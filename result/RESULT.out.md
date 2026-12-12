# Result

<!-- 由 script/result/result.py build 按 result/record/ 与 config/result.yaml 生成，勿直接修改。 -->

三维临界 Ising 研究结果的人工提炼列表，逐条给出陈述、条件、适用范围、核验程度与原文位置。列表只做导航，采用结论前回到原文；未提炼的原文与旧版 Finding DAG 用 `uv run script/result/result.py query <词>` 一并检索，覆盖见 [COVERAGE.out.md](COVERAGE.out.md)。原文链接指向读取时所在的提交；尚未提交的原文链接到本机文件。

核验程度按证据定，不因引用次数升格；有未证前提的标为条件性。

* **候选**（0 条）：只有作者自查或没有复核记录
* **局部复核**（0 条）：部分步骤有独立复核或复算
* **整链复核**（0 条）：整条证明链有独立复核记录
* **形式核验**（21 条）：所列陈述在 Lean 中证明，量词范围以 scope 为准

## 原格筛选

### 同温度的自由边界极限唯一

`ising-free-state-unique` · 形式核验

对同一逆温，若两份格点自旋概率律都满足题面指定的自由边界柱事件极限，它们作为格点自旋律相等。

* 范围：只固定热力学极限中的自由态。不同格距趋零时的场律选择仍需另证。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonzeroQFT/FreeState.lean#L126-L127](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/3cecc7d24d3d177f058d7282ea0faf90762fa0d0/research/nonzero-qft/output/NonzeroQFT/FreeState.lean#L126-L127)
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/STATE.md#L15-L22](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/b1e4cacaa8ae182d67aa25ebf55dbb902ebffd5c/research/nonzero-qft/work/STATE.md#L15-L22)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/README.md#L26-L31](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/b1e4cacaa8ae182d67aa25ebf55dbb902ebffd5c/research/nonzero-qft/output/README.md#L26-L31)

### 非高斯子列上的二点平方和界

`ising-selected-bubble-control` · 形式核验

三维最近邻临界 Ising 的每个自由态可选严格递增的正整数半径列 $N_j$，使同一列同时给出非零 OS 极限、分离四阶见证和二点平方和上界。记 $G$ 为二点函数，$\chi(N)$ 为半径 $N$ 盒 $Q_N$ 中二点函数之和。存在 $C>0$ 使每个所选半径 $N$ 都满足 $\sum_{x\in Q_N}G(x)^2\le C\chi(N)^2/N^3$。

* 范围：只对选出的半径列作此估计。常数先于测试窗选取。
* 原文：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Selection.lean#L24-L25](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/016dbde57398e3db9daa685b9c8394a4e93a15dc/research/positive-fourth-lean/output/PositiveFourth/Selection.lean#L24-L25)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Selection.lean#L14-L20](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/016dbde57398e3db9daa685b9c8394a4e93a15dc/research/positive-fourth-lean/output/PositiveFourth/Selection.lean#L14-L20)
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/README.md#L13-L21](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/README.md#L13-L21)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/check.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/check.json)

### 保留远距二点估计的非高斯子列

`ising-selected-inverse-distance` · 形式核验

对三维最近邻临界 Ising 的每个自由态，可在同一严格递增半径列 $N_j$ 上得到分离四阶见证、二点平方和界与远距离上界。记 $Z_a$ 为指定选列探针的格点磁化标准差。存在 $D>0$ 使对充分大的 $j$ 及格点半径 $r(z)\ge N_j$，二点函数满足 $G(z)/Z_{1/N_j}^2\le D N_j/r(z)$。

