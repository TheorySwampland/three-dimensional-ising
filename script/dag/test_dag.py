#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml>=6"]
# ///
"""Test the annotation pipeline of dag.py on throwaway repositories: parsing, label resolution, re-sync.

Run: uv run script/dag/test_dag.py
"""

import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

SCRIPT = Path(__file__).resolve().parent / "dag.py"

CONFIG = """
source_root_list:
  - name: src
    path: src
    include_list: [research]
group_pattern_list: [research/*]
limit: {index_token: 3000, page_line: 100, note_character: 120}
topic_title: {moment: 矩}
"""

A = """# A

### SL5 前置估计

<!-- dag
id: test-prior-estimate
claim: 在设定 S 下，前置估计成立。
-->

### SL7 零原子与逆一阶矩界

<!-- dag
id: test-zero-atom-bound
claim: 在设定 S 下，零原子与逆一阶矩界成立。
use: [SL5, SL6]
assume: [test-open-question]
refer: [no-such-node]
topic_list: [moment]
-->

### SL6 未登记的引理

```markdown
<!-- dag
id: test-inside-fence
claim: 代码块中的示例不算标注。
-->
```

### 问题：还需证明 X

<!-- dag
id: test-open-question
kind: question
claim: 还需证明 X。
-->

### 路线：逐项比较

<!-- dag
id: test-route-compare
kind: route
claim: 逐项用 GKS 比较来证明 X。
address: [test-open-question]
-->

### 缺 id 的结论

<!-- dag
claim: 一个没有 id 的结论。
-->
"""

B = """### 结论 B

<!-- dag
id: test-closer
claim: X 成立。
close: [test-open-question]
use: [test-zero-atom-bound]
-->
"""

NONE = "<!-- dag: none -->\n\n# 日志\n"

Q = """# Q

### 问题 Q

<!-- dag
id: q-one
kind: question
claim: 还需证明 Q。
-->
"""

C = """### 结论 C

<!-- dag
id: c-one
claim: Q 成立。
close: [q-one]
topic_list: [moment]
verification: self_check
-->
"""

S = """SL4 逆矩界
=========

<!--dag
id: setext-bound
claim: 逆矩界 Δ 成立。
-->

<!-- an ordinary comment
### SL8 注释里的标题
-->

### SL9 同一标题下的两段标注

<!-- dag
id: shared-one
claim: 第一条。
-->

<!-- dag
id: shared-two
kind: question
claim: 第二条。
-->

### 引用

<!-- dag
id: shared-user
claim: 用到 SL9。
use: [SL9]
-->
"""

BAD = """### 坏的标注

<!-- dag
id: "newline-id\\n"
claim: x
topic_list: [[moment]]
-->
"""


def run(root, *args, check=True):
    result = subprocess.run([sys.executable, str(root / "script/dag/dag.py"), *args], capture_output=True, text=True)
    if check and result.returncode:
        raise AssertionError(f"dag.py {' '.join(args)} failed:\n{result.stdout}\n{result.stderr}")
    return result.stdout if check else (result.returncode, result.stdout + result.stderr)


def commit(src, files, message, move=None):
    if move:
        (src / move[1]).parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "-C", str(src), "mv", move[0], move[1]], check=True)
    for path, text in files.items():
        (src / path).parent.mkdir(parents=True, exist_ok=True)
        (src / path).write_text(text, encoding="utf-8")
    subprocess.run(["git", "-C", str(src), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(src), "-c", "user.name=test", "-c", "user.email=test@example.com", "commit",
                    "-q", "-m", message], check=True)


def workspace(directory, config=CONFIG, sources=("src",)):
    root = Path(directory)
    (root / "script/dag").mkdir(parents=True)
    shutil.copy(SCRIPT, root / "script/dag/dag.py")
    (root / "config").mkdir()
    (root / "config/dag.yaml").write_text(config, encoding="utf-8")
    for name in sources:
        (root / name).mkdir()
        subprocess.run(["git", "-C", str(root / name), "init", "-q"], check=True)
    return root, root / sources[0]


