#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Keep the result list of the three-dimensional Ising research: one searchable list, without a dependency graph.

Three layers are searched together, each labelled as such:

* record: results distilled by hand into result/record/<name>.yaml, each with its claim, conditions, scope, the
  level of verification its evidence supports, and its locations in the original documents.
* legacy: a read-only projection of the Phase 1 Finding DAG, read where it lies; it is an old version and was not
  reviewed again.
* source: the locatable entries of every original document in the configured sources, that is Markdown headings,
  labelled TeX theorems and Lean theorem declarations; an entry not distilled into a record is an index into the
  original only.

A location is <repository>/<path in the repository>#<anchor>@<Git blob prefix of the file>. The blob is filled by
pin; check then reports a record whose original changed since. Configuration: config/result.yaml.

Commands:
    query <word ...>  Search the three layers; every word must occur. --layer, --status, --topic, --unit and --limit
                      narrow the search; --json prints JSON lines.
    check             Validate the records: fields and values, unique IDs, locations that exist, anchors, the blob of
                      each original, repeated locations and similar claims. Exit 1 on a violation.
    pin               Record the blob of the original in each location that has none; --refresh renews all of them,
                      after the records were reviewed against the changed originals.
    build             Write result/RESULT.out.md, the list of records; result/COVERAGE.out.md, the coverage of each
                      source and unit; and result/result.json. --dry-run only prints what would change.
    status            Print the counts of the three layers.

The source index is kept in result/.cache/ and refreshed by file modification time on every command.
"""

import argparse
import difflib
import fnmatch
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
CONFIG = yaml.safe_load((ROOT / "config" / "result.yaml").read_text())
RESEARCH = Path.home() / "Project" / "Research"
REPOSITORY = {r["name"]: RESEARCH / r["path"] for r in CONFIG["repository_list"]}
URL = {r["name"]: r.get("url") for r in CONFIG["repository_list"]}
RECORD = ROOT / CONFIG["record"]
OUTPUT = ROOT / "result"
CACHE = OUTPUT / ".cache"
LOCATION = re.compile(r"^(?P<repository>[A-Za-z0-9._-]+)/(?P<path>[^#@]+)(?:#(?P<anchor>[^@]*))?(?:@(?P<blob>[0-9a-f]{7,40}))?$")
ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
TEX_SECTION = re.compile(r"\\(section|subsection|subsubsection)\*?\{([^}]*)\}")
TEX_THEOREM = re.compile(r"\\begin\{(theorem|lemma|proposition|corollary|conjecture|claim|definition|remark)\}"
                         r"(?:\[([^\]]*)\])?\s*(?:\\label\{([^}]*)\})?")
LEAN_DECLARATION = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+)?(theorem|lemma)\s+([^\s:(\[{]+)",
                              re.M)
LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")


# Locations


def blob(data):
    """The Git blob hash of a file's content."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def parse(location):
    m = LOCATION.match(location)
    return m.groupdict() if m else None


def slug(text):
    """The anchor GitHub gives a heading."""
    text = LINK.sub(lambda m: m.group(1), re.sub(r"<[^>]+>", "", text)).replace("`", "")
    return re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")


def entries(path, text):
    """The locatable entries of a document: (anchor, title, line, excerpt)."""
    out = []
    if path.suffix == ".md":
        lines = text.splitlines()
        fence, seen = False, Counter()
        for i, line in enumerate(lines):
            if FENCE.match(line):
                fence = not fence
                continue
            m = None if fence else HEADING.match(line)
            if m:
                anchor = slug(m.group(2))
                seen[anchor] += 1
                if seen[anchor] > 1:
                    anchor = f"{anchor}-{seen[anchor] - 1}"
                excerpt = next((x.strip() for x in lines[i + 1:i + 8] if x.strip() and not HEADING.match(x)), "")
                out.append((anchor, m.group(2), i + 1, excerpt[:200]))
    elif path.suffix == ".tex":
        for m in TEX_SECTION.finditer(text):
            out.append((slug(m.group(2)), m.group(2), text.count("\n", 0, m.start()) + 1, ""))
        for m in TEX_THEOREM.finditer(text):
            title = m.group(1) + (f" ({m.group(2)})" if m.group(2) else "")
            excerpt = re.sub(r"\s+", " ", text[m.end():m.end() + 240]).strip()
            out.append((m.group(3) or "", title, text.count("\n", 0, m.start()) + 1, excerpt[:200]))
    elif path.suffix == ".lean":
        for m in LEAN_DECLARATION.finditer(text):
            before = text[max(0, m.start() - 600):m.start()]
            doc = re.search(r"/--(.*?)-/\s*$", before, re.S)
            excerpt = re.sub(r"\s+", " ", doc.group(1)).strip() if doc else ""
            out.append((m.group(2), f"{m.group(1)} {m.group(2)}", text.count("\n", 0, m.start()) + 1, excerpt[:200]))
    return out


