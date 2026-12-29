#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Keep the result list of the three-dimensional Ising research: one searchable list, without a dependency graph.

Three layers are searched together, each labelled as such:

* record: results distilled into result/record/<name>.yaml by a model or a person, named in the file's extraction,
  each with its claim, conditions, scope, the
  level of verification its evidence supports, and its locations in the original documents.
* legacy: a read-only projection of the Phase 1 Finding DAG; it is an old version and was not reviewed again.
* source: the locatable entries of every original document in the configured sources, that is Markdown headings,
  labelled TeX theorems and Lean theorem declarations; an entry not distilled into a record is an index into the
  original only.

A location is <repository>/<path in the repository>#<anchor>@<Git blob prefix of the file>. The blob is filled by
pin; check then reports a record whose original changed since. Configuration: config/result.yaml.

The legacy layer and the source index live in the SQLite file result/.cache/index.sqlite. query only reads it, so
many sessions can search at once; index refreshes it, reading only the files whose time or size changed.

Commands:
    query <word ...>  Search the three layers; every word must occur, in any case. --layer, --status, --topic, --unit
                      and --limit narrow the search; --json prints JSON lines. Read-only.
    index             Refresh the source index and the legacy layer from the originals.
    check             Validate the records: fields and values, unique IDs, locations that exist, anchors, the blob of
                      each original, repeated locations and similar claims. Exit 1 on a violation. check, pin and
                      build take --file NAME to work on finished record files while others are still being written.
    pin               Record the blob of the original in each location that has none; --refresh renews all of them,
                      after the records were reviewed against the changed originals.
    build             Refresh the index, then write result/RESULT.out.md, the list of records with links to the source
                      commits; result/COVERAGE.out.md, the coverage of each source and unit; and result/result.json.
                      --dry-run only prints what would change.
    status            Print the counts of the three layers and the time of the index.
    packet --unit U   Cut the next packet, looking at linked sources first and then unlinked Markdown in work/.
                      Use --whole for one input item per document. Writes result/packet/<name>.md and .json.
    run <packet>      Run one packet with codex exec, read-only and without subagents, then ingest its output.
                      Inherit CODEX_HOME and use the model and effort from config/result.yaml. One packet at a time.
    ingest <packet>   Turn the JSON output of a packet into records of result/record/<unit>.yaml, keeping IDs unique,
                      and log the packet with its dispositions and token use in result/packet/ledger.jsonl. When
                      that file names another extractor, the records go to result/record/<unit>-<model>.yaml.
"""

import argparse
import datetime
import time
import difflib
import hashlib
import json
import re
import sqlite3
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path

import yaml

LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
ROOT = Path(__file__).resolve().parents[2]
CONFIG = yaml.load((ROOT / "config" / "result.yaml").read_text(), Loader=LOADER)
RESEARCH = Path.home() / "Project" / "Research"
REPOSITORY = {r["name"]: RESEARCH / r["path"] for r in CONFIG["repository_list"]}
URL = {r["name"]: r.get("url") for r in CONFIG["repository_list"]}
REVISION = {r["name"]: r["revision"] for r in CONFIG["repository_list"] if "revision" in r}
RECORD = ROOT / CONFIG["record"]
OUTPUT = ROOT / "result"
INDEX = OUTPUT / ".cache" / "index.sqlite"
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
SCHEMA = """
CREATE TABLE IF NOT EXISTS document(key TEXT PRIMARY KEY, repository TEXT, path TEXT, source TEXT, unit TEXT,
                                    mtime INTEGER, size INTEGER, blob TEXT);
