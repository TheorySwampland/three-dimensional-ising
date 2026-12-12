#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Check how packets are cut, on small synthetic documents.

A wrong cut shows least in daily runs: the records still look fine while the rest of a long document is never
extracted. The cases are the ones met so far. Run: uv run script/result/test.py
"""
import sys
from pathlib import Path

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


# a long section spans packets: each packet takes what is still pending, the last one the remainder, as the 661
# items of the title index of 20261211-tangent-uniqueness would
text = document(range(1, 662))
items = result.items_of(LOCATION, ".md", text)
expect("paragraph items", len(items), 661)
handled = set()
taken = []
while True:
    todo = result.pending(items, handled, set(), set())
    if not todo:
        break
    batch = todo[:LIMIT]
    taken.append(len(batch))
    handled |= {i.hash for i in batch}
expect("packets of a long section", taken, [60] * 11 + [1])

# a revision: a new paragraph on top moves every line, one paragraph changes; only these two are pending
revised = document(range(1, 662)).replace("* 第 1 条结论", "* 新增的结论：$b>0$。\n* 第 1 条结论").replace(
    "第 7 条结论：$a_{7}>0$", "第 7 条结论：$a_{7}\\ge0$")
todo = result.pending(result.items_of(LOCATION, ".md", revised), handled, set(), set())
expect("revision", {i.location for i in todo}, {f"{LOCATION}#L5", f"{LOCATION}#L12"})
# a record located by line range follows its paragraph when lines move, by the hash of the paragraph's text
moved = {i.hash: i.location for i in result.items_of(LOCATION, ".md", revised)}
expect("relocation", moved.get(items[1].hash), f"{LOCATION}#L7")

# an item a packet left unresolved stays pending; a section handled as a whole covers its paragraphs
section = f"{LOCATION}#结论"
expect("section covers paragraphs", result.pending(items, set(), {section}, set()), [])
expect("cited paragraph", len(result.pending(items, set(), set(), {items[0].location})), 660)

# a title index is navigation, prose with links is not
index = "# 索引\n\n" + "".join(f"* [第 {k} 篇](work/{k}.md)\n" for k in range(1, 30))
prose = "# 结论\n\n" + "".join(f"由[第 {k} 篇](work/{k}.md)的估计，在所列条件下第 {k} 个量严格为正，且与格距无关。\n"
                               for k in range(1, 30))
expect("index is navigation", result.navigation(index), True)
expect("prose is not navigation", result.navigation(prose), False)

for line in failure:
    print("FAIL", line)
print(f"{len(failure)} failures")
sys.exit(1 if failure else 0)