# Source index


def unit_of(source, relative):
    """The research unit of a file, relative to the root of its source."""
    if source["unit"] == ".":
        return source["name"]
    return relative.parts[0] if len(relative.parts) > 1 else source["name"]


def scan():
    """The documents of every source: {(repository, path): (source, unit, file)}."""
    out = {}
    exclude = set(CONFIG.get("exclude", []))
    for source in CONFIG["source_list"]:
        base = REPOSITORY[source["repository"]]
        root = (base / source["root"]).resolve() if source["root"] != "." else base.resolve()
        if not root.exists():
            continue
        skip = exclude | set(source.get("exclude", []))
        for file in sorted(root.rglob("*")):
            if file.suffix not in CONFIG["include"] or not file.is_file():
                continue
            relative = file.relative_to(root)
            if any(part in skip for part in relative.parts):
                continue
            path = file.relative_to(base.resolve()).as_posix()
            out[(source["repository"], path)] = (source, unit_of(source, relative), file)
    return out


def index():
    """The source index, refreshed by modification time: {(repository, path): document}."""
    CACHE.mkdir(parents=True, exist_ok=True)
    cache_file = CACHE / "index.json"
    old = json.loads(cache_file.read_text()) if cache_file.exists() else {}
    new = {}
    for (repository, path), (source, unit, file) in scan().items():
        key = f"{repository}/{path}"
        stat = file.stat()
        stamp = [stat.st_mtime_ns, stat.st_size]
        if key in old and old[key]["stamp"] == stamp:
            new[key] = old[key]
            new[key]["source"], new[key]["unit"] = source["name"], unit
            continue
        data = file.read_bytes()
        text = data.decode("utf-8", "replace")
        new[key] = {"stamp": stamp, "blob": blob(data), "source": source["name"], "unit": unit,
                    "entry": entries(file, text)}
    if new != old:
        # several readers may run at once: write aside, then rename
        temporary = cache_file.with_suffix(f".{os.getpid()}.tmp")
        temporary.write_text(json.dumps(new, ensure_ascii=False))
        os.replace(temporary, cache_file)
    return new


# Records


def load_records():
    """[(file name, unit header, record)] from result/record/."""
    out = []
    for file in sorted(RECORD.glob("*.yaml")):
        data = yaml.safe_load(file.read_text()) or {}
        for record in data.get("result_list") or []:
            out.append((file.name, data, record))
    return out


def text_of(record):
    return " ".join(str(record.get(k) or "") for k in ("id", "title", "claim", "condition", "scope"))


def label(record):
    """The flags a record shows: its kind, level, conditionality and retraction."""
    flag = [CONFIG["status"][record["verification"]["status"]].split("：")[0]]
    if (record.get("condition") or "").strip():
        flag.append("条件性")
    if record.get("kind") != "conclusion":
        flag.insert(0, CONFIG["kind"][record["kind"]])
    if record.get("retraction"):
        flag.insert(0, "已撤回")
    return flag


# Commands