* 范围：上界使用选列探针的场单位和格点盒半径。未给出其他尺度上的唯一极限。
* 原文：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Selection.lean#L17-L19](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/a044eebe40e6a3284e1062a46d5651ad9d8391ad/research/atlas-tangent-lean/output/AtlasTangent/Selection.lean#L17-L19)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonzeroQFT/SelectionInfrared.lean#L21-L29](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/0ef2712e2d7f5a05dc003f269017464094b0f0cd/research/nonzero-qft/output/NonzeroQFT/SelectionInfrared.lean#L21-L29)
* 核验：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/lean.txt](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d5f1edfaf7f0609d1d30dbea24e3fb0f46e988dc/research/atlas-tangent-lean/work/verification/lean.txt)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/STATE.md#L18-L24](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/3390d90f54218fd177fbb51602e935a638a1da81/research/atlas-tangent-lean/work/STATE.md#L18-L24)

## 非高斯

### 方差归一化与逐正窗四阶严格性的共同见证

`ising-atlas-common-positive-witness` · 形式核验

给定三维最近邻临界 Ising 的任一自由态，可取同一列正整数倒数作格距。按固定高斯形探针归一化所得的极限场同时满足 Atlas 的方差归一化极限要求和逐非负非零 Schwartz 窗的严格负四阶累积量结论。

* 范围：这种共同选择保留聚类和分离四阶见证。这里使用的是 Lean 工程的内部加强命题。
* 原文：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Common.lean#L36-L40](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/acad7c419cf707ee0ed1cd7846e3fac5f60a3167/research/atlas-tangent-lean/output/AtlasTangent/Common.lean#L36-L40)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L19-L28](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/90bf29fe63ea8bdc8c07896cf9082d7ee2d4be45/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L19-L28)
* 核验：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/lean.txt#L163-L168](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d5f1edfaf7f0609d1d30dbea24e3fb0f46e988dc/research/atlas-tangent-lean/work/verification/lean.txt#L163-L168)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/README.md#L17-L32](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/9c37fcf31d8b13ec846f1183cb262b43420a9355/research/atlas-tangent-lean/output/README.md#L17-L32)

### 四槽连通矩的逐点包络界

`ising-fourth-absolute-envelope` · 形式核验 · 条件性

对三维临界 Ising 的探针归一化场，设全部混合矩沿正格距列收敛到场律 $\mu$ 的矩。若四组实 Schwartz 测试逐点满足 $|g_i|\le f_i$，则 $\lvert D_\mu(g_1,g_2,g_3,g_4)\rvert\le D_\mu(f_1,f_2,f_3,f_4)$，其中 $D$ 为三个二点配对的和减去四点矩。

* 条件：输入是同一自由态、同一归一化探针及同一格距列的全部混合矩收敛。
* 范围：只要求相应的矩收敛。此处给出非严格比较。
* 原文：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Comparison.lean#L33-L36](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/251ca699b3173179817c55886cc976cdfac52812/research/positive-fourth-lean/output/PositiveFourth/Comparison.lean#L33-L36)
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/check.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/check.json)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L18-L26](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L18-L26)

### 有限非负权的格点四阶亏损界

`ising-lattice-fourth-deficit` · 形式核验

在三维最近邻临界 Ising 的任一自由态中，设 $S$ 是有限站集，$f_x\ge0$，$Y=\sum_{x\in S}f_x\sigma_x$，$V=E[Y^2]$，$G$ 为二点函数。则 $V^4\le 9(\sum_{x\in S}f_x^2)^2(\sum_{x,y\in S}G(y-x)^2)(3V^2-E[Y^4])$。

* 范围：使用有限支撑与非负系数。右侧的二点平方和只取支撑中的点对。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Power.lean#L17-L18](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/080ee0e3fb34ed775e09d03e3ab15e1ccccec712/research/nonzero-qft/output/NonGaussianQFT/Power.lean#L17-L18)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Lattice.lean#L19-L31](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/080ee0e3fb34ed775e09d03e3ab15e1ccccec712/research/nonzero-qft/output/NonGaussianQFT/Lattice.lean#L19-L31)
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d683008e423d964a39887f5196f3e331b97a923c/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L27-L34](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L27-L34)

### 原格选列尾部的固定测试正亏损

`ising-positive-deficit-tail` · 形式核验 · 条件性