def node_file(root, nid):
    return root / "dag/node" / hashlib.sha1(nid.encode()).hexdigest()[:2] / f"{nid}.yaml"


def node(root, nid):
    path = node_file(root, nid)
    return yaml.safe_load(path.read_text(encoding="utf-8")) if path.exists() else None


def keys(n):
    return {(r["type"], r.get("target_id") or r.get("target_location")) for r in n.get("relation_list", [])}


def errors(root):
    return run(root, "check").splitlines()[-1].split(", ")[2]


def test_label_and_title():
    spec = importlib.util.spec_from_file_location("dag", SCRIPT)
    dag = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dag)
    assert dag.heading_label("SL7 零原子与逆一阶矩界") == "SL7"
    assert dag.heading_label("S3. Exact certificates") == "S3" and dag.heading_label("Z2 symmetry") is None
    assert dag.heading_label("定理 AR5：原无限条件态") == "AR5" and dag.heading_title("定理 AR5：原无限条件态") == "原无限条件态"
    for heading in ("Theorem 4.1", "Claim-level checks", "定理与推导", "引理：零原子界"):
        assert dag.heading_title(heading) == heading and dag.heading_label(heading) is None, heading


def test_annotation_round_trip():
    with tempfile.TemporaryDirectory() as directory:
        root, src = workspace(directory)
        commit(src, {"research/u/work/a.md": A, "research/u/work/b.md": B, "research/u/log/note.md": NONE}, "first")

        run(root, "sync", "--dry-run")
        assert not (root / "dag/coverage.jsonl").exists(), "dry run wrote the ledger"
        out = run(root, "sync")
        assert "no-such-node matches no label" in out and "missing id" in out, out
        assert node(root, "test-inside-fence") is None, "annotation inside a code fence was parsed"
        bound = node(root, "test-zero-atom-bound")
        assert bound["title"] == "零原子与逆一阶矩界" and bound["source_label"] == "SL7", bound
        assert bound["source_location_list"] == ["research/u/work/a.md#sl7-零原子与逆一阶矩界"], bound
        assert keys(bound) == {("use", "test-prior-estimate"), ("use", "research/u/work/a.md#sl6-未登记的引理"),
                               ("assume", "test-open-question")}, keys(bound)
        assert keys(node(root, "test-route-compare")) == {("address", "test-open-question")}
        ledger = {e["path"]: e for e in map(json.loads, (root / "dag/coverage.jsonl").read_text().splitlines())}
        assert ledger["research/u/log/note.md"]["method"] == "none_declaration"
        assert ledger["research/u/work/a.md"]["method"] == "annotation_parsing" and ledger["research/u/work/a.md"][
            "issue_list"], ledger
        shown = run(root, "show", "test-open-question")
        assert "state: closed" in shown and "close from test-closer" in shown, shown
        assert "unmet_premise" not in run(root, "show", "test-zero-atom-bound")
        assert run(root, "find", "零原子").startswith("test-zero-atom-bound"), run(root, "find", "零原子")
        assert errors(root) == "0 errors"

        # A relation added outside the annotation, as semantic extraction would, must survive a re-sync.
        extra = {"type": "refer", "target_location": "research/u/work/c.md", "evidence_location": "research/u/work/c.md"}
        data = node(root, "test-zero-atom-bound")
        data["relation_list"].append(extra)
        node_file(root, "test-zero-atom-bound").write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False),
                                                           encoding="utf-8")
        changed = A.replace("use: [SL5, SL6]", "use: [SL5]").replace("[no-such-node]", "[no-such-node, test-closer]")
        changed = changed.replace("id: test-route-compare", "id: test-route-renamed")
        commit(src, {"research/u/work/a.md": changed,
                     "research/u/work/b.md": B + "\n### 重名\n\n<!-- dag\nid: test-prior-estimate\nclaim: 重名。\n-->\n"
                     "\n### 重复键\n\n<!-- dag\nid: test-repeated\nclaim: 一。\nclaim: 二。\n-->\n"}, "second")
        out = run(root, "sync")
        assert "b.md:12: id test-prior-estimate is already used at research/u/work/a.md#sl5" in out, out
        assert "annotation of test-route-compare was removed" in out, out
        assert "repeated key claim" in out and node(root, "test-repeated") is None, out
        bound = node(root, "test-zero-atom-bound")
        assert keys(bound) == {("use", "test-prior-estimate"), ("assume", "test-open-question"),
                               ("refer", "test-closer"), ("refer", "research/u/work/c.md")}, keys(bound)
        assert node(root, "test-prior-estimate")["claim"] == "在设定 S 下，前置估计成立。"
        assert node(root, "test-route-compare") is not None and node(root, "test-route-renamed") is not None
        assert errors(root) == "0 errors"