def command_query(argument):
    words = [w.lower() for w in argument.word]
    match = lambda text: all(w in text.lower() for w in words)  # noqa: E731
    out = []
    if argument.layer in (None, "record"):
        for name, head, record in load_records():
            if argument.status and record.get("verification", {}).get("status") != argument.status:
                continue
            if argument.topic and argument.topic not in (record.get("topic_list") or []):
                continue
            if argument.unit and argument.unit not in (head.get("unit") or ""):
                continue
            if match(text_of(record) + " " + " ".join(record.get("source_location_list") or [])):
                out.append({"layer": "record", "id": record["id"], "flag": label(record), "title": record["title"],
                            "claim": record["claim"], "condition": record.get("condition") or "",
                            "location": record.get("source_location_list") or []})
    if argument.layer in (None, "legacy") and not (argument.status or argument.topic or argument.unit):
        legacy = CONFIG["legacy"]
        graph = json.loads((REPOSITORY[legacy["repository"]] / legacy["path"]).read_text())
        for node in graph["node"]:
            if node.get("kind") == "source":
                continue
            if match(" ".join(str(node.get(k) or "") for k in ("id", "title", "summary"))):
                out.append({"layer": "legacy", "id": node["id"], "flag": ["旧版", "未复核", node.get("kind"),
                                                                         node.get("state")],
                            "title": node.get("title", ""), "claim": node.get("summary", ""),
                            "location": [f"{legacy['source_repository']}/{s}" for s in node.get("source") or []]})
    if argument.layer in (None, "source") and not (argument.status or argument.topic):
        for key, document in index().items():
            if argument.unit and argument.unit not in document["unit"]:
                continue
            for anchor, title, line, excerpt in document["entry"]:
                if match(f"{key} {title} {excerpt}"):
                    out.append({"layer": "source", "id": "", "flag": ["原文索引"], "title": title, "claim": excerpt,
                                "location": [f"{key}#{anchor}"], "line": line})
    shown = Counter()
    for item in out:
        if shown[item["layer"]] >= argument.limit:
            continue
        shown[item["layer"]] += 1
        if argument.json:
            print(json.dumps(item, ensure_ascii=False))
            continue
        flag = " · ".join(str(f) for f in item["flag"] if f)
        head = f"[{item['layer']} · {flag}]" + (f" {item['id']} —" if item["id"] else "")
        print(f"{head} {item['title']}")
        if item["claim"]:
            print(f"    {item['claim'][:300]}")
        if item.get("condition"):
            print(f"    条件：{item['condition'][:200]}")
        for location in item["location"][:3]:
            print(f"    {location}")
    total = Counter(item["layer"] for item in out)
    print(f"# {', '.join(f'{layer} {total[layer]}' for layer in ('record', 'legacy', 'source'))}"
          + (f"; showing at most {argument.limit} per layer" if any(v > argument.limit for v in total.values())
             else ""), file=sys.stderr)
    return 0


def findings():
    """Violations and notes of the records."""
    violation, note = [], []
    records = load_records()
    documents = index()
    seen = {}
    for name, head, record in records:
        where = f"{name}: {record.get('id', '?')}"
        for key in ("id", "kind", "title", "claim", "verification", "source_location_list", "topic_list"):
            if not record.get(key):
                violation.append(f"{where}: missing {key}")
        if record.get("id") and not ID.match(record["id"]):
            violation.append(f"{where}: id is not a slug")
        if record.get("id") in seen:
            violation.append(f"{where}: id also in {seen[record['id']]}")
        seen[record.get("id")] = name
        if record.get("kind") and record["kind"] not in CONFIG["kind"]:
            violation.append(f"{where}: kind {record['kind']!r} is not in config/result.yaml")
        status = (record.get("verification") or {}).get("status")
        if status not in CONFIG["status"]:
            violation.append(f"{where}: verification status {status!r} is not in config/result.yaml")
        if status in ("partial_review", "chain_review", "formal_verification") and \
                not (record.get("verification") or {}).get("record_location_list"):
            violation.append(f"{where}: {status} needs the location of its review or proof")
        for topic in record.get("topic_list") or []:
            if topic not in CONFIG["topic"]:
                violation.append(f"{where}: topic {topic!r} is not in config/result.yaml")
        locations = list(record.get("source_location_list") or []) + \
            list((record.get("verification") or {}).get("record_location_list") or []) + \
            ([record["retraction"]["location"]] if (record.get("retraction") or {}).get("location") else [])
        for location in locations:
            v, n = check_location(location, documents)
            violation += [f"{where}: {x}" for x in v]
            note += [f"{where}: {x}" for x in n]
    ids = set(seen)
    for name, head, record in records:
        for key in ("target_id", "duplicate_id"):
            if record.get(key) and record[key] not in ids:
                violation.append(f"{name}: {record['id']}: {key} {record[key]!r} is not a record")
    # repeated locations and similar claims
    place = defaultdict(list)
    for name, head, record in records:
        for location in record.get("source_location_list") or []:
            p = parse(location)
            if p:
                place[(p["repository"], p["path"], p["anchor"] or "")].append(record["id"])
    linked = {(r["id"], r["duplicate_id"]) for _, _, r in records if r.get("duplicate_id")}
    for where, ids_here in place.items():
        pairs = [(a, b) for a in ids_here for b in ids_here if a < b and (a, b) not in linked and (b, a) not in linked]
        if pairs:
            note.append(f"{where[0]}/{where[1]}#{where[2]}: located by {', '.join(sorted(set(ids_here)))}")
    claims = [(r["id"], re.sub(r"\s+", " ", r.get("claim") or "")) for _, _, r in records]
    for i, (a, ca) in enumerate(claims):
        for b, cb in claims[i + 1:]:
            if (a, b) in linked or (b, a) in linked:
                continue
            matcher = difflib.SequenceMatcher(None, ca, cb)
            if matcher.real_quick_ratio() >= CONFIG["similarity"] and matcher.quick_ratio() >= CONFIG["similarity"] \
                    and matcher.ratio() >= CONFIG["similarity"]:
                note.append(f"{a} and {b}: similar claims; mark one with duplicate_id if they are the same result")
    return violation, note