在已有逐正窗严格四阶极限的三维临界 Ising 选列上，固定一个非负非零实 Schwartz 测试 $f$，记格点归一化读数为 $X_j(f)$。存在 $d>0$，使所有充分大的 $j$ 满足 $3E[X_j(f)^2]^2-E[X_j(f)^4]>d$。

* 条件：需同一选列、同一探针下的 PositiveFourthLimit。
* 范围：下界和起始指标都可依赖测试函数。
* 原文：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L89-L92](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/90bf29fe63ea8bdc8c07896cf9082d7ee2d4be45/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L89-L92)
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/check.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/check.json)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L18-L26](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L18-L26)

### 任意归一化探针下的非高斯边缘

`ising-probe-nongaussian-marginal` · 形式核验

给定三维最近邻临界 Ising 的一个自由态和任意一个非负非零实 Schwartz 归一化探针，存在一列趋零正格距，使方差归一化磁化场收敛到具有非高斯实 Schwartz 边缘的场律。

* 范围：该辅助声明中，见证非高斯的测试可与归一化探针不同。正窗加强另给出同一子列上逐窗的严格结论。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Challenge.lean#L30-L31](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/5244de2efbf3e4caeef8c6daf0e4a3d85ba15c59/research/nonzero-qft/output/NonGaussianQFT/Challenge.lean#L30-L31)
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d683008e423d964a39887f5196f3e331b97a923c/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/comparator-marginal.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/a03f078767e5f27b2f11f2cf99833b1e134cccca/research/positive-fourth-lean/work/verification/comparator-marginal.json)

### 同一组半径兼容所有正归一化探针

`ising-same-radii-all-probes` · 形式核验

对于每个三维最近邻临界 Ising 自由态，存在一组严格递增的整数半径和一个按指定探针方差归一化的极限场。对任何非负非零实 Schwartz 探针，都可在同一组半径上按新探针归一化，极限为原场乘仅依赖探针的正常数。全部混合矩收敛、逐窗严格负四阶累积量和分离见证均保留。

* 范围：不同探针共用这一选列。这没有比较两组不同半径列。
* 原文：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L103-L106](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/90bf29fe63ea8bdc8c07896cf9082d7ee2d4be45/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L103-L106)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Unit.lean#L64-L67](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/767d9b3dcc5146ba8f0149370e6fea668792796c/research/positive-fourth-lean/output/PositiveFourth/Unit.lean#L64-L67)
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/check.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/check.json)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L18-L26](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L18-L26)

### 命题 B 的同一子列分离四阶见证

`ising-separated-fourth-tangent` · 形式核验

三维最近邻临界 Ising 对每个临界自由态都可选取严格递增的正整数半径列。取倒数为格距，在同一子列得到非零 OS 场及混合矩收敛，并有四个紧支撑实 Schwartz 测试，闭支撑两两不交，联合四阶连通矩非零。

* 范围：命题 B 的目标是存在性。逐个临界自由态的入口保留具体半径列，未断言任意子列的极限相同。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Challenge.lean#L16-L17](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/5244de2efbf3e4caeef8c6daf0e4a3d85ba15c59/research/nonzero-qft/output/NonGaussianQFT/Challenge.lean#L16-L17)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Challenge.lean#L21-L22](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/5244de2efbf3e4caeef8c6daf0e4a3d85ba15c59/research/nonzero-qft/output/NonGaussianQFT/Challenge.lean#L21-L22)
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d683008e423d964a39887f5196f3e331b97a923c/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/comparator-b.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/4ae84b15ee244a59f2ddd235b2b45df61b73b431/research/positive-fourth-lean/work/verification/comparator-b.json)

### 四个分离非负窗的严格负连通矩

`ising-separated-positive-witness` · 形式核验

三维最近邻临界 Ising 的每个自由态都有一条方差归一化收敛子列。在其非零 OS 极限场上，存在四个非负紧支撑实 Schwartz 窗，闭支撑两两不交，联合四阶连通矩严格为负。

