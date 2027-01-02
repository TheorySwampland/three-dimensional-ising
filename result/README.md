# Critical 3D Ising

[按研究单元查看记录与覆盖](COVERAGE.out.md) · [逐条结果](RESULT.out.md) · [机器可读列表](result.json) · [来源配置](../config/result.yaml)

本页汇集三维临界 Ising 的研究原稿、已知结论、缺口与形式化证明。从具体问题进入，先看适用范围、勘误和所依赖的候选输入。结论以原文为准，历史综述中的缺口需与后续研究对照。

## Question

* **已经构造了什么场？** [非高斯性研究综述](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/archive/ising/review/non-gaussianity/independent/README.md)和 [Ising I](https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex) 讨论同一格距子列上的非零 OS 极限、分离四点见证与正测试窗的严格四阶累积量。
* **所有格距都收敛吗？** [Comparator 的 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) 要求沿全部正格距取得非零极限，任何正归一化下的非零弱极限只差正常数。该问题仍未解决。[Ising II](https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/conformal-invariance/v3/en/paper.tex) 区分唯一性给出的伸缩律、共形协变所需的额外估计和单倍率判据。
* **固定点、共形性和纯幂振幅各需什么条件？** 先对照 [Atlas 第 13 题](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/problem.md)和[唯一性综述](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/archive/ising/review/uniqueness/README.md)，再看[应力张量](https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex)、[解析 EFT](https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/analytic-eft/v4/en/paper.tex) 与[受控近似重整化](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/README.md)。

## Current research