def check_location(location, documents):
    p = parse(location)
    if not p:
        return [f"location {location!r} is not <repository>/<path>#<anchor>@<blob>"], []
    if p["repository"] not in REPOSITORY:
        return [f"location {location!r}: repository not in config/result.yaml"], []
    file = REPOSITORY[p["repository"]] / p["path"]
    if not file.is_file():
        return [f"location {location!r}: no such file"], []
    violation, note = [], []
    key = f"{p['repository']}/{p['path']}"
    document = documents.get(key)
    if p["anchor"]:
        anchors = {e[0] for e in document["entry"]} if document else {e[0] for e in entries(file, file.read_text(
            errors="replace"))}
        if p["anchor"] not in anchors and not re.fullmatch(r"L\d+(-L\d+)?", p["anchor"]):
            violation.append(f"location {location!r}: no such anchor")
    current = document["blob"] if document else blob(file.read_bytes())
    if not p["blob"]:
        note.append(f"location {key}: not pinned; run pin")
    elif not current.startswith(p["blob"]):
        note.append(f"location {key}: the original changed since it was read; review the record, then pin --refresh")
    return violation, note


def command_check(argument):
    violation, note = findings()
    for line in note:
        print("note       " + line)
    for line in violation:
        print("violation  " + line)
    print(f"{len(violation)} violations, {len(note)} notes")
    return 1 if violation else 0


def command_pin(argument):
    documents = index()
    changed = 0
    for file in sorted(RECORD.glob("*.yaml")):
        text = file.read_text()
        new = text

        def fill(m):
            nonlocal changed
            location = m.group(0)
            p = parse(location)
            if not p or p["repository"] not in REPOSITORY:
                return location
            if p["blob"] and not argument.refresh:
                return location
            target = REPOSITORY[p["repository"]] / p["path"]
            if not target.is_file():
                return location
            key = f"{p['repository']}/{p['path']}"
            current = documents[key]["blob"] if key in documents else blob(target.read_bytes())
            base = location.split("@")[0]
            if location != f"{base}@{current[:12]}":
                changed += 1
            return f"{base}@{current[:12]}"

        new = re.sub(r"(?<=['\"\s-])(?:" + "|".join(map(re.escape, REPOSITORY)) + r")/[^\s'\"#@]+(?:#[^\s'\"@]*)?"
                     r"(?:@[0-9a-f]{7,40})?(?=['\"\s,\]]|$)", fill, text, flags=re.M)
        if new != text:
            file.write_text(new)
    print(f"{changed} locations pinned")
    return 0


def link(location):
    """A Markdown link to a location, relative to result/, for reading on this machine."""
    p = parse(location)
    if not p or p["repository"] not in REPOSITORY:
        return location
    target = (REPOSITORY[p["repository"]] / p["path"]).resolve()
    relative = Path(*[".."] * (len(OUTPUT.resolve().relative_to(RESEARCH).parts))) / target.relative_to(RESEARCH)
    anchor = f"#{p['anchor']}" if p["anchor"] else ""
    return f"[{p['repository']}/{p['path']}{anchor}]({relative.as_posix()}{anchor})"