* 范围：存在一组这样的分离窗。任意四个不同正窗、任意子列极限上的严格性不在这一声明内。
* 原文：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth.lean#L18-L32](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/90bf29fe63ea8bdc8c07896cf9082d7ee2d4be45/research/positive-fourth-lean/output/PositiveFourth.lean#L18-L32)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Separation.lean#L31-L32](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/767d9b3dcc5146ba8f0149370e6fea668792796c/research/positive-fourth-lean/output/PositiveFourth/Separation.lean#L31-L32)
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/check.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/check.json)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L18-L26](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L18-L26)

### 小窗二阶矩与四阶亏损的统一比较

`ising-small-window-deficit` · 形式核验 · 条件性

在按固定探针归一化的三维临界 Ising 子列极限 $X$ 上，若该子列同时保留分离四阶见证和选列二点平方和界，则存在统一的 $M>0$。对任意非零、非负、至多为一的紧支撑实 Schwartz 窗 $p$，若非零集直径至多为一，记 $V=E[X(p)^2]$，则 $V>0$ 且 $V^4\le M(3V^2-E[X(p)^4])$。

* 条件：沿同一半径列满足 FourthTangent 与 BubbleScales。
* 范围：常数对这类窗统一，二阶矩可随窗变小。
* 原文：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Limit.lean#L20-L24](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/016dbde57398e3db9daa685b9c8394a4e93a15dc/research/positive-fourth-lean/output/PositiveFourth/Limit.lean#L20-L24)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Window.lean#L17-L20](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/016dbde57398e3db9daa685b9c8394a4e93a15dc/research/positive-fourth-lean/output/PositiveFourth/Window.lean#L17-L20)
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/README.md#L13-L21](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/README.md#L13-L21)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/check.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/check.json)

### 同一子列对每个非负非零窗严格非高斯

`ising-strict-fourth-all-positive` · 形式核验

对三维最近邻临界 Ising 的每个自由态，可先选一列严格递增的正整数半径，再取倒数为格距。按指定探针归一化后，磁化场及全部混合矩沿同一列收敛到非零 OS 场 $X$。对每个非负非零实 Schwartz 测试 $f$ 都有 $E[X(f)^4]-3E[X(f)^2]^2<0$，该边缘不服从任何实高斯律。

* 范围：先选子列再量化测试。没有对所有窗统一的正缺口要求，也没有证明全格距收敛。
* 原文：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth.lean#L18-L32](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/90bf29fe63ea8bdc8c07896cf9082d7ee2d4be45/research/positive-fourth-lean/output/PositiveFourth.lean#L18-L32)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L78-L80](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/90bf29fe63ea8bdc8c07896cf9082d7ee2d4be45/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L78-L80)
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/check.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/check.json)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L18-L26](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L18-L26)

### 任意方向远移下的多项式聚类

`ising-subsequence-polynomial-cluster` · 形式核验 · 条件性

对三维最近邻临界 Ising 的选列极限场，取两组有限个实 Schwartz 测试。第二组共同平移到无穷远时，两组磁化读数各自乘积的协方差趋于零，平移方向可以改变。

* 条件：同一选列满足 FourthTangent 及 SelectedPointwiseDecay。
* 范围：不要求两组测试紧支撑。该结果适用于保留相应远距控制的子列。
* 原文：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Clustering.lean#L23-L25](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/a044eebe40e6a3284e1062a46d5651ad9d8391ad/research/atlas-tangent-lean/output/AtlasTangent/Clustering.lean#L23-L25)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Clustering.lean#L47-L48](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/a044eebe40e6a3284e1062a46d5651ad9d8391ad/research/atlas-tangent-lean/output/AtlasTangent/Clustering.lean#L47-L48)
* 核验：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/lean.txt#L169-L187](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d5f1edfaf7f0609d1d30dbea24e3fb0f46e988dc/research/atlas-tangent-lean/work/verification/lean.txt#L169-L187)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/comparator-89.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/bb0f3b346b57d77e0f91631c1a2dd5c1836c8573/research/atlas-tangent-lean/work/verification/comparator-89.json)

## 二点函数

### 临界盒磁化率的线性下界与二次上界

`ising-critical-box-bounds` · 形式核验

