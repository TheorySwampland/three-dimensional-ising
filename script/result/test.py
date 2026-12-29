#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Check packet boundaries and fixed source citations on small synthetic documents.

A wrong cut shows least in daily runs: the records still look fine while the rest of a long document is never
extracted. The cases are the ones met so far. Run: uv run script/result/test.py
"""
import json
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).absolute().parent))
import result  # noqa: E402

failure = []


def expect(name, got, want):
    if got != want:
        failure.append(f"{name}:\n  got  {got!r}\n  want {want!r}")


LOCATION = "research-atlas-cache/problem/x/attempt/u/note.md"
LIMIT = result.EXTRACTION["item"]


def document(bullets, intro="# 笔记\n\n## 结论\n\n"):
    return intro + "".join(f"* 第 {k} 条结论：$a_{{{k}}}>0$。\n" for k in bullets)


# the full state: what packets handled, by text within the same document and by location at a version
V1, V2 = "a" * 40, "b" * 40
OTHER = "research-atlas-cache/problem/x/attempt/w/note.md"

# a long section spans packets: each packet takes what is still pending, the last one the remainder, as the 661
# items of the title index of 20261211-tangent-uniqueness would
text = document(range(1, 662))
items = result.items_of(LOCATION, ".md", text)
expect("paragraph items", len(items), 661)
handled, place = {LOCATION: set()}, {}
taken = []
while True:
    todo = result.pending(items, V1, handled, place, {})
    if not todo:
        break
    batch = todo[:LIMIT]
    taken.append(len(batch))
    handled[LOCATION] |= {i.hash for i in batch}
    place.update({i.location: V1 for i in batch})
expect("packets of a long section", taken, [60] * 11 + [1])

# a revision, with the full state: a new paragraph on top moves every line and paragraph 7 gains a premise; only
# these two are pending, although paragraph 7 keeps a location that was handled at the old version
revised = document(range(1, 662)).replace("* 第 1 条结论", "* 新增的结论：$b>0$。\n* 第 1 条结论").replace(
    "第 7 条结论：$a_{7}>0$", "第 7 条结论：若 $c>0$，则 $a_{7}>0$")
todo = result.pending(result.items_of(LOCATION, ".md", revised), V2, handled, place, {})
expect("revision", {i.location for i in todo}, {f"{LOCATION}#L5", f"{LOCATION}#L12"})
# a record located by line range follows its paragraph when lines move, by the hash of the paragraph's text
moved = {i.hash: i.location for i in result.items_of(LOCATION, ".md", revised)}
expect("relocation", moved.get(items[1].hash), f"{LOCATION}#L7")

# the same text in another unit's document is not covered by what was handled here
expect("other document", len(result.pending(result.items_of(OTHER, ".md", text), V1, handled, place, {})), 661)

# a section handled or cited as a whole covers its paragraphs at the same version only
section = f"{LOCATION}#结论"
expect("section at its version", result.pending(items, V1, {}, {section: V1}, {}), [])
expect("section at another version", len(result.pending(items, V2, {}, {section: V1}, {})), 661)
expect("cited paragraph", len(result.pending(items, V1, {}, {}, {items[0].location: V1[:12]})), 660)
expect("cited paragraph changed", len(result.pending(items, V2, {}, {}, {items[0].location: V1[:12]})), 661)

# a title index is navigation, prose with links is not
index = "# 索引\n\n" + "".join(f"* [第 {k} 篇](work/{k}.md)\n" for k in range(1, 30))
prose = "# 结论\n\n" + "".join(f"由[第 {k} 篇](work/{k}.md)的估计，在所列条件下第 {k} 个量严格为正，且与格距无关。\n"
                               for k in range(1, 30))
expect("index is navigation", result.navigation(index), True)
expect("prose is not navigation", result.navigation(prose), False)

# An attempt need not list all its papers in the entry.
with tempfile.TemporaryDirectory() as folder:
    unit = Path(folder) / "attempt"
    work = unit / "work"
    (work / "nested").mkdir(parents=True)
    (work / ".cache").mkdir()
    (work / ".cache/draft.md").write_text("ignore")
    (unit.parent / "outside.md").write_text("different unit")
    entry = unit / "ATTEMPT.md"
    entry.write_text("[main](work/main.md) [also](work/main.md#title) [other](../outside.md)")
    (work / "main.md").write_text("# 标题\n\n[other](nested/detail.md)")
    (work / "nested/detail.md").write_text("# 详情")
    (work / "unlinked.md").write_text("# 补记")
    expect("discover unlinked work once", result.packet_paths(entry),
           ["work/main.md", "work/nested/detail.md", "work/unlinked.md", "ATTEMPT.md"])

whole = result.whole_item(LOCATION, text)
expect("full paper anchor", whole.location, LOCATION + "#笔记")
expect("full paper independent of section cutoff", whole.hash, result.Item(LOCATION, text, None).hash)
expect("no unique title", result.whole_item(LOCATION, "# A\n# B\n").location, LOCATION + "#L1-L2")
expect("revision of whole paper", len(result.pending([whole], V2, {}, {whole.location: V1}, {})), 1)

# A failed retry must not import a previous output as if the new effort produced it.
with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "u-01.md").write_text("Example")
    out = root / "run" / "u-01"
    out.mkdir(parents=True)
    (out / "output.json").write_text('{"old": true}')
    arg = SimpleNamespace(packet="u-01", effort="medium")
    with patch.multiple(result, PACKET=root, RUN=root / "run", LEDGER=root / "ledger.jsonl"), \
            patch.object(result.subprocess, "run") as run, patch.object(result, "command_ingest") as ingest:
        run.return_value.returncode = 1
        try:
            result.command_run(arg)
        except SystemExit:
            pass
        expect("failed run does not ingest", ingest.call_count, 0)
        expect("failed run preserves earlier data", (out / "output.json").read_text(), '{"old": true}')

        def success(command, **kwargs):
            Path(command[command.index("-o") + 1]).write_text('{"new": true}')
            return SimpleNamespace(returncode=0)

        run.side_effect = success
        result.command_run(arg)
        expect("inherit the caller's Codex account", run.call_args.kwargs.get("env"), None)
        expect("ingested a new output", ingest.call_count, 1)
        expect("run uses new data", (out / "output.json").read_text(), '{"new": true}')
        clock = json.loads((out / "time.json").read_text())
        expect("record actual run settings", (clock["model"], clock["effort"]), (result.EXTRACTION["model"], "medium"))

# A citation pins the bytes of one file. Its remote link pins the commit containing that file.
with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    data = b"# Statement\n"
    stamp = result.blob(data)
    revision = "c" * 40
    name, path = "fixture", "old/statement.md"
    tree = f"100644 blob {stamp}\t{path}\0".encode()
    source = {"name": "fixed", "root": "old", "repository": name, "unit": "."}
    with patch.dict(result.REPOSITORY, {name: root}), patch.dict(result.REVISION, {name: revision}), \
            patch.dict(result.CONFIG, {"source_list": [source]}), patch.object(result, "INDEX", root / "index"), \
            patch.object(result.subprocess, "check_output", side_effect=[tree, data]):
        location = f"{name}/{path}#statement@{stamp}"
        expect("file digest and anchor", result.check_location(location, result.Original()), ([], []))
        expect("revision for the remote link", result.Commit()(name, path), revision)
        expect("packet source", (result.source_root(name) / path).read_bytes(), data)
    result.source_root.cache_clear()

for line in failure:
    print("FAIL", line)
print(f"{len(failure)} failures")
sys.exit(1 if failure else 0)