def render(records):
    """result/RESULT.out.md."""
    out = ["# Result", "",
           "<!-- 由 script/result/result.py build 按 result/record/ 与 config/result.yaml 生成，勿直接修改。 -->", "",
           "三维临界 Ising 研究结果的人工提炼列表，逐条给出陈述、条件、适用范围、核验程度与原文位置。"
           "列表只做导航，采用结论前回到原文；未提炼的原文与旧版 Finding DAG 用 "
           "`uv run script/result/result.py query <词>` 一并检索，覆盖见 [COVERAGE.out.md](COVERAGE.out.md)。", ""]
    count = Counter(r["verification"]["status"] for _, _, r in records)
    out.append("核验程度按证据定，不因引用次数升格；有未证前提的标为条件性。")
    out.append("")
    for status, meaning in CONFIG["status"].items():
        out.append(f"* **{meaning.split('：')[0]}**（{count[status]} 条）：{meaning.split('：', 1)[1]}")
    out.append("")
    flagged = [x for x in records if x[2].get("retraction") or x[2]["kind"] in ("counterexample", "erratum")]
    if flagged:
        out += ["## 撤回、反例与勘误", ""]
        out += [entry(head, record) for _, head, record in flagged]
    for topic, title in CONFIG["topic"].items():
        group = [x for x in records if topic == (x[2].get("topic_list") or ["other"])[0]
                 and not (x[2].get("retraction") or x[2]["kind"] in ("counterexample", "erratum"))]
        if not group:
            continue
        out += [f"## {title}", ""]
        order = list(CONFIG["status"])[::-1]
        group.sort(key=lambda x: (order.index(x[2]["verification"]["status"]), x[2]["id"]))
        out += [entry(head, record) for _, head, record in group]
    return "\n".join(out).rstrip("\n") + "\n"


def entry(head, record):
    flag = " · ".join(label(record))
    lines = [f"### {record['title']}", "", f"`{record['id']}` · {flag}", "", record["claim"].strip(), ""]
    if (record.get("condition") or "").strip():
        lines += [f"* 条件：{record['condition'].strip()}"]
    if (record.get("scope") or "").strip():
        lines += [f"* 范围：{record['scope'].strip()}"]
    if record.get("retraction"):
        lines += [f"* 撤回：{record['retraction'].get('note', '')} {link(record['retraction'].get('location', ''))}"]
    if record.get("target_id"):
        lines += [f"* 更正：`{record['target_id']}`"]
    if record.get("duplicate_id"):
        lines += [f"* 与 `{record['duplicate_id']}` 为同一结果"]
    lines += ["* 原文：" + "；".join(link(x) for x in record["source_location_list"])]
    evidence = (record.get("verification") or {}).get("record_location_list") or []
    if evidence:
        lines += ["* 核验：" + "；".join(link(x) for x in evidence)]
    return "\n".join(lines) + "\n"