下表给出 [Atlas 第 13 题全部尝试](https://github.com/TheorySwampland/research-atlas-cache/tree/main/problem/0013-three-dimensional-ising-limit/attempt)中的专题入口。每个入口汇总当时的进展和未决问题。以下推导均须保留各稿的前提及核验状态。

| 研究方向 | 原文入口与适用边界 |
| --- | --- |
| [固定点抵消](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261214-fixed-point-subtraction/ATTEMPT.md) | [中心磁点导数](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261214-fixed-point-subtraction/work/center.md)、[分离磁窗](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261214-fixed-point-subtraction/work/mirror.md)、[正质量带](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261214-fixed-point-subtraction/work/focus.md)给出非固定运动必须留下的信号。另见[圆盘条件互信息](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261214-fixed-point-subtraction/work/sweep.md)与[两类短弧等号](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261214-fixed-point-subtraction/work/arc.md)，后者只判定一条切线。 |
| [临界磁响应与尺度演化](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-bridge-entropy/ATTEMPT.md) | [热坐标单值性](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-bridge-entropy/work/scattergraph.md)在共同短距固定端、有限信息等前提下比较热耦合。[热轴推广](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-bridge-entropy/work/wallaxis.md)覆盖迹首能量小于二的分支。另见[体信息分支](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-bridge-entropy/work/scatterresult.md)、[原格条件互信息](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-bridge-entropy/work/noiseedge.md)和[升温 EFT](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-bridge-entropy/work/eft.md)。 |
| [固定点附近的充分条件](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-bridge-entropy/work/wallresult.md) | 用[两倍率面资料](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-bridge-entropy/work/walldirection.md)比较磁场律。若存在一个实际固定点，且在它的某个相对邻域内两倍率的费用一致有界，则可推出 C。该上界尚未证明。 |
| [单磁源伸缩动力学](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-single-source-dynamics/ATTEMPT.md) | [切线集的有限维性](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-single-source-dynamics/work/dimension.md)、[最近邻各向异性](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-single-source-dynamics/work/anisotropy.md)、[降温正相](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-single-source-dynamics/work/ordinary.md)和[磁场与能量谱底](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-single-source-dynamics/work/threshold.md)。 |
| 热波与回归 | [角向偏移与核心障碍](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/ATTEMPT.md)及[热角恒等式与勘误](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/ATTEMPT.md)。 |
| [应力迹](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/ATTEMPT.md) | 原格上的[有限正源表](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/mask.md)、[周期底面检验](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/period.md)与[平面压强](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/surface.md)提供不同的检验办法。迹衰减所需的小量仍待证。 |
| [非临界与缺陷](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/ATTEMPT.md) | 升温零场的[四粒子产生](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/production.md)与[从周期压力反演散射](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/thermo-inverse.md)使用同一子列的欧氏重构等输入。[翻号线的相关态](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/line-relevant.md)另有共形前提。 |

## Earlier research

* **第一期**　[原稿](https://github.com/TheorySwampland/ising-model/tree/main/research)、[Finding DAG](https://github.com/TheorySwampland/ising-model/blob/main/navigation/index/INDEX.md)、[历史缺口](https://github.com/TheorySwampland/ising-model/blob/main/navigation/index/FRONTIER.md)和[全格距收敛](https://github.com/TheorySwampland/ising-model/blob/main/navigation/index/FRONTIER.md#component-convergence)。按主题查[热响应与能量场](https://github.com/TheorySwampland/ising-model/blob/main/navigation/index/topic/thermal.md)、[归一化与矩](https://github.com/TheorySwampland/ising-model/blob/main/navigation/index/topic/moment.md)或[反例与适用边界](https://github.com/TheorySwampland/ising-model/blob/main/navigation/index/topic/obstruction.md)。
* **第二期**　[原稿](https://github.com/TheorySwampland/ising-model-cache/tree/main/research)及[专题综述](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/archive/ising/review/uniqueness/README.md)。三份标题索引分别收录[尺度演化与比较](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/archive/ising/review/uniqueness/scale-path.md)、[磁源与压力](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/archive/ising/review/uniqueness/source-flow.md)和 [FK 几何](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/archive/ising/review/uniqueness/fk-geometry.md)。
* **联合研究**　[各单元入口和勘误](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)、[早期候选清单](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/archive/ising/review/uniqueness/codex4-index.md)、[研究综述目录](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/archive/ising/review/README.md)和[调节模型与近似重整化](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/archive/ising/review/model-tuning-and-rg-gain.zh.md)。

## Lean

早期的 A、B、C 按题面仓 `e07f0cf` 的[历史题面](https://github.com/ACACIA0047/constructive-qft--comparator/tree/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d)索引。现行声明见 [Ising3D](https://github.com/ACACIA0047/constructive-qft--comparator/tree/main/QFTModel/Ising3D)。

[证明工程](https://github.com/TheorySwampland/three-dimensional-ising--lean/tree/main/research)中的 [nonzero-qft](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/nonzero-qft/output/NONGAUSSIAN.md) 给出非零 OS 子列与非高斯性。[正窗加强](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/positive-fourth-lean/output/README.md)和 [Atlas 适配](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/atlas-tangent-lean/output/README.md)保留同一子列。形式核验的范围以对应 Lean 陈述为准。

## Query

在本仓库根目录运行：

```sh
uv run script/result/result.py query 应力 二点
uv run script/result/result.py query 唯一的全极限 --unit lean-statement
uv run script/result/result.py query 四阶 --layer record --status chain_review
uv run script/result/result.py query 热坐标 --unit bridge-entropy --layer record --json
uv run script/result/result.py query 截锥 --unit fixed-point-subtraction --layer source
```

每个词都须出现，不分大小写。检索只读本机索引 `result/.cache/index.sqlite`，多个会话可同时查询；索引由 `index` 增量更新，只重读改过的原文，`status` 显示索引的时间。首次使用或原文大量更新后，先运行 `uv run script/result/result.py index`。

输出按层标明来源：

* `record`：提炼记录，由模型或人从原文提炼，提炼者见各条的“提炼”；带核验程度与条件，提炼本身不是复核；全部记录见 [RESULT.out.md](RESULT.out.md)，机器读取用 [result.json](result.json)。
* `legacy`：Phase 1 Finding DAG 的只读投影，旧版、未复核。
* `source`：原文索引，即各来源全部原文中的 Markdown 标题、带标签的 TeX 定理与 Lean 定理声明；未提炼的条目只指向原文，不是结论。

在网页上只读某一项研究时，可从[覆盖表](COVERAGE.out.md)的“记录”列直接打开对应分表。括号内的数字分别链接到不同文件。一个结果引用多个研究单元时会在多行出现，按 `id` 去重。

用 GitHub 连接器读取长文件时，可在文件链接末尾加 `#L1-L60` 这样的行号范围。先读条目的 `condition`、`scope` 和 `verification`，再按 `source_location_list` 查原文。

## Reading

* 核验程度按证据定：候选、局部复核、整链复核、形式核验。研究端标为候选的输入仍是候选，被多处引用也不升格。
* 有未证前提的结论标为条件性，前提写在“条件”中；形式核验的量词范围以“范围”为准。
* 撤回、反例与勘误在列表开头单列。
* 原文位置为 `<仓库>/<仓库内路径>#<锚点>`；`@` 之后是读取时原文的版本，原文此后改过的记录由 `check` 报出。列表中的链接指向原文所在提交的远端页面；尚未提交的原文链接到本机文件并注明。

## Maintenance

来源由 [config/result.yaml](../config/result.yaml) 列出。抽取与增量更新见 [Result](../workflow/result.md)。各单元原稿可先于抽取入索引，未入表的研究可用 `--layer source` 按标题查找。