对三维最近邻临界 Ising 的每个无限体积自由态，以 $\chi(r)$ 表示二点函数在半径 $r$ 的格点立方体上的和。存在常数 $C>0$，使所有正整数 $r$ 都满足 $r/6\le\chi(r)\le Cr^2$。

* 范围：这是原格盒和的界，未确定临界指数。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonzeroQFT/BalancedLowerActual.lean#L20-L21](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/99fb1708b53175b96c501c4f3e947154da1c4eb8/research/nonzero-qft/output/NonzeroQFT/BalancedLowerActual.lean#L20-L21)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonzeroQFT/AtlasUpperCube.lean#L15-L16](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/509168be35a7edebdae357265e5631bf1c1c257a/research/nonzero-qft/output/NonzeroQFT/AtlasUpperCube.lean#L15-L16)
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/STATE.md#L15-L22](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/b1e4cacaa8ae182d67aa25ebf55dbb902ebffd5c/research/nonzero-qft/work/STATE.md#L15-L22)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/README.md#L18-L24](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/b1e4cacaa8ae182d67aa25ebf55dbb902ebffd5c/research/nonzero-qft/output/README.md#L18-L24)

### 高斯形探针给出全格距可用的方差单位

`ising-gaussian-probe-normalization` · 形式核验

对三维最近邻临界 Ising 自由态，取 $f_\star(x)=\exp(-\sum_{i=0}^2x_i^2)$ 和 $M_a(f)=a^3\sum_{z\in\mathbb Z^3}\sigma_z f(az)$。对每个实格距 $a>0$，有 $E[M_a(f_\star)^2]\ge a^6$。因此可用该二阶矩的正平方根归一化全部读数。

* 范围：归一化在每个正格距都有定义。沿全部格距的收敛仍是独立问题。
* 原文：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Gaussian.lean#L49-L50](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/4a5b475b843dc13b0eea31c222c7991fea12a7ac/research/atlas-tangent-lean/output/AtlasTangent/Gaussian.lean#L49-L50)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Normalization.lean#L61-L62](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/4a5b475b843dc13b0eea31c222c7991fea12a7ac/research/atlas-tangent-lean/output/AtlasTangent/Normalization.lean#L61-L62)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Normalization.lean#L78-L80](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/4a5b475b843dc13b0eea31c222c7991fea12a7ac/research/atlas-tangent-lean/output/AtlasTangent/Normalization.lean#L78-L80)
* 核验：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/lean.txt](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d5f1edfaf7f0609d1d30dbea24e3fb0f46e988dc/research/atlas-tangent-lean/work/verification/lean.txt)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/STATE.md#L13-L17](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/3390d90f54218fd177fbb51602e935a638a1da81/research/atlas-tangent-lean/work/STATE.md#L13-L17)

### 平方盒磁化率超过体积幂的子列

`ising-susceptibility-power-subsequence` · 形式核验

对三维最近邻临界 Ising 的每个自由态，记 $\chi(n)$ 为格点立方体半径 $n$ 内二点函数之和。存在 $0<\delta<1$，使 $\chi(n)^2/n^{3+\delta}$ 在正整数半径上无界。

* 范围：不要求每个充分大的半径都达到同一个幂下界。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Growth.lean#L19-L20](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/427794106d4c4b518ba1b59727d1dc7317a52e0f/research/nonzero-qft/output/NonGaussianQFT/Growth.lean#L19-L20)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Lattice.lean#L13-L17](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/080ee0e3fb34ed775e09d03e3ab15e1ccccec712/research/nonzero-qft/output/NonGaussianQFT/Lattice.lean#L13-L17)
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d683008e423d964a39887f5196f3e331b97a923c/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L27-L34](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L27-L34)

## 形式化

### Atlas 第 13 题方差归一化的非高斯子列

`ising-atlas-13-variance-nongaussian` · 形式核验

三维最近邻临界零场 Ising 有一列趋零正格距，方差归一化的磁化场沿这条子列得到满足题面要求的标量 OS 极限，并有一个实 Schwartz 测试的边缘分布不是高斯分布。