def test_changes_elsewhere():
    """Kind changes, removed fields, moved files, labels of existing nodes, setext headings, bad input."""
    with tempfile.TemporaryDirectory() as directory:
        root, src = workspace(directory)
        commit(src, {"research/u/q.md": Q, "research/u/c.md": C, "research/u/s.md": S, "research/u/bad.md": BAD},
               "first")
        out = run(root, "sync")
        setext = node(root, "setext-bound")
        assert setext["source_location_list"] == ["research/u/s.md#sl4-逆矩界"] and setext["source_label"] == "SL4"
        assert node(root, "shared-user").get("relation_list") is None and "label SL9 names several nodes" in out, out
        assert "invalid id" in out and "unknown topic" in out, out
        assert run(root, "find", "Δ").startswith("setext-bound")
        # A node from elsewhere with a label in s.md, as a legacy node would be.
        legacy = {"id": "legacy-q3", "kind": "question", "title": "Q3", "claim": "还需证明 Q3。",
                  "source_location_list": ["research/u/s.md#q3"], "source_label": "Q3",
                  "extraction": {"method": "legacy_import", "extracted_at": "2026-10-26T15:10:00+08:00"}}
        node_file(root, "legacy-q3").parent.mkdir(parents=True, exist_ok=True)
        node_file(root, "legacy-q3").write_text(yaml.safe_dump(legacy, allow_unicode=True, sort_keys=False),
                                                encoding="utf-8")

        commit(src, {"research/u/q.md": Q.replace("kind: question", "kind: conclusion"),
                     "research/u/s.md": S.replace("use: [SL9]", "close: [Q3]")}, "second")
        out = run(root, "sync")
        assert "close from c-one to q-one dropped: the target is now a conclusion" in out, out
        assert keys(node(root, "shared-user")) == {("close", "legacy-q3")}, node(root, "shared-user")
        assert errors(root) == "0 errors"

        moved = S.replace("close: [Q3]", "").replace("逆矩界 Δ 成立。", "逆矩界成立，改过。")
        commit(src, {"research/u/c.md": C.replace("close: [q-one]\ntopic_list: [moment]\nverification: self_check\n", ""),
                     "research/v/s.md": moved}, "third", move=("research/u/s.md", "research/v/s.md"))
        out = run(root, "sync")
        c_one = node(root, "c-one")
        assert "topic_list" not in c_one and "verification" not in c_one and not c_one.get("relation_list"), c_one
        setext = node(root, "setext-bound")
        assert setext["source_location_list"] == ["research/v/s.md#sl4-逆矩界"], setext
        assert setext["claim"] == "逆矩界成立，改过。" and "already used" not in out, out
        assert errors(root) == "0 errors"


def test_overlapping_roots():
    config = CONFIG.replace("    include_list: [research]\n", "    include_list: [research]\n"
                            "  - name: copy\n    path: copy\n    include_list: [research]\n", 1)
    with tempfile.TemporaryDirectory() as directory:
        root, src = workspace(directory, config, ("src", "copy"))
        commit(src, {"research/u/q.md": Q}, "first")
        commit(root / "copy", {"research/u/q.md": Q}, "first")
        code, out = run(root, "sync", check=False)
        assert code and "may belong to one source repository only" in out, out


if __name__ == "__main__":
    test_label_and_title()
    test_annotation_round_trip()
    test_changes_elsewhere()
    test_overlapping_roots()
    print("ok")