def coverage(records, documents):
    """result/COVERAGE.out.md: per source and unit, the documents, locatable entries and records, and the documents
    that the legacy Finding DAG processed."""
    legacy = CONFIG["legacy"]
    graph = json.loads((REPOSITORY[legacy["repository"]] / legacy["path"]).read_text())
    old = {f"{legacy['source_repository']}/{s.split('#')[0]}" for n in graph["node"] if n.get("kind") != "source"
           for s in n.get("source") or []}
    cited = defaultdict(set)
    stale = Counter()
    for name, head, record in records:
        for location in record.get("source_location_list") or []:
            p = parse(location)
            if not p:
                continue
            key = f"{p['repository']}/{p['path']}"
            if key in documents:
                cited[key].add(record["id"])
                if p["blob"] and not documents[key]["blob"].startswith(p["blob"]):
                    stale[documents[key]["unit"], documents[key]["source"]] += 1
    out = ["# Coverage", "",
           "<!-- 由 script/result/result.py build 生成，勿直接修改。 -->", "",
           "按来源与研究单元统计：原文份数、可定位条目数（Markdown 标题、带标签的 TeX 定理、Lean 定理声明）、"
           "人工提炼的记录数、被记录引用的原文份数，以及原文在提炼后改过的记录数。未被引用的原文只在原文索引中可查；"
           "收录目录不等于覆盖。", ""]
    for source in CONFIG["source_list"]:
        docs = {k: d for k, d in documents.items() if d["source"] == source["name"]}
        if not docs:
            continue
        units = sorted({d["unit"] for d in docs.values()})
        record_count = {u: len({i for k, d in docs.items() if d["unit"] == u for i in cited.get(k, ())}) for u in units}
        legacy_docs = sum(1 for k in docs if k in old)
        out += [f"## {source['title']}", "",
                f"`{source['repository']}/{source['root']}`：{len(units)} 个单元，{len(docs)} 份原文，"
                f"{sum(len(d['entry']) for d in docs.values())} 个可定位条目，"
                f"{sum(record_count.values())} 条记录；{sum(1 for u in units if not record_count[u])} 个单元尚无记录"
                + (f"；旧版 Finding DAG 处理过其中 {legacy_docs} 份，其余 {len(docs) - legacy_docs} 份只在原文索引中"
                   if legacy_docs else "") + "。", "",
                "| 单元 | 原文 | 条目 | 记录 | 引用的原文 | 旧版处理的原文 | 原文已改 |",
                "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
        for unit in units:
            unit_docs = [k for k, d in docs.items() if d["unit"] == unit]
            out.append(f"| `{unit}` | {len(unit_docs)} | {sum(len(docs[k]['entry']) for k in unit_docs)} | "
                       f"{record_count[unit]} | {sum(1 for k in unit_docs if cited.get(k))} | "
                       f"{sum(1 for k in unit_docs if k in old)} | {stale[unit, source['name']]} |")
        out.append("")
    kinds = Counter(n.get("kind") for n in graph["node"] if n.get("kind") != "source")
    out += [f"## {legacy['title']}", "",
            f"只读投影 `{legacy['repository']}/{legacy['path']}`："
            + "，".join(f"{k} {v} 条" for k, v in kinds.most_common())
            + "；不重誊，检索时直接读取。", ""]
    return "\n".join(out).rstrip("\n") + "\n"


def command_build(argument):
    violation, _ = findings()
    if violation:
        for line in violation:
            print("violation  " + line)
        print("check the records first")
        return 1
    records = [(n, h, r) for n, h, r in load_records()]
    documents = index()
    files = {
        OUTPUT / "RESULT.out.md": render(records),
        OUTPUT / "COVERAGE.out.md": coverage(records, documents),
        OUTPUT / "result.json": json.dumps({"result_list": [dict(r, unit=h.get("unit")) for _, h, r in records]},
                                           ensure_ascii=False, indent=1, sort_keys=True) + "\n",
    }
    for path, text in files.items():
        if not path.exists() or path.read_text() != text:
            print(f"{'would write' if argument.dry_run else 'wrote'} {path.relative_to(ROOT)}")
            if not argument.dry_run:
                path.write_text(text)
    return 0


def command_status(argument):
    records = load_records()
    documents = index()
    legacy = CONFIG["legacy"]
    graph = json.loads((REPOSITORY[legacy["repository"]] / legacy["path"]).read_text())
    print(f"record  {len(records)} in {len({n for n, _, _ in records})} files: "
          + ", ".join(f"{k} {v}" for k, v in Counter(r['verification']['status'] for _, _, r in records).items()))
    print(f"legacy  {sum(1 for n in graph['node'] if n.get('kind') != 'source')} nodes, read-only")
    print(f"source  {len(documents)} documents, {sum(len(d['entry']) for d in documents.values())} entries")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    query = sub.add_parser("query")
    query.add_argument("word", nargs="+")
    query.add_argument("--layer", choices=["record", "legacy", "source"])
    query.add_argument("--status", choices=list(CONFIG["status"]))
    query.add_argument("--topic", choices=list(CONFIG["topic"]))
    query.add_argument("--unit")
    query.add_argument("--limit", type=int, default=20)
    query.add_argument("--json", action="store_true")
    sub.add_parser("check")
    pin = sub.add_parser("pin")
    pin.add_argument("--refresh", action="store_true")
    build = sub.add_parser("build")
    build.add_argument("--dry-run", action="store_true")
    sub.add_parser("status")
    argument = parser.parse_args()
    return {"query": command_query, "check": command_check, "pin": command_pin, "build": command_build,
            "status": command_status}[argument.command](argument)


if __name__ == "__main__":
    sys.exit(main())
