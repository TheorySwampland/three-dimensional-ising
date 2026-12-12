# Result

三维临界 Ising 研究结果的检索入口：一份逐条可查的单一列表，不建依赖图。新会话先在这里查已有结果、适用边界与勘误，再回到原文；列表只做导航，结论以原文为准。

## Query

在本仓库根目录运行：

```sh
uv run script/result/result.py query 应力 二点
uv run script/result/result.py query 四阶 --layer record --status chain_review
uv run script/result/result.py query entropy --unit 20261211-scale-information --json
```

每个词都须出现，不分大小写。检索只读本机索引 `result/.cache/index.sqlite`，多个会话可同时查询；索引由 `index` 增量更新，只重读改过的原文，`status` 显示索引的时间。首次使用或原文大量更新后，先运行 `uv run script/result/result.py index`。

输出按层标明来源：

* `record`：提炼记录，由模型或人从原文提炼，提炼者见各条的“提炼”；带核验程度与条件，提炼本身不是复核；全部记录见 [RESULT.out.md](RESULT.out.md)，机器读取用 [result.json](result.json)。
* `legacy`：Phase 1 Finding DAG 的只读投影，旧版、未复核。
* `source`：原文索引，即各来源全部原文中的 Markdown 标题、带标签的 TeX 定理与 Lean 定理声明；未提炼的条目只指向原文，不是结论。

各来源与研究单元的原文、条目、记录数及未覆盖的部分见 [COVERAGE.out.md](COVERAGE.out.md)。

## Reading

* 核验程度按证据定：候选、局部复核、整链复核、形式核验。研究端标为候选的输入仍是候选，被多处引用也不升格。
* 有未证前提的结论标为条件性，前提写在“条件”中；形式核验的量词范围以“范围”为准。
* 撤回、反例与勘误在列表开头单列。
* 原文位置为 `<仓库>/<仓库内路径>#<锚点>`；`@` 之后是读取时原文的版本，原文此后改过的记录由 `check` 报出。列表中的链接指向原文所在提交的远端页面；尚未提交的原文链接到本机文件并注明。

## Source

来源与取值见 [config/result.yaml](../config/result.yaml)：#13 的全部同题尝试（含各现任单元，见[现任表](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/session/README.md#swarm)）、ising-model-cache 与 ising-model 的研究单元、#13 与 #89 的 Lean 工程与 Comparator 题面、讨论与本轮跨端复评。提炼与维护见 [Result](../workflow/result.md)。