* 范围：通过 Comparator 的是 VarianceNonGaussian 子声明，不包括共形协变或完整唯一性。
* 原文：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/VarianceNonGaussian.lean#L14-L17](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/acad7c419cf707ee0ed1cd7846e3fac5f60a3167/research/atlas-tangent-lean/output/AtlasTangent/VarianceNonGaussian.lean#L14-L17)
* 核验：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/comparator-13.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/9c37fcf31d8b13ec846f1183cb262b43420a9355/research/atlas-tangent-lean/work/verification/comparator-13.json)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/lean.txt#L49-L51](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d5f1edfaf7f0609d1d30dbea24e3fb0f46e988dc/research/atlas-tangent-lean/work/verification/lean.txt#L49-L51)

### Atlas 第 89 题的方差归一化 OS 子列

`ising-atlas-89-variance-qft` · 形式核验

三维最近邻临界零场 Ising 存在一个自由态和一列严格递减到零的正格距。磁化场按固定探针方差归一化后，场律及全部混合矩收敛到同一非零居中标量 OS 场。极限满足欧氏不变性、增长界、多项式反射正性、任意方向的多项式聚类以及严格正的反射二点配对。

* 范围：第 89 题 Main 的原声明通过 Comparator 默认内核检查。该声明要求子列存在性，不包含全格距唯一性。
* 原文：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Main.lean#L15-L28](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/acad7c419cf707ee0ed1cd7846e3fac5f60a3167/research/atlas-tangent-lean/output/AtlasTangent/Main.lean#L15-L28)
* 核验：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/comparator-89.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/bb0f3b346b57d77e0f91631c1a2dd5c1836c8573/research/atlas-tangent-lean/work/verification/comparator-89.json)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/lean.txt#L41-L43](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d5f1edfaf7f0609d1d30dbea24e3fb0f46e988dc/research/atlas-tangent-lean/work/verification/lean.txt#L41-L43)

### 命题 A 的非零标量 OS 场子列

`ising-os-nonzero-subsequence` · 形式核验

三维最近邻临界 Ising 有一个无限体积自由态、一列趋零的正格距和确定的正场单位，使磁化场在 Schwartz 强对偶上依律收敛，任意有限组实 Schwartz 测试的混合矩沿同一列收敛。极限为非零居中标量场，满足题面的欧氏不变性、OS 公理与增长界。

* 范围：命题 A 只要求存在子列。严格正的反射二点配对给出非零性。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonzeroQFT/Challenge.lean#L54-L55](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/6bf8358c0a61d3b0ea87c1e953c123eb9c0d4f65/research/nonzero-qft/output/NonzeroQFT/Challenge.lean#L54-L55)
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/STATE.md#L9-L13](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/b1e4cacaa8ae182d67aa25ebf55dbb902ebffd5c/research/nonzero-qft/work/STATE.md#L9-L13)

### 从全部测试混合矩收敛取得多项式反射正性

`ising-polynomial-reflection-positive` · 形式核验 · 条件性

对三维最近邻临界 Ising 的探针归一化场，若沿正格距列全部混合矩收敛到同一场律的矩，则该场律满足 Atlas 题面定义的多项式反射正性。各项次数可以不同。

* 条件：要求每个格距严格为正且 ProbeMomentsConverge 对同一探针与场律成立。
* 范围：涉及正时间测试的有限多项式和相应反射形式的可积性及非负性。
* 原文：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Reflection.lean#L19-L22](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/4a5b475b843dc13b0eea31c222c7991fea12a7ac/research/atlas-tangent-lean/output/AtlasTangent/Reflection.lean#L19-L22)
* 核验：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/lean.txt#L169-L187](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d5f1edfaf7f0609d1d30dbea24e3fb0f46e988dc/research/atlas-tangent-lean/work/verification/lean.txt#L169-L187)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/comparator-89.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/bb0f3b346b57d77e0f91631c1a2dd5c1836c8573/research/atlas-tangent-lean/work/verification/comparator-89.json)