CREATE TABLE IF NOT EXISTS entry(key TEXT, anchor TEXT, title TEXT, line INTEGER, excerpt TEXT, text TEXT);
CREATE INDEX IF NOT EXISTS entry_key ON entry(key);
CREATE TABLE IF NOT EXISTS legacy(id TEXT, kind TEXT, state TEXT, title TEXT, summary TEXT, location TEXT, text TEXT);
CREATE TABLE IF NOT EXISTS meta(name TEXT PRIMARY KEY, value TEXT);
"""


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


@cache
def source_root(name):
    """Keep files from a fixed revision available for indexing, citation checks and later packet reads."""
    repo = REPOSITORY[name]
    if name not in REVISION or not repo.exists():
        return repo
    rev = REVISION[name]
    if not re.fullmatch("[0-9a-f]{40}", rev):
        raise ValueError(f"Expected a full commit for {name}")
    dest = INDEX.parent / "source" / name / rev
    for source in CONFIG["source_list"]:
        if source["repository"] != name:
            continue
        root = source["root"]
        tree = subprocess.check_output(["git", "-C", repo, "ls-tree", "-r", "-z", rev, "--", root])
        if not tree:
            raise ValueError(f"Missing {name}/{root} at {rev}")
        for row in tree.decode().rstrip("\0").split("\0"):
            meta, path = row.split("\t", 1)
            mode, kind, oid = meta.split()
            file = dest / path
            if kind != "blob" or not mode.startswith("100") or file.suffix not in CONFIG["include"]:
                continue
            if file.is_file() and blob(file.read_bytes()) == oid:
                continue
            file.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=file.parent, delete=False) as temp:
                temp.write(subprocess.check_output(["git", "-C", repo, "cat-file", "blob", oid]))
            Path(temp.name).replace(file)
    return dest


def scan():
    """The documents of every source: {(repository, path): (source, unit, file)}."""
    out = {}
    exclude = set(CONFIG.get("exclude", []))
    for source in CONFIG["source_list"]:
        base = source_root(source["repository"])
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


def connect(write=False):
    """The index: read-only unless write, so that queries never block one another."""
    if write:
        INDEX.parent.mkdir(parents=True, exist_ok=True)
        db = sqlite3.connect(INDEX, timeout=120)
        db.execute("PRAGMA journal_mode=WAL")
        db.executescript(SCHEMA)
        return db
    if not INDEX.exists():
        raise SystemExit("no index yet: run `uv run script/result/result.py index`")
    return sqlite3.connect(f"file:{INDEX}?mode=ro", uri=True, timeout=120)


def indexed_at(db):
    return (db.execute("SELECT value FROM meta WHERE name='indexed_at'").fetchone() or ["?"])[0]


def refresh():
    """Bring the index up to date with the originals; return (changed, removed, total)."""
    db = connect(write=True)
    known = {k: (m, z, s, u) for k, m, z, s, u in db.execute("SELECT key, mtime, size, source, unit FROM document")}
    files = scan()
    changed = 0
    with db:
        for (repository, path), (source, unit, file) in files.items():
            key = f"{repository}/{path}"
            stat = file.stat()
            old = known.get(key)
            if old and old[:2] == (stat.st_mtime_ns, stat.st_size):
                if old[2:] != (source["name"], unit):
                    db.execute("UPDATE document SET source=?, unit=? WHERE key=?", (source["name"], unit, key))
                continue
            data = file.read_bytes()
            rows = entries(file, data.decode("utf-8", "replace"))
            db.execute("DELETE FROM entry WHERE key=?", (key,))
            db.execute("INSERT OR REPLACE INTO document VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                       (key, repository, path, source["name"], unit, stat.st_mtime_ns, stat.st_size, blob(data)))
            db.executemany("INSERT INTO entry VALUES (?, ?, ?, ?, ?, ?)",
                           [(key, a, t, n, x, f"{key} {t} {x}".lower()) for a, t, n, x in rows])
            changed += 1
        removed = set(known) - {f"{r}/{p}" for r, p in files}
        for key in removed:
            db.execute("DELETE FROM entry WHERE key=?", (key,))
            db.execute("DELETE FROM document WHERE key=?", (key,))
        legacy = CONFIG["legacy"]
        data = (REPOSITORY[legacy["repository"]] / legacy["path"]).read_bytes()
        stamp = blob(data)
        if (db.execute("SELECT value FROM meta WHERE name='legacy'").fetchone() or [None])[0] != stamp:
            db.execute("DELETE FROM legacy")
            rows = []
            for node in json.loads(data)["node"]:
                if node.get("kind") == "source":
                    continue
                location = json.dumps([f"{legacy['source_repository']}/{x}" for x in node.get("source") or []])
                text = " ".join(str(node.get(k) or "") for k in ("id", "title", "summary")).lower()
                rows.append((node["id"], node.get("kind"), node.get("state"), node.get("title", ""),
                             node.get("summary", ""), location, text))
            db.executemany("INSERT INTO legacy VALUES (?, ?, ?, ?, ?, ?, ?)", rows)
            db.execute("INSERT OR REPLACE INTO meta VALUES ('legacy', ?)", (stamp,))
        now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds")
        db.execute("INSERT OR REPLACE INTO meta VALUES ('indexed_at', ?)", (now,))
    db.close()
    return changed, len(removed), len(files)


# Records


ONLY = None  # the record files that check, pin and build are limited to, from --file


def record_files():
    files = sorted(RECORD.glob("*.yaml"))
    if ONLY:
        missing = set(ONLY) - {f.name for f in files}
        if missing:
            raise SystemExit(f"no such record file: {', '.join(sorted(missing))}")
        files = [f for f in files if f.name in ONLY]
    return files


def load_records():
    """[(file name, unit header, record)] from result/record/."""
    out = []
    for file in record_files():
        data = yaml.load(file.read_text(), Loader=LOADER) or {}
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


class Original:
    """The originals read during one run: their blob and anchors, each file read once."""

    def __init__(self):
        self.seen = {}

    def __call__(self, repository, path):
        key = (repository, path)
        if key not in self.seen:
            file = source_root(repository) / path
            if not file.is_file():
                self.seen[key] = None
            else:
                data = file.read_bytes()
                self.seen[key] = (blob(data), {e[0] for e in entries(file, data.decode("utf-8", "replace"))})
        return self.seen[key]


# Commands


def command_query(argument):
    words = [w.lower() for w in argument.word]
    out = []
    if argument.layer in (None, "record"):
        for name, head, record in load_records():
            if argument.status and record.get("verification", {}).get("status") != argument.status:
                continue
            if argument.topic and argument.topic not in (record.get("topic_list") or []):
                continue
            if argument.unit and argument.unit not in (head.get("unit") or ""):
                continue
            text = (text_of(record) + " " + " ".join(record.get("source_location_list") or [])).lower()
            if all(w in text for w in words):
                out.append({"layer": "record", "id": record["id"], "flag": label(record), "title": record["title"],
                            "claim": record["claim"], "condition": record.get("condition") or "",
                            "scope": record.get("scope") or "",
                            "location": record.get("source_location_list") or []})
    narrow = argument.status or argument.topic
    db = connect() if argument.layer != "record" else None
    like = " AND ".join(["text LIKE ?"] * len(words))
    pattern = [f"%{w}%" for w in words]
    if argument.layer in (None, "legacy") and not (narrow or argument.unit):
        for row in db.execute(f"SELECT id, kind, state, title, summary, location FROM legacy WHERE {like} LIMIT ?",
                              pattern + [argument.limit + 1]):
            out.append({"layer": "legacy", "id": row[0], "flag": ["旧版", "未复核", row[1], row[2]], "title": row[3],
                        "claim": row[4], "location": json.loads(row[5])})
    if argument.layer in (None, "source") and not narrow:
        unit = " AND document.unit LIKE ?" if argument.unit else ""
        query = (f"SELECT entry.key, anchor, title, line, excerpt FROM entry JOIN document ON entry.key = document.key "
                 f"WHERE {like}{unit} LIMIT ?")
        for row in db.execute(query, pattern + ([f"%{argument.unit}%"] if argument.unit else []) + [argument.limit + 1]):
            out.append({"layer": "source", "id": "", "flag": ["原文索引"], "title": row[2], "claim": row[4],
                        "location": [f"{row[0]}#{row[1]}"], "line": row[3]})
    shown = Counter()
    for item in out:
        if shown[item["layer"]] >= argument.limit:
            continue
        shown[item["layer"]] += 1
        if argument.json:
            print(json.dumps(item, ensure_ascii=False))
            continue
        flag = " · ".join(str(f) for f in item["flag"] if f)
        print(f"[{item['layer']} · {flag}]" + (f" {item['id']} —" if item["id"] else "") + f" {item['title']}")
        if item["claim"]:
            claim = item["claim"] if item["layer"] == "record" else item["claim"][:300]
            print(f"    {claim}")
        if item.get("condition"):
            print(f"    条件：{item['condition']}")
        if item.get("scope"):
            print(f"    范围：{item['scope']}")
        for location in item["location"][:3]:
            print(f"    {location}")
    total = Counter(item["layer"] for item in out)
    indexed = indexed_at(db) if db else ""
    more = any(total[layer] > argument.limit for layer in total)
    print(f"# {', '.join(f'{layer} {total[layer]}' + ('+' if total[layer] > argument.limit else '') for layer in ('record', 'legacy', 'source'))}"
          + (f"; at most {argument.limit} shown per layer" if more else "")
          + (f"; index of {indexed}" if indexed else ""), file=sys.stderr)
    return 0


def findings():
    """Violations and notes of the records."""
    violation, note = [], []
    records = load_records()
    original = Original()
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
            v, n = check_location(location, original)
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
    for where, here in place.items():
        if any((a, b) not in linked and (b, a) not in linked for a in here for b in here if a < b):
            note.append(f"{where[0]}/{where[1]}#{where[2]}: located by {', '.join(sorted(set(here)))}")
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


def moved(location):
    """Where the paragraph that a packet item located by line range now stands, found by the hash of its text in
    the ledger: the new location, the same one when only other text changed, or None when the paragraph itself
    changed or the location has no hash."""
    if not hasattr(moved, "hash"):
        moved.hash = {e["location"]: e["hash"] for row in ledger() for e in row.get("item_state") or []}
    base, _, _ = location.partition("@")
    p = parse(base)
    if not p or not re.fullmatch(r"L\d+(-L\d+)?", p["anchor"] or "") or base not in moved.hash:
        return None
    file = source_root(p["repository"]) / p["path"]
    if not file.is_file():
        return None
    for item in items_of(f"{p['repository']}/{p['path']}", file.suffix, file.read_text(errors="replace")):
        if item.hash == moved.hash[base]:
            return item.location
    return None


def check_location(location, original):
    p = parse(location)
    if not p:
        return [f"location {location!r} is not <repository>/<path>#<anchor>@<blob>"], []
    if p["repository"] not in REPOSITORY:
        return [f"location {location!r}: repository not in config/result.yaml"], []
    found = original(p["repository"], p["path"])
    if found is None:
        return [f"location {location!r}: no such file"], []
    current, anchors = found
    violation, note = [], []
    if p["anchor"] and p["anchor"] not in anchors and not re.fullmatch(r"L\d+(-L\d+)?", p["anchor"]):
        violation.append(f"location {location!r}: no such anchor")
    key = f"{p['repository']}/{p['path']}"
    if not p["blob"]:
        note.append(f"location {key}: not pinned; run pin")
    elif not current.startswith(p["blob"]):
        new = moved(location)
        if new and new != location.split("@")[0]:
            note.append(f"location {location.split('@')[0]}: the paragraph moved to {new}; pin --refresh relocates it")
        elif new:
            note.append(f"location {key}: changed elsewhere, the paragraph itself is unchanged; pin --refresh")
        else:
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


def command_index(argument):
    changed, removed, total = refresh()
    print(f"{changed} documents indexed, {removed} removed, {total} in all")
    return 0


def command_pin(argument):
    original = Original()
    changed = 0
    pattern = re.compile(r"(?<=['\"\s-])(?:" + "|".join(map(re.escape, REPOSITORY)) +
                         r")/[^\s'\"#@]+(?:#[^\s'\"@]*)?(?:@[0-9a-f]{7,40})?(?=['\"\s,\]]|$)", re.M)
    for file in record_files():
        text = file.read_text()

        def fill(m):
            nonlocal changed
            location = m.group(0)
            p = parse(location)
            if not p or (p["blob"] and not argument.refresh):
                return location
            found = original(p["repository"], p["path"])
            if found is None:
                return location
            target = location.split("@")[0]
            if argument.refresh and p["blob"] and not found[0].startswith(p["blob"]):
                target = moved(location) or target  # a paragraph that moved is located anew
            pinned = f"{target}@{found[0][:12]}"
            changed += pinned != location
            return pinned

        new = pattern.sub(fill, text)
        if new != text:
            file.write_text(new)
    print(f"{changed} locations pinned")
    return 0


class Commit:
    """The commit at which a clean, tracked original can be read on the remote; None for a file that is uncommitted
    or modified in its working tree."""

    def __init__(self):
        self.dirty, self.seen = {}, {}

    def __call__(self, repository, path):
        if repository in REVISION:
            return REVISION[repository]
        if repository not in self.dirty:
            run = subprocess.run(["git", "--no-optional-locks", "-C", str(REPOSITORY[repository]), "status",
                                  "--porcelain", "-z", "--untracked-files=all"], capture_output=True)
            self.dirty[repository] = {x[3:].decode("utf-8", "replace") for x in run.stdout.split(b"\0") if x}
        if path in self.dirty[repository]:
            return None
        if (repository, path) not in self.seen:
            run = subprocess.run(["git", "--no-optional-locks", "-C", str(REPOSITORY[repository]), "log", "-1",
                                  "--format=%H", "--", path], capture_output=True, text=True)
            self.seen[repository, path] = run.stdout.strip() or None
        return self.seen[repository, path]


def link(location, commit):
    """A Markdown link to a location: at the commit of the original on its remote, or else to the file on this
    machine, relative to result/."""
    p = parse(location)
    if not p or p["repository"] not in REPOSITORY:
        return location
    anchor = f"#{p['anchor']}" if p["anchor"] else ""
    name = f"{p['repository']}/{p['path']}{anchor}"
    at = commit(p["repository"], p["path"])
    if at and URL.get(p["repository"]):
        return f"[{name}]({URL[p['repository']]}/blob/{at}/{p['path']}{anchor})"
    target = (source_root(p["repository"]) / p["path"]).resolve()
    relative = Path(*[".."] * len(OUTPUT.resolve().relative_to(RESEARCH).parts)) / target.relative_to(RESEARCH)
    return f"[{name}]({relative.as_posix()}{anchor})（本机，未提交）"


def render(records, commit):
    """result/RESULT.out.md."""
    out = ["# Result", "",
           "<!-- 由 script/result/result.py build 按 result/record/ 与 config/result.yaml 生成，勿直接修改。 -->", "",
           "三维临界 Ising 研究结果的提炼记录，逐条给出陈述、条件、适用范围、核验程度、原文位置与提炼者；提炼由模型或人完成，本身不是复核。"
           "列表只做导航，采用结论前回到原文；未提炼的原文与旧版 Finding DAG 用 "
           "`uv run script/result/result.py query <词>` 一并检索，覆盖见 [COVERAGE.out.md](COVERAGE.out.md)。"
           "原文链接指向读取时所在的提交；尚未提交的原文链接到本机文件。", ""]
    count = Counter(r["verification"]["status"] for _, _, r in records)
    out.append("核验程度按证据定，不因引用次数升格；有未证前提的标为条件性。")
    out.append("")
    for status, meaning in CONFIG["status"].items():
        out.append(f"* **{meaning.split('：')[0]}**（{count[status]} 条）：{meaning.split('：', 1)[1]}")
    out.append("")
    flagged = [x for x in records if x[2].get("retraction") or x[2]["kind"] in ("counterexample", "erratum")]
    if flagged:
        out += ["## 撤回、反例与勘误", ""]
        out += [entry(head, record, commit) for _, head, record in flagged]
    order = list(CONFIG["status"])[::-1]
    for topic, title in CONFIG["topic"].items():
        group = [x for x in records if topic == (x[2].get("topic_list") or ["other"])[0] and x not in flagged]
        if not group:
            continue
        out += [f"## {title}", ""]
        group.sort(key=lambda x: (order.index(x[2]["verification"]["status"]), x[2]["id"]))
        out += [entry(head, record, commit) for _, head, record in group]
    return "\n".join(out).rstrip("\n") + "\n"


def entry(head, record, commit):
    lines = [f"### {record['title']}", "", f"`{record['id']}` · {' · '.join(label(record))}", "",
             record["claim"].strip(), ""]
    if (record.get("condition") or "").strip():
        lines += [f"* 条件：{record['condition'].strip()}"]
    if (record.get("scope") or "").strip():
        lines += [f"* 范围：{record['scope'].strip()}"]
    if record.get("retraction"):
        lines += [f"* 撤回：{record['retraction'].get('note', '')} "
                  f"{link(record['retraction'].get('location', ''), commit)}"]
    if record.get("target_id"):
        lines += [f"* 更正：`{record['target_id']}`"]
    if record.get("duplicate_id"):
        lines += [f"* 与 `{record['duplicate_id']}` 为同一结果"]
    lines += ["* 原文：" + "；".join(link(x, commit) for x in record["source_location_list"])]
    extraction = head.get("extraction") or {}
    if extraction:
        lines += [f"* 提炼：{extraction.get('method', '')}，{extraction.get('model', '')}，{extraction.get('extracted_at', '')}"]
    evidence = (record.get("verification") or {}).get("record_location_list") or []
    if evidence:
        lines += ["* 核验：" + "；".join(link(x, commit) for x in evidence)]
    return "\n".join(lines) + "\n"


def coverage(records):
    """result/COVERAGE.out.md: per source and unit, the documents, locatable entries and records, and the documents
    that the legacy Finding DAG processed."""
    db = connect()
    legacy = CONFIG["legacy"]
    old = {x for (value,) in db.execute("SELECT location FROM legacy") for x in
           (y.split("#")[0] for y in json.loads(value))}
    document = {key: (source, unit, b) for key, source, unit, b in
                db.execute("SELECT key, source, unit, blob FROM document")}
    count = dict(db.execute("SELECT key, count(*) FROM entry GROUP BY key"))
    cited, stale = defaultdict(set), defaultdict(set)
    record_file = {record["id"]: name for name, _, record in records}
    for name, head, record in records:
        for location in record.get("source_location_list") or []:
            p = parse(location)
            key = p and f"{p['repository']}/{p['path']}"
            if key in document:
                cited[key].add(record["id"])
                if p["blob"] and not document[key][2].startswith(p["blob"]):
                    stale[document[key][:2]].add(record["id"])
    out = ["# Coverage", "",
           "<!-- 由 script/result/result.py build 生成，勿直接修改。 -->", "",
           "点击“记录”列的数字可读相应分表。记录分散在多份文件时，括号中按文件列出各自的条数。"
           "每个单元内，同一条记录只计一次。引用多个单元的记录会在各单元分别计入。", "",
           "“条目”包括原文中的 Markdown 标题、带标签的 TeX 定理和 Lean 定理声明。"
           "“原文已改”给出提炼后原文有变动的记录数。未被引用的原文仍可按标题查询。", ""]
    for source in CONFIG["source_list"]:
        docs = {k: v for k, v in document.items() if v[0] == source["name"]}
        if not docs:
            continue
        units = sorted({v[1] for v in docs.values()})
        by_unit = {u: [k for k, v in docs.items() if v[1] == u] for u in units}
        records_of = {u: {i for k in by_unit[u] for i in cited.get(k, ())} for u in units}
        unique = set().union(*records_of.values())
        legacy_docs = sum(1 for k in docs if k in old)
        out += [f"## {source['title']}", "",
                f"`{source['repository']}/{source['root']}`：{len(units)} 个单元，{len(docs)} 份原文，"
                f"{sum(count.get(k, 0) for k in docs)} 个可定位条目，{len(unique)} 条记录；"
                f"{sum(1 for u in units if not records_of[u])} 个单元尚无记录"
                + (f"；旧版 Finding DAG 处理过其中 {legacy_docs} 份，其余 {len(docs) - legacy_docs} 份只在原文索引中"
                   if legacy_docs else "") + "。", "",
                "| 单元 | 原文 | 条目 | 记录 | 引用的原文 | 旧版处理的原文 | 原文已改 |",
                "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
        for unit in units:
            keys = by_unit[unit]
            groups = Counter(record_file[i] for i in records_of[unit])
            links = [f"[{groups[file]}](record/{file})" for file in sorted(groups)]
            total = str(len(records_of[unit]))
            cell = total + "（" + "、".join(links) + "）" if len(links) > 1 else "".join(links) or total
            out.append(f"| `{unit}` | {len(keys)} | {sum(count.get(k, 0) for k in keys)} | {cell} | "
                       f"{sum(1 for k in keys if cited.get(k))} | {sum(1 for k in keys if k in old)} | "
                       f"{len(stale[source['name'], unit])} |")
        out.append("")
    kinds = Counter(k for (k,) in db.execute("SELECT kind FROM legacy"))
    out += [f"## {legacy['title']}", "",
            f"只读投影 `{legacy['repository']}/{legacy['path']}`："
            + "，".join(f"{k} {v} 条" for k, v in kinds.most_common()) + "；不重誊，检索时直接读取。", ""]
    return "\n".join(out).rstrip("\n") + "\n"


def command_build(argument):
    violation, _ = findings()
    if violation:
        for line in violation:
            print("violation  " + line)
        print("check the records first")
        return 1
    refresh()
    records = load_records()
    commit = Commit()
    files = {
        OUTPUT / "RESULT.out.md": render(records, commit),
        OUTPUT / "COVERAGE.out.md": coverage(records),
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
    db = connect()
    print(f"record  {len(records)} in {len({n for n, _, _ in records})} files: "
          + ", ".join(f"{k} {v}" for k, v in Counter(r['verification']['status'] for _, _, r in records).items()))
    print(f"legacy  {db.execute('SELECT count(*) FROM legacy').fetchone()[0]} nodes, read-only")
    print(f"source  {db.execute('SELECT count(*) FROM document').fetchone()[0]} documents, "
          f"{db.execute('SELECT count(*) FROM entry').fetchone()[0]} entries, index of "
          f"{indexed_at(db)}")
    return 0


# Extraction


PACKET = OUTPUT / "packet"
LEDGER = PACKET / "ledger.jsonl"
RUN = OUTPUT / ".cache" / "run"
EXTRACTION = CONFIG["extraction"]
RESULT_HEADING = re.compile(EXTRACTION["heading"], re.I)


def ledger():
    return [json.loads(line) for line in LEDGER.read_text().splitlines() if line.strip()] if LEDGER.exists() else []


def unit_root(unit):
    """(repository, path of the unit in it) from the index."""
    db = connect()
    row = db.execute("SELECT repository, path FROM document WHERE unit = ? ORDER BY length(path) LIMIT 1",
                     (unit,)).fetchone()
    if not row:
        raise SystemExit(f"{unit}: no documents in the index; run index")
    repository, path = row
    for source in CONFIG["source_list"]:
        if source["repository"] == repository and source["unit"] == "." and source["name"] == unit:
            return repository, source["root"]
    parts = Path(path).parts
    return repository, str(Path(*parts[:parts.index(unit) + 1]))


class Item:
    """One input item of a packet: a result section, or a paragraph of a long one, at a location of the current
    version of its document. Its hash is that of its own text, so that it is recognized after the lines around it
    move, and becomes pending again once its text changes."""

    def __init__(self, location, text, parent):
        self.location, self.parent = location, parent
        self.hash = hashlib.sha1(re.sub(r"\s+", " ", text).strip().encode()).hexdigest()[:16]


def navigation(text):
    """Whether a document only navigates: nearly every line other than its headings is a link with a short label,
    as in a title index. It stays in the source index and is not cut into packets."""
    lines = [l for l in text.splitlines() if l.strip() and not HEADING.match(l)]
    if len(lines) < EXTRACTION["navigation"]["line"]:
        return False
    rest = EXTRACTION["navigation"]["rest"]
    link = sum(1 for l in lines if LINK.search(l) and len(LINK.sub("", l).strip(" *-|·,，、;；:：.。")) < rest)
    return link >= EXTRACTION["navigation"]["share"] * len(lines)


def items_of(location, suffix, text):
    """The input items of a document at location: its result sections, a long one split into its paragraphs and
    top-level list items located by line range; without result headings, its first heading as one item."""
    lines = text.splitlines()
    heads = entries(Path("x" + suffix), text)
    chosen = [e for e in heads if RESULT_HEADING.search(e[1])]
    if not chosen and not location.endswith(("/FORUM.md", "/HANDOFF.md", "/RECOVERY.md", "/RESUME.md")):
        chosen = heads[:1]  # a document without result headings is read whole; a discussion log only where it states results
    out = []
    for anchor, title, line, excerpt in chosen:
        out += paragraphs(location, anchor, lines, line)
    return out


def paragraphs(location, anchor, lines, line):
    """The items of one section: the section itself, or, when longer than the limit, its paragraphs and top-level
    list items, each located by line range with the section as parent."""
    section = f"{location}#{anchor}"
    if not anchor or line < 1 or line > len(lines):
        return [Item(section, "\n".join(lines[max(line, 1) - 1:line + 3]), None)]
    level = len(lines[line - 1]) - len(lines[line - 1].lstrip("#"))
    end = next((i for i in range(line, len(lines)) if (m := HEADING.match(lines[i])) and len(m.group(1)) <= level),
               len(lines))
    body = lines[line:end]
    if len(body) <= EXTRACTION["section"]:
        return [Item(section, "\n".join(lines[line - 1:end]), None)]
    out, start = [], None
    for i, text in enumerate(body + [""], start=line + 1):
        new_block = not text.strip() or re.match(r"^[*+-] |^\d+[.)] |^#{1,6} ", text)
        if new_block and start is not None:
            where = f"{location}#L{start}-L{i - 1}" if i - 1 > start else f"{location}#L{start}"
            out.append(Item(where, "\n".join(lines[start - 1:i - 1]), section))
            start = None
        if text.strip() and start is None:
            start = i
    return out or [Item(section, "\n".join(body), None)]


def state():
    """What earlier work covers, each part tied to its own document and version:
    handled  {document: hashes of the items a packet recorded or skipped}, which hold for any version, since a hash
             is that of the item's own text;
    place    {location: version of the document when a packet handled it}, for items handled by location, such as a
             whole section;
    cited    {location: pinned version or None}, the locations that records cite.
    An item a packet left unresolved stays pending."""
    handled, place = defaultdict(set), {}
    for row in ledger():
        version = row.get("version") or {}
        for entry in row.get("item_state") or []:
            if entry.get("action") in ("record", "skip"):
                document = entry["location"].split("#")[0]
                handled[document].add(entry["hash"])
                place[entry["location"]] = version.get(document)
    cited = {}
    for _, _, r in load_records():
        for x in r.get("source_location_list") or []:
            base, _, pinned = x.partition("@")
            cited[base] = pinned or None
    return handled, place, cited


def pending(items, version, handled, place, cited):
    """The items of one document at version that earlier work does not cover. An item is covered when its text was
    handled in this same document, or when its location, or the section it belongs to, was handled or cited at this
    same version. An item whose text changed, such as a paragraph that gained a premise, is pending again even at an
    old location; text handled in another document covers nothing here."""
    def same(at):
        return at is None or (version or "").startswith(at) or (at or "").startswith(version or "-")

    out = []
    for i in items:
        document = i.location.split("#")[0]
        if i.hash in handled.get(document, ()):
            continue
        if any(where in place and place[where] is not None and same(place[where]) or
               where in cited and same(cited[where]) for where in (i.location, i.parent) if where):
            continue
        out.append(i)
    return out


def packet_paths(entry):
    """Linked papers first, followed by the remaining local work, never a different attempt."""
    root = entry.parent.resolve()
    order = {}
    skip = set(CONFIG["exclude"])

    def include(path):
        path = path.resolve()
        if not path.is_relative_to(root) or not path.is_file() or path in order:
            return False
        rel = path.relative_to(root)
        if skip.intersection(rel.parts):
            return False
        order[path] = rel.as_posix()
        return True

    def follow(document, depth):
        for target in re.findall(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)", document.read_text(errors="replace")):
            path = document.parent / target
            if include(path) and depth and path.name in ("result.md", "INDEX.md", "REFERENCE.md", "README.md"):
                follow(path, depth - 1)

    follow(entry, 1)
    for path in sorted((root / "work").rglob("*.md")):
        include(path)
    include(entry)
    return list(order.values())


def whole_item(location, text):
    """Use the document title if it spans the document, or an explicit line range."""
    heads = entries(Path("paper.md"), text)
    lines = text.splitlines()
    h1 = [h for h in heads if lines[h[2] - 1].startswith("# ")]
    anchor = h1[0][0] if len(h1) == 1 and h1[0][2] == 1 else None
    return Item(f"{location}#{anchor or ('L1-L' + str(len(lines)))}", text, None)


def command_packet(argument):
    repository, root = unit_root(argument.unit)
    base = source_root(repository)
    entry = next((base / root / n for n in ("ATTEMPT.md", "ENTRY.md", "README.md") if (base / root / n).is_file()), None)
    if entry is None and not argument.document:
        raise SystemExit(f"{argument.unit}: no entry document; select files with --document")
    handled, place, cited = state()
    order = list(dict.fromkeys(argument.document)) if argument.document else packet_paths(entry)
    limit = min(argument.item or EXTRACTION["item"], EXTRACTION["item"])
    items, documents, version = [], [], {}
    for relative in order:
        key = f"{root}/{relative}"
        file = base / key
        if not file.resolve().is_relative_to((base / root).resolve()):
            raise SystemExit(f"document outside unit: {relative}")
        data = file.read_bytes()
        text = data.decode("utf-8", "replace")
        if not text.strip() or navigation(text):
            continue
        location = f"{repository}/{key}"
        # A whole-document packet also covers a subsequent section scan of the identical text.
        if Item(location, text, None).hash in handled.get(location, ()):
            continue
        candidates = [whole_item(location, text)] if argument.whole else items_of(location, file.suffix, text)
        todo = pending(candidates, blob(data), handled, place, cited)
        room = limit - len(items)
        if not todo:
            continue
        if documents and (len(documents) >= EXTRACTION["document"] or room <= 0):
            break
        documents.append(key)
        version[f"{repository}/{key}"] = blob(data)
        items += todo[:room]  # the rest of a long document goes into the next packet
    if not items:
        print(f"{argument.unit}: nothing left to pack")
        return 0
    taken = {p.stem for p in PACKET.glob(f"{argument.unit}-*.md")} | {row["packet"] for row in ledger()}
    number = 1
    while f"{argument.unit}-{number:02d}" in taken:
        number += 1
    name = f"{argument.unit}-{number:02d}"
    text = (ROOT / "template" / "result-packet.md").read_text().format(
        packet=name, unit=argument.unit, repository_path=Path(base).relative_to(RESEARCH).as_posix(),
        count=len(items), items="\n".join(f"* `{i.location}`" for i in items))
    if argument.whole:
        text += "\n本包逐篇提炼，每篇为一项。只记独立的主要结论、反例、勘误或障碍，给出关键式号、假设与未决方向。\n"
    PACKET.mkdir(parents=True, exist_ok=True)
    (PACKET / f"{name}.md").write_text(text)
    (PACKET / f"{name}.json").write_text(json.dumps(
        {"item": [{"location": i.location, "hash": i.hash, "parent": i.parent} for i in items], "version": version},
        ensure_ascii=False, indent=1) + "\n")
    print(f"result/packet/{name}.md: {len(documents)} documents, {len(items)} items")
    return 0


def usage(events):
    """The token use of a codex exec run, from its JSON event stream."""
    total = {}
    for line in events.read_text(errors="replace").splitlines() if events.exists() else []:
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        found = event.get("usage") or (event.get("msg") or {}).get("info", {}).get("total_token_usage") \
            if isinstance(event, dict) else None
        if isinstance(found, dict):
            total = found
    return total


def command_run(argument):
    packet = PACKET / f"{argument.packet}.md"
    if not packet.is_file():
        raise SystemExit(f"no packet {packet}")
    if any(row["packet"] == argument.packet for row in ledger()):
        raise SystemExit(f"{argument.packet} is already in the ledger")
    out = RUN / argument.packet
    out.mkdir(parents=True, exist_ok=True)
    fresh = out / "pending.json"
    fresh.unlink(missing_ok=True)
    effort = argument.effort or EXTRACTION["effort"]
    command = ["codex", "exec", "--ephemeral", "-m", EXTRACTION["model"], "-c", f"model_reasoning_effort={effort}",
               "-s", "read-only", "--disable", "multi_agent_v2", "--disable", "multi_agent", "-C", str(ROOT),
               "--output-schema", str(ROOT / "config" / "result-packet.schema.json"), "-o", str(fresh),
               "--json", packet.read_text()]
    started = time.time()
    with open(out / "events.jsonl", "w") as events:
        try:
            run = subprocess.run(command, stdout=events, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                 timeout=60 * (EXTRACTION["minute"] + 5))
        except subprocess.TimeoutExpired:
            raise SystemExit(f"{argument.packet}: timed out; see {out / 'events.jsonl'}")
    if run.returncode or not fresh.is_file() or not fresh.stat().st_size:
        raise SystemExit(f"{argument.packet}: no successful output; see {out / 'events.jsonl'}")
    json.loads(fresh.read_text())
    fresh.replace(out / "output.json")
    (out / "time.json").write_text(json.dumps({"started": started, "finished": time.time(),
                                              "model": EXTRACTION["model"], "effort": effort}))
    argument.output = None
    return command_ingest(argument)


def command_ingest(argument):
    """Merge a packet's output into the records of its unit. A packet is ingested once: its ledger row, written
    before the records, names the IDs it added, so that a replay is refused, or with --replace first removes them.
    A file names one extractor: when the unit's file names another, the records go to <unit>-<model>.yaml."""
    out = RUN / argument.packet
    output = Path(argument.output) if getattr(argument, "output", None) else out / "output.json"
    data = json.loads(output.read_text())
    clock = json.loads((out / "time.json").read_text()) if (out / "time.json").exists() else {}
    model = clock.get("model", EXTRACTION["model"])
    effort = clock.get("effort", EXTRACTION["effort"])
    unit = argument.packet.rsplit("-", 1)[0]
    repository, root = unit_root(unit)
    file = RECORD / f"{unit}.yaml"
    rows = ledger()
    earlier = [row for row in rows if row["packet"] == argument.packet]
    if earlier and not getattr(argument, "replace", False):
        raise SystemExit(f"{argument.packet} is already ingested; use --replace to ingest it again")
    head = yaml.load(file.read_text(), Loader=LOADER) if file.exists() else None
    if head and (head.get("extraction") or {}).get("model") != model:
        file = RECORD / f"{unit}-{model}.yaml"
        head = yaml.load(file.read_text(), Loader=LOADER) if file.exists() else None
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds")
    if not head:
        head = {"unit": f"{repository}/{root}", "extraction": {"method": "semantic_extraction",
                                                                 "model": model, "extracted_at": now},
                "result_list": []}
    gone = {i for row in earlier for i in row.get("result_id") or []}
    head["result_list"] = [r for r in head["result_list"] if r["id"] not in gone]
    taken = {r["id"] for n, _, r in load_records() if n != file.name} | {r["id"] for r in head["result_list"]}
    rename = {}
    for item in data["result_list"]:
        new = item["id"]
        k = 2
        while new in taken:
            new = f"{item['id']}-{k}"
            k += 1
        rename[item["id"]] = new
        taken.add(new)
    side = PACKET / f"{argument.packet}.json"
    sidecar = json.loads(side.read_text()) if side.exists() else {"item": [], "version": {}}
    by_item = {d["item"].strip("`"): d["action"] for d in data["disposition"]}
    action = Counter(d["action"] for d in data["disposition"])
    row = {"packet": argument.packet, "unit": unit, "model": model, "effort": effort,
           "item": [d["item"] for d in data["disposition"]],
           "item_state": [{"location": x["location"], "hash": x["hash"],
                           "action": by_item.get(x["location"], "unresolved")} for x in sidecar["item"]],
           "version": sidecar.get("version", {}), "result_id": [rename[i["id"]] for i in data["result_list"]],
           "record": action["record"], "skip": action["skip"], "unresolved": action["unresolved"],
           "result": len(data["result_list"]), "usage": usage(out / "events.jsonl"),
           "minute": round((clock.get("finished", 0) - clock.get("started", 0)) / 60, 1) if clock else None,
           "ingested_at": now}
    PACKET.mkdir(parents=True, exist_ok=True)
    LEDGER.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows if r["packet"] != argument.packet)
                      + json.dumps(row, ensure_ascii=False) + "\n")
    for item in data["result_list"]:
        record = {"id": rename[item["id"]], "kind": item["kind"], "title": item["title"], "claim": item["claim"]}
        for key in ("condition", "scope"):
            if item.get(key):
                record[key] = item[key]
        record["verification"] = {"status": item["status"], "record_location_list": item["record_location_list"]}
        record["topic_list"] = item["topic_list"] or ["other"]
        record["source_location_list"] = item["source_location_list"]
        if item.get("retraction_location"):
            record["retraction"] = {"location": item["retraction_location"], "note": item.get("retraction_note") or ""}
        for key in ("target_id", "duplicate_id"):
            if item.get(key):
                record[key] = rename.get(item[key], item[key])
        head["result_list"].append(record)
    file.write_text(yaml.safe_dump(head, allow_unicode=True, sort_keys=False, width=1000))
    tokens = row["usage"] or {}
    print(f"{argument.packet}: {len(data['result_list'])} records into result/record/{file.name}"
          + (f", replacing {len(gone)}" if gone else "") + f"; {action['record']} items recorded, "
          f"{action['skip']} skipped, {action['unresolved']} unresolved; input {tokens.get('input_tokens', 0)} "
          f"(cached {tokens.get('cached_input_tokens', 0)}), output {tokens.get('output_tokens', 0)}; {row['minute']} min")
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
    sub.add_parser("index")
    check = sub.add_parser("check")
    pin = sub.add_parser("pin")
    pin.add_argument("--refresh", action="store_true")
    build = sub.add_parser("build")
    build.add_argument("--dry-run", action="store_true")
    for command in (check, pin, build):
        command.add_argument("--file", action="append", metavar="NAME",
                             help="limit to this record file of result/record/, such as a unit whose records are done "
                                  "while others are being written; repeatable")
    sub.add_parser("status")
    packet = sub.add_parser("packet")
    packet.add_argument("--unit", required=True)
    packet.add_argument("--whole", action="store_true", help="use a short paper as one item, preserving its context")
    packet.add_argument("--document", action="append", metavar="PATH",
                        help="cut from these documents of the unit, relative to its root, instead of following its entry")
    packet.add_argument("--item", type=int, help="at most this many items, below the limit of config/result.yaml")
    run = sub.add_parser("run")
    run.add_argument("packet")
    run.add_argument("--effort", choices=("low", "medium"), help="override the configured effort for this packet")
    ingest = sub.add_parser("ingest")
    ingest.add_argument("packet")
    ingest.add_argument("--output")
    ingest.add_argument("--replace", action="store_true", help="ingest a packet again, replacing its records")
    argument = parser.parse_args()
    global ONLY
    ONLY = getattr(argument, "file", None)
    return {"query": command_query, "index": command_index, "check": command_check, "pin": command_pin,
            "build": command_build, "status": command_status, "packet": command_packet, "run": command_run,
            "ingest": command_ingest}[argument.command](argument)


if __name__ == "__main__":
    sys.exit(main())
