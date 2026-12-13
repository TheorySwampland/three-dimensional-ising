# Result

<!-- 由 script/result/result.py build 按 result/record/ 与 config/result.yaml 生成，勿直接修改。 -->

三维临界 Ising 研究结果的提炼记录，逐条给出陈述、条件、适用范围、核验程度、原文位置与提炼者；提炼由模型或人完成，本身不是复核。列表只做导航，采用结论前回到原文；未提炼的原文与旧版 Finding DAG 用 `uv run script/result/result.py query <词>` 一并检索，覆盖见 [COVERAGE.out.md](COVERAGE.out.md)。原文链接指向读取时所在的提交；尚未提交的原文链接到本机文件。

核验程度按证据定，不因引用次数升格；有未证前提的标为条件性。

* **候选**（513 条）：只有作者自查或没有复核记录
* **局部复核**（2 条）：部分步骤有独立复核或复算
* **整链复核**（0 条）：整条证明链有独立复核记录
* **形式核验**（23 条）：所列陈述在 Lean 中证明，量词范围以 scope 为准

## 撤回、反例与勘误

### No graph-uniform constant compares relay connection with the squared two-point function

`relay-double-current-square-chain-counterexample` · 反例 · 候选

Let $\mathsf Q_\Gamma$ be the relay law in which a sourceless native parity is completed by independent Bernoulli($t^2$) edges, $t=\tanh J$. On a single square with opposite poles $x,y$, $G(x,y)=2t^2/(1+t^4)$ and $\mathsf Q(x\leftrightarrow y)=(3t^4-t^8)/(1+t^4)$, so $\kappa(t)=\mathsf Q/G^2=1-(1-t^4)^2/4<1$. Joining $N$ such squares in series at opposite corners gives a nearest-neighbour subgraph of $\mathbb Z^3$ of maximum degree four for which $\mathsf Q(x_0\leftrightarrow x_N)/G(x_0,x_N)^2=\kappa(t)^N\to0$, even with every edge at the coupling $\beta_c(\mathbb Z^3)$. This excludes a positive graph-uniform constant in $\mathsf Q_\Gamma(x\leftrightarrow y)\ge c\,G_\Gamma(x,y)^2$, so the relay cycle-rank weight $d\mathsf Q/d\mathsf D=Z_t2^{-c(\omega)}$ cannot be removed uniformly over graphs.

* 范围：A finite-subgraph example identifying the missing cost; it says nothing about the frequency of such geometry under the critical full-lattice source law and does not rule out estimates using more geometry.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/backbone-relay-cycle-cost.md#4-a-square-chain-obstruction](https://github.com/ACACIA0047/research-atlas-cache/blob/fcb4159c6c4490258e65382e6a414924497f95f2/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/backbone-relay-cycle-cost.md#4-a-square-chain-obstruction)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/ATTEMPT.md#the-remaining-relay-cost-is-a-cycle-rank-tilt](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/ATTEMPT.md#the-remaining-relay-cost-is-a-cycle-rank-tilt)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### Equal raw binary colour tensors with different marked connection probabilities

`binary-color-tensor-loses-marked-event` · 反例 · 候选

Under uniform zero-source parity, a simple cycle through three terminals $a,b,c$ has terminal partition law $\tfrac12\delta_{a|b|c}+\tfrac12\delta_{abc}$, and a theta graph with $a,b,c$ inside its three paths has law $\tfrac14\delta_{a|b|c}+\tfrac14(\delta_{ab|c}+\delta_{ac|b}+\delta_{bc|a})$. By the pointwise two-colour identity $P_{ab|c}(2)+P_{ac|b}(2)+P_{bc|a}(2)=P_{a|b|c}(2)+2P_{abc}(2)$, their raw binary colour tensors coincide exactly, while $\mathbb P(a\leftrightarrow b)$ is $1/2$ and $1/4$. Placed in a sourced experiment by a forced source path at $a$ and an independent red background meeting the piece only at $b$, they give different blue-to-red connection probabilities. No rank or Euclidean-price invariant of the raw tensor can recover the marked event; series–parallel composition amplifies the loss to limits $1-e^{-1}$ versus $0$.

* 范围：Conditional finite-graph constructions; nothing is said about the mass of such records under the critical four-source law. Full partition joining with closed components of weight one remains faithful.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/stochastic-partition-sewing.md#3-equal-raw-binary-tensors-different-physical-connections](https://github.com/ACACIA0047/research-atlas-cache/blob/eaf13e7de25d9f435e918a184232b8c76aaaf81f/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/stochastic-partition-sewing.md#3-equal-raw-binary-tensors-different-physical-connections)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### Linear Euclidean price with exponentially small four-source joining

`linear-price-ladder-exponential-joining` · 反例 · 候选

On the width-one ladder with $n$ plaquettes used as the FK source component of both colours (red sources at column $0$, blue sources at column $n$, tree arms moving the sources to separated positions in a box of radius $R\asymp n$), the cycle-space tensor has Euclidean price $O(R)$, while the conditional probability of four-source joining in the odd union is exactly $(3/4)^n$ and that for the full integer-current support is exponentially small. Every normalized affine cut-family witness $X$ (any compatible cuts, any prior) has second moment $EX^2\ge(4/3)^n$. These are actual critical FK source records of positive probability in finite volume.

* 范围：Excludes a deterministic price-to-probability implication for every record; it is not an averaged statement about the critical source law, whose source-weighted mass of such records is not bounded.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/ladder-obstruction.md#result](https://github.com/ACACIA0047/research-atlas-cache/blob/0325c522ea93ff9f0a8e4279ccd49e620bd282ef/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/ladder-obstruction.md#result)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/ladder-obstruction.md#4-consequence-for-every-valid-affine-cut-family](https://github.com/ACACIA0047/research-atlas-cache/blob/0325c522ea93ff9f0a8e4279ccd49e620bd282ef/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/ladder-obstruction.md#4-consequence-for-every-valid-affine-cut-family)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### Three-port triangle improving on the root-unit certificate family (withdrawn)

`triangle-example-root-unit-comparison` · 已撤回 · 候选

An earlier comparison asserted that on the three-port triangle example a connection certificate does strictly better than the admissible root-unit family, i.e. the source-separating cut certificates with connected shores and exact root-unit probability $2^{1-k_B}$.

* 范围：The withdrawn comparison used a cut that does not separate the sources and a trace marking both endpoints of each crossing edge.
* 撤回：Withdrawn by the unit. The source-separating bond δ({a}), with one physical endpoint marked per edge, already gives the exact probability 1/2, so the triangle does not improve on the root-unit family. [research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/ATTEMPT.md#correction-in-this-continuation](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/ATTEMPT.md#correction-in-this-continuation)
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/ATTEMPT.md#correction-in-this-continuation](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/ATTEMPT.md#correction-in-this-continuation)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### The "Gaussian native containment" input is a proved theorem, not a Gaussian-field hypothesis

`gaussian-containment-is-proved-theorem` · 勘误 · 候选

Correction: the phrase "Gaussian-containment hypothesis" in an earlier continuation was inaccurate. The input is a proved original-law containment theorem for a Gaussian endpoint envelope $w_R(x)=e^{-|x|^2/(2R^2)}$ (the CT manuscript, inherited as NMT4): the native source component escapes $Q_{MR}$ with probability at most $C/M$, uniformly in finite free graphs and without Binder vanishing or a selected sequence. TH transfers it to the fixed compact separated source profiles through square-marginal normalizer comparisons, so $Q_{g,R}(S\subset Q_{MR})\ge3/4$ and $EN_H\ge c/R$ hold on the selected square-marginal sequence without assuming a Gaussian field or Gaussian scaling limit.

* 范围：Changes the stated assumptions only; the previously calculated lower-bound orders are unchanged.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/critical-bond-cost.md#6-assumption-audit-gaussian-source-profile-not-gaussian-field](https://github.com/ACACIA0047/research-atlas-cache/blob/9878d22b489ecca25c81b71e4a26360b0776c570/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/critical-bond-cost.md#6-assumption-audit-gaussian-source-profile-not-gaussian-field)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### Corrections to the finite tensor algebra of the parity-tensor route

`parity-tensor-algebra-corrections` · 勘误 · 候选

Corrections: the binary output maps $x,y,x+y$ give the XOR tensor, equivalent over $\mathbb C$ to $\Delta_3(2)$ (one shared bit), not $\Delta_3(4)$; binary indices do not require coefficients in characteristic two, the Fourier calculation is over $\mathbb C$, and the earlier change-of-characteristic argument was invalid. The macroscopic disjoint-cycle packing number is not a trace or matching rank, so the earlier implication from its $O(R^2)$ bound to the relevant matching modes is withdrawn. The four-region scalar quotient has at most one independent cycle bit. The multi-terminal identity requires the conditional uniform affine law after the background reveal, which arbitrary restriction of the blue graph does not recreate.

* 范围：Corrections made in place in the original notes of this unit; they concern finite algebraic examples, not estimates for the critical lattice law.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/output/status.md#correction](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/output/status.md#correction)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### 连接不同固定点的游走轨道反例

`wandering-orbit-coboundary-counterexample` · 反例 · 候选 · 条件性

沿一条连接两个不同固定点的游走轨道推前轨道时间的 Lebesgue 测度，所得测度对流不变，但一个可积差 f−f∘σ_s 的积分可等于两端固定点处的函数值之差，因而可以非零。测度不变性本身不足以保证可积差的积分为零。

* 条件：例子取一条连接两个不同固定点的游走轨道，并用其时间参数推前 Lebesgue 测度。
* 范围：针对仅凭测度不变性推断积分消去的一般说法。原文以游走轨道举例。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/return.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/return.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:36:09+08:00

### 勘误：错配报告的指数屏蔽需要稀疏组坏事件的乘积上界

`mismatched-report-screening-needs-product-bound` · 勘误 · 候选

勘误：共同报告下的指数屏蔽（channel/path.md (1)–(3)）用于错配报告，即由另一格宽的临界态在相同物理比例生成的信号时，需要稀疏组坏事件的乘积上界 $\Pr(\bigcap_{z\in I}B_z)\le(C_*p)^{|I|}$；只有逐小盒密度界不够，不能把任意相关的错配信号直接代入指数结论。真报告、独立白噪声，以及每个输入都有分离界、局部坏事件可拆为各片坏事件之并的有限个信号源，可以核对这一上界。

* 范围：只限制指数屏蔽中错配与任意相关信号的情形；单个局部上盖仍可只用逐小盒密度假设。原稿现已把乘积上界列为前提。
* 更正：`pinned-cell-contraction-report-screening`
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/path.md#分离输入](https://github.com/ACACIA0047/research-atlas-cache/blob/fde45e975b34df1ee07a10506e357d75c025834c/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/path.md#分离输入)；[research-task/task/research-swarm/ising/review/uniqueness/codex4-index.md#correction](https://github.com/ACACIA0047/research-task/blob/075a6480f6519af7b56b6c09c2260d9d6691f01e/task/research-swarm/ising/review/uniqueness/codex4-index.md#correction)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 勘误：相对真空反射型须有一致的倍数，逐表倍数不足以排除外响应

`cubic-response-relative-form-erratum` · 勘误 · 候选

勘误：初稿把相对型的强度当作不随测试选择变化。更正后，只对每一张有限表取得依表而变的真空倍数，或只对有限个半径有符号，都不足以排除三次外响应；正负方向数只在带号反射型上计算；通常的 OS 正性单独作用于真空项，不能代入有号插入。需要的是对某个固定倍数和有限余维的单侧上盖，缺少该输入时不把必要障碍当作证明。

* 范围：针对本单元 lattice 目录相对型稿 (relative.md) 及其与 index、table 两稿的连接。
* 更正：`cubic-exterior-response-infinite-inertia`
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/lattice/README.md#三次外响应的局部反射型](https://github.com/ACACIA0047/research-atlas-cache/blob/e6a49916f5d1e1ab31a02e3a7cab13daa4a5d4c0/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/lattice/README.md#三次外响应的局部反射型)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 球面二阶资料与反射正性不足以给尺度势严格正导数（显式反例泛函）

`sphere-second-order-data-cannot-force-monotonicity` · 反例 · 候选

在三球面上，对满足圆球 Möbius 协变 $W(u)=W(u\circ h+\log\Omega_h)$ 的 $C^2$ 泛函 $W$（$u$ 为对数长度源，$w(t)=W(t\mathbf1)$，$K_t=D^2W_{t\mathbf1}$，$s$ 为弦距），常源 Ward 给 $3w'(t)-w''(t)=-\frac12\langle K_t,s^2\rangle$。核 $K=\operatorname{FP}s^{-6}+\frac13\operatorname{FP}s^{-4}+\frac16s^{-2}=\frac{\pi^2}{12}L(L-3)/\sqrt{L+1}$（$L=-\Delta_{S^3}$）半正、在常数与一次球谐上为零、分离核处处正、对任意赤道反射正且无额外二阶接触，却与 $w'=w''=0$ 及平坦迹核系数 $c=1$ 相容。进一步，在光滑三维共形度量上有显式曲率泛函，同时满足全局尺度不变、任意微分同胚换元、反射对称背景下的分离 Hessian 正性、非零平坦迹核与圆球无额外二阶接触，而对常源的所有尺度导数为零。所以单靠常源 Ward、分离反射正、平坦二点主项、无额外接触、球面对称与二阶反射正性，都不能证明尺度势有严格正导数或锁定全局单调性。

* 范围：反例泛函不取自 Ising，只约束证明方法：它由维数一的响应（$(-\Delta)^{-1/2}$ 型核）产生，若该核有翻号偶局部代表，Ising 的严格偶混合会排除它；用三枚互不相交的度量测试可在平坦背景检出它的非零线性小半径首项，而实际 Ising 的分离应力三点为严格高于一次的幂。一般几何 Ward 能否排除这类低次项仍待证。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/metric/sphere.md#一个无额外接触的核](https://github.com/ACACIA0047/research-atlas-cache/blob/9c114f52ea08eb0c4f3288e2c0d88866dfe12fa0/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/metric/sphere.md#一个无额外接触的核)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/metric/curvature.md#与临界-ising-的差别](https://github.com/ACACIA0047/research-atlas-cache/blob/9c114f52ea08eb0c4f3288e2c0d88866dfe12fa0/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/metric/curvature.md#与临界-ising-的差别)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/metric/README.md#球面度量与尺度势](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/metric/README.md#球面度量与尺度势)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 仅三偏振压缩资料与标量端点不能推出迹平均为零（改例）

`three-polarization-example-satisfies-scalar-endpoint` · 反例 · 候选 · 条件性

记 $A$ 为应力迹平均。本单元在不变概率下的标量一致性给新约束 $[\nu(Qx)Z_{-Qx}]_\ell\to-A/8$（固定正质量与 $1<x<2$ 的测试）。20261211-ising-c4-08-even-spectrum 的横轴（helicity）代数例子在此给 $-1/2$，而其 $A=5$ 要求 $-5/8$，故该例不能作为完整物理色散数据。但把该例角矩阵 $G$ 的 $ev,ve$ 两格从 2 改为 $2-\cos(4\theta)$，同时保持零、一、二次角矩、质量嵌入、支撑以及 $A=5$、$D=101$、$q_\kappa=4$，Schur 补仍严格正，所得三偏振改例满足新的标量端点。因此仅用三个偏振的压缩资料及所列软、硬端点不能推出 $A=0$，须继续使用整空间条件。

* 条件：标量一致性 (7)（metric/contact.md）及其依赖的双槽校准与重叠估计是候选输入；原稿称其中 Wick 换元与因果分裂仍须独立复核。
* 范围：代数改例，未构造全部输出等式、实空间能量、其它极化的 Ward 或任何有界光线，不是 Ising 反例；只说明这一组压缩资料不足。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/metric/deformation.md#容许标量端点的三偏振改例](https://github.com/ACACIA0047/research-atlas-cache/blob/e8b92bb7c223293249237d9ed6ae21c8c8ecf3d3/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/metric/deformation.md#容许标量端点的三偏振改例)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/metric/comparison.md#代数例子的标量软硬对照](https://github.com/ACACIA0047/research-atlas-cache/blob/55a268a6d58437a3ac83aef9ed9eb6346d90d69f/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/metric/comparison.md#代数例子的标量软硬对照)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/metric/README.md#两光线接触](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/metric/README.md#两光线接触)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 只用前缀和、后缀和谱条件时三内点逆序传播有反例

`three-inner-point-spectral-cone-counterexample` · 反例 · 候选

在伸缩不变概率下的压缩应力 $S=PTP$ 上，两内点情形有等价：对单迹真空波闭张成中的所有 $\psi$，严格类时降序两内点的反交换矩 $\langle\psi,(A(x)B(y)+B(y)A(x))\Omega\rangle=0$（$y\prec x$），当且仅当单迹外点严格早于两内点时可在真空三点中从一端移到另一端。这一两点结论不能仅凭前缀和、后缀和的同类谱条件推广到三内点：取严格未来协向量 $p$，分布 $D(x_1,x_2,x_3)=\delta(p\cdot(x_1-x_2+x_3)+1)$ 的正频部分沿 $(p,-p,p)$，所有后缀和在正闭锥，负频部分所有前缀和在负闭锥，它在 $0\prec x_1\prec x_2\prec x_3$ 上为零，却在 $V_+^3$ 上非零。

* 范围：反例只检验谱锥推理，不满足也不代替所需的真实场乘积假设，未断言严格链生成整个整锥图；两内点等价本身依本单元压缩应力与迹多项式空间的候选输入。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/reverse/pair.md#两点以外的限制](https://github.com/ACACIA0047/research-atlas-cache/blob/266baaed64243a249d4428ab6372f9f26231a973/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/reverse/pair.md#两点以外的限制)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/reverse/pair.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/266baaed64243a249d4428ab6372f9f26231a973/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/reverse/pair.md#结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 勘误：三应力标量系数需要混合迹端点交换，三迹交换不能直接套用

`triple-stress-coefficient-needs-mixed-exchange` · 勘误 · 候选

勘误与范围：本单元三应力稿 (orbit/triple.md (1)) 确定最后一份标量系数时，需要混合 $T\Theta\Theta$（一枚应力、两枚迹）的两个迹端点交换；仅由三枚迹的交换不能直接套用该步，三标量迹的交换条件还允许对数项 $b_0(uvw)^{-3/2}$，不能直接套用混合槽的消去。另外，CPT 恒等式 $CBC=B^{-1}$ 本身不给 $B^\dagger$ 在单迹上的作用；若有限损失分支中 $B^\dagger\psi=-\psi$ 对某一非零单迹外波成立则该分支已被排除，但尚无使该伴随式成立的一般论证。

* 范围：更正适用范围，不改变两内点逆序图的结论；三个标量插入本身是否已有非零类时反交换，仍须排除对数项。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/reverse/README.md#勘误与范围](https://github.com/ACACIA0047/research-atlas-cache/blob/e6a49916f5d1e1ab31a02e3a7cab13daa4a5d4c0/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/reverse/README.md#勘误与范围)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 勘误：光面校准须扣去参考二阶算子留下的 Aδ₀/4

`light-plane-calibration-reference-term-erratum` · 勘误 · 候选

勘误：零向真实割边的光面校准（nulljump/plane.md (1)–(4)，第一槽改为 $T_{nn}$ 乘质量差平方的权重）中，恒等算子虽被质量差平方消去，参考二阶微分算子还留下 $A\delta_0/4$（$A$ 为迹平均）；该项须在光面读数中扣去，双迹全轴主稿 (7) 的有理项已将它消掉。

* 范围：只影响较弱的光面读法，不改变全轴主稿给出的跳跃读数 $-16AK_*/\pi_{\rm c}$。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/nulljump/README.md#入口](https://github.com/ACACIA0047/research-atlas-cache/blob/28d07a1142c74935d757167b60e71460ecdc5854/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/nulljump/README.md#入口)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 勘误：统一图误差只用单个 Blaschke 因子会在高质量段少一个质量权

`odd-polarization-graph-error-blaschke-erratum` · 勘误 · 候选

勘误：奇偏振的统一图误差稿 (nulljump/polar.md (1)–(10)) 在伸缩不变概率上给 $\delta/D\ge c(B/D)^k$，$D$ 为单剪切谱系数，$B=\langle Z,\nu(1)Z\rangle$，$\delta=4F(1,0,1)$，$k$ 固定有限；原证明只用单个 Blaschke 因子，会在高质量段少一个质量权，已改用换轴相位分部与复参数两常数定理。

* 范围：只修正证明手段；结论的指数仍只证明为固定有限（后续稿给 $k=3$ 的版本，待独立审读），未得线性下盖。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/nulljump/README.md#奇偏振](https://github.com/ACACIA0047/research-atlas-cache/blob/28d07a1142c74935d757167b60e71460ecdc5854/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/nulljump/README.md#奇偏振)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 沿有号实方向配分模不一定径向增加的两站反例

`signed-real-direction-modulus-not-radial-counterexample` · 反例 · 候选

取两站一边的铁磁图，耦合 $J=\log3$，正虚窗 $v=(\arctan9,\arctan(1/9))$（$v_1+v_2=\pi/2$，故 $M(sv)>0$ 对 $0\le s\le1$），有号实方向 $h=(2,-3)$，则 $\frac{d}{dt}\log|Z(th+iv)|$ 在 $t=(\log2)/2$ 处严格为负。整数手算：对 $a,b=\pm1$ 取 $u_{ab}=9^{\mathbf1_{a=b}}2^{(a+1)+3(1-b)/2}[9(1-ab)+i(81a+b)]$，$A=\sum u_{ab}=594-472i$，$B=\sum(2a-3b)u_{ab}=2790+4344i$，导数为 $\Re(B/A)$，其分子 $594\cdot2790-472\cdot4344<0$。故实场模比较不能加强为沿任意有号实方向的径向单调。

* 范围：不违背正虚窗的模下界，也未否定正实方向上的单调性；镜奇实方向的限制不由此例决定。数值脚本只用于寻找候选，结论以手算整数例为准。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/outward.md#任意实方向上的模不一定径向增加](https://github.com/ACACIA0047/research-atlas-cache/blob/1576e5778a1b2a94cd33ba1fb63e6b4d1d1d368f/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/outward.md#任意实方向上的模不一定径向增加)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 公共增键不传递正窗首根序的三站反例

`common-bond-addition-first-root-order-counterexample` · 反例 · 候选

同一站集上两张连通铁磁图 $A,B$ 即使对所有非负窗满足首根倒数序 $F_A(w)\le F_B(w)$，同时增加同一条键后序也可能反转。三站零场律取二点 $g_{12}=2/5$、$g_{23}=3/10$、$g^A_{13}=3/25$、$g^B_{13}=1/5$：两者都是有限连通铁磁图（三站概率为 $(1+\sum_{i<j}g_{ij}\sigma_i\sigma_j)/8$，键非负等价于 $g_{ij}\ge g_{ik}g_{jk}$），且由 $M_X(w)/\prod_l\cos w_l=1-\sum_{i<j}g^X_{ij}\tan w_i\tan w_j$ 知序成立；两图同加一条 $13$ 键（双曲正切 $t>0$）后 $g^{A'}_{12}=(g_{12}+tg_{23})/(1+tg^A_{13})>g^{B'}_{12}$，任意仅在站 1、2 非零且同为正的窗都有 $F_{A'}>F_{B'}$，给第三站加充分小的正源仍成立。故一般有限图中无条件的公共增键传递不成立；正向传递需各站预留角度：对每条增键边 $e=ij$ 分配正角 $\alpha_{i,e},\alpha_{j,e}$，$\tan\alpha_{i,e}\tan\alpha_{j,e}\ge\tanh u_{B,e}$ 且 $\sum_{e\ni i}\alpha_{i,e}\le v_i$。

* 范围：角条件在实际格距问题中不可忽略：对固定光滑体窗，单站源趋零，相应边允许的增量也趋零；尚未覆盖把一个格距整体改为另一个格距所需的变化。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/deform/shift.md#失效版本](https://github.com/ACACIA0047/research-atlas-cache/blob/f7149bd0f0d1464c40892d211564322b6b46d6c1/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/deform/shift.md#失效版本)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/deform/shift.md#有限多条键](https://github.com/ACACIA0047/research-atlas-cache/blob/f7149bd0f0d1464c40892d211564322b6b46d6c1/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/deform/shift.md#有限多条键)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 临界概率树上逐路径有界变差不足以排除连续价格

`continuous-price-path-variation-counterexample` · 反例 · 候选 · 条件性

在每层分支数为偶数的概率树上（第 $j$ 层总胞数 $N_j$，权 $q_j$ 满足 $q_j/N_j^2\asymp1/(j\log^2(j+1))$；可按实际切线的严格滑动幂取 $q_j=K_X(B^{-j})/K_X(1)$，使三点直径能量与树能量 $E(\mu)=\sum_jq_j\sum_C\mu(C)^3$ 同阶），存在一枚连续价格 $\psi$，对每一个 $E(\mu)<\infty$ 的概率 $\mu$，其条件均值鞅的总变差期望 $\sum_j\mathbb E_\mu|\mathbb E_\mu[\psi\mid\mathcal F_j]-\mathbb E_\mu[\psi\mid\mathcal F_{j-1}]|=\infty$。另一方面，对任意常数 $A>\|\psi\|_\infty$，最大化 $\int(A-\psi)d\mu-E(\mu)$ 的非零极大点满足 $W=A-3V_\mu=\psi$（$\mu$ 几乎处处）、$W\le\psi$ 处处，其部分和预测在每条路径上的总变差有共同上盖，而 $W$ 的条件均值鞅总变差期望仍无穷。因此从分离胞逐次加场所得的逐路径变差，连同非活跃点上的单侧最优性，单独不足以排除这种价格。

* 条件：树上结论为初等测度论；与实际切线的联系只用 20261211-tangent-uniqueness 单元 rigidity/upper.md 的滑动幂与 20261211-scale-rigidity 单元 capacity/dual.md 的三点能量二分盒式。
* 范围：针对正源变分（polar/variation.md）中把质量项换成 $\int\psi\,d\mu$ 的设想；没有应用未证的磁梯度变差界，仍需实际磁梯度的额外约束。改用更大整数倍率逐层建树时，不能未经核对使用与实际直径能量的双侧等价。作者端已独立核对。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/price.md#稳定于一切有限能量测度的价格](https://github.com/ACACIA0047/research-atlas-cache/blob/5c3f0bba55d7ab2ba07c32971954c1cd817fc3d3/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/price.md#稳定于一切有限能量测度的价格)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/price.md#逐路径总变差不足的反例](https://github.com/ACACIA0047/research-atlas-cache/blob/5c3f0bba55d7ab2ba07c32971954c1cd817fc3d3/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/price.md#逐路径总变差不足的反例)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 任意邻胞背景使远探针损失增量的跨表序失效

`neighbor-cell-background-increment-order-counterexample` · 反例 · 候选 · 条件性

令 $X$ 为题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）任一实际磁切线的固定正倍数，$Y=X(k\cdot)$（$k\ge1$ 固定，允许 $k=1$），$b_Z(h;y)=D_yQ_Z(h)$ 为远端磁荷在观测位置 $y$ 的梯度，对非负背景 $w$ 与非负增量 $v$ 定义对数损失增量 $I_Z(w,v;y)=\log b_Z(w;y)-\log b_Z(w+v;y)$。取相邻两胞 $B_s(-se_1)$、$B_s(se_1)$（$0<s\le1$，可随构造参数 $N$ 趋零），观测点 $y=-se_1$，$v$ 在左胞、$w$ 在右胞，各为光滑紧支正体源。则固定任意 $0<t<1$ 后可使 $I_Y(tw,tv;y)/I_X(w,v;y)\to+\infty$（$N\to\infty$），且全表在所有球上的原始质量乘该球二点根一致趋零；取 $t=t_N\downarrow0$ 时还可同时要求 $\sup_z\sum_l[g_Y(2^l)t_N(w+v)(B_{2^l}(z))]^2\to0$ 与 $\inf_zb_Y(t_N(w+v);z)\to1$。因此不能以固定常数跨表比较有任意背景的增量；把无背景局部序推广至任意邻胞背景的设想已撤回。

* 条件：沿用本单元 entropy/remote.md (2)、(6) 的远端相对式、cosine/ledger.md (1)–(2) 的窗口、cosine/stretch.md (1) 的三边伸长及各自上游候选。
* 范围：$w$ 可接近公共壁、尺度横跨任意多层；没有给出两胞距离固定可比胞宽时的反例。只排除跨表比较有任意背景的增量，不影响总损失的无背景序、本表撤邻居后的整胞替换（20261211-ising-kac-fold 单元 response/gradient.md (7)–(8) 与 10 单元 tilt/ancestor.md (4)–(10) 的原有量词）或仅对特定近极值列提出的条件。20261211-ising-c4-10-replica-coupling 单元在讨论收束中采纳此反测并说明影响，未列对它的独立验算步骤，故仍为候选；该处“核对”指本单元对 10 单元分离探针与祖先费用的核对，不是反向。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/exchange/wall.md#两个相邻立方](https://github.com/ACACIA0047/research-atlas-cache/blob/d2eddd0d65d12dfb27c7b1e99a80fab4f750547a/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/exchange/wall.md#两个相邻立方)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/exchange/wall.md#使用边界](https://github.com/ACACIA0047/research-atlas-cache/blob/d2eddd0d65d12dfb27c7b1e99a80fab4f750547a/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/exchange/wall.md#使用边界)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/FORUM.md#远探针薄支撑与跨胞增量的讨论结论](https://github.com/ACACIA0047/research-atlas-cache/blob/fd81b9769759aef4427cefc4b7c2de2ae40c1de9/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/FORUM.md#远探针薄支撑与跨胞增量的讨论结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/FORUM.md#十二月十二日讨论收束](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/FORUM.md#十二月十二日讨论收束)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 两窗硬接线上盖旧证误用钉死边界的一致下界

`two-window-wire-bound-pinned-boundary-correction` · 勘误 · 候选

本单元 cosine/wire.md 的两窗合并硬接线最优上盖：两枚归一非负窗 $x,y$ 满足 $F(x)=F(y)=1$（$F$ 为首根倒数），$d=\tanh(\Omega/4)$，$\Omega=\iint P_{st}\,ds\,dt$（$P(s,t)=\log Ee^{sX(x)+tX(y)}$），结论为 $F(ax+by)\ge1\Rightarrow\cot(\pi a/2)\cot(\pi b/2)\le d$（$0<a,b<1$）。旧证在双站解中直接以 $e^{\pi(|s|+|t|)/2}$ 统一下盖分母，遗漏了钉死一站的极限：$a=1$、$t\to+\infty$ 时第一站条件配分在 $s=\log\delta/\pi$ 处消失。现稿改用 Cauchy–Riemann 积分，不再使用该下盖，结论不变，作者端审查通过。

* 范围：改正只涉及双站解的证明步骤；向实际切线使用时仍沿用四角实压稿所列候选前提，待独立审读。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/cosine/wire.md#双站解](https://github.com/ACACIA0047/research-atlas-cache/blob/f7149bd0f0d1464c40892d211564322b6b46d6c1/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/cosine/wire.md#双站解)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/FORUM.md#两种场轴的比较](https://github.com/ACACIA0047/research-atlas-cache/blob/fd81b9769759aef4427cefc4b7c2de2ae40c1de9/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/FORUM.md#两种场轴的比较)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 四阶求积早版在独立两站的负数值是数值伪影

`fourth-order-quadrature-spurious-negative-value` · 勘误 · 候选

在数值排查重复磁窗猜想 $-D^4S_3(v)[u,u,u,u]\ge0$（$S_3$ 为正窗的三次倒根幂和，$v$ 严格正，$u$ 任意有号）时，早版 120 点求积公式未按 $\min_iv_i$ 调整积分尺度，曾在独立两站给出约 $-0.021$ 的数值；独立时 $S_3$ 是单站权立方和的常数倍，四阶导数精确为零，故该负值是伪影、该版失效。现版用最小权换元，180 点 Gauss 求积在 2–8 站每种 700 例中未检出反例，该猜想仍待证。同页另记：旧 refine 例在双精度近根下给出的负特征值约 $-9.5\times10^{-6}$，用 60 位十进制运算后落到 $10^{-52}$ 以下（该不连通图的跨分量方向本有零特征值），亦不作反例。

* 范围：只涉及有限数值排查，不承担证明；逐站二次重复也不能直接改作两个不同站。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/coefficient/ATTEMPT.md#失效版本](https://github.com/ACACIA0047/research-atlas-cache/blob/c4023256a6788dc7725eff020ec7d387dc6bc02c/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/coefficient/ATTEMPT.md#失效版本)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/coefficient/ATTEMPT.md#核验](https://github.com/ACACIA0047/research-atlas-cache/blob/c4023256a6788dc7725eff020ec7d387dc6bc02c/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/coefficient/ATTEMPT.md#核验)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 复制切口反例排除只靠离散单调与 Lipschitz 条件的真实切口统一上盖

`copied-cut-counterexample-uniform-cut-bound` · 反例 · 候选 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）原格上，采用 20261211-ising-c4-10-replica-coupling 单元 boundary/physical.md (1)–(4) 的真实切口定义。给定 $\epsilon>0$、$M>0$，任意大的整数 $R$ 都可选到只读 $Q_R=[-R,R]^2\cap\mathbb Z^2$ 的同一枚奇读数 $F$，满足离散单调与 Lipschitz 条件 $0\le F(d')-F(d)\le R^{-2}\sum_{x\in Q_R}(d'_x-d_x)$（$d\le d'$）与 $p(F)\le\epsilon$，而切口总响应 $J_{\rm sum}(F)\ge M$（改变非线性项符号亦可 $\le-M$）；$F$ 可光滑延拓、保持格正方形群对称，且 $p+d+u\le\epsilon$，一阶格差与任意预定阶 $m$ 内的高阶导数乘 $R^2$ 后至多 $\epsilon$（$p,d,u$ 按该单元原格选择稿的定义）。因此该单元真实切口 (4) 若只用离散单调和 Lipschitz 条件，所求统一上盖不成立。机制是一张长差表能在许多位置留下可辨认的局部记录，借禁止相邻对辨认复制层，再选择逐档叠加的测试。

* 条件：另用 20261211-ising-c4-10-replica-coupling 单元 boundary/stack.md (1)–(2) 的单条切口两窗、20261211-tangent-uniqueness 单元 higher/signed.md (1) 的有号磁荷、fk/mixing.md (4) 的图样交叉比与共同严格磁幂等候选前提。
* 范围：未使用任何无尺度律切线；没有把 $F$ 限制在该单元三路分支的像中，也没有把 $J_{\rm sum}$ 当作逐站插值的伸缩导数。不触及限定递推来源（如固定三路复合读数族）或把改变分散在不留可辨痕迹的随机位置的判据；非线性选取项在未作切口的真表上连同一阶导数以指数高概率为零，不能据此推断原切线有非零伸缩导数。被反驳的 20261211-ising-c4-10-replica-coupling 单元在讨论收束中采纳此反例并说明其影响范围，未列独立验算步骤，故仍为候选。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/cut.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/9e636f5247c36403d75b67e1be954441e6712734/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/cut.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/cut.md#核验边界](https://github.com/ACACIA0047/research-atlas-cache/blob/9e636f5247c36403d75b67e1be954441e6712734/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/cut.md#核验边界)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/FORUM.md#十二月十二日讨论收束](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/FORUM.md#十二月十二日讨论收束)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 撤回以一次普通转移余差从两格补一格的简说

`two-external-labels-one-step-shortcut-withdrawn` · 勘误 · 候选

在两枚远外标同时移动一格的相对误差证明中，早先用一次普通转移余差从两格前差补出一格前差的简短论证已撤回：当远近比 $D/L$（较远外标与较近外标到内区的距离比）无界时，它会损失远处一枚磁幂。现稿对分开的两外标直接用一格前差的键镜秩一估计（20261211-conformal-locality 单元 thermal-seam/nearest.md (1)），对近对用两张平行格面间一步正转移 $P$（$0\le P\le I$）的谱估计 $\sup_{0\le v\le1}v^{k-1}(1-v)$，结论 (1)–(5) 不变。

* 范围：撤回只涉及该步的论证方式；现稿结论经 20261211-ising-c4-09 单元核对。
* 更正：`two-external-labels-joint-shift-relative-error`
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/FORUM.md#2026-12-12-0010-pst-讨论收束](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/FORUM.md#2026-12-12-0010-pst-讨论收束)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/separation.md#分开的一对](https://github.com/ACACIA0047/research-atlas-cache/blob/9bae0020e32b15927bd59880d020122a9affbecf/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/separation.md#分开的一对)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 平滑局部行积须在同一报告盒内平均锚点

`band-local-row-anchor-same-box-correction` · 勘误 · 候选

在薄频集平板上盖所用的局部报告共同鞅（band/local.md）中，旧版把各锚点的后验条件行换成随锚点移动的报告盒、并使用该盒正中心处的条件核版本；这不可靠，因为移动盒的正中央可能落在条件核的零测例外集。现稿对每个中心 $z$，把 $\phi*\xi_\lambda(z)$ 中所有锚点 $x$ 的行换成同一只盒 $Q_R(z)$ 内报告的条件行，位移只积中间半盒 $Q_{R/2}(z)$，再按 $\phi(z-x)dx$ 作锚点平均并分取实虚部；所需上盖 $A\le C(\Lambda R)^K\langle\lambda\rangle^{-b_0}$ 保持。

* 范围：修正只涉及构造读数时锚点平均的位置，不改变平板积分亏损 $O(\epsilon^{2+\delta})$ 上盖的陈述；该上盖仍依赖候选上游，作者建议由他端再次审读局部目标与联合熵。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/band/local.md#适用的平滑局部行积](https://github.com/ACACIA0047/research-atlas-cache/blob/854e45b690b98ea376f0bd673ee5d648bb04d96c/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/band/local.md#适用的平滑局部行积)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/band/README.md#复核与限制](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/band/README.md#复核与限制)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 固定次序的逐步最优可严格差于整体最优

`fixed-order-transport-counterexample` · 反例 · 候选 · 条件性

原文记录了一组有限联合输运例子，其中按任意固定次序使用单对最优的固定与合并策略，费用均严格差于整体最优。单对策略在已知历史下的最优性，以及后续有序耦合保留该步期望，都不足以推出全局最优。

* 条件：采用有限例子所指定的端点表与固定、合并费用。
* 范围：有限输运例子。原文记载整数最小费用流的有限复算，比较范围限于这些例子。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L48](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L48)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/README.md#已有下界与障碍](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/README.md#已有下界与障碍)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L9](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L9)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 半盒子式在小正逆温下可严格为负

`negative-half-box-minor-at-small-beta` · 反例 · 候选

在三维最近邻、单位耦合、零场自由半盒中，取 a=0、b=e₁、c=n(e₁+e₃)、d=c+e₁，R={ne₃,(n+1)e₁}，以 Z(U) 记逆温 β 下的自由半盒自旋积期望。对任一固定 n≥2，在容纳所需最短路的有限盒中，充分小的正 t=tanh β 使 Z(R∪{a,c})Z(R∪{b,d})−Z(R∪{a,d})Z(R∪{b,c}) 严格为负，构成全温逐 R 非负的反例。

* 范围：固定 n≥2、容纳所需最短路的有限盒和充分小的正逆温。临界 β_c 下整个加权和的符号仍未定。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L57](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L57)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L37-L47](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L37-L47)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:42:17+08:00

### 全尺度精确平行时热波范数恒定，Bessel 例子缺少统一界

`parallel-heat-wave-normalization` · 勘误 · 候选 · 条件性

对 Carbon 第一稿命题 4 的适用范围作更正。若单条实际切线在每个尺度的热波夹角均为零，则 $L(t)=\log B_{1/(2\sqrt t)}$ 有界，五项方程的解 $a+c\log t+d/t$ 只能为常数。Bessel 模型的 $B_s$ 与 $s^{-2\alpha}$ 成正比，$\alpha>0$ 时违反上下界，源的累计谱量也以 $L^{1+2\alpha}$ 增长。

* 条件：实际切线一侧采用两束热波的半群表示、内积归一、范数平方在全尺度有统一正下界和有限上界。
* 范围：保留 Bessel 计算作为放宽假设后的例子。原函数有界不要求除以趋零迹幅后的一阶极限有界。
* 更正：`bessel-parallel-power-example`
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/check.md#bessel-模型](https://github.com/ACACIA0047/research-atlas-cache/blob/a47b707a1e0ed654d930c4bf98745a0d592beec3/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/check.md#bessel-模型)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/excursion.md#L63-L86](https://github.com/ACACIA0047/research-atlas-cache/blob/a47b707a1e0ed654d930c4bf98745a0d592beec3/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/excursion.md#L63-L86)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/ATTEMPT.md#L22-L28](https://github.com/ACACIA0047/research-atlas-cache/blob/4f318815312b06ff7691b55e8475c8418a97a573/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/ATTEMPT.md#L22-L28)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:11:16+08:00

### 维数三的投影选择不能直接认作标准应力三点耦合

`marginal-trace-projection-scope` · 勘误 · 候选 · 条件性

Carbon 第一稿 (9) 涉及的是归一化应力迹极限所给的正长度边界项。若同一规范下有 $-c_1 a_* =2\sum_h e^{(3-h)\tau}\Re\langle v_{1,*},\nu_*(1) Z[O_h]\rangle$，则 $h\ne3$ 的合并配对系数为零。这里 $\nu(1)$ 为有界位置差乘子。此推论没有删除各个 $O_h$ 态，也没有把留下的配对算成标准分离三点 $\langle T T O_3\rangle$ 的非零倍数。

* 条件：依赖归一化迹的固定窗强传递、正长度截断、有界位置乘子传递、固定点初级分解及同一 Ward 规范下的另一腿与各伸缩像传递。后者的比例及符号须核准。
* 范围：只约束放大极限的斜率解释。既未认定实际切线含有维数三标量，也未证明必须先排除它。
* 更正：`near-fixed-heat-norm-slope`
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/check.md#维数三判据到底读到什么](https://github.com/ACACIA0047/research-atlas-cache/blob/a47b707a1e0ed654d930c4bf98745a0d592beec3/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/check.md#维数三判据到底读到什么)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/check.md#需要补上的两个导数极限](https://github.com/ACACIA0047/research-atlas-cache/blob/a47b707a1e0ed654d930c4bf98745a0d592beec3/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/check.md#需要补上的两个导数极限)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:11:16+08:00

### 外部夹角界的反证须保留固定集邻域外的质量

`exterior-mass-normalization-correction` · 勘误 · 候选 · 条件性

Carbon 第二稿定理 1 的反证在将 $\int b\,dm$ 归一为一后，不能同时假定外部 $\int_{\mathcal O^c}b\,dm$ 有统一正下界。可直接归一化外部质量，或在与固定集不交的紧集 $D$ 上证明 $\inf_{X\in D}\int_{-L}^{L}E_1(\sigma_t X)\,dt>0$ 对某个有限 $L$ 成立，再对 $D$ 积分。

* 条件：采用实际切线紧性、单位距离迹二点 $b$ 的连续性、全尺度热波界、五项关系和波形分离下界。$E_1$ 为单位尺度夹角正切平方。
* 范围：修正选点论证，保留外部积分不等式。有限时间窗可以依赖 $D$。
* 更正：`exterior-heat-angle-estimate`
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/check.md#L87-L89](https://github.com/ACACIA0047/research-atlas-cache/blob/a47b707a1e0ed654d930c4bf98745a0d592beec3/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/check.md#L87-L89)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/excursion.md#离开时有统一有限时间的读数](https://github.com/ACACIA0047/research-atlas-cache/blob/a47b707a1e0ed654d930c4bf98745a0d592beec3/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/excursion.md#离开时有统一有限时间的读数)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:11:16+08:00

### Bessel 热波在放宽全尺度范数界后可精确平行而范数变化

`bessel-parallel-power-example` · 反例 · 候选 · 条件性

在半轴上取 $Q=\lambda^2$、$H=-\partial_\lambda^2+\alpha(\alpha-1)/\lambda^2$、$\zeta=\lambda^\alpha$，$0<\alpha<1/2$。对相应径向热核的端点源，热波内积为一、夹角恒零，$B_s=\|V_s\|^2=\Gamma(1/2+\alpha)s^{-2\alpha}/2$。在每个固定 $p>0$，余弦变分差的首项为 $\pi^2\alpha^2/3$。

* 条件：取容许 $f(0)\ne0$ 的加权自然边界，闭型对 $f\lambda^\alpha$ 为 $\int_0^\infty|f'|^2\lambda^{2\alpha}\,d\lambda$，源读 $f(0)$。
* 范围：只检验部分抽象算子关系。该模型不满足实际热波的全尺度范数界，不能反驳 Ising 夹角比较或唯一性。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/heat-angle-slope.md#explicit-bessel-operator-sharpness-model](https://github.com/ACACIA0047/research-atlas-cache/blob/1623f7b71e6131298bd6b7f74519b5527d3a9f79/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/heat-angle-slope.md#explicit-bessel-operator-sharpness-model)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:10:02+08:00

### 两场孔心损失的比较须允许扩大半径

`hole-loss-comparison-needs-enlargement` · 勘误 · 候选 · 条件性

孔心逆差积分使用 $Y_D$ 归一后，原式重复除以 $1+g_D^2J_s^2$。改用磁荷增量后，存在固定充分大的 $L$ 使 $d_{Z,LD}\lesssim d_{W,D}\lesssim d_{Z,D}$，两场的极限孔心损失仍同时为零或同时为正。

* 条件：沿用同一极限源、连续外截断、首根序、完整磁荷及环上反正切增量的前提。
* 范围：撤回无条件的同半径反向比较。现有 $d_{Z,D}\lesssim (1+g_DJ_W(D))d_{W,D}$，还需大侧归一磁荷有上界，才恢复同半径双向比较。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/projection/sync.md#L3-L5](https://github.com/ACACIA0047/research-atlas-cache/blob/8dabed8e9ea95bad5c6ccfdb3432dba2fb8513c4/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/projection/sync.md#L3-L5)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/projection/sync.md#L58-L81](https://github.com/ACACIA0047/research-atlas-cache/blob/8dabed8e9ea95bad5c6ccfdb3432dba2fb8513c4/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/projection/sync.md#L58-L81)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/RESUME.md#L11](https://github.com/ACACIA0047/research-atlas-cache/blob/fd81b9769759aef4427cefc4b7c2de2ae40c1de9/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/RESUME.md#L11)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:31:16+08:00

### 全部倒根有序及整数计数约束仍容许不同速度

`integer-counts-ordered-ranks-variable-speed` · 反例 · 候选

有限星形图上的两个非负自伴矩阵 $L_U$ 可使 $K_U=(I+L_U)^{-1}$ 的偶行列式 $M_U(h)=\det(I-K_Uh)\det(I+K_Uh)$ 具有共同的全表首正倒根一和相同的位置导数。对所有非负表以及从全表删量至严格根前再沿正方向加量的全部排名，正倒根始终同向有序。原始整数计数和有限跳跃的位置质量仍容许不同叶子具有不同的速度倍率。

* 范围：有限行列式反测。多项式在实射线上无界，不能作为真实随机场特征函数。未实现真实格距族的共同缩放与原窗严格三次差，不能据此否定 Ising 唯一性。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/projection/startest.md#L1-L28](https://github.com/ACACIA0047/research-atlas-cache/blob/fd81b9769759aef4427cefc4b7c2de2ae40c1de9/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/projection/startest.md#L1-L28)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/projection/startest.md#L51-L59](https://github.com/ACACIA0047/research-atlas-cache/blob/fd81b9769759aef4427cefc4b7c2de2ae40c1de9/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/projection/startest.md#L51-L59)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/projection/startest.md#L61-L77](https://github.com/ACACIA0047/research-atlas-cache/blob/fd81b9769759aef4427cefc4b7c2de2ae40c1de9/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/projection/startest.md#L61-L77)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:26:51+08:00

### 反向旋转的单频除法少计一阶质量

`angular-division-loses-mass` · 勘误 · 候选 · 条件性

记 $D=(1+\mathcal M^2)^{1/2}$、$\mathcal J=\mathcal M S$。从一般 $D$ 图作角零点除法只能直接控制 $D^{-2}\mathcal J$。撤回由此直接得到 $D^{-1}\mathcal J$ 的高通捷径。

* 条件：单频加强仅在两种指定的双径向质量实现中以二阶导数和零迹补足。
* 范围：实际磁切线的 Schwartz 横窗使用横窗稿式 (1) 的独立证明及其前提。无空间衰减的实指数窗不在此结论内。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/marginal/rotation.md#L5-L12](https://github.com/ACACIA0047/research-atlas-cache/blob/c15d5fd51959ac5a8b405c249e1635bf3e4dab7f/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/marginal/rotation.md#L5-L12)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/marginal/rotation.md#L27](https://github.com/ACACIA0047/research-atlas-cache/blob/c15d5fd51959ac5a8b405c249e1635bf3e4dab7f/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/marginal/rotation.md#L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/FORUM.md#L343-L345](https://github.com/ACACIA0047/research-atlas-cache/blob/7c5ee094e57d4eeb8f8b60316b5f3184f17dc546/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/FORUM.md#L343-L345)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/pencil/profile.md#L14-L16](https://github.com/ACACIA0047/research-atlas-cache/blob/995b484df45f54afc7f328fcf19ade2336549f39/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/pencil/profile.md#L14-L16)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:31:16+08:00

### 端点平衡要求在回归测度的正测度集合上严格

`endpoint-balance-needs-positive-measure` · 勘误 · 候选 · 条件性

撤回仅从一条轨道上的严格不等式推出整体端点平衡矛盾的推法。必须使严格性落在回归测度选中的正测度集合上。

* 条件：使用端点平衡积分及其回归测度。单条可积轨道上的加权次序判据另有可积性条件。
* 范围：回归测度可能不给一条指定轨道正质量。不能直接将该轨道的严格性传给积分。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/FORUM.md#L430](https://github.com/ACACIA0047/research-atlas-cache/blob/7c5ee094e57d4eeb8f8b60316b5f3184f17dc546/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/FORUM.md#L430)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/escape/height/order.md#L3-L13](https://github.com/ACACIA0047/research-atlas-cache/blob/ff5cdb1a330e9eff3a9e489b0af8cb34d07c9a11/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/escape/height/order.md#L3-L13)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:31:16+08:00

### 光向应力点源的二次系数符号更正

`stress-light-axis-sign-convention` · 勘误 · 候选

光向动量为 $b$，抛物线标架使用 $T_{vv}\Omega=b^2U$。若以 $(ib)^jw$ 记物理点源最高分量，则二阶应力的系数为 $w=-U$。偶部光轴、全动量与临界稿已将相应符号按 $b^2$ 统一。

* 范围：影响两种标架间的系数换算。沿应力直线取商的估计不变，剪切势与交叉核仍用 $J_t^*U=1$。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/flight.md#L90-L92](https://github.com/ACACIA0047/research-atlas-cache/blob/f6accc317872404b4f78e1d68fd899654312b883/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/flight.md#L90-L92)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:24:59+08:00

## 原格筛选

### 同温度的自由边界极限唯一

`ising-free-state-unique` · 形式核验

对同一逆温，若两份格点自旋概率律都满足题面指定的自由边界柱事件极限，它们作为格点自旋律相等。

* 范围：只固定热力学极限中的自由态。不同格距趋零时的场律选择仍需另证。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonzeroQFT/FreeState.lean#L126-L127](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/3cecc7d24d3d177f058d7282ea0faf90762fa0d0/research/nonzero-qft/output/NonzeroQFT/FreeState.lean#L126-L127)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/STATE.md#L15-L22](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/b1e4cacaa8ae182d67aa25ebf55dbb902ebffd5c/research/nonzero-qft/work/STATE.md#L15-L22)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/README.md#L26-L31](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/b1e4cacaa8ae182d67aa25ebf55dbb902ebffd5c/research/nonzero-qft/output/README.md#L26-L31)

### 非高斯子列上的二点平方和界

`ising-selected-bubble-control` · 形式核验

三维最近邻临界 Ising 的每个自由态可选严格递增的正整数半径列 $N_j$，使同一列同时给出非零 OS 极限、分离四阶见证和二点平方和上界。记 $G$ 为二点函数，$\chi(N)$ 为半径 $N$ 盒 $Q_N$ 中二点函数之和。存在 $C>0$ 使每个所选半径 $N$ 都满足 $\sum_{x\in Q_N}G(x)^2\le C\chi(N)^2/N^3$。

* 范围：只对选出的半径列作此估计。常数先于测试窗选取。
* 原文：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Selection.lean#L24-L25](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/016dbde57398e3db9daa685b9c8394a4e93a15dc/research/positive-fourth-lean/output/PositiveFourth/Selection.lean#L24-L25)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Selection.lean#L14-L20](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/016dbde57398e3db9daa685b9c8394a4e93a15dc/research/positive-fourth-lean/output/PositiveFourth/Selection.lean#L14-L20)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/README.md#L13-L21](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/README.md#L13-L21)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/check.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/check.json)

### 保留远距二点估计的非高斯子列

`ising-selected-inverse-distance` · 形式核验

对三维最近邻临界 Ising 的每个自由态，可在同一严格递增半径列 $N_j$ 上得到分离四阶见证、二点平方和界与远距离上界。记 $Z_a$ 为指定选列探针的格点磁化标准差。存在 $D>0$ 使对充分大的 $j$ 及格点半径 $r(z)\ge N_j$，二点函数满足 $G(z)/Z_{1/N_j}^2\le D N_j/r(z)$。

* 范围：上界使用选列探针的场单位和格点盒半径。未给出其他尺度上的唯一极限。
* 原文：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Selection.lean#L17-L19](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/a044eebe40e6a3284e1062a46d5651ad9d8391ad/research/atlas-tangent-lean/output/AtlasTangent/Selection.lean#L17-L19)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonzeroQFT/SelectionInfrared.lean#L21-L29](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/0ef2712e2d7f5a05dc003f269017464094b0f0cd/research/nonzero-qft/output/NonzeroQFT/SelectionInfrared.lean#L21-L29)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/lean.txt](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d5f1edfaf7f0609d1d30dbea24e3fb0f46e988dc/research/atlas-tangent-lean/work/verification/lean.txt)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/STATE.md#L18-L24](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/3390d90f54218fd177fbb51602e935a638a1da81/research/atlas-tangent-lean/work/STATE.md#L18-L24)

### 两枚远外标同时沿轴移动一格的相对误差

`two-external-labels-joint-shift-relative-error` · 局部复核 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）原格上，内区 $B_r(o)$ 加非负实场 $h$，$x$ 为内标，$Q=Q(h)$ 为远端磁荷，$b_x=\partial_{h_x}Q$，$G_y=G(o,y)$；两外标 $y,z$ 满足 $L=\min(|y-o|_\infty,|z-o|_\infty)\gg r\ge1$（允许 $y=z$），$\Delta$ 表把两外标都沿给定坐标方向前移一格后的值减原值。则存在 $C,\gamma>0$ 使 $L|\Delta\partial_{h_x}E_h(\sigma_y\sigma_z)|\le C(r/L)^\gamma b_xQG_yG_z$ 与 $L|\Delta(\kappa_{3,h}(x,y,z)+2b_xQG_yG_z)|\le C(r/L)^\gamma b_xQG_yG_z$（两标相距小于 $c_0L$ 时要求沿该轴有同侧空带）；积分得对任意非负有序增量 $h\le h'$，$L|\Delta_y\{b_h(y)-b_{h'}(y)-G_yQ_2\}|\le C(r/L)^\gamma G_yQ_2$，$Q_2=Q(h')^2-Q(h)^2$，$b_h(y)=\partial_{h_y}Q(h)$。常数不要求场有强弱上下盖；同侧空带下对每个固定阶 $j$ 的共同格差有 $L^j$ 版本；传到实际切线后 $L\Delta$ 可读作沿轴位移导数。

* 条件：按 20261211-ising-c4-09 单元 entropy/remote.md 的记号与候选输入（小区振幅、有间隙相对传递、偶图样融合、有号图样、共同实场差比较）；分开外标的一格前差用 20261211-conformal-locality 单元 thermal-seam/nearest.md (1) 的键镜秩一估计；另用 20261211-tangent-uniqueness 单元 higher/signed.md (2) 的有号图样比较、本单元 gradient/slice.md 的格层转移，以及 09 单元 cosine/relative.md (3) 或 20261211-ising-kac-fold 单元 amplitude.md 的小区磁荷。
* 范围：只需外标分离或共同移动的窗处在同侧空带，未把非分离的连续磁标乘积当作点值；远近比 $D/L$ 可任意大。局部复核限于 (1)–(5) 所用一格镜面估计的适用性，见 20261211-ising-c4-09 的 FORUM；其余步骤与上游未经独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/separation.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/9bae0020e32b15927bd59880d020122a9affbecf/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/separation.md#陈述)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/separation.md#保住磁荷和梯度](https://github.com/ACACIA0047/research-atlas-cache/blob/9bae0020e32b15927bd59880d020122a9affbecf/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/separation.md#保住磁荷和梯度)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00
* 核验：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/FORUM.md#逐位置取等和清环](https://github.com/ACACIA0047/research-atlas-cache/blob/fd81b9769759aef4427cefc4b7c2de2ae40c1de9/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/FORUM.md#逐位置取等和清环)

### 相邻厚带读数差的二阶矩

`adjacent-band-readout-variance` · 候选 · 条件性

在接线先验下，记 $P$ 为把内盒 $B_R$ 与图内远外区 $(B_{4R})^c$ 分别收为自由自旋后得到的自旋与观测联合律。观测壳 $B_{3R}\setminus B_{2R}$ 自内向外分成 $N$ 道连续格带 $U_j$。给定反映强度 $t$ 的报告 $Y_i=\sqrt{t/\chi_R}\,\sigma_i+Z_i$，其中 $Z_i$ 为独立标准高斯且独立于自旋，定义 $L_j=\sqrt{\chi_R/t}\sum_{i\in U_j}Y_i$。设 $q_s=G(0,se_1)$、$\chi_s=s^3q_s$、$v_r=r^3\sqrt{q_r}$，$\mathcal H_{j-1}$ 为此前的报告历史。则 $\mathbb E_P\operatorname{Var}_P(L_j\mid\mathcal H_{j-1})\le\mathbb E_P(L_j-L_{j-1})^2\le CN^2v_r^2$。

* 条件：采用 $\chi_R/\chi_r\lesssim(R/r)^{2-2\delta}$、$q_l/q_d\lesssim(d/l)^{1+2\delta}$、原格二点行和及固定倍径比较，并使用相对梯度界 $|G(x+e,y)-G(x,y)|\le C q_s/s$，$s=|x-y|_\infty\ge2$、$e$ 为单位向量。使用接线先验与原零场律的密度比较及有限自由图与无限自由格的实场交叉比比较。
* 范围：有限自由图中的相邻完整立方带，$j\ge2$，带厚 $d=Kr\asymp r$，$r=\lfloor R/(KN)\rfloor$，$t\ge C_0N^2$、$R\ge C_1N$。条件方差在报告历史上取平均。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L85-L90](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L85-L90)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/higher/fusion.md#结论与假设](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/higher/fusion.md#结论与假设)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 条件协方差二阶行列式的平均绝对值上界

`annealed-covariance-minor-bound` · 候选 · 条件性

在三维最近邻、单位耦合、临界零场 Ising 自由态中，令 π 为零层自旋图样的律，Γξ 为给定该图样的上半空间协方差。若 F₁、F₂ 读闭上半空间内原点最大范数半宽 r 的闭盒内记录，G₁、G₂ 读同一闭半空间内半宽 MR 的闭盒外记录，则存在 η>0，使 E_π[|det(Γξ(F_i,G_j))_{i,j≤2}|]≤C(r/R)^{3+η}。行列式由同一底面图样下的条件协方差组成，取绝对值后再对 π 平均。

* 条件：使用逐底面的条件协方差相对分解，承接真实平面协方差重权混合的前提，即 ising-c4-05 在 4c6016c 的中转 (1)、任意底面 Harnack 与振幅、半环 (2)、两段比较 (7)–(10)，以及 t13s 在 53550e6 的任意实场相对表 (3) 和滑动幂。另用 ising-c4-05 在 450e0fa 的任意图样相对表 (1)、(3)，以及平方稿 (10) 给出的 E_π[Γξ(X_r,X_R)²] 量级，其中 X_s 为中心轴高度 s 的自旋除以轴向二点函数的平方根。
* 范围：原格上 r、R 为正整数，R/r 充分大，M 为充分大的固定数。普通读数上确界至多一，内外端各允许相应的归一化轴上参考读数。上界在真平面平均意义下成立。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/annealed.md#L27-L41](https://github.com/ACACIA0047/research-atlas-cache/blob/304d91c21edad457a005e15ce5b3dbd7b60ac502/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/annealed.md#L27-L41)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/annealed.md#L7-L25](https://github.com/ACACIA0047/research-atlas-cache/blob/304d91c21edad457a005e15ce5b3dbd7b60ac502/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/annealed.md#L7-L25)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:42:44+08:00

### 真平面平均后条件协方差乘积的秩一首项

`annealed-covariance-product-rank-one` · 候选 · 条件性

在三维最近邻、单位耦合、临界零场 Ising 自由态中，令 Q_s 为原点最大范数半宽 s 的闭盒，π 为零层自旋图样的律，Γξ 为给定零层图样的上半空间协方差。令 z_s=(0,0,s)，X_s=σ_{z_s}/√E[σ₀σ_{z_s}]，b=Γξ(X_r,X_R)，P=E_π[b²]。对读闭上半空间 Q_r 内记录的 F₁、F₂ 和读同一闭半空间 Q_{MR} 外记录的 G₁、G₂，置 𝒜(F₁,F₂;G₁,G₂)=E_π[Γξ(F₁,G₁)Γξ(F₂,G₂)]。则 P 与 (r/R)³ 双向可比。存在统一 ε>0，使 𝒜(F₁,F₂;G₁,G₂) 与 𝒜(F₁,F₂;X_R,X_R)𝒜(X_r,X_r;G₁,G₂)/P 的绝对差至多 C(r/R)^{3+ε}。

* 条件：承接真实平面协方差重权混合及其前提。其输入为 ising-c4-05 在 4c6016c 的中转 (1)、任意底面 Harnack 与振幅、半环 (2)、两段比较 (7)–(10)，以及 t13s 在 53550e6 的任意实场相对表 (3) 和滑动幂。另用 ising-c4-05 在 450e0fa 的任意图样相对表 (1)、(3)，P 的量级直接引用 ising-c4-05 的平方稿 (10)。
* 范围：原格上 r、R 为正整数，R/r 充分大，M 为充分大的固定数。普通读数上确界至多一，内外端分别允许参考读数 X_r、X_R。读数可与底面图样相关，秩一首项及余项对真平面律 π 平均后成立。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/annealed.md#L7-L25](https://github.com/ACACIA0047/research-atlas-cache/blob/304d91c21edad457a005e15ce5b3dbd7b60ac502/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/annealed.md#L7-L25)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mixing.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/304d91c21edad457a005e15ce5b3dbd7b60ac502/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mixing.md#陈述)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:42:44+08:00

### 厚壳高斯观测筛选的任意幂上界

`arbitrary-power-posterior-screening` · 候选 · 条件性

在包含 $B_{5R}$ 的三维最近邻临界 Ising 有限零场自由图中，$B_s$ 为最大范数格盒。取内端 $A=B_R$、外端 $B=(B_{4R})^c$ 与图的交集，并在 $U=B_{3R}\setminus B_{2R}$ 报告 $Y_i=\sqrt{t/(R^3q_R)}\,\sigma_i+Z_i$，其中 $q_R=G(0,Re_1)$ 为无限自由态轴向二点，$Z_i$ 为独立标准高斯且独立于自旋。报告生成与后验计算使用同一 Ising 先验。记 $p_Y$ 为两端完整自旋记录的后验联合表、$p_Y^A,p_Y^B$ 为边际，则对每个固定 $p<\infty$，$\mathbb E\sup_{a,b}|\log[p_Y(a,b)/(p_Y^A(a)p_Y^B(b))]|\le C_p t^{-p}$。

* 条件：沿用本页厚壳筛选界的全尺度上、下幂、零场接线界、局部薄簇估计和相邻带估计所用的原格相对梯度界，并使用逐层振幅乘积 (10)。其输入为按固定正比例间距选取完整立方表面后，给定实场的总极端对数交叉比至多为各中间段极端对数交叉比的乘积乘 $C_k$，$k$ 为预先固定的段数。原文也引用错配观测稿 (3) 已包含的同先验情形。
* 范围：有限自由图，$t\ge1$，保留 $R\ge C\sqrt t$ 的原范围。任意幂上界作用于观测平均。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L115](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L115)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/mismatch.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/mismatch.md#陈述)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/mismatch.md#穿过多段的振幅乘积](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/mismatch.md#穿过多段的振幅乘积)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 接线端点平均协方差的衰减指数

`averaged-wired-covariance-decay` · 候选 · 条件性

在三维最近邻临界 Ising 有限零场自由图上，将内盒 $B_R$ 与远外区 $(B_{4R})^c$ 分别收为自由自旋 $S,T$，在中间壳 $B_{3R}\setminus B_{2R}$ 观测 $Y_i=\sqrt{t/(R^3q_R)}\,\sigma_i+Z_i$，其中 $q_R=G(0,Re_1)$ 为无限自由态轴向二点，$Z_i$ 为独立标准高斯且独立于自旋。以 $P$ 为接线先验及其观测联合律，用 $N$ 道连续带估计时有 $\mathbb E_P\operatorname{Cov}_P(S,T\mid Y)\le CN^{-\delta/2}$。取 $N$ 为 $\sqrt t$ 的足够小固定倍数向下取整，原未接线模型的两端完整记录后验联合表相对边际乘积的对数密度绝对值上确界，其观测平均衰减可取指数 $\alpha=\delta/4$。

* 条件：采用分区稿全尺度上、下幂及接线界，其中 $g_s=\sqrt{q_s}$，$g_R/g_r\lesssim N^{-1/2-\delta}$、$r=\lfloor R/(KN)\rfloor$。还采用局部薄簇估计、其给出的逐带协方差界、使用原格相对梯度界的相邻带读数二阶矩界，以及接线与原先验的观测律密度比较。
* 范围：协方差在接线先验 $P$ 的整份报告律下取平均，包括最后剩余壳带的报告。分带估计取 $t\ge C_0N^2$、$R\ge C_1N$；改用 $t$ 表示原先验的筛选衰减时，范围为 $t\ge1$、$R\ge C\sqrt t$。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L98-L111](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L98-L111)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/sector.md#两份零场自旋的分歧簇在新盒里有正的厚度概率](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/sector.md#两份零场自旋的分歧簇在新盒里有正的厚度概率)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 有限字母条件对数比上的紧解析分块映射

`compact-analytic-letter-block-map` · 候选 · 条件性

对有处处正连续单点条件概率的平移不变字母律，以相容条件对数比 $q_i(a)=\log[\Pr(A_i=a_i\mid A_{i^c})/\Pr(A_i=o\mid A_{i^c})]$ 为状态，放在按连通支撑加权 $e^{\alpha|P|}$ 的 Banach 空间 $\mathcal B_\alpha$ 中（$\alpha'>\alpha$ 时 $\mathcal B_{\alpha'}\to\mathcal B_\alpha$ 紧）。在固定足够小的逐字母全变差目标下，存在 $\alpha'>\alpha>0$ 与门槛 $b_0$，对每个固定整数 $b\ge b_0$：每一层允许核的字母条件对数比满足 $\|q\|_{\alpha'}\le C$（常数不随原格宽），故全部状态在 $\mathcal B_\alpha$ 中相对紧；对固定的目标报告函数，细层状态决定粗层状态，在实际细层状态闭包的一个开邻域内有实解析映射 $\mathcal R_{b,j}:\mathcal B_\alpha^{\mathbb R}\to\mathcal B_{\alpha'}^{\mathbb R}$，在一致大小的局部邻域有有界复延拓（界不依赖格宽与层数），作为 $\mathcal B_\alpha$ 上的映射局部紧、微分为紧算子；同一 $b$ 可取有限组图表。

* 条件：依赖单胞递推、有限字母混合与逐级复合三页，后两者以 20261211-tangent-uniqueness 的候选稿为输入。
* 范围：只在每份图表内部解析，未断言所有作用都能迭代，没有全局单调性；解析紧映射可有周期、复返与不同固定点，仪器记忆、边际谱与沿不动点集的法向速度另需处理，未推出 C。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/flow/map.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/24a01d34b7ec3465d28024f3060f402f4b66922c/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/flow/map.md#陈述)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/flow/map.md#尚缺输入](https://github.com/ACACIA0047/research-atlas-cache/blob/24a01d34b7ec3465d28024f3060f402f4b66922c/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/flow/map.md#尚缺输入)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 二阶行列式上界不足以推出平均秩一

`covariance-minor-factorization-obstruction` · 已排除的路线 · 候选 · 条件性

在三维临界零场 Ising 自由态的原格真平面设定中，记 Γξ 为给定零层图样 ξ 的上半空间协方差，π 为该图样的律。对内外分离的读数 F_i、G_j，由 E_π[|det(Γξ(F_i,G_j))_{i,j≤2}|]≤C(r/R)^{3+η} 单独无法得到 E_π[Γξ(F₁,G₁)Γξ(F₂,G₂)] 的秩一首项及其严格幂余项。原文指出，还须从底面图样中分离内外两端因子。

* 条件：原文以所给条件协方差行列式上界为出发点。
* 范围：针对原格上内盒半宽 r、外部读数起于半宽 MR 的分离尺度设定，以及对真平面律 π 平均的乘积公式。r、R 为正整数，R/r 充分大，M 为充分大的固定数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/annealed.md#L27-L41](https://github.com/ACACIA0047/research-atlas-cache/blob/304d91c21edad457a005e15ce5b3dbd7b60ac502/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/annealed.md#L27-L41)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/annealed.md#L7-L25](https://github.com/ACACIA0047/research-atlas-cache/blob/304d91c21edad457a005e15ce5b3dbd7b60ac502/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/annealed.md#L7-L25)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:42:44+08:00

### 空带磁化协方差的分歧簇表示

`disagreement-cluster-band-coupling` · 候选 · 条件性

在有限零场自由图中将内盒 $B_R$ 收为自由端点自旋 $S$，并把远外端另收为一枚自由自旋。把观测壳 $B_{3R}\setminus B_{2R}$ 自内向外铺设连续格带 $U_j$，记 $\mathcal H_{j-1}$ 为第 $j$ 带之前的高斯报告历史，$P$ 为该接线先验及报告联合律。给定历史，取分别条件于 $S=+1$ 和 $S=-1$ 的独立样本。在双副本的分歧域取双倍耦合 FK 键，设 $C$ 为包含 $S$ 的分歧簇。把第一份样本在 $C$ 上翻转，得到两种端点条件律的单调耦合，耦合样本只在 $C$ 上不同。记 $M_j=\sum_{i\in U_j}\sigma_i$、$p=P(S=+1\mid\mathcal H_{j-1})$，则 $\operatorname{Cov}_P(S,M_j\mid\mathcal H_{j-1})=4p(1-p)\mathbb E[|C\cap U_j|\mid\mathcal H_{j-1}]$。

* 条件：采用双副本分区。共同实场由历史报告产生，只位于已经读过的内带；分歧域无共同线性场，一致域承受双倍共同实场。
* 范围：第 $j$ 带读数加入前的条件律。原文取大整数 $N$，$t\ge C_0N^2$、$R\ge C_1N$，带厚 $Kr$，$r=\lfloor R/(KN)\rfloor$，$K$ 为充分大的固定整数，$C_1\ge2K$。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L56-L66](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L56-L66)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/sector.md#两份零场自旋的分歧簇在新盒里有正的厚度概率](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/sector.md#两份零场自旋的分歧簇在新盒里有正的厚度概率)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 双电流删去带端分量后的远区一致界

`distant-endpoint-current-bound` · 候选 · 条件性

在三维最近邻、单位耦合、精确临界、零场无限自由态中，令 R 为原格观测宽度，G 为原格二点函数，q(d)=G(de₁)。固定有界盒 A，取 x∈RA 和 |y|∞=d≥C_*R 的远端 y，其中 C_* 是选定的大常数。令 μ_{xy} 为源集分别为 {x,y} 和空集的双电流中带端分量 K 的律乘有限图二点函数，Φ_{Γ∖K}(v) 为在宿主图 Γ 删去 K 后、保留原定标的有号窗特征函数。则 c_{A,v}q(d)≤∫Φ_{Γ∖K}(v)² dμ_{xy}≤G(x−y)，其中 c_{A,v}>0。

* 条件：沿用严格 Rayleigh 稿的 (2) 至 (10)。引用的全尺度和电流推导按工作稿使用。窗 v 支在固定盒内且振幅有共同上盖。
* 范围：原格有限自由宿主先对每组给定位置充分耗尽。远端距离比 d/R 可任意大，界在所述远区一致。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/zero/remote.md#L16-L21](https://github.com/ACACIA0047/research-atlas-cache/blob/a3d41afed32eb4f774d8b604e1634622c147895a/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/zero/remote.md#L16-L21)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/zero/remote.md#L3-L12](https://github.com/ACACIA0047/research-atlas-cache/blob/a3d41afed32eb4f774d8b604e1634622c147895a/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/zero/remote.md#L3-L12)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:05:47+08:00

### 翻号偶协方差的热首项

`even-thermal-rank-one` · 候选 · 条件性

在三维最近邻临界零场无限格自由态中，用 P(r,R) 表示两份独立自旋的一致域和分歧域从 0、re₁ 各走一条不同域的实臂到半径 R 的概率除以 qᵣ=E[σ₀σ_{re₁}]。当内外读数 F,H 至少一端整体翻号偶时，协方差绝对值至多 C P(r,R)E|F|E|H|。有格对称不变的局部线性热系数 Λ，在最近邻自旋积上取一，使扣去 Λ(F)Cov(σ₀σ_{e₁},H) 的余项再小一个因子 (r/R)^γ，γ>0。

* 条件：采用分区稿的全尺度输入，特别是全正臂上界和滑动磁幂界，并用偶融合、热秩一、热臂准乘和奇奇传递。
* 范围：F 读半径 r 的盒，H 读半径 R−1 的盒外，R/r 充分大。允许稀有图样。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/thermal/rank.md](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/thermal/rank.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 有限字母报告下逐份成立的后验指数混合

`finite-letter-report-posterior-mixing` · 候选 · 条件性

取 $R$ 为四的倍数，把格分成边长 $R$ 的格胞，场单位 $X_R(f)=(R^3g_R)^{-1}\sum_{x\in C}f(x/R)\sigma_x$，$g_R=\sqrt{G(\lfloor R\rfloor e_1)}$。对任一充分小的固定收缩目标 $\eta>0$，存在有限字母表 $\mathcal Y$ 与有限组核 $K^j(y\mid\sigma_D)=k^j_y((X_R(f))_{f\in\mathcal F})$：每个报告只读格胞内立方 $D$（半宽 $(1/2-s)R$）内的有限组光滑磁窗，$k^j_y$ 是全域有界 Lipschitz 的实解析函数，每个输出概率至少 $m>0$；对每个充分大 $R$ 可择一项 $j$，对每枚实际切线可在其相对邻域内的全部晚期原格用同一 $j$，且可换成平均一次误差小于 $\epsilon_*$ 的任意只读 $D$ 的严格正核。给定这些报告后：在目标格胞周围指标距离二的整圈格胞上任意指定字母（或整体固定部分格胞自旋），改变圈外任意边界条件，目标格胞自旋条件律的全变差至多 $\eta$；对任意大的有限粗格盒指定任意整张字母表并另钉部分格胞，远边界的改变在相距 $n$ 层以上的格胞上引起的全变差至多 $Ce^{-cn}$，常数不依赖 $R$ 与字母图样。核可取为翻号等变，并有一枚奇字母函数 $H$ 保持非零磁响应：$c\le g_R\,\ell(\sum_yH(y)\widetilde K(y\mid\sigma_D))\le C$，$\ell(F)=\lim_{|u|\to\infty}E[F\sigma_u]/G(u)$。

* 条件：以 20261211-tangent-uniqueness 的整核收敛 (1)、交叉比 (3)、严格滑动幂 (2) 与有号首项 (1)–(2) 为候选输入，并用本单元局部收缩 (channel/block.md (1)) 与路径稿的确定性耦合段。
* 范围：是选定通道下的后验估计，单独不能比较未观测的磁场律，也未由混合得出唯一切线；观察同一个输出不等于固定整胞自旋。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/letter.md#格胞与归一化](https://github.com/ACACIA0047/research-atlas-cache/blob/fde45e975b34df1ee07a10506e357d75c025834c/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/letter.md#格胞与归一化)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/letter.md#整圈的分离](https://github.com/ACACIA0047/research-atlas-cache/blob/fde45e975b34df1ee07a10506e357d75c025834c/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/letter.md#整圈的分离)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 真实平面条件协方差的带符号二次界

`folded-plane-signed-sum` · 候选 · 条件性

令 ξ 为真实全格平面自旋，Kᵢⱼ 为给定 ξ 后上半空间第一层的条件协方差。尺度 s 面块内，将距离在 [s,2s) 的 ξᵢξⱼKᵢⱼ 乘绝对值至多一的任意确定权后求和，二阶矩为 O(s⁻ε)。面积版本允许先中心化再带一阶距离权。

* 条件：采用折叠臂、符号和、两站交叉比及面积版的候选输入。
* 范围：真实未形变平面、第一层、指定距离带和面块，结论在二阶矩意义下。形变后波泛函的同类上界尚缺。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 自由半空间的两端接线臂

`free-half-space-arm` · 候选 · 条件性

在三维最近邻临界零场半盒 Q_R∩{z≥0} 中，把内半盒 Qᵣ∩{z≥0} 和外半盒表面 (∂Q_R)∩{z≥0} 分别接成两枚符号自由的端点。两端 FK 实连接概率 d(r,R)≤Cr/R。原文另引同题端给出的严格表面幂改进，指数为 1+κ。

* 条件：半径比上界采用全尺度正臂上界、内点比较与单盒去接线、分离区域赔率界。严格表面幂保留为原文所引另一研究端的候选加强。
* 范围：1≤r<R，底面除两端占据部分外自由。适用边界为这一自由表面设置。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/harnack/surface.md](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/harnack/surface.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 自由壁接线臂严格幂和偶通道三次量级

`free-wall-arms` · 候选 · 条件性

临界最近邻零场自由半空间中，以底面点为心，1≤r<R 的贴壁接线臂满足 d(r,R)≤C(r/R)^{1+κ}，κ>0。双副本奇奇算子范数 m_H(r,R) 与 (r/R)³ 可比。

* 条件：严格壁臂使用唯一性工作稿的表面一次幂候选输入及两组分开钉正的磁化轮廓。三次量级采用表面上盖及精确下盖，后者要求完整自由平底。
* 范围：最近邻原格自由半空间。三次上盖允许厚度至多 r 的底层内部减键。下盖限完整自由平底。无需尺度律。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#自由壁与全场选择](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#自由壁与全场选择)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 极端交叉比控制完整自旋表

`full-spin-table-density-bound` · 候选

有限铁磁 Ising 图上，在实场 $h$ 下记两组不交自旋的联合表为 $p_h$，极端对数交叉比为 $L_h=\log[p_h(+,+)p_h(-,-)/(p_h(+,-)p_h(-,+))]$，其中 $\pm$ 表示组内全同号。对任意两端图样 $a,b$，有 $1\le p_h(a,b)p_h(-,-)/[p_h(a,-)p_h(-,b)]\le e^{L_h}$。联合表对自身边际乘积的密度在 $[e^{-2L_h},e^{2L_h}]$ 内。若外组已有若干站固定，可删去这些站，在邻站加相应实场，对剩余自旋应用同一控制。

* 范围：任意有限铁磁图上的完整联合表，允许共同实场及外组部分自旋固定。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L31-L35](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L31-L35)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/fk/mixing.md#不限制事件的正负号或概率](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/fk/mixing.md#不限制事件的正负号或概率)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 厚壳高斯观测后的完整记录筛选

`gaussian-shell-posterior-screening` · 候选 · 条件性

在包含最大范数格盒 $B_{5R}$ 的三维最近邻临界 Ising 有限零场自由图中，取内端 $A=B_R$、观测壳 $U=B_{3R}\setminus B_{2R}$、外端 $B=(B_{4R})^c$ 与图的交集。以无限自由态轴向二点 $q_R=G(0,Re_1)$ 定义 $\chi_R=R^3q_R$。在 $U$ 各站报告 $Y_i=\sqrt{t/\chi_R}\,\sigma_i+Z_i$，噪声为独立标准高斯且独立于自旋。记 $p_Y$ 为两端完整自旋记录的后验联合表，$p_Y^A,p_Y^B$ 为其边际。则 $D_Y=\sup_{a,b}|\log[p_Y(a,b)/(p_Y^A(a)p_Y^B(b))]|$ 一致至多为 $C$，且 $\mathbb E D_Y\le Ct^{-\alpha}$，其中 $C,\alpha>0$。

* 条件：采用分区稿的全尺度上、下幂和接线界。记 $g_s=\sqrt{q_s}$，则对某个 $\delta>0$，$c(r/R)^{3/4-\delta}\le g_R/g_r\le C(r/R)^{1/2+\delta}$（$1\le r\le R$）；$a_r^+\lesssim g_r$，其中 $a_r^+$ 为正边界中心磁化，小盒与远外壁各自接线的二点至多 $C g_R/g_r$，小盒与相距 $R$ 的单站二点至多 $Cq_R/g_r$（$R\ge Cr$）。还用细簇估计 (2)，即完整 $B_{3r}$ 内有局部分歧 FK 簇碰 $B_r$ 和 $\partial B_{2r}$ 且站数不超过 $\epsilon r^3g_r$ 的概率至多 $C\exp(-c\epsilon^{-a})$，$0<\epsilon<1$；该输入沿用固定倍径比较、正衰减幂、行和上界 $\sum_{|i|\le r}q_{1\vee|i|}\lesssim r^3q_r$ 和局部 Harnack 原格输入。相邻带估计使用相对梯度界 $|G(x+e,y)-G(x,y)|\le C q_s/s$，$s=|x-y|_\infty\ge2$，$e$ 为单位向量。
* 范围：有限自由图，$t\ge1$、$R\ge C\sqrt t$。四个相对半径可换成任意固定严格递增的正数，图在最外层以前须完整，常数可依赖所选半径。外端可换为整个外邻层，原文以最近邻 Markov 性给出两版本等价。衰减界在观测律下取平均。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L3-L20](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L3-L20)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/sector.md#两份零场自旋的分歧簇在新盒里有正的厚度概率](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/sector.md#两份零场自旋的分歧簇在新盒里有正的厚度概率)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/thin.md#分歧-fk-簇的直径不能以很小的质量实现](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/thin.md#分歧-fk-簇的直径不能以很小的质量实现)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/higher/fusion.md#结论与假设](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/higher/fusion.md#结论与假设)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 固定大倍率的逐级有限字母块变换与字母律收敛判据

`iterated-letter-block-transform` · 候选 · 条件性

在有限字母报告的规范下（场单位改用固定窗 $p$ 的实际均方根 $Z_R\asymp g_R$），对任意充分大的固定整数倍率 $b$，下一层（格宽 $bR$）的粗字母只由细层字母经 $T(y\mid A)=k^{j'}_y((\lambda U_b(f))_f)$ 与私有随机数产生，$U_b(f)=b^{-3}\sum_if(i/b)H(A_i)$；所得有效核与理想核的平均一次误差至多 $C(b^{-\zeta}+|\lambda/\lambda_*-1|)$，且误差在任意多层迭代中不累积。增益可只用有限字母盒的连续条件概率计算，$\lambda=(E_{\nu^\alpha}U_b(p)^2)^{-1/2}$，相对误差 $C(b^{-\zeta}+M^{-a})$；字母场的单点条件核沿任何穷尽收敛到唯一的处处连续条件核。充分条件：若沿 $R_j=R_0b^j$ 的整格字母律 $\nu_j$ 弱收敛，则沿 $R_j$ 的方差规范磁场极限唯一；若两条公比对数比无理的等比列上字母律都收敛（或同一列对 $R_j$ 与 $b'R_j$ 给出同一极限），则极限对全部正倍率不变，经紧性得全正实收敛，再经量词归约得 Comparator C。

* 条件：以 20261211-tangent-uniqueness 的局部读数 (3) 及有限字母报告的全部候选输入为前提；最后一步用 ising 协调区的量词归约（review/uniqueness/README.md）。
* 范围：字母律收敛以及磁场任意两个聚点相同都尚未证明，判据本身不给 C；条件核的一致收敛也不保证选中唯一的 Gibbs 态。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/iteration.md#一步](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/iteration.md#一步)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/iteration.md#增益只用有限盒的条件概率](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/iteration.md#增益只用有限盒的条件概率)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/iteration.md#若字母轨道收敛](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/iteration.md#若字母轨道收敛)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 局部荷一致小时远端磁荷的精确三次幂局部化

`localized-exact-cubic-power-of-remote-charge` · 候选 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）原格上，取非零非负有限支撑场 $h$，站表 $H$ 最小间距至少 $L\ge1$，$p_i=\tanh h_i$，$M=\sum p_i$，$g(s)=\sqrt{G(0,\lfloor s\rfloor e_1)}$（取非增上包络），$Q_A=Q(h\mathbf1_A)$ 为远端磁荷，$Q=Q_H$。对 $A\subset H$、$i\in A$ 记 $x_i(A)=\partial_{p_i}Q_A$，$U_{A,i}(s)=g(s)Q_{A\cap B_s(i)}$（以 $i$ 为心球内的无量纲磁荷），$y_i(A)=\sup_{s\ge L}U_{A,i}(s)^Px_i(A\cap B_s(i))$，$e_i(A)=\sup_{s\ge L}U_{A,i}(s)$，$P>0$ 预先固定。存在 $e_0>0$、$C<\infty$，若 $\max_ie_i\le e_0$，则 $Q\le C\sum_ip_i(x_i+y_i)^{1/3}$ 且 $Q^3/M^2\le C^3\sum_ip_i(x_i+y_i)$，常数与表、剂量、$L$ 无关；若 $y_i\le A_0t^3$ 的例外集质量为 $\omega$，则 $\sum_ip_ix_i\ge cQ^3/M^2-A_0t^3M-e_0^P\omega$。实际切线的有界密度版本可先随机切边再用未切表的球读数。

* 条件：采用本单元 cosine/packet.md (1) 的磁荷分配、cosine/increment.md (1)、(6) 的逐环损失、packet/exterior.md 的外势定量估计、packet/kernel.md (1) 的三标核幂模及其所引输入（packet/projection.md、packet/window.md、packet/cut.md 等）；有限场下界用 20261211-ising-kac-fold 单元 weak.md。
* 范围：补上硬钉变分交接的首个缺口，允许 $Q/|h|$ 本身趋零，球内梯度项不可删；仍允许有界层号出现强球，第二个缺口（正的三次能量下盖须落在趋细尾部）仍在。新增步骤作者端交叉重读，未重验上游。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/entropy/power.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/70797b48c87bfbd273fee55f2c4440e0798f9867/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/entropy/power.md#结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 两端完整微观核的强收敛

`microscopic-endpoint-kernel` · 候选 · 条件性

在三维临界自由 Ising 原格上，以 K_R 表示两张严格分离的同心坐标立方之间的内外两端完整自旋联合律相对两边际乘积的密度。沿磁化场收敛的子列，将两端边际分别耦合到其开域极限场，再独立相乘。若生成各边际资料的可数光滑读数依概率收敛，则 K_R 在每个有限 L^p 中趋向两侧极限场联合律相对其边际乘积的密度。

* 条件：采用开壳稿前提、任意背景比较及壳内有限高斯观测逼近。
* 范围：给定收敛子列和分别耦合后的独立边际乘积。有限自由宿主中两张表面与宿主边界须有固定正的宏观距离。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/kernel.md](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/kernel.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 由格面分歧概率控制两端协方差

`middle-surface-covariance-bound` · 候选 · 条件性

在厚壳分带观测中，以 $P$ 表示将内端 $B_R$ 和远外端 $(B_{4R})^c$ 分别收为自由自旋 $S,T$ 后的先验及报告联合律，$\mathcal H_{j-1}$ 为第 $j$ 带之前的报告历史。给定历史，在分别固定 $S=+1,-1$ 的两个样本中构造双倍键 FK 分歧簇 $C$，取含 $S$ 的一簇。将第 $j$ 带中央完整最大范数格面分成由 $O(N^2)$ 个半径 $r$ 的盒 $J$ 覆盖的小片，三倍盒有界重叠。则 $\operatorname{Cov}_P(S,T\mid\mathcal H_{j-1})\le C(g_R/g_r)\sum_J\Pr(C\cap J\ne\varnothing\mid\mathcal H_{j-1})$，其中 $g_s=\sqrt{G(0,se_1)}$，$G$ 为零场无限自由态二点。

* 条件：采用双副本单调耦合、任意实场的极端交叉比界及零场接线界 $Cg_R/g_r$，用于固定格面其余自旋时比较一片图样对远端均值的影响。
* 范围：有限原格自由图上的第 $j$ 带读数加入前。带位于 $B_{3R}\setminus B_{2R}$，有 $N$ 道带，带厚 $Kr$，$r=\lfloor R/(KN)\rfloor$，$t\ge C_0N^2$、$R\ge C_1N$，$K$ 为充分大的固定整数，$C_1\ge2K$。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L68-L73](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L68-L73)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 镜像奇的偶读数多得一次距离比

`mirror-odd-mixing` · 候选 · 条件性

若内读数 F 自旋翻号偶、关于过盒心的坐标镜为奇，外读数 H 远离该盒，则原格内外配对绝对值由 C(r/R)(q_R/q_r)E|F|E|H| 控制，其中 r、R 是内外尺度，q_s=Eσ₀σ_{⌊s⌋e₁}。

* 条件：采用所引原格内外比较与镜面折叠输入。
* 范围：三维最近邻临界零场自由原格，外读数可为任意可积读数，内外尺度充分分离。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 错配高斯报告下的厚壳屏蔽

`mismatched-shell-screening` · 候选 · 条件性

在三维临界原格自由图的完整厚立方壳上，令报告为独立单位白噪声加任意独立于噪声的信号。以 χᵣ=r³E[σ₀σ_{⌊r⌋e₁}]、强度 λᵢ≍1/χᵣ 将报告 Yᵢ 读成 Ising 实场 √λᵢYᵢ。若所用每个半宽 10r 的壳内小盒的报告相对白噪声密度有统一 L² 上界，则尺度 R 的厚壳两端极端对数交叉比的期望 ≤C_j(r/R)^j，对每个固定 j 成立。两端完整微观联合表相对自身边际乘积的对数密度上确界也有同样的期望上界。

* 条件：采用分区稿全尺度输入与局部薄簇上界。报告噪声各站独立，整份信号独立于整份噪声，信号内部可任意相依。
* 范围：有限原格自由图，壳及缓冲几何比例固定，1≤r≤R。对壳外任意实场一致。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/mismatch.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/mismatch.md#陈述)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 两种观测长度分离时的屏蔽

`mixed-length-shell-screening` · 候选 · 条件性

两张临界原格的格宽分别为 1/S 与 1/R。第一张格以强度 t_P 产生加物理单位白噪声的格胞磁报告，第二张格以强度 t_Q 和自己的 Ising 先验解读。在物理长度 1/N 上令 s=S/N、r=R/N、a_P=t_Pχ_s/χ_S、a_Q=t_Qχ_r/χ_R，其中 χ_u=u³E[σ₀σ_{⌊u⌋e₁}]。若 s,r≥1、a_Q≤C 且 c≤a_Pa_Q≤C，第二张格在固定正厚度的立方开壳两端的极端对数交叉比期望至多 C_jN^{-j}，任意固定 j 均可。

* 条件：采用错配屏蔽的原格输入，另用同号场的有效相互作用比较 (4)。以同一物理白噪声报告作格胞积分，并按两格胞交叠体积读取信号。
* 范围：允许两种观测长度之比无界。壳中间使用完整格胞，第二张格壳外实场任意。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/cross.md](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/cross.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 完整开壳分隔两侧场资料

`open-shell-conditional-independence` · 候选 · 条件性

对三维最近邻临界自由 Ising 磁场的任一子列极限，由两个同心坐标立方夹出的完整开壳 U，其内外两侧开域的场资料，在给定 U 内全部光滑紧支场读数生成的完备资料后条件独立。

* 条件：采用分区稿全尺度输入。传递涉及微观端点的断言时使用壳内有限高斯观测逼近。
* 范围：无限原格，或宿主边长与尺度可比的有限自由立方。开壳及正宽内外缓冲须在完整区域内。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/markov.md](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/markov.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 有序改键图的整区概率比

`ordered-deletion` · 候选 · 条件性

在满足各比较所需键序与共同完整区条件的改键图中，一对宏观磁二点差 o(q_R)、一枚内键差 o(p_R) 与远离改键处整片自旋图样的概率比趋一相联系。q_R、p_R 分别是原格轴向二点和全格热传递。

* 条件：采用有序删图整区图样、热接触、有序接缝的候选推导及各自规定的共同完整区与键序。
* 范围：有序比较，测试整区与改键处保持分离。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 任意钉住整胞下的局部收缩与共同报告下的指数屏蔽

`pinned-cell-contraction-report-screening` · 候选 · 条件性

在三维最近邻临界原格（允许实外场、删点与钉值）上，把格分成边长 $L$ 的格胞 $C_z$，在完整格区施加报告场 $h_x=\sqrt{\lambda_x}(Z_x+u_x)$：$Z$ 为独立标准高斯，$c/\chi_r\le\lambda_x\le C/\chi_r$，$\chi_r=r^3q_r$（$r$ 为观测长度，$q_r$ 为轴向二点），信号 $u$ 在半宽 $10r$ 的小盒上对标准高斯有统一二阶密度界。对任意 $0<\eta<1$ 存在只依赖 $Q_{3L}(o_z)$ 内报告的坏事件 $B_z$，$\Pr(B_z)\le C_{\eta,j}(r/L)^j$（对每个 $j$），使在 $B_z$ 之外，无论把其它格胞整体钉成何种共同自旋图样、在网面细带内改场或钉值，比较 $Q_{4L}$ 外任意两种边界条件，$C_z$ 内自旋条件律的全变差至多 $\eta$。若再有稀疏组乘积上界 $\Pr(\bigcap_{z\in I}B_z)\le(C_*p)^{|I|}$（$I$ 两两粗指标间距至少 20），则取 $L/r$ 为充分大的固定常数后，存在只读中心半宽 $R$ 内共同报告的随机量 $0\le D_R\le C$，$ED_R\le C\exp(-cR/r)$，使两种只在半宽 $R$ 外不同的远端条件下，中心格胞全部剩余自旋的任一事件概率比满足 $|\log(\Pr_1(A)/\Pr_2(A))|\le D_R$，并对一切共同整胞钉值、删点与面带改动同时有效。乘积上界对真报告、独立白噪声，以及信号胞小于物理 $L$、满足小盒条件的一类错配报告（另一格宽的临界态在相同物理比例给出信号）核对成立。

* 条件：以 20261211-tangent-uniqueness 的任意实场交叉比 (3)、接线比较 (2)、严格滑动幂 (2)（$a>1/2$）与错配屏蔽 (3) 为输入，原稿按其本机版本 53550e6 引用，均为候选稿。指数屏蔽另需稀疏组坏事件的乘积上界 (1)；对任意相关的错配信号，逐小盒密度界推不出这一上界。
* 范围：只估计同一份共用报告下的后验影响，不比较未加报告时两种格宽的磁场律是否同律，也不声称大面积报告有统一似然比；局部收缩不是对所有报告的确定性结论，不能在核心环带内部再任意钉站。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/block.md#局部结论](https://github.com/ACACIA0047/research-atlas-cache/blob/fde45e975b34df1ee07a10506e357d75c025834c/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/block.md#局部结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/path.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/fde45e975b34df1ee07a10506e357d75c025834c/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/channel/path.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#本端复用表](https://github.com/ACACIA0047/research-atlas-cache/blob/41bcf38ea8aa95639c9071cb492741d00c2ca24e/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#本端复用表)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 真实面上多块偶扰动的条件协方差界

`plane-even-block` · 候选 · 条件性

在大小 s 的面片内，同时加入半径 O(r)、相互 r 分离的有界偶扰动。距面片 L≫s 的有界测试 F 与各扰动的条件协方差之和，在二次范数中至多 C‖F‖∞(r/s)^κ(s/L)^{1+κ}。

* 条件：采用真实面偶块候选输入。
* 范围：指定面片、分离块尺度和远端测试，结论在二次范数中。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 有限链后验依赖度的乘积上盖与环带平方递推

`posterior-dependence-chain-product-bound` · 候选 · 条件性

对有限值变量 $A,B$ 与报告 $Y$，令 $\beta(A,B\mid Y)=E\sum_{a,b}|\Pr(a,b\mid Y)-\Pr(a\mid Y)\Pr(b\mid Y)|$（平均条件总变差的两倍）。若固定全体报告时 $(A,B,Y)$ 的未归一联合表有非负矩阵乘积分解 $P=LK_1D_1K_2\cdots D_{n-1}K_nH$，每个 $K_j$ 是两道局部记录 $(X_j,Z_j)$ 与局部报告 $Y_j$ 的联合表（总质量一），连接段因子 $D_j$ 对其报告积分后逐项至多 $C\ge1$，端因子 $L,H$ 积分求和后行列至多一，则 $\beta(A,B\mid Y)\le2^{1+3n/2}C^{n-1}\prod_{j=1}^nb_j^{1/2}$，$b_j=\beta(X_j,Z_j\mid Y_j)$ 按单独的 $K_j$ 计算；另有链式 $\beta((A_1,\dots,A_m),B\mid Y)\le\sum_i\beta(A_i,B\mid Y,A_{<i})$ 与 $\beta(A,B\mid Y,V_A,V_B)\le4\beta(A,B\mid Y)$。用于平移不变最近邻 Markov 自旋先验的格上四重环带迭代：若无报告先验下相隔至少 $N/10$、半径在 $[N,4N+1]$ 的两张同心立方表面的联合密度对边际乘积至多常数 $C$，则环带依赖度 $e(N)\le C_1e(\lfloor N/2048\rfloor)^2$；只要某个固定倍径区间上 $e_R$ 足够小，就对所有更大尺度有拉伸指数衰减 $e_R(N)\le C_2\exp[-c(N/(LR))^{\log_{2048}2}]$。

* 条件：有限链不等式无未证前提。用于题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）时，表面密度比上界由 20261211-tangent-uniqueness 单元 box/posterior.md 的两端极端比及固定比例分离盒的接线估计给出（候选）；对独立高斯格边差分，小初值 (9) 另由本单元 annulus.md 的条件互信息插值与 screen/sheet.md 的有片白噪声屏蔽给出。
* 范围：每一道环带只要求在原先验下的一份局部试验平均，允许报告大幅改变单一后验中的转移，无需最坏图样间的收缩；常数未优化，不依赖报告噪声或取值空间。观测中须允许附带固定数量的真面片。只在固定一套通道的各空间尺度间比较，未更换模型耦合。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/transfer.md#一条有限链](https://github.com/ACACIA0047/research-atlas-cache/blob/e7c1d08baa0f5008feea81927e959bbf49285dfd/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/transfer.md#一条有限链)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/transfer.md#格上迭代](https://github.com/ACACIA0047/research-atlas-cache/blob/e7c1d08baa0f5008feea81927e959bbf49285dfd/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/transfer.md#格上迭代)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/transfer.md#一个固定倍径区间足够](https://github.com/ACACIA0047/research-atlas-cache/blob/e7c1d08baa0f5008feea81927e959bbf49285dfd/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/transfer.md#一个固定倍径区间足够)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 逐底面的条件协方差相对分解

`quenched-relative-covariance-factorization` · 候选 · 条件性

在三维最近邻、单位耦合、临界零场 Ising 自由态中，给定零层图样 ξ，记上半空间条件协方差为 Γξ。令 z_s=(0,0,s)，X_s=σ_{z_s}/√E[σ₀σ_{z_s}]，b=Γξ(X_r,X_R)。若 F 读闭上半空间内原点最大范数半宽 r 的闭盒内记录，G 读同一闭半空间内半宽 MR 的闭盒外记录，则两端比值 L(F)=Γξ(F,X_R)/b 与 N(G)=Γξ(X_r,G)/b 均一致有界。存在 η>0，使 |Γξ(F,G)/b−L(F)N(G)|≤C(r/R)^η。

* 条件：承接真实平面协方差重权混合的前提，即 ising-c4-05 在 4c6016c 的中转 (1)、任意底面 Harnack 与振幅、半环 (2)、两段比较 (7)–(10)，以及 t13s 在 53550e6 的任意实场相对表 (3) 和滑动幂。另用 ising-c4-05 在 450e0fa 的任意图样相对表 (1)、(3)。
* 范围：原格上逐底面成立。r、R 为正整数，R/r 充分大，M 为充分大的固定数。普通读数上确界至多一，内外端分别允许参考读数 X_r、X_R。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/annealed.md#L27-L41](https://github.com/ACACIA0047/research-atlas-cache/blob/304d91c21edad457a005e15ce5b3dbd7b60ac502/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/annealed.md#L27-L41)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/annealed.md#L7-L25](https://github.com/ACACIA0047/research-atlas-cache/blob/304d91c21edad457a005e15ce5b3dbd7b60ac502/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/annealed.md#L7-L25)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:42:44+08:00

### 远探针梯度误差同时保留磁荷与内标的相对式

`remote-probe-relative-gradient-formula` · 候选 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）原格上，$h\ge0$ 支在 $B_r(o)$（$r\ge1$），$Q=Q(h)$ 为远端磁荷，$b_x=\partial_{h_x}Q(h)$，$G_y=G(o,y)$。对 $x\in B_r(o)$ 与距 $o$ 最小距离为 $L\gg r$ 的 $y,z$（允许 $y=z$），存在模型指数 $\gamma>0$ 使 $0\le\partial_{h_x}E_h[\sigma_y\sigma_z]\le C(r/L)^\gamma b_xQG_yG_z$ 与 $-\kappa_{3,h}(x,y,z)=2b_xQG_yG_z(1+O((r/L)^\gamma))$；特别对 $|y-o|=L\gg r$，$-\partial_{h_y}b_x=2G_yQb_x(1+O((r/L)^\gamma))$。即使 $Qg_r$ 与 $b_x$ 都任意小，误差仍相对二者乘积给出；可含硬钉（换 $p_x=\tanh h_x$）；两份有序场的远探针差也保留磁荷平方差的相对精度。

* 条件：采用 20261211-ising-kac-fold 单元 amplitude.md (1)–(3) 的小区振幅、本单元 cosine/relative.md (1)、(3) 的有间隙相对传递、20261211-tangent-uniqueness 单元 fk/fusion.md (1) 的偶图样融合、higher/signed.md (1)–(2) 的有号图样与 box/posterior.md 的共同实场差比较等候选输入。
* 范围：不要求内场弱、分盒总荷缓增或 $b$ 有正下盖；新增的是内标偶投影的一次范数上盖。外标沿轴共同移动见 20261211-scale-information 单元 separation.md。作者记载新增的双重相对误差步骤经与另两个研究单元交叉核对后接受，复核方未另留记录，故按候选列出。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/entropy/remote.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/d2eddd0d65d12dfb27c7b1e99a80fab4f750547a/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/entropy/remote.md#结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 分离两组自旋的交叉比上界

`separated-group-odds-bounds` · 候选 · 条件性

在三维最近邻临界原格上，有限自由图中两组自旋在任意共同实场下的极端对数交叉比 $L_h$，即两组同号联合概率之积与异号联合概率之积的对数比，满足以下上界。若内组在半径 $r$ 小盒内、外组在距离至少 $R\gg r$ 的远处，则 $L_h\le Cg_R/g_r$，其中 $g_s=\sqrt{G(0,se_1)}$，$G$ 为零场无限自由态二点。若内组直径为 $O(R)$ 且两组间距至少 $cR$，则 $L_h\le C_c$。

* 条件：采用任意实场极端交叉比界及零场接线界。全尺度正边界中心磁化满足 $a_s^+\le K g_s$；在 $R\ge C_Kr$ 时，小盒和远外壁各自接线后的零场二点至多 $C_Kg_R/g_r$。
* 范围：有限原格自由图，分别适用于小盒与远端、以及直径和间距同阶的两种几何。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L37](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L37)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/fk/mixing.md#分离内外两区的相对混合与完整分划](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/fk/mixing.md#分离内外两区的相对混合与完整分划)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 坐标面线性磁迹的分隔与强预测

`sharp-coordinate-trace` · 候选 · 条件性

任一三维临界自由 Ising 磁切线中，给定坐标立方表面或整张坐标平面的二幂方片线性磁迹，两侧场资料条件独立，两侧完备资料之交即迹资料。对整张坐标平面，若一侧有界微观读数与片迹联合收敛，且耦合使片迹依概率收敛，则给定整张微观格平面的条件均值在 L² 中趋于给定极限磁迹的条件均值。

* 条件：采用平面迹、相邻切面接触的平方和、自由半空间接线臂、片迹及局部重采样输入。任意旋转方向另需全旋转不变性输入。
* 范围：强预测沿给出该切线的收敛列，微观读数位于固定宏观盒内并与格面有固定正的宏观距离。坐标面分隔适用于每条切线。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/fk/sharp.md#格平面条件均值的强收敛](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/fk/sharp.md#格平面条件均值的强收敛)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 有号图样的磁首项

`signed-magnetic-rank-one` · 候选 · 条件性

在三维最近邻临界零场无限格自由态中，令 g_s=E[σ₀σ_{⌊s⌋e₁}]^{1/2}，G(y)=E[σ₀σ_y]。内侧局部读数 F 的远端系数 ℓ(F)=lim_{|y|→∞}E[Fσ_y]/G(y) 存在。对内外读数 F,H，|Cov(F,H)−ℓ(F)E[σ₀H]|≤C(g_R/g_r)(r/R)^η E|F|E|H|，其中 η>0。

* 条件：使用双侧完整环带、接线相对混合、偶图样混合及全尺度平方泡界。
* 范围：F 读 Qᵣ，H 读 Q_{R−1} 外，R/r 充分大。误差常数对图样概率和点数一致，允许任意稀有有号图样。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/higher/signed.md](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/higher/signed.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 任意整胞固定下的单胞收缩给局部边际的复解析展开

`single-cell-recursion-analytic-marginal` · 候选 · 条件性

在 $\mathbb Z^3$（最大范数单位步邻接）上，每胞有任意有限个隐藏状态与一枚外加字母，参考权由严格正最近邻权与本胞权组成，允许非平移不变。设对任意（可有孔洞的）待积分集 $D$、$i\in D$ 及固定的外部整胞状态，给定 $D\cap(Q_3(i)\setminus Q_2(i))$ 后 $i$ 的参考边际对该环状态的依赖全变差至多 $\epsilon$。则存在绝对常数 $\epsilon_0,t,\rho>0$：若 $\epsilon\le\epsilon_0$ 且扰动 $V=\sum_AV_A$（$A$ 有限连通）满足 $\|V\|_1=\sup_i\sum_{A\ni i}e^{|A|}\|V_A\|_\infty<\rho$，则实扰动下所有单胞边际有复解析延拓，按连通支撑展开的范数 $\|M_{D,i}\|_{t,i}\le e^{1/4}$，界不依赖胞内状态数；远边界的影响均匀消失，故对实扰动，任意指定字母下隐藏模型的局部边际唯一。

* 条件：前提是对任意孔洞一致的单胞混合假设 (1)；只有无孔盒上的混合估计时不能使用此递推。
* 范围：独立的有限状态推导，未调用完全解析性定理；若只用直径指数代替连通覆盖大小的权，论证失去控制。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/flow/analytic.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/24a01d34b7ec3465d28024f3060f402f4b66922c/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/flow/analytic.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/flow/analytic.md#参考系与小扰动](https://github.com/ACACIA0047/research-atlas-cache/blob/24a01d34b7ec3465d28024f3060f402f4b66922c/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/flow/analytic.md#参考系与小扰动)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 站镜奇读数的磁偶极与热偶极

`site-mirror-dipoles` · 候选 · 条件性

在三维最近邻临界零场无限格自由态中，取关于站镜 x₁=0 为奇的内侧读数 F。整体翻号奇时用 Z(x)=σₓ、a_s=g_s，整体翻号偶时用横键 Z(x)=σₓσ_{x+e₂}−E[σ₀σ_{e₂}]、a_s=P(1,s)，其中 P 为双域实臂热尺度。令 D₁Z=Z(e₁)−Z(−e₁)。远端比值 L₁(F)=lim_{N→∞}E[FZ(Ne₁)]/E[(D₁Z)Z(Ne₁)] 存在。对外侧读数 H，扣去 L₁(F)E[(D₁Z)H] 后，|E[FH]−L₁(F)E[(D₁Z)H]|≤C(r/R)^{1+γ}(a_R/a_r)E|F|E|H|。

* 条件：沿用站镜正配对的前提，热项另用双臂准乘。
* 范围：原格坐标站镜、镜上中心和相应法向。F 在半径 r 的盒内，H 读半径 R−1 的盒外，R≥C₀r。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/defect/mirror-rank.md](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/defect/mirror-rank.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 首根前无源格盒的小相位启动

`source-free-box-small-phase-start` · 候选 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）原格上，$v\ge0$ 为首根前的有限支撑虚源，$q_y(v)=-\partial_{v_y}\log M(v)$，$J(v)=\lim_{y\to\infty}q_y(v)/G_{yo}$，$g_r^2=G_{o,re_1}$，$Q_r(x)$ 为最大范数闭格盒，$\phi(P)$ 为把站集 $P$ 全钉正时 $Ee^{i\sigma(v)}$ 自零剂量连续提升的相位。存在模型常数 $d,c,C>0$，对任意整数 $r\ge1$ 与 $v|_{Q_{5r}(x)}=0$：若 $\phi(Q_r(x))\ge1/32$，则 $\inf_{y\in Q_r(x)}q_y(v)\ge dg_r$；因此 $g_rJ(v)\le c$ 时 $q_x(v)\le Cg_r^2J(v)$ 且 $\phi(Q_{\epsilon r}(x))\le Cg_rJ(v)$；若 $v$ 支在 $Q_{R/8}(o)$，则 $g_RJ(v)\le c\Rightarrow\phi(\partial Q_R(o))\le Cg_RJ(v)$。另有覆盖不等式：若各小片 $\phi(P_j)<\pi/2$，则 $\phi(P)\le2\sum_j\phi(P_j)$。常数不读首根余量 $1-F(v)$。

* 条件：接本单元 rank/mirror.md、rank/increment.md、rank/local.md、rank/row.md (1)、rank/chain.md (1)–(8)，另用 rank/relay.md 及所引 01、05 单元中转估计、20261211-tangent-uniqueness 单元 rigidity/upper.md 的全尺度二点输入与本单元 tube.md (3) 的正实增量相位中点。
* 范围：可沿实际切线按格上极限上盖理解；源贴着已选壁时不能把整窗直接套入第三式；未由无源外壁推出不同切线间首根的统一间隙或 C。无源外壁启动与 20261211-ising-c4-05 单元 zero/barrier.md 的清环 (1)–(2) 部分重合（该单元以复鞅差独立覆盖并有导数结论）。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/rank/start.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/71cd759d1ac96452e416cf05ffbcd8f5231cb1b5/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/rank/start.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/rank/start.md#使用范围](https://github.com/ACACIA0047/research-atlas-cache/blob/71cd759d1ac96452e416cf05ffbcd8f5231cb1b5/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/rank/start.md#使用范围)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 局部薄簇界控制带前端点协方差

`thin-cluster-band-covariance-bound` · 候选 · 条件性

设三维最近邻临界 Ising 有限零场自由图的内盒 $B_R$ 与远外区 $(B_{4R})^c$ 分别接成自由自旋 $S,T$，并在壳 $B_{3R}\setminus B_{2R}$ 内由内向外报告 $N$ 道带的带噪自旋。记 $P$ 为接线先验及报告联合律，$\mathcal H_{j-1}$ 为第 $j$ 带之前的历史，$M_j$ 为第 $j$ 带磁化，$c_j=\operatorname{Cov}_P(S,T\mid\mathcal H_{j-1})$，$a_j=\operatorname{Cov}_P(S,M_j\mid\mathcal H_{j-1})$。取 $g_s=\sqrt{G(0,se_1)}$、$v_r=r^3g_r$，则 $c_j\le C(g_R/g_r)\{a_j/(\epsilon v_r)+N^2e^{-c\epsilon^{-a}}\}$，其中 $0<\epsilon<1$。

* 条件：使用接线端点二元表的统一正下界、带磁化协方差的分歧簇表示、格面分歧概率界、任意实场极端交叉比给出的局部密度上盖，以及零场局部薄簇估计 (2)。后者在完整 $B_{3r}$ 中将碰到 $B_r$ 和 $\partial B_{2r}$ 且站数不超过 $\epsilon v_r$ 的分歧 FK 簇事件控制为 $C\exp(-c\epsilon^{-a})$，沿用分区稿的全尺度输入。分区正关联与薄簇估计用于两份无实场的局部样本。
* 范围：第 $j$ 带尚未观测，带厚 $Kr$，$r=\lfloor R/(KN)\rfloor$，$t\ge C_0N^2$、$R\ge C_1N$。各格面覆盖盒的三倍盒在本带内有完整无场缓冲，并有界重叠。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L75-L81](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L75-L81)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/thin.md#分歧-fk-簇的直径不能以很小的质量实现](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/thin.md#分歧-fk-簇的直径不能以很小的质量实现)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 两枚源拉远时扣去线性响应的单轴速度符号与相对误差

`two-sources-gap-speed-relative-error` · 候选 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）原格上，有限实场 $u,v$ 支于 $B_r(0)$（$r\ge1$），$v_L$ 为 $v$ 沿第一坐标平移 $L$ 格，$\Lambda(u)=\log Ee^{\sigma(u)}$，$J(L)=\Lambda(u+v_L)-\Lambda(u)-\Lambda(v)$，$V(L)=E[\sigma(u)\sigma(v_L)]$，$a=\sum|u_i|$，$b=\sum|v_i|$，$A=Q(|u|)$，$B=Q(|v|)$（$Q$ 为远端磁荷），$D_*=ab-AB$，$d_*=(\sum u_i)(\sum v_i)-Q(u)Q(v)$，$q_L=G(0,Le_1)$，$\Delta$ 为 $L$ 的一步前差。则对每个固定整数 $j\ge0$ 与 $L\gg r$，$L^j|\Delta^j(J-Q(u)Q(v)q_L)|\le C_j(r/L)^\gamma q_LAB$，$L^j|\Delta^j(V-J-d_*q_L)|\le C_j(r/L)^\gamma q_LD_*$（第二式不是分别估计再相减）。对非负非零两窗 $d_*=D_*>0$，故超过固定分离倍率后 $0<(-1)^j\Delta^jJ<(-1)^j\Delta^jV$，两段正差分别等价于 $q_LAB/L^j$ 与 $q_LD_*/L^j$；场可同时趋强、趋弱或集中，两胞不需同形或镜偶。

* 条件：用本单元 gap/odd.md (1) 的奇投影、20261211-tangent-uniqueness 单元 higher/signed.md (1)–(2) 的有号图样与有号振幅 (2)–(3)，以及单轴格层转移（gradient/slice.md）的候选输入。
* 范围：差分只移动胞间空带，不动各胞内部；没有对所有 $j$ 共用的分离倍率；未得逐根排序或同一图样整体伸缩的符号。gap/rank.md 另有任意固定道数的随机门槛版，可用于每条实际切线。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/gap/speed.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/345234d3f8289044a0cda91c89e1984634e669cb/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/gap/speed.md#结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 接线端点协方差控制后验相对依赖

`wired-endpoint-covariance-control` · 候选 · 条件性

在三维最近邻临界 Ising 零场自由图的厚壳观测中，记 $D_Y$ 为内盒和远外区的完整记录后验联合表相对其边际乘积的对数密度绝对值上确界。以 $P$ 表示将内、外两端分别收成自由自旋 $S,T$ 并使用同一壳上高斯报告的联合律。给出全部报告后，$S,T$ 二元表的对数交叉比等于原模型两端各取全正或全负时的极端对数交叉比 $L_h$，且 $D_Y\le 2L_h\le C\operatorname{Cov}_P(S,T\mid Y)$。逐站加入报告时，在 $P$ 下平均的端点后验协方差非增。

* 条件：使用两端极端交叉比及完整表密度界，并使用接线先验在任意部分观测后的四项条件概率统一正下界。
* 范围：有限原格自由图。内端 $B_R$、外端 $(B_{4R})^c$ 与图的交集，观测壳为 $B_{3R}\setminus B_{2R}$。非增性是对已读报告取平均的结论。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L47-L52](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L47-L52)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 接线先验的四项后验概率下界

`wired-prior-posterior-nondegeneracy` · 候选 · 条件性

在包含 $B_{5R}$ 的三维最近邻临界 Ising 有限零场自由图中，$B_s$ 为最大范数格盒。把内端 $B_R$ 与外端 $(B_{4R})^c$ 在图内的部分分别收缩成自由自旋 $S,T$，记所得先验和观测联合律为 $P$。中间壳 $U=B_{3R}\setminus B_{2R}$ 采用独立标准高斯加自旋信号的报告。给定任意一部分报告，$S,T$ 的四种符号组合各有后验概率至少 $c_*>0$。接线先验与原零场自由先验产生的整份报告律的双向密度一致有界。

* 条件：采用零场接线界及由此得到的固定有限分块的极端交叉比界，用于相隔固定比例距离的 $U$ 与两端并集。
* 范围：有限自由图，常数对报告的取值和读取的壳站子集一致。两种先验使用相同观测核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L41-L45](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L41-L45)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/fk/mixing.md#分离内外两区的相对混合与完整分划](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/fk/mixing.md#分离内外两区的相对混合与完整分划)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

## 非高斯

### 方差归一化与逐正窗四阶严格性的共同见证

`ising-atlas-common-positive-witness` · 形式核验

给定三维最近邻临界 Ising 的任一自由态，可取同一列正整数倒数作格距。按固定高斯形探针归一化所得的极限场同时满足 Atlas 的方差归一化极限要求和逐非负非零 Schwartz 窗的严格负四阶累积量结论。

* 范围：这种共同选择保留聚类和分离四阶见证。这里使用的是 Lean 工程的内部加强命题。
* 原文：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Common.lean#L36-L40](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/acad7c419cf707ee0ed1cd7846e3fac5f60a3167/research/atlas-tangent-lean/output/AtlasTangent/Common.lean#L36-L40)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L19-L28](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/90bf29fe63ea8bdc8c07896cf9082d7ee2d4be45/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L19-L28)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/lean.txt#L163-L168](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d5f1edfaf7f0609d1d30dbea24e3fb0f46e988dc/research/atlas-tangent-lean/work/verification/lean.txt#L163-L168)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/README.md#L17-L32](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/9c37fcf31d8b13ec846f1183cb262b43420a9355/research/atlas-tangent-lean/output/README.md#L17-L32)

### 从磁化率记录中选出双侧受控的整数半径

`ising-balanced-record-radii` · 形式核验

设 $\chi(n)$ 在正整数上严格为正，$\chi(n)\le Cn^2$，$0<\delta<1$，且 $F(n)=\chi(n)^2/n^{3+\delta}$ 无界。可取严格递增的整数列 $N_j\ge2$，使每个 $N=N_j$ 满足 $F(r)\le F(N)$ 及 $\chi(r)/\chi(N)\le\sqrt{r/N}$（$1\le r\le N$），同时 $\chi(s)/s^2\le 2\chi(N)/N^2$（$s\ge N$）。

* 范围：这是带明示假设的 Lean 选列引理。对三维临界 Ising 取格盒磁化率，后续还要再抽子列。未指定 $N_j=2^j$ 或 $3^j$，没有给出所选半径的密度。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/RecordScale.lean#L91-L102](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/080ee0e3fb34ed775e09d03e3ab15e1ccccec712/research/nonzero-qft/output/NonGaussianQFT/RecordScale.lean#L91-L102)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonzeroQFT/BalancedScale.lean#L24-L29](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/4876a0fe82be2d6d0e0e04db26c266b89668fdc2/research/nonzero-qft/output/NonzeroQFT/BalancedScale.lean#L24-L29)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Detection.lean#L99-L110](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/080ee0e3fb34ed775e09d03e3ab15e1ccccec712/research/nonzero-qft/output/NonGaussianQFT/Detection.lean#L99-L110)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:22:13+08:00
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d683008e423d964a39887f5196f3e331b97a923c/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/RecordScale.lean#L94-L126](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/080ee0e3fb34ed775e09d03e3ab15e1ccccec712/research/nonzero-qft/output/NonGaussianQFT/RecordScale.lean#L94-L126)

### 四槽连通矩的逐点包络界

`ising-fourth-absolute-envelope` · 形式核验 · 条件性

对三维临界 Ising 的探针归一化场，设全部混合矩沿正格距列收敛到场律 $\mu$ 的矩。若四组实 Schwartz 测试逐点满足 $|g_i|\le f_i$，则 $\lvert D_\mu(g_1,g_2,g_3,g_4)\rvert\le D_\mu(f_1,f_2,f_3,f_4)$，其中 $D$ 为三个二点配对的和减去四点矩。

* 条件：输入是同一自由态、同一归一化探针及同一格距列的全部混合矩收敛。
* 范围：只要求相应的矩收敛。此处给出非严格比较。
* 原文：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Comparison.lean#L33-L36](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/251ca699b3173179817c55886cc976cdfac52812/research/positive-fourth-lean/output/PositiveFourth/Comparison.lean#L33-L36)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/check.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/check.json)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L18-L26](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L18-L26)

### 固定四阶亏损可沿进一步抽出的同一子列保留

`ising-fourth-deficit-subsequence-extraction` · 形式核验

对每个三维最近邻临界自由态，给定严格递增的双侧受控半径列 $N_j$。若固定选择探针的方差归一读数在每个格距 $1/N_j$ 上的四阶矩都比二阶矩平方的三倍至少小同一个 $d>0$，则有严格递增指标 $k$ 和一个场律 $\mu$，使格距 $1/N_{k(j)}$ 上有场律和混合矩收敛、非零 OS 极限及四个分离窗的非零连通四阶矩。

* 范围：Lean 的双侧条件为 IsBalancedSusceptibilityScale。紧性保留一致亏损，结论只覆盖 $N\circ k$。即便输入半径列选自二幂，也未证明整条二幂列收敛。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Detection.lean#L55-L76](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/080ee0e3fb34ed775e09d03e3ab15e1ccccec712/research/nonzero-qft/output/NonGaussianQFT/Detection.lean#L55-L76)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Detection.lean#L26-L36](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/080ee0e3fb34ed775e09d03e3ab15e1ccccec712/research/nonzero-qft/output/NonGaussianQFT/Detection.lean#L26-L36)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonzeroQFT/BalancedScale.lean#L26-L29](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/4876a0fe82be2d6d0e0e04db26c266b89668fdc2/research/nonzero-qft/output/NonzeroQFT/BalancedScale.lean#L26-L29)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:22:13+08:00
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L27-L34](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L27-L34)；[ising-3d-scaling-limit-lean/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d683008e423d964a39887f5196f3e331b97a923c/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39)

### 有限非负权的格点四阶亏损界

`ising-lattice-fourth-deficit` · 形式核验

在三维最近邻临界 Ising 的任一自由态中，设 $S$ 是有限站集，$f_x\ge0$，$Y=\sum_{x\in S}f_x\sigma_x$，$V=E[Y^2]$，$G$ 为二点函数。则 $V^4\le 9(\sum_{x\in S}f_x^2)^2(\sum_{x,y\in S}G(y-x)^2)(3V^2-E[Y^4])$。

* 范围：使用有限支撑与非负系数。右侧的二点平方和只取支撑中的点对。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Power.lean#L17-L18](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/080ee0e3fb34ed775e09d03e3ab15e1ccccec712/research/nonzero-qft/output/NonGaussianQFT/Power.lean#L17-L18)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Lattice.lean#L19-L31](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/080ee0e3fb34ed775e09d03e3ab15e1ccccec712/research/nonzero-qft/output/NonGaussianQFT/Lattice.lean#L19-L31)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d683008e423d964a39887f5196f3e331b97a923c/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L27-L34](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L27-L34)

### 原格选列尾部的固定测试正亏损

`ising-positive-deficit-tail` · 形式核验 · 条件性

在已有逐正窗严格四阶极限的三维临界 Ising 选列上，固定一个非负非零实 Schwartz 测试 $f$，记格点归一化读数为 $X_j(f)$。存在 $d>0$，使所有充分大的 $j$ 满足 $3E[X_j(f)^2]^2-E[X_j(f)^4]>d$。

* 条件：需同一选列、同一探针下的 PositiveFourthLimit。
* 范围：下界和起始指标都可依赖测试函数。
* 原文：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L89-L92](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/90bf29fe63ea8bdc8c07896cf9082d7ee2d4be45/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L89-L92)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/check.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/check.json)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L18-L26](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L18-L26)

### 任意归一化探针下的非高斯边缘

`ising-probe-nongaussian-marginal` · 形式核验

给定三维最近邻临界 Ising 的一个自由态和任意一个非负非零实 Schwartz 归一化探针，存在一列趋零正格距，使方差归一化磁化场收敛到具有非高斯实 Schwartz 边缘的场律。

* 范围：该辅助声明中，见证非高斯的测试可与归一化探针不同。正窗加强另给出同一子列上逐窗的严格结论。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Challenge.lean#L30-L31](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/5244de2efbf3e4caeef8c6daf0e4a3d85ba15c59/research/nonzero-qft/output/NonGaussianQFT/Challenge.lean#L30-L31)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d683008e423d964a39887f5196f3e331b97a923c/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/comparator-marginal.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/a03f078767e5f27b2f11f2cf99833b1e134cccca/research/positive-fourth-lean/work/verification/comparator-marginal.json)

### 同一组半径兼容所有正归一化探针

`ising-same-radii-all-probes` · 形式核验

对于每个三维最近邻临界 Ising 自由态，存在一组严格递增的整数半径和一个按指定探针方差归一化的极限场。对任何非负非零实 Schwartz 探针，都可在同一组半径上按新探针归一化，极限为原场乘仅依赖探针的正常数。全部混合矩收敛、逐窗严格负四阶累积量和分离见证均保留。

* 范围：不同探针共用这一选列。这没有比较两组不同半径列。
* 原文：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L103-L106](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/90bf29fe63ea8bdc8c07896cf9082d7ee2d4be45/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L103-L106)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Unit.lean#L64-L67](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/767d9b3dcc5146ba8f0149370e6fea668792796c/research/positive-fourth-lean/output/PositiveFourth/Unit.lean#L64-L67)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/check.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/check.json)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L18-L26](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L18-L26)

### 命题 B 的同一子列分离四阶见证

`ising-separated-fourth-tangent` · 形式核验

三维最近邻临界 Ising 对每个临界自由态都可选取严格递增的正整数半径列。取倒数为格距，在同一子列得到非零 OS 场及混合矩收敛，并有四个紧支撑实 Schwartz 测试，闭支撑两两不交，联合四阶连通矩非零。

* 范围：命题 B 的目标是存在性。逐个临界自由态的入口保留具体半径列，未断言任意子列的极限相同。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Challenge.lean#L16-L17](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/5244de2efbf3e4caeef8c6daf0e4a3d85ba15c59/research/nonzero-qft/output/NonGaussianQFT/Challenge.lean#L16-L17)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Challenge.lean#L21-L22](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/5244de2efbf3e4caeef8c6daf0e4a3d85ba15c59/research/nonzero-qft/output/NonGaussianQFT/Challenge.lean#L21-L22)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d683008e423d964a39887f5196f3e331b97a923c/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/comparator-b.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/4ae84b15ee244a59f2ddd235b2b45df61b73b431/research/positive-fourth-lean/work/verification/comparator-b.json)

### 四个分离非负窗的严格负连通矩

`ising-separated-positive-witness` · 形式核验

三维最近邻临界 Ising 的每个自由态都有一条方差归一化收敛子列。在其非零 OS 极限场上，存在四个非负紧支撑实 Schwartz 窗，闭支撑两两不交，联合四阶连通矩严格为负。

* 范围：存在一组这样的分离窗。任意四个不同正窗、任意子列极限上的严格性不在这一声明内。
* 原文：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth.lean#L18-L32](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/90bf29fe63ea8bdc8c07896cf9082d7ee2d4be45/research/positive-fourth-lean/output/PositiveFourth.lean#L18-L32)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Separation.lean#L31-L32](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/767d9b3dcc5146ba8f0149370e6fea668792796c/research/positive-fourth-lean/output/PositiveFourth/Separation.lean#L31-L32)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/check.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/check.json)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L18-L26](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L18-L26)

### 小窗二阶矩与四阶亏损的统一比较

`ising-small-window-deficit` · 形式核验 · 条件性

在按固定探针归一化的三维临界 Ising 子列极限 $X$ 上，若该子列同时保留分离四阶见证和选列二点平方和界，则存在统一的 $M>0$。对任意非零、非负、至多为一的紧支撑实 Schwartz 窗 $p$，若非零集直径至多为一，记 $V=E[X(p)^2]$，则 $V>0$ 且 $V^4\le M(3V^2-E[X(p)^4])$。

* 条件：沿同一半径列满足 FourthTangent 与 BubbleScales。
* 范围：常数对这类窗统一，二阶矩可随窗变小。
* 原文：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Limit.lean#L20-L24](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/016dbde57398e3db9daa685b9c8394a4e93a15dc/research/positive-fourth-lean/output/PositiveFourth/Limit.lean#L20-L24)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Window.lean#L17-L20](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/016dbde57398e3db9daa685b9c8394a4e93a15dc/research/positive-fourth-lean/output/PositiveFourth/Window.lean#L17-L20)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/README.md#L13-L21](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/README.md#L13-L21)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/check.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/check.json)

### 同一子列对每个非负非零窗严格非高斯

`ising-strict-fourth-all-positive` · 形式核验

对三维最近邻临界 Ising 的每个自由态，可先选一列严格递增的正整数半径，再取倒数为格距。按指定探针归一化后，磁化场及全部混合矩沿同一列收敛到非零 OS 场 $X$。对每个非负非零实 Schwartz 测试 $f$ 都有 $E[X(f)^4]-3E[X(f)^2]^2<0$，该边缘不服从任何实高斯律。

* 范围：先选子列再量化测试。没有对所有窗统一的正缺口要求，也没有证明全格距收敛。
* 原文：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth.lean#L18-L32](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/90bf29fe63ea8bdc8c07896cf9082d7ee2d4be45/research/positive-fourth-lean/output/PositiveFourth.lean#L18-L32)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L78-L80](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/90bf29fe63ea8bdc8c07896cf9082d7ee2d4be45/research/positive-fourth-lean/output/PositiveFourth/Common.lean#L78-L80)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/check.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/674038c7eb437a302ab24b9cb812e8ced71d308e/research/positive-fourth-lean/work/verification/check.json)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L18-L26](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L18-L26)

### 任意方向远移下的多项式聚类

`ising-subsequence-polynomial-cluster` · 形式核验 · 条件性

对三维最近邻临界 Ising 的选列极限场，取两组有限个实 Schwartz 测试。第二组共同平移到无穷远时，两组磁化读数各自乘积的协方差趋于零，平移方向可以改变。

* 条件：同一选列满足 FourthTangent 及 SelectedPointwiseDecay。
* 范围：不要求两组测试紧支撑。该结果适用于保留相应远距控制的子列。
* 原文：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Clustering.lean#L23-L25](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/a044eebe40e6a3284e1062a46d5651ad9d8391ad/research/atlas-tangent-lean/output/AtlasTangent/Clustering.lean#L23-L25)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Clustering.lean#L47-L48](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/a044eebe40e6a3284e1062a46d5651ad9d8391ad/research/atlas-tangent-lean/output/AtlasTangent/Clustering.lean#L47-L48)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/lean.txt#L169-L187](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d5f1edfaf7f0609d1d30dbea24e3fb0f46e988dc/research/atlas-tangent-lean/work/verification/lean.txt#L169-L187)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/comparator-89.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/bb0f3b346b57d77e0f91631c1a2dd5c1836c8573/research/atlas-tangent-lean/work/verification/comparator-89.json)

### 逐端选共同点权的首二矩四点证书至多为 χ²/(R³B)

`common-point-weight-certificate-ceiling` · 已排除的路线 · 候选 · 条件性

在原临界态取 $f_x=\varphi(x/R)$（$\varphi\ge0$ 光滑紧支、在一枚立方上有正下界），$V=\operatorname{Var}\sum_xf_x\sigma_x$，$\chi_R=\sum_{Q_R}G$，$B_R=\sum_{Q_R}G^2$。对每组有序四端 $a$，令 $\mathcal L(a)$ 为首碰换源下界 $T(w)^2/(\sqrt{D_\pi(w)}+\sqrt{D_{\pi'}(w)})^2$ 在一切非负有限支撑共同点权 $w$（可看完四端再选、支撑遍及全格）与一切两种不同配对 $\pi\ne\pi'$ 上的上确界，$S_R=V^{-2}\sum_a(\prod_if_{a_i})\mathcal L(a)$。则对所有充分大 $R$ 有 $c_\varphi\chi_R^2/(R^3B_R)\le S_R\le C_\varphi\chi_R^2/(R^3B_R)$，无需两点正则变化，包括碰撞、任意速率的融合及窗外共同点。把图式二访和换成两条各补一份真空的磁根的真实二访矩只改变固定因子。若 $q(r)\asymp r^{-3/2}(\log r)^a$（$a>0$）则 $S_R\asymp1/\log R$，对一般慢变平方泡 $S_R\to0$。

* 条件：以 ising-model-cache 的平台估计 (7)（marginal-contact-scale.md）、原格立方平方泡容量估计（critical-flux-feedback.md）及删簇与真实二访等式（current-encounter.md）为输入。
* 范围：只是这类首、二矩（二访）证书能取得的上限，不是对真实 $-\kappa_4(M)/V^2$ 的上界，真实缺口可以更大。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/capacity.md#给每组外端分别选取共同点权重的极限](https://github.com/ACACIA0047/research-atlas-cache/blob/bbd139df4a73d7461fafedbc2e411e5bea9efb48/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/capacity.md#给每组外端分别选取共同点权重的极限)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/capacity.md#真实的二访矩](https://github.com/ACACIA0047/research-atlas-cache/blob/bbd139df4a73d7461fafedbc2e411e5bea9efb48/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/capacity.md#真实的二访矩)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:23:22+08:00

### The dense boundary-cluster sprinkling criterion has vanishing original mass

`dense-sprinkling-original-mass-vanishes` · 已排除的路线 · 候选 · 条件性

Let $\mathcal H$ be the full two-current support of the original critical four-source law, $h_R$ the mean two-point function, $A_R=R^{3/2}h_R$ and $\mathcal L_R=1+\log_+(R/A_R^2)$. For any physical subgraph $\omega\subseteq\mathcal H$ coupled with the source law, the event that boundary clusters in $Q_{8L}$, $L\asymp R$, visit every box of radius $\ell$ (the density premise of the supercritical double-current uniqueness criterion) has probability at most $C\ell^2A_R^2\mathcal L_R/R$. At bounded square-marginal height and $\ell=o(\log R)$ this tends to zero; a dense-cloud event of probability at least $\delta>0$ would force $\ell\ge c\sqrt{\delta R/(A_R^2\mathcal L_R)}$, of order $\sqrt{R/\log R}$, outside the sublogarithmic regime of that criterion. The bound holds before conditioning, so retaining only this event certifies at most its vanishing mass.

* 条件：On the inherited square-marginal scale sequence, using the full-union envelope $P_{\rm src}(x\leftrightarrow y\text{ in }\mathcal H)\le[G_c(x-y)+Ch_R]^2$ with the endpoint normalizers retained.
* 范围：Excludes this specific dense-cloud implementation on the stated height branch; it does not show that true joining vanishes or that all sprinkling arguments fail, since sparse suitable contacts can suffice.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/critical-bond-cost.md#5-what-dense-cloud-sprinkling-would-actually-pay](https://github.com/ACACIA0047/research-atlas-cache/blob/9878d22b489ecca25c81b71e4a26360b0776c570/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/critical-bond-cost.md#5-what-dense-cloud-sprinkling-would-actually-pay)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### 双真空四站同簇率的 Hamilton 圈双侧界

`double-vacuum-four-site-cycle-bounds` · 候选 · 条件性

在任意有限零场铁磁 Ising 图上，$G_{ij}=\langle\sigma_i\sigma_j\rangle$，$P_{00}$ 为两份独立无源整数电流并图之律。对四个标记，$C_1,C_2,C_3$ 为三种 Wick 配对的二点乘积，$W=\sum_iC_i$，$u=-U_4$，$P_4$ 为四站同簇概率，$\Gamma_4=2\sum_{i<j}C_iC_j$。则 $P_4\ge\max_{i<j}C_iC_j$，常数 1 在自由树上达到；并且逐构形 $\tfrac54u^2\le\Gamma_4-P_4\le\tfrac32Wu-u^2$，Hamilton 圈前的上界系数 2 与圈亏损的二次系数 5/4 都最优。由此在两点均与 $h$ 同阶的四个分离窗上，以 $h^4$ 归一的平均圈亏损有正下界当且仅当以 $h^2$ 归一的平均磁四点亏损有正下界。另外双真空中任意两项指定的二站连接事件正相关：$E\,\mathbf 1_{a\leftrightarrow b}\mathbf 1_{c\leftrightarrow d}\ge G_{ab}^2G_{cd}^2$。

* 条件：下界用已发表的 Duminil-Copin–Lis–Qian 源单调性。上界与最优系数以 ising-model-cache 的双标删簇等式与两对分簇权（vacuum-loop-occupation.md、poisson-loop-contact.md）及四站 Hamilton 圈上界（vacuum-magnetic-angle.md）为输入。
* 范围：有限图逐构形不等式，经自由耗尽用于无限态；本身不含临界尺度估计。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/vacuum-cycle.md#双真空四站同簇的-hamilton-圈下界](https://github.com/ACACIA0047/research-atlas-cache/blob/c5da6625843b443dae72eb1fb8197ebf89650b2c/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/vacuum-cycle.md#双真空四站同簇的-hamilton-圈下界)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/vacuum-cycle.md#两个配对机会的真实二访](https://github.com/ACACIA0047/research-atlas-cache/blob/c5da6625843b443dae72eb1fb8197ebf89650b2c/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/vacuum-cycle.md#两个配对机会的真实二访)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/cycle-deficit.md#双真空四站圈的精确系数与六个磁窗](https://github.com/ACACIA0047/research-atlas-cache/blob/79f7eecce32f87862852ee0f0070ad3ecd3524b6/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/cycle-deficit.md#双真空四站圈的精确系数与六个磁窗)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:23:22+08:00

### A remote energy response forces native-backbone traversal; sharp excursion exponents

`energy-response-forces-native-traversal` · 候选 · 条件性

In any finite free graph with positive couplings, for the sourced current whose sources are the endpoints of a bond $e$ and its native backbone $\gamma$ read with any priority order, $0\le\operatorname{Cov}(E_e,E_f)=\partial_{J_f}G_e\le c_\beta\,G_e\,\Pr(f\in\gamma)$ for every bond $f$, where $E_f$ is the bond energy $\sigma_i\sigma_j$, $G_e=EE_e$ and $c_\beta=\partial_J\log\tanh J$ at the coupling; so a positive remote energy response must be paid by a traversal of the native backbone. On the square-marginal branch of the critical $\mathbb Z^3$ model this gives, at all radii and uniformly in the priority prescription: the native trail of the $0,e_1$ current reaches $\partial Q_D(0)$ before arriving at $e_1$ with probability $D^{-3/2+o(1)}$; for fixed sources $a,v$ with $|a-v|_\infty=t=D^{\alpha+o(1)}$, $0\le\alpha<1$, it reaches $\partial Q_D(a)$ with probability $(t/D)^{3/2}D^{o(1)}$; and for any prescribed bond $h$ at $x$ in any direction, $r^{-o(1)}G(a,x)G(v,x)/G(a,v)\le P^{a,v}(h\in\Gamma)\le C\,G(a,x)G(v,x)/G(a,v)$ with $r=\min(|a-x|_\infty,|v-x|_\infty)$.

* 条件：The finite-graph inequality has no further premise. The exponent statements assume the square-marginal branch $G(z)=(1+|z|)^{-3/2+o(1)}$ and use the upstream critical thermal-shell estimate and the fixed axial bond-energy estimate of ising-model-cache (critical-energy-correlation.md).
* 范围：The endpoints are prescribed sources. A middle piece cut from a macroscopic four-source trajectory has an additional past and terminal continuation that are not covered.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/energy-native-excursion.md#the-energy-derivative-forces-the-native-trail-to-cross-a-remote-bond](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/energy-native-excursion.md#the-energy-derivative-forces-the-native-trail-to-cross-a-remote-bond)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/energy-native-excursion.md#the-excursion-probability-for-two-neighboring-sources](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/energy-native-excursion.md#the-excursion-probability-for-two-neighboring-sources)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/energy-native-excursion.md#moving-one-endpoint-while-the-other-three-stay-far-away](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/energy-native-excursion.md#moving-one-endpoint-while-the-other-three-stay-far-away)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/energy-native-excursion.md#arbitrary-target-direction-and-magnetic-triangle](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/energy-native-excursion.md#arbitrary-target-direction-and-magnetic-triangle)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### 混合不同场律不会自动保留四阶累积量的负号

`field-mixture-cumulant-obstruction` · 已排除的路线 · 候选

对由指标 $i$ 混合的中心化场律，单窗读数 $Y$ 的四阶累积量满足 $\kappa_4(Y)=\mathbb E_i\kappa_{4,i}(Y)+3\operatorname{Var}_i(\mathbb E_iY^2)$。两份聚类场律的同一局部二点值若不同，远移并复制这对测试后，混合律的连通四点趋于该二点值的正方差。

* 范围：前式只需条件中心化与有限四阶矩。后式取两份场律的非平凡混合并假定相应的分离聚类。改变尺度时另选场律还须满足同一原格的兼容性，未构成 Ising 唯一性的反例。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/check.md#L5-L18](https://github.com/ACACIA0047/research-atlas-cache/blob/a47b707a1e0ed654d930c4bf98745a0d592beec3/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/check.md#L5-L18)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:11:16+08:00

### 高温磁化差分首次下降的场强定位

`first-decrease-field-location` · 候选 · 条件性

固定 $\beta<\beta_c$，$t=\beta_c-\beta$，$f(h)=m_\beta(h)/h$，$\Delta(h)=f(h)-f(2h)$，$Q(h)=\Delta(2h)/\Delta(h)$，$H_q=\inf\{h>0:Q(h)\le q\}$，$H_1$ 为差分首次不增的场强；记号 $A,h_0,g,D,D_6$ 同三场比值判据。恒有 $1/2\le Q\le4$（Lee–Yang 与 GHS），$Q(0+)=4$，$Q(+\infty)=1/2$。在 $p_*=3/2$ 分支上，对每个固定 $2^{-2/3}<q<4$ 有 $H_q=t^{3/2+o(1)}$；无任何指数假设时 $H_1/h_0\le2^{1+C/A}$，于是 $\liminf H_1/h_0<\infty$ 与 $\limsup A>0$ 等价，足以推出临界非高斯子列。若 $q_c(n)\asymp n^{-3/2}(\log n)^a$，则每个充分近临界的高温态都有 $H_1/h_0\le C(\log r)^{18a+3}$，足够长的倍增场段中至少 $2/3-o(1)$ 的步满足 $\Delta(2h)\le\Delta(h)$，非线性区内比值的几何平均趋于 $2^{-2/3}$。在单个确定场 $h_b=\sqrt{6\chi/D}$ 上 $4-Q(h_b)\ge c/(1+\chi D_6/D^2)\ge c'\sqrt g/\ell(g)^{3/2}$。

* 条件：主要结论以 $p_*=3/2$ 分支（或正则对数振幅）为前提；用三场比值判据与六点估计，以及 ising-model-cache 的零动量反泡图高温极限（marked-arm-recoloring.md）。
* 范围：未把首次下降压到 $h_0$ 的固定倍数；$h_b/h_0=\sqrt{6/A}$ 在 $A\to0$ 时发散，$h_b$ 上的常数不能直接传回临界分离四点。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/response-crossover.md#高温磁化差分首次下降的场强](https://github.com/ACACIA0047/research-atlas-cache/blob/9791db76c632ae58019b17da943d5e9fc67d48d8/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/response-crossover.md#高温磁化差分首次下降的场强)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/response-crossover.md#首次下降与匹配场](https://github.com/ACACIA0047/research-atlas-cache/blob/9791db76c632ae58019b17da943d5e9fc67d48d8/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/response-crossover.md#首次下降与匹配场)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/response-crossover.md#在由四阶响应确定的单个场强上](https://github.com/ACACIA0047/research-atlas-cache/blob/9791db76c632ae58019b17da943d5e9fc67d48d8/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/response-crossover.md#在由四阶响应确定的单个场强上)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:25:10+08:00

### 同一尺度列上四枚确定自旋的逆对数四阶缺口

`four-source-common-scale-inverse-log-deficit` · 候选 · 条件性

在三维最近邻 Ising 精确临界、零场、无限体积自由态中，记 $G$ 为二点函数，$Q_s=[-s,s]^3\cap\mathbb Z^3$，$h_s=|Q_s|^{-1}\sum_{z\in Q_s}G(z)$ 为盒内平均二点，$U(a,b,c,d)$ 为四个自旋的联合四阶累积量（四点矩减三个 Wick 配对积），距离用最大范数。存在一条无界二幂尺度列 $R$ 及常数 $c>0$，使对该列每个尺度、每个平移 $u$、每组 $a,b,c,d\in u+Q_{R/64}$（允许重合）都有 $-U(a,b,c,d)\ge c\,h_R^2/\log R$。若四点两两相距至少 $\delta R$，三个 Wick 配对之和 $W$ 与 $h_R^2$ 一致可比，故 $-U/W\ge c_\delta/\log R$；这条子列与 $\delta$ 及四点位置无关。把四点分别放进四个预定的、满足这一几何的光滑正窗积分，四个分离探针在原宽窗方差归一下的混合四阶缺口也至少 $c/\log R$。

* 条件：以 ising-model-cache 的有限图四端首碰换源不等式 (14)（critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md）为输入，原稿称之为仓内既有结果；其余只用 MMS 二点比较与 Duminil-Copin–Panis 的三维临界泡图下界。
* 范围：只在一条无界二幂子列上成立，不是每个大尺度；缺口为逆对数阶，不给尺度无关的常数下界，单独不推出非高斯子列。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/four-point.md#共同尺度的结论](https://github.com/ACACIA0047/research-atlas-cache/blob/bbd139df4a73d7461fafedbc2e411e5bea9efb48/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/four-point.md#共同尺度的结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/four-point.md#选尺及证明](https://github.com/ACACIA0047/research-atlas-cache/blob/bbd139df4a73d7461fafedbc2e411e5bea9efb48/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/four-point.md#选尺及证明)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/ATTEMPT.md#前期结果](https://github.com/ACACIA0047/research-atlas-cache/blob/4bdc97e061e55387277a3bdd49b52fe922ba1d9e/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/ATTEMPT.md#前期结果)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:23:22+08:00

### 跨四窗的真空大簇及清除它对远端磁关联的损失

`four-window-cluster-removal-loss` · 候选 · 条件性

在四窗共同尺度上取四个边长为 $R$ 小固定倍数、两两相距至少 $\delta R$ 的格盒 $W_i$，$N=R^3$，$\chi=\chi_R=\sum_{Q_R}G$，$h=\chi/N$。原双真空中以至少 $c$ 的概率有同一分量在四个 $W_i$ 各含至少 $c\chi$ 站；均匀取 $b\in W_1$，令 $H_b$ 为 $b$ 的双真空簇 $C_b$ 满足此质量条件，则 $\Pr(H_b)\asymp h$。若全部子列高斯，清除 $C_b$ 后另一宏观源点的相对磁势损失须在 $H_b$ 条件下按平方均值趋零：$d_{f}=-\kappa_4(M_f)/V_f^2\ge c'E[((F(a)-(G_{H-C_b}f)(a))/F(a))^2\mid H_b]$，$F=Gf$，$G_{H-C_b}$ 为删去 $C_b$ 后的二点，$a$ 在第五窗均匀。另一方向，在剩余平方边际 $q(r)=r^{-3/2+o(1)}$ 上，令 $B=1+\sum_{Q_{CR}}G^2$、$e_R=(\chi^2/N)/[B^2(1+\log B)^2]=R^{-o(1)}$：只删 $T=C_b\cap W_2$，在与前四窗宏观分离的两窗放非零非负光滑磁源 $f,g$，$V=G(f,g)$，则 $\Pr((V-G_{H-T}(f,g))/V<te_R\mid H_b)\le C_1\exp(-c_1t^{-1/4})$（$0<t\le1$），两磁端彼此及到删集都至少相距 $\delta R$；这份损失按原双标记权线性付回四个彼此分离窗的四点，$E_{b,x}[-\kappa_4(\sigma_b,\sigma_x,M_f,M_g)]/(hV)\ge c'e_R$（$x$ 在 $W_3$ 均匀）。同窗版本中清除整簇对 $G(g,g)$ 的相对损失以正条件概率至少 $ce_R$，且可只计离整簇至少 $R^\theta$（$\theta<3/4$）、彼此相距至少 $R^\gamma$（$\gamma<1$）的端点对。

* 条件：第二部分设剩余平方边际 $q(r)=r^{-3/2+o(1)}$（分支前提）。以 ising-model-cache 的下列仓内推导为输入：三、四、八站圈估计与簇质量截断（vacuum-multiple-disk.md），原二点与非负 Yukawa 质量混合径向核的定量比较 $G(x)=K(|x|_2)+O_\xi(|x|^{-2+\xi})$（lattice-magnetic-markov-reference.md），有限图双标换源与两色首次命中式（local-thermal-bridge.md），独立骨架与一簇的命中上界（first-backbone-meeting.md），深平台逐键热导（magnetic-thermal-window.md），全阶访问链（conditional-arc-scale.md），一单位桥等式与均匀削键（layer-hole-supply.md）。共同尺度列来自 four-point.md（依赖首碰换源不等式 (14)）。
* 范围：只在共同尺度列上。$e_R$ 可趋零，例如 $q\asymp r^{-3/2}(\log r)^a$ 时为 $(\log R)^{-2a-2}(\log\log R)^{-2}$ 量级；推出非高斯子列仍需尺度一致的正损失。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/vacuum-cycle.md#四个宏观体窗中的同一枚真空簇](https://github.com/ACACIA0047/research-atlas-cache/blob/c5da6625843b443dae72eb1fb8197ebf89650b2c/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/vacuum-cycle.md#四个宏观体窗中的同一枚真空簇)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/remote-hole.md#只删中间窗内的簇测量两个远窗之间的磁关联](https://github.com/ACACIA0047/research-atlas-cache/blob/4bdc97e061e55387277a3bdd49b52fe922ba1d9e/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/remote-hole.md#只删中间窗内的簇测量两个远窗之间的磁关联)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/remote-hole.md#把桥的响应付给四个分离的原磁端](https://github.com/ACACIA0047/research-atlas-cache/blob/4bdc97e061e55387277a3bdd49b52fe922ba1d9e/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/remote-hole.md#把桥的响应付给四个分离的原磁端)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/cluster-hole.md#清除四窗大簇造成的远端磁响应损失](https://github.com/ACACIA0047/research-atlas-cache/blob/79f7eecce32f87862852ee0f0070ad3ecd3524b6/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/cluster-hole.md#清除四窗大簇造成的远端磁响应损失)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:23:22+08:00

### 冻结两条磁根后长端口二矩证书至多 J_R/B_s

`frozen-root-port-second-moment-ceiling` · 已排除的路线 · 候选 · 条件性

按普通宽窗 $f_R(x)=f(x/R)$ 与原二点权抽端，取两份独立有源电流的完整本色根 $P,Q$，工作窗 $W=Q_{MR}$，$J_R=\chi_R^2/R^3$，$B_l=\sum_{Q_l}G^2$。冻结 $P,Q$ 后，对 $a\in P\cap W$、$b\in Q\cap W$、$|a-b|_\infty\ge s$ 的任意非负端口权 $w_{ab}$（可看完两根再选），令 $X_w=\sum w_{ab}\mathbf 1_{a\leftrightarrow b}$ 在一份独立双真空中计数，$\mathcal P_s=\sup_w(EX_w)^2/EX_w^2$。则对 $1\le s\le2MR$ 有 $E_{P,Q}\mathcal P_s\le C_MJ_R/B_s$，$s=\delta R$ 时更有 $E\mathcal P_s\le C_{\delta,M}(J_R/B_R)^2$；在 $B_s\gg J_R$ 的范围单靠长端口的确定非负选权及真实双真空二访留不下常数。另一方面，两根各取每站质量至多 $1/n$ 的荷（成功概率 $p$，$m=n^2/R^3$）时，平滑位移的真实二矩 $\mathcal F_R(r)\ge c_M(B_R/J_R)[p^2-C_M(J_R/B_R)B_{Cr}/m]_+^2$；在平方边际 $p\ge p_0$、$m\to\infty$ 时对 $r\le\min(R,m^A)$ 它发散，故必须直接保留实际近遇的概率份额。

* 条件：以 ising-model-cache 的本色根容量真空覆盖估计 (1)–(3)（reflected-root-contact.md）、原位移谱判据与两访预算 (14)–(15)（root-translation-volume.md）、增广磁根真实两访 (1)–(2)（current-encounter.md）及本单元 vacuum-cycle.md 的四站同簇下界为输入；发散结论另设平方边际 $q(r)=r^{-3/2+o(1)}$。
* 范围：只约束二矩给出的成功率下界；一次实际成功的概率仍可能高得多。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/pair-moment.md#冻结两枚原磁根后哪些二矩仍支付整个平方泡](https://github.com/ACACIA0047/research-atlas-cache/blob/c5da6625843b443dae72eb1fb8197ebf89650b2c/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/pair-moment.md#冻结两枚原磁根后哪些二矩仍支付整个平方泡)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/pair-moment.md#两根的平滑位移二矩本身有发散下界](https://github.com/ACACIA0047/research-atlas-cache/blob/c5da6625843b443dae72eb1fb8197ebf89650b2c/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/pair-moment.md#两根的平滑位移二矩本身有发散下界)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:23:22+08:00

### 融合近对的四点对四窗归一缺口贡献趋零

`fused-near-pair-window-contribution-vanishes` · 已排除的路线 · 候选 · 条件性

任取四个非负权 $f_i$，支于 $Q_{CR}$，可随 $R$ 改变并集中在个别格点，记 $V_i=f_i^{\mathsf T}Gf_i$，$\chi_l=\sum_{Q_l}G$，$E_s$ 为 $|a-b|\le s$ 且四条交叉端距都至少 $\delta R$ 的四端构形。则在每个尺度上，原四阶累积量 $-U$ 在 $E_s$ 上按 $f_1(a)f_2(b)f_3(c)f_4(d)$ 加权之和除以 $\sqrt{V_1V_2V_3V_4}$，介于 0 与 $C_{\delta,C}(\chi_R/R^3)(s^3/\chi_s)\le C_{\delta,C}\,s/R$ 之间。因此即使用随尺度集中的任意非负线性磁探针，单靠 $s=o(R)$ 的融合四元组，按四窗各自标准差归一的贡献仍趋零，这条路线不能给常数缺口。在融合估计的共同尺度列上，固定分离几何内这一受限贡献的上确界 $F_R(s)$ 满足 $c_\delta\frac{h_R}{h_s}\frac{1+\log(R/s)}{1+\log R}\le F_R(s)\le C_\delta\frac{h_R}{h_s}$，$h_l=\chi_l/l^3$。

* 条件：上界不用仓内候选输入，只用二点能量、MMS 与 Aizenman–Duminil-Copin 滑动尺度红外界。$F_R(s)$ 的下侧依赖 ising-model-cache 的有限图四端首碰换源不等式 (14)。
* 范围：上界直接针对真实四点，不只是证书；固定宏观比例 $s/R>0$ 的真实接通率不在此限制内。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/crossover.md#尖峰磁窗能否收回近对](https://github.com/ACACIA0047/research-atlas-cache/blob/d5c0cddf17cf662d56b7a57e389f136b687e7949/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/crossover.md#尖峰磁窗能否收回近对)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:23:22+08:00

### 任意融合距离下四点缺口对交叉 Wick 权之比

`fusion-distance-crossed-wick-ratio` · 候选 · 条件性

记号同上。取 $a,b,c,d$ 在同一个平移的 $Q_{R/64}$ 中，$c,d$ 到 $\{a,b\}$ 的距离都至少 $\delta R$（$c,d$ 之间不限），$s=1\vee|a-b|_\infty$，$W_\times=G(a,c)G(b,d)+G(a,d)G(b,c)$ 为两种交叉 Wick 积之和。存在一条与 $\delta$、四端及 $s$ 都无关的无界二幂尺度列，在其上同时有 $-U(a,b,c,d)/W_\times\ge c_\delta\,(1+\log(R/s))/(1+\log R)$，$s$ 可随尺度任意变化；由换源恒等式 $-U=2G(a,c)G(b,d)P_{ac|bd}$，两种交叉配对下两份原有源电流的四端同通率有同一下界。特别对固定 $0<\theta<1$ 与 $|a-b|\le R^\theta$，比值有只依赖 $\delta,\theta$ 的常数下界（较早的 fusion 稿另在一条列上给 $c_\delta(1-\theta^{1/4})$）；固定宏观近远比时只剩逆对数。若再设正则平方边际 $q(r)\asymp r^{-3/2}L(r)$（$L$ 慢变）且 $c,d$ 也相距至少 $\delta R$，则按四端分别优化共同点权所得的首碰下界 $\mathcal L$ 在每个充分大尺度满足 $\mathcal L/W_\times\asymp_\delta S_{k,n}/A_n$，其中 $s_j=2^{3j}q(2^j)^2$，$S_{k,n}=\sum_{j=k}^ns_j$，$A_n=S_{0,n}$，$n=\lfloor\log_2R\rfloor$，$k=\lfloor\log_2s\rfloor$。

* 条件：以 ising-model-cache 的有限图四端首碰换源不等式 (14) 为输入。最优性部分另设二点为正则平方边际 $q(r)\asymp r^{-3/2}L(r)$，此前提未证。
* 范围：下界只在一条共同二幂尺度列上。近对 $|a-b|\le R^\theta$ 的构形在原宏观窗的交叉 Wick 权中只占 $O_\delta(R^{-3(1-\theta)})$，积分后不给整窗常数缺口。最优性只约束这一共同点权方法。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/crossover.md#同一条尺度列上的任意融合距离](https://github.com/ACACIA0047/research-atlas-cache/blob/d5c0cddf17cf662d56b7a57e389f136b687e7949/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/crossover.md#同一条尺度列上的任意融合距离)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/crossover.md#正则平方边际下的最优下界](https://github.com/ACACIA0047/research-atlas-cache/blob/d5c0cddf17cf662d56b7a57e389f136b687e7949/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/crossover.md#正则平方边际下的最优下界)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/fusion.md#固定幂融合距离上的原电流接通](https://github.com/ACACIA0047/research-atlas-cache/blob/bbd139df4a73d7461fafedbc2e411e5bea9efb48/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/fusion.md#固定幂融合距离上的原电流接通)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:23:22+08:00

### 正则对数分支上方差减半处的泡图损失与逆对数四点

`half-variance-bubble-loss-inverse-log` · 候选 · 条件性

设 $q_c(r)\asymp r^{-3/2}(\log r)^a$，$a\ge0$，$\ell=\log R$，按 $V_{\beta_R}(R)=\theta V_c(R)$ 选温，$t_R=\beta_c-\beta_R$。则 $cR^{-3/2}\ell^{-a-1}\le t_R\le CR^{-3/2}\ell^{a+1}$（下界后改进为 $t_R\gtrsim R^{-3/2}\ell^{-a}/\log\ell$），$\sup_x(G_c-G_{\beta_R})(x)\le CR^{-3/2}\ell^{3a+2}$；半径 $R$ 内平方二点和的实际损失比例 $1-\sum_{Q_R}G_{\beta_R}^2/B_c(R)$ 夹在 $c_\theta/\log R$ 与 $C_\theta\log\log R/\log R$ 之间；单盒四源首碰估计给所有充分大 $R$ 的 $b_{\beta_R}(R)\ge c_{\theta,w,a}/\log R$。在选温态取 $h=(\log R)^{1/4}/\sqrt{V_{\beta_R}(R)}$，真实均匀场的磁化率损失 $\chi_{\beta_R}-m_{\beta_R}(h)/h\ge c\,u_R/\sqrt{\log R}$，$u_R=\sum_{Q_R}G_c$。

* 条件：除最后一式外均设正则对数振幅 $q_c(r)\asymp r^{-3/2}(\log r)^a$，此前提未证。四点下界与磁化读数以 ising-model-cache 的有限图首碰换源不等式 (14)（marked-arm-recoloring.md）为输入。
* 范围：只给逆对数阶，说明该单盒四源检验在选温曲线上为何丢一个对数，不给常数缺口。磁化率损失式在一般情形只在 thermal-four-point 的无穷多个二幂尺度上成立，正则对数分支下对所有充分大 $R$ 成立；除以 $\chi_{\beta_R}$ 后仍可趋零。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/ATTEMPT.md#方差减半后的实际泡图](https://github.com/ACACIA0047/research-atlas-cache/blob/9791db76c632ae58019b17da943d5e9fc67d48d8/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/ATTEMPT.md#方差减半后的实际泡图)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md#方差减半温度上的磁化读数](https://github.com/ACACIA0047/research-atlas-cache/blob/d6108c5457459b6488c6ec80eb115a2bed94401a/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md#方差减半温度上的磁化读数)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:25:10+08:00

### 高温零动量四点振幅为正即给临界非高斯子列

`high-temperature-zero-momentum-amplitude-criterion` · 候选 · 条件性

对 $\beta<\beta_c$ 的无限自由态，$\xi$ 为轴向指数相关长度，$r=\lceil\xi\rceil\ge2$，$\chi=\sum G_\beta$，$u_r=\sum_{Q_r}G_c$，$H=-u_{4,\beta}$，$D_\beta=\sum_{x,y,z}H(0,x,y,z)=-m_\beta'''(0)$，$g_\beta=D_\beta/(r^3\chi^2)$，$A_\beta=D_\beta/(r^3u_r^2)$。对任意趋向 $\beta_c$ 的高温序列，若 $\limsup A_\beta>0$，则精确临界场有非高斯子列，并有四个固定、支撑互离的光滑探针作见证。关键是不设临界指数的尾界：四端最大距离 $s>Kr$ 或最小距离 $d<\varepsilon r$ 部分的零动量四点和至多 $(Ce^{-cK}+C(\varepsilon+1/r)^3)\,r^3\chi^2$；另有 $\chi\le Cu_r$、$0\le g_\beta\le C$。在正则对数分支，同一见证可先转到方差减半曲线再传回临界。实场读数：取 $h_\beta=\lambda\sqrt\chi/(r^{3/2}u_r)$，有 $m_\beta(h_\beta)/(h_\beta\chi)\ge1/(1+\lambda^2A_\beta/6)$；在 $A_\beta\ge\delta>0$ 的列上，对任意固定 $\lambda>0$ 有 $1-m_\beta(h_\beta)/(h_\beta\chi)\ge c_\delta\lambda^2/(1+C_\delta\lambda^2)$。故 $A_\beta\to0$ 等价于该场单位下齐次响应趋于线性。

* 条件：以 ising-model-cache 的正转移与原格长度比较 (1)（critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md）为输入；传回临界用 Camia–Jiang–Newman 单调性（勘误后的证明），得子列用仓内方差归一场紧性与矩传递。$\limsup A_\beta>0$ 本身未证。
* 范围：仅知 $g_\beta\ge c$ 时还须控制 $\chi/u_r$；沿 $\chi/u_r\to0$ 的子列 $A_\beta\to0$。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/thermal-four-point.md#从高温零动量四点取出宏观分离的部分](https://github.com/ACACIA0047/research-atlas-cache/blob/f1e61975286bc9db9723cbd94d6f5ef90560b4f0/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/thermal-four-point.md#从高温零动量四点取出宏观分离的部分)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/thermal-four-point.md#一个均匀实场的读数](https://github.com/ACACIA0047/research-atlas-cache/blob/f1e61975286bc9db9723cbd94d6f5ef90560b4f0/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/thermal-four-point.md#一个均匀实场的读数)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:25:10+08:00

### Four common sites in interlaced visit orders give a Binder criterion

`interlaced-visit-order-four-site-criterion` · 候选 · 条件性

Count sets of four distinct common sites of the two native backbones in the window $W$ (diameter bound $D$), labelled by first-visit order on red, and let $X_\times$ count those visited by blue in order $2413$ or $3142$; their six magnetic legs form the complete graph $K_4$. With $q(t)=G(te_1)$, $s_0=1$, $s_j=2^{3j}q(2^j)^2$ and $B_D=\sum_{|x|_\infty\le D}G^2$, the anchored $K_4$ diagram is comparable to $\sum_{j\le\log_2D}s_j^3$ and $EX_\times\le CJ\sum_js_j^3$, where $J=R^3h_1h_2$ comes from the two source factors; hence $EX_\times/(JB_D^3)\le C(\max_js_j/B_D)^2$. If a sequence of true source scales has $EX_\times\ge\theta JB_D^3$ for a fixed $\theta>0$, then along unbounded radii $t\le D$ a fixed broad positive probe has normalized fourth-cumulant deficit $d_t(F)\ge c_F\sqrt\theta$, giving a non-Gaussian subsequential limit. Identical visit orders instead carry the full $B_D^3$, so ordinary fourth moments of contact counts do not suffice.

* 条件：Uses the fixed-probe inverse-bubble inequality (2) of ising-model-cache (bubble-four-point-bound.md) to convert the pattern count into a Binder deficit.
* 范围：A sufficient condition only. The required supply of interlaced quadruples has not been established in the critical lattice experiment; the radii found may be smaller than $R$.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/native-order-affinity.md#four-common-sites-in-incompatible-visit-orders](https://github.com/ACACIA0047/research-atlas-cache/blob/b3e1febdf61af299efdc473f0d7005d6cd2c413e/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/native-order-affinity.md#four-common-sites-in-incompatible-visit-orders)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/ATTEMPT.md#earlier-four-visit-estimate](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/ATTEMPT.md#earlier-four-visit-estimate)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### 四阶亏损的二幂好尺度有正下密度，收敛另取子列

`ising-dyadic-gap-positive-lower-density` · 候选

三维临界零场最近邻自由态中，记 $G(x)=E[\sigma_0\sigma_x]$，$B_R=\sum_{\|x\|_\infty\le R}G(x)^2$。文稿以定理 1.1 的 $\epsilon>0$ 选取 $B_{2^{n+1}}/B_{2^n}\ge 2^\epsilon$ 的指数 $n$。这些指数有正下密度。以任意固定非负非零 Schwartz 窗的标准差归一后，每个固定的光滑非负非零紧支窗在这批尺度上的四阶累积量都有依窗而定的严格负上界。再抽一条 $R_j=2^{n_j}$ 子列，场律和全部混合矩共同收敛。

* 范围：原论文的二幂选法。正下密度只说明四阶亏损在足够多的指数上有下界，未给最终收敛子列的密度、整条二幂列或三幂列的收敛。反证幂改进时用的低记录列另有用途。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-critical-magnetic-path/work/argument.md#L7-L14](https://github.com/ACACIA0047/research-atlas-cache/blob/b70dac2fe7f9283ad3f8e57bc2a0a178a962e002/problem/0013-three-dimensional-ising-limit/attempt/20261211-critical-magnetic-path/work/argument.md#L7-L14)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-critical-magnetic-path/paper/field.tex#L14-L24](https://github.com/ACACIA0047/research-atlas-cache/blob/b70dac2fe7f9283ad3f8e57bc2a0a178a962e002/problem/0013-three-dimensional-ising-limit/attempt/20261211-critical-magnetic-path/paper/field.tex#L14-L24)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-critical-magnetic-path/paper/field.tex#L33-L37](https://github.com/ACACIA0047/research-atlas-cache/blob/b70dac2fe7f9283ad3f8e57bc2a0a178a962e002/problem/0013-three-dimensional-ising-limit/attempt/20261211-critical-magnetic-path/paper/field.tex#L33-L37)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-critical-magnetic-path/paper/statement.tex#L16-L25](https://github.com/ACACIA0047/research-atlas-cache/blob/b70dac2fe7f9283ad3f8e57bc2a0a178a962e002/problem/0013-three-dimensional-ising-limit/attempt/20261211-critical-magnetic-path/paper/statement.tex#L16-L25)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:22:13+08:00

### A long red return near one blue visit has probability at most R^(-3(β-α)/2+o(1)) if all limits are Gaussian

`long-native-return-near-blue-visit-criterion` · 候选 · 条件性

Two original independent native backbones with normalized endpoint-leg bounds $h_1,h_2$ in a source-free window $W$ of volume $O(R^3)$, and $J=R^3h_1h_2$. Let $U(t,D)$ be the event that red visits $x\in W$, later reaches distance at least $D$ from $x$ and later returns within $t$ of $x$, while blue visits within $t$ of $x$ at any time. On the square-marginal branch, $\Pr(U(t,D))\le C_\epsilon J(1+t)^{3/2+\epsilon}D^{-3/2+\epsilon}$ for $1\le t$, $D\ge100(t+1)$, $D=O(R)$; in the fixed four-window geometry with $t=R^{\alpha+o(1)}$, $D=R^{\beta+o(1)}$, $0\le\alpha<\beta\le1$, this is $R^{-3(\beta-\alpha)/2+o(1)}$. Hence a subpower lower bound for one blue approach to the mouth of a long red return, along an unbounded sequence of the stated source scales, would exclude the all-Gaussian alternative. Without any exponent hypothesis, any measured $\Pr(U(t,D))$ converts into a lower bound for the fourth-cumulant deficit $d_r(F)$ of a fixed broad positive probe at radius $r\asymp D$ (equations (E3)–(E4)).

* 条件：The exponent bound assumes the square-marginal branch and the cold-side length implication (T2); it uses the fixed-probe inverse-bubble estimate (2), (4) of ising-model-cache (critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md).
* 范围：A criterion only. The interlacements actually constructed have comparable diameters; the required lower bound for a long return is open.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/native-excursion-return.md#a-long-return-of-one-path-near-a-single-approach-by-the-other](https://github.com/ACACIA0047/research-atlas-cache/blob/ee6497458257c55b4c94dff716c640f1f3a6db11/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/native-excursion-return.md#a-long-return-of-one-path-near-a-single-approach-by-the-other)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/native-excursion-return.md#a-finite-radius-test-at-the-excursion-scale](https://github.com/ACACIA0047/research-atlas-cache/blob/ee6497458257c55b4c94dff716c640f1f3a6db11/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/native-excursion-return.md#a-finite-radius-test-at-the-excursion-scale)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### 按真实删簇损失取样的根簇在介观尺度有质量

`loss-weighted-root-cluster-mesoscopic-mass` · 候选 · 条件性

取三枚彼此宏观分离的固定站 $a,b,c$，在原双真空 $P_{00}$ 中清除 $b$ 的整簇 $C=C_b$，$\Delta=G(a,c)-G_{H-C}(a,c)$；一访恒等式给 $E_{00}\Delta=G(a,b)G(b,c)$，故可按 $dQ=\Delta/(G(a,b)G(b,c))\,dP_{00}$ 以真实损失取样。在固定幂融合的共同尺度列上，对每个固定 $0<\theta<1$ 与一切 $1\le s\le R^\theta$，$E_Q|C\cap Q_s(b)|\asymp_\theta\chi_s$ 且 $Q\{|C\cap Q_s(b)|\ge c_\theta\chi_s\}\ge c_\theta$；$X_s=\sum_{x\in Q_s(b)}G(b,x)\mathbf 1_{x\in C}$ 以至少 $c_\theta$ 的 $Q$ 概率不小于 $c_\theta B_s$，而普通双真空下 $E_{00}X_s=O(1)$。换回原律，在平方边际对任意 $\varepsilon>0$，逐端相对损失 $\Delta/G(a,c)\ge R^{-\varepsilon}$ 且簇在 $b$ 周围介观环有 $c\chi_{R^{\theta'}}$ 质量的事件有原概率至少 $c_\varepsilon\chi_R/R^3$。

* 条件：以 ising-model-cache 的有场删簇式与连通分拆（conditional-arc-scale.md 式 (2)）、cycle-deficit.md 引用的双标揭簇式，以及经 arXiv:2611.09151 勘误的有符号 Ursell 耦合单调性为输入。共同尺度列来自 fusion.md（依赖首碰换源不等式 (14)）。换回原律的部分另设平方边际 $q(r)=r^{-3/2+o(1)}$。
* 范围：质量只保证在 $R^\theta$（$\theta<1$）以内的介观环，常数依赖三个远标的固定间距；未把同一权重保到固定比例距离。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/loss-weight.md#按真实远端损失取样的根簇在什么尺度有质量](https://github.com/ACACIA0047/research-atlas-cache/blob/4bdc97e061e55387277a3bdd49b52fe922ba1d9e/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/loss-weight.md#按真实远端损失取样的根簇在什么尺度有质量)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/loss-weight.md#根附近实际积累的泡图质量](https://github.com/ACACIA0047/research-atlas-cache/blob/4bdc97e061e55387277a3bdd49b52fe922ba1d9e/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/loss-weight.md#根附近实际积累的泡图质量)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:23:22+08:00

### A single vacuum loop links both native backbones through two macroscopic windows

`macroscopic-vacuum-loop-relay` · 候选 · 条件性

Take four fixed disjoint smooth source profiles paired in the ordinary two-point source law, and two cubes $A,B$ of radius $\lfloor R/20\rfloor$ centred at $0$ and $100Re_1$, disjoint from the sources. Let $\Gamma_1,\Gamma_2$ be the two independent native source backbones and add an independent sourceless current with uniform local pairings of odd half-edges. On the square-marginal branch, the event $U$ that a single paired loop touches $\Gamma_1$ in $A$ and $\Gamma_2$ in $B$ has comparison probability at least $c_\epsilon R^{-\epsilon}$ for every $\epsilon>0$ at every large $R$; the profiles can be replaced by four deterministic endpoints and the windows placed in any displacement direction. Transfer to the original two currents gives $P(D_0)+P(F)\ge P_{\rm comparison}(U)$ and $P(J)\ge\tfrac12P_{\rm comparison}(U)$, where $D_0$ is the event that the red backbone uses a tested blue edge, $F$ the event that the occupied union has a component containing all four sources and a closed edge-simple trail meeting both $A$ and $B$, and $J$ four-terminal joining.

* 条件：Square-marginal branch $G(z)=(1+|z|)^{-3/2+o(1)}$ together with the cold-side length $L(\beta_ce^{-v})=v^{-2/3+o(1)}$, the latter proved conditionally on that branch in ising-model-cache. Uses the backbone transfer (BP3), (ST3) of backbone-source-transfer.md, the one-bond bound (A13) and the bond-energy estimate of ising-model-cache (critical-energy-correlation.md).
* 范围：A subpower lower bound only; it still falls short of a scale-independent Binder deficit.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/macroscopic-loop-relay.md#four-sources-connected-through-two-macroscopic-windows](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/macroscopic-loop-relay.md#four-sources-connected-through-two-macroscopic-windows)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/macroscopic-loop-relay.md#what-survives-in-the-original-two-currents](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/macroscopic-loop-relay.md#what-survives-in-the-original-two-currents)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### Marked Shannon width deficit equals a geometric factor times the source mutual information

`marked-shannon-deficit-joining-equivalence` · 候选 · 条件性

Fix sites $a,b,c,d$ with source pairs $ac$ and $bd$, whose current union has partition $\{\{a,c\},\{b,d\}\}$ with probability $1-p$ and full joining with probability $p$, and colour the blocks with independent fair bits. With the cut-integrated Shannon width $\mathcal W_1$, $S=|a-c|+|b-d|$, $g=S-W(\{a,b,c,d\})$ ($W$ the normalized mean width) and $j(p)=1-h_2((1-p)/2)$, one has exactly $S-\mathcal W_1=g\,j(p)$. For the fixed crossed source sector with the original two-point endpoint prior and fixed-$R$ free exhaustion, $g\in[g_-R,g_+R]$ and $\frac{g_-}{2\ln2}\bar p_R^2\le\mathcal D_R/R\le g_+\bar p_R$, with $\mathcal D_R$ the averaged deficit and $\bar p_R$ the averaged joining probability; on the selected square-marginal scales the normalized fourth deficit satisfies $\mathfrak B_R(\varphi)\ge w_*\bar p_R\ge(w_*/g_+)\mathcal D_R/R$. Thus an order-$R$ deficit is equivalent to a positive joining floor on this sector and would imply a Binder floor. Revealing a record $\mathcal H$ costs exactly $Ej(p_{\mathcal H})-j(p)=I(\mathcal H;X_a\oplus X_b)$, and a sound conditional certificate average $\mathcal A_R$ gives $\mathcal D_R\ge\bar g_Rj(\mathcal A_R/\bar g_R)\ge\mathcal A_R^2/(2\ln2\,\bar g_R)$.

* 条件：The Binder relation uses the inherited source comparison $2C_{13,R}C_{24,R}/V_R(\varphi)^2\ge w_*>0$ on the selected square-marginal scales.
* 范围：An exact reformulation and bookkeeping device, not an independently established lower bound; the order-$R$ lower bound remains open.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/marked-information-deficit.md#2-exact-four-terminal-source-identity](https://github.com/ACACIA0047/research-atlas-cache/blob/1d48056b62054ec3a164dd020226771bdb97d04b/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/marked-information-deficit.md#2-exact-four-terminal-source-identity)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/marked-information-deficit.md#4-original-source-weights-and-the-binder-relation](https://github.com/ACACIA0047/research-atlas-cache/blob/1d48056b62054ec3a164dd020226771bdb97d04b/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/marked-information-deficit.md#4-original-source-weights-and-the-binder-relation)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/ATTEMPT.md#revealing-a-source-record-has-an-exact-information-cost](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/ATTEMPT.md#revealing-a-source-record-has-an-exact-information-cost)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### Literal intersection of two native backbones at every radius, at inverse-bubble cost

`native-backbone-intersection-inverse-bubble` · 候选 · 条件性

Write $b=1+\sum_{|x|_\infty\le C_0R}G(x)^2$ and $l=\log(2+b)$. There are four fixed nonnegative smooth compact endpoint profiles with mutually separated supports and a fixed-shape macroscopic source-free slab $W_R$ such that the two independent native ordered backbones $\Gamma_1,\Gamma_2$ of the original sourced currents, with pairs sampled by their two-point weights and normalizers, satisfy $\Pr\{\Gamma_1\cap\Gamma_2\cap W_R\ne\varnothing\}\ge c/(b^4l^6)$ for all sufficiently large integers $R$, without any assumed critical exponent. A literal meeting joins the four physical terminals before any auxiliary vacuum is added. On the square-marginal branch $b=R^{o(1)}$, so the probability is at least $c_\varepsilon R^{-\varepsilon}$ for every $\varepsilon>0$ at every large radius.

* 条件：Uses ising-model-cache inputs, including the finite-scale susceptibility bound (critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md, Eq. (4)) and the Duminil-Copin–Panis near-critical two-point lower bound. The $R^{-\varepsilon}$ form assumes the square-marginal branch.
* 范围：The bound may vanish with the critical bubble; no scale-independent positive lower bound is claimed.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/bubble-native-intersection.md#a-finite-radius-inverse-bubble-bound-for-two-ordinary-source-paths](https://github.com/ACACIA0047/research-atlas-cache/blob/b3e1febdf61af299efdc473f0d7005d6cd2c413e/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/bubble-native-intersection.md#a-finite-radius-inverse-bubble-bound-for-two-ordinary-source-paths)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/symmetric-source-window.md#native-intersection-at-every-radius-for-a-fixed-source-geometry](https://github.com/ACACIA0047/research-atlas-cache/blob/fa70b87b2d235d638ae739e254ef38aedca28b23/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/symmetric-source-window.md#native-intersection-at-every-radius-for-a-fixed-source-geometry)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/ATTEMPT.md#earlier-square-marginal-estimate](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/ATTEMPT.md#earlier-square-marginal-estimate)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### Two native backbones meet in a prescribed remote cube with probability ℓ³n^(-3+o(1))

`native-backbones-meet-remote-cube-exponent` · 候选 · 条件性

Zero-field nearest-neighbour critical Ising model on $\mathbb Z^3$, infinite free state, two-point function $G$. For two independent sourced currents with source pairs $\{a,v\}$ and $\{b,d\}$, let $\Gamma_r,\Gamma_b$ be their native odd-edge backbones (the trail from one source to the first arrival at its partner, read with any predetermined local priority orders), and $U_4$ the joint fourth cumulant. On the square-marginal branch, for any four fixed sites at pairwise distances comparable to $n$, any cube $S=Q_\ell(z)$ with $1\le\ell\le cn$ at distance comparable to $n$ from each site, and any two prescribed priority orders, $P^{av,bd}(\Gamma_r\cap\Gamma_b\cap S\ne\varnothing)=\ell^3n^{-3+o(1)}$ and $-U_4(a,v,b,d)=n^{-3+o(1)}$. The first statement holds for a single site with $\ell^3$ replaced by one, and with the same exponent if both backbones must traverse one prescribed bond. With unequal source scales (red pair at distance comparable to $n$ from $S$, blue pair of size $m$ around $S$, $|S|\asymp m^3$), $G(a,v)G(b,d)P^{av,bd}(\Gamma_r\cap\Gamma_b\cap S\ne\varnothing)=n^{-3+o(1)}$, so the localized native meeting retains the exponent of both crossed Wick products and at least an $n^{-o(1)}$ fraction of full four-source joining.

* 条件：Square-marginal branch $G(z)=(1+|z|)^{-3/2+o(1)}$ uniformly in direction, which is not proved for the model. Uses the critical axial bond-energy estimate of ising-model-cache (critical-3d-ising-yang-mills-transfer/work/critical-energy-correlation.md) through the one-bond traversal bound (A13) of energy-native-excursion.md.
* 范围：Exponent (subpower) accuracy only, at every sufficiently large scale. At a fixed macroscopic aspect ratio the normalized deficit may still decay logarithmically or by another subpower; a positive fraction of the uncrossed Wick product, i.e. a Binder floor, is not obtained.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/remote-native-meeting.md#four-deterministic-sources-and-an-arbitrary-target-direction](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/remote-native-meeting.md#four-deterministic-sources-and-an-arbitrary-target-direction)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/remote-native-meeting.md#a-native-four-terminal-meeting-on-a-long-excursion](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/remote-native-meeting.md#a-native-four-terminal-meeting-on-a-long-excursion)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/output/status.md#status](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/output/status.md#status)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### Many separated near approaches of the native backbones would give a uniform Binder deficit

`native-near-approach-cell-criterion` · 候选 · 条件性

In the four separated endpoint windows with the original two-point sampling of each pair, suppose that with probability at least $\rho>0$ the two original unconditioned native backbones have, in at least $\zeta M$ distinct cells separated by $cR/M$, a red and a blue site within $g$ lattice spacings, where $M\to\infty$, $M=R^{o(1)}$ and $4\le g\le M^A$. With $\bar h_R=R^{-3}\sum_{Q_R}G$, $J_R=R^3\bar h_R^2$, $q(t)=G(\lfloor t\rfloor e_1)$, $L=\lceil C_\epsilon(1+g)^{1+\epsilon}\rceil$, $\mathcal B=1+B_{C_1L}$ and $H=C\mathcal B[1+\log_+(J_R(1+L)^3/M)]$, the fourth-cumulant deficit of the broad covering profile satisfies $d_R(F)\ge c\min\{1,Mg^2q(C_2g)^2/(H^2\min\{H,g\mathcal B\}^2)\}$. In particular, with $g=M^{\alpha+o(1)}$ and $\log(2+J_R)\le M^{\lambda+o(1)}$, a uniform positive lower bound follows whenever $\alpha+2\lambda+2\min\{\alpha,\lambda\}<1$ (for example $\alpha=1/4$, $\lambda=1/8$), improving the earlier condition $\alpha+12\lambda<1$.

* 条件：Square-marginal branch $G(z)=(1+|z|)^{-3/2+o(1)}$, with the exterior magnetic legs comparable to $\bar h_R$ as in the cited cache (ising-model-cache critical-3d-ising-yang-mills-transfer, magnetic-backbone-gap.md (12)–(15)).
* 范围：A sufficient condition. The positive-probability supply of such near approaches on the same sequence is not established; known FK contact and Yukawa common-cell estimates furnish different separations.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/backbone-gap-transfer.md#a-near-approach-of-two-native-backbones-and-the-fourth-cumulant](https://github.com/ACACIA0047/research-atlas-cache/blob/fa70b87b2d235d638ae739e254ef38aedca28b23/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/backbone-gap-transfer.md#a-near-approach-of-two-native-backbones-and-the-fourth-cumulant)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/output/status.md#a-near-approach-in-the-original-four-source-law](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/output/status.md#a-near-approach-in-the-original-four-source-law)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### 两条磁根近遇匹配的非高斯判据与 1/3 幂阈值

`near-encounter-matching-criterion` · 候选 · 条件性

取两枚独立、同一非负磁窗 $f$ 的普通有源电流，记完整本色根为 $P,Q$，$d_f=-\kappa_4(M_f)/\operatorname{Var}(M_f)^2$；$\mathcal M_r$ 为 $P\cap W$ 与 $Q\cap W$ 间两站距离至多 $r$ 的最大匹配数（可看完两根再选，配对方向与距离各异）。在剩余幂边际 $q(t)=t^{-3/2+o(1)}$ 下，对每个 $0<\epsilon<1/3$ 及 $n\to\infty$，$(1-o(1))\Pr\{\mathcal M_{\lfloor n^{1/3-\epsilon}\rfloor}\ge n\}\le2d_f$，误差对 $W$、磁窗尺度和所选站形一致。所以只需在普通两根的固定正概率样本上供应这种匹配即得非高斯子列。反之，若预定的 $n$ 对端口距离都至少 $n^{1/3+\epsilon}$，同一份双真空接通其中任一对的概率至多 $n^{-3\epsilon+o(1)}$，即该指定配对试验的幂阈值为 $1/3$。同位移版本给出保留端口形状、无需为候选位移数付费的四点下界。

* 条件：剩余幂边际 $q(t)=t^{-3/2+o(1)}$（分支前提）。以 ising-model-cache 的同一份双真空接两枚本色根式 (1)（marginal-cell-fusion.md）与双真空四站同簇上界 (2)（vacuum-magnetic-angle.md）为输入。
* 范围：只给判据，未证明原律下普通两根以固定正概率产生所需匹配；在临界幂处慢因子与端口形状仍能影响命中率。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/near-contact.md#把许多近遇接回原来的两条磁根](https://github.com/ACACIA0047/research-atlas-cache/blob/d5c0cddf17cf662d56b7a57e389f136b687e7949/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/near-contact.md#把许多近遇接回原来的两条磁根)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/near-contact.md#同一位移时保留端口形状](https://github.com/ACACIA0047/research-atlas-cache/blob/d5c0cddf17cf662d56b7a57e389f136b687e7949/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/near-contact.md#同一位移时保留端口形状)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:23:22+08:00

### 两条原磁根实际供应的近遇数达不到接回门槛

`near-encounter-supply-short-of-threshold` · 已排除的路线 · 候选 · 条件性

设 $q(t)=t^{-3/2+o(1)}$。固定四个两两分离的宏观端窗及与之分离的厚窗 $W$（均按 $R$ 缩放），存在同一无界尺度列，使对任意固定 $0<\theta<1$、$r=\lfloor R^\theta\rfloor$，两条独立、按各自真实二点权取端的原本色根在 $W$ 中距离至多 $r$ 的最大匹配数 $M_r$ 满足 $EM_r=r^{3/2+o(1)}$、$\Pr\{M_r\ge r^{3/2-o(1)}\}\ge R^{-o(1)}$，且对每个固定 $\eta,K>0$ 有 $\Pr\{M_r\ge r^{3/2+\eta}\}\le C_{\theta,\eta,K}R^{-K}$。另一方面，允许一枚近遇胞中所有红站与所有蓝站互接时，一份共用双真空以 $1-o(1)$ 条件概率接回两根只需 $r^\eta$ 枚分散近遇胞或 $r^{3/2+\eta}$ 个不重复近对。因此在 $r=R^\theta$ 时这一固定正幂的盈余不以固定概率出现，此路线在指数 $3/2$ 处须比较慢因子、胞的分散程度及其真实下分位数。严格分离样本上另有 $\Pr\{M_{Cr}\ge k_r,\ P\cap Q=\varnothing\}\ge c(r/R)^2-Cd_{f_R}-O(R^{-K})$。

* 条件：剩余幂边际（分支前提）。以 ising-model-cache 的局部降温厚度与有标记势 (4)–(6)（marginal-root-distribution.md）、原两根平移共站矩（root-translation-volume.md）与多胞磁荷接通 (1)–(3)（marginal-cell-fusion.md）为输入。
* 范围：针对无偏置的独立两根。附加的单质量 Yukawa 切核分支另有 $s=o(R)$ 的常数概率近遇供应，但缺 $M\lambda_s$ 的正下界。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/matching-supply.md#两条原有源磁根实际供应多少个近遇](https://github.com/ACACIA0047/research-atlas-cache/blob/c5da6625843b443dae72eb1fb8197ebf89650b2c/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/matching-supply.md#两条原有源磁根实际供应多少个近遇)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/matching-supply.md#从一次近遇到一份实际桥](https://github.com/ACACIA0047/research-atlas-cache/blob/c5da6625843b443dae72eb1fb8197ebf89650b2c/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/matching-supply.md#从一次近遇到一份实际桥)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/matching-supply.md#严格分离样本上已经付到的尺度](https://github.com/ACACIA0047/research-atlas-cache/blob/c5da6625843b443dae72eb1fb8197ebf89650b2c/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/matching-supply.md#严格分离样本上已经付到的尺度)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:23:22+08:00

### Same-loop probability in one sourceless current dominates the bond-energy covariance

`paired-vacuum-loop-energy-covariance` · 候选

Let $D$ be a finite free subgraph of $\mathbb Z^3$ with positive couplings $J_e$. Draw one sourceless Ising current, keep its set $\eta$ of odd edges, and at every vertex match the incident occupied half-edges independently and uniformly; the resulting closed trails partition $\eta$. Write $e\sim f$ when two bonds lie on the same trail, $t_e=\tanh J_e$, $w_e=t_e/(1-t_e^2)$, $E_e=\sigma_u\sigma_v$ for $e=uv$, and $p_D(e)=P_D(e\in\eta)$. For distinct bonds, $P_D(e\sim f)=w_ew_f\operatorname{Cov}_D(E_e,E_f)+p_D(e)\,E[p_D(f)-p_{D'}(f)\mid e\in\eta]\ge w_ew_f\operatorname{Cov}_D(E_e,E_f)$, where $D'$ is the graph left after exposing the paired loop of $e$ together with the tested even edges.

* 范围：Finite-graph identity for one current with local matching randomness, checked by exhaustive enumeration on the free 3×3 grid at $t=1/3$; the critical-lattice application is in macroscopic-vacuum-loop-relay.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/paired-vacuum-loop.md#an-exact-thermal-lower-bound](https://github.com/ACACIA0047/research-atlas-cache/blob/c0494205bbf9c7436d64ff5ef69037763ea5ba95/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/paired-vacuum-loop.md#an-exact-thermal-lower-bound)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### Polynomially many packed near approaches have vanishing probability on the square-marginal branch

`polynomial-near-approach-supply-excluded` · 已排除的路线 · 候选 · 条件性

In the reflected four-source experiment with source-free thick window $W$ of volume $O(R^3)$, let $\mathcal N(s,g)$ be the largest number of pairs $x_i\in\Gamma_1\cap W$, $y_i\in\Gamma_2\cap W$ with $|x_i-y_i|\le g$ and the $x_i$ pairwise at distance at least $s$. On the square-marginal branch $E\mathcal N(s,g)\le C_\eta J_R(1+g)^\eta$ for every $\eta>0$ ($s\ge10g+10$). Consequently, for $g\asymp R^\gamma$, $s\asymp R^\sigma$, $0<\gamma<\sigma\le1$ and every fixed $\mu>0$, $\Pr\{\mathcal N(s,g)\ge cR^\mu\}\le R^{-\mu+o(1)}$. This rules out, in its own geometry, the positive-probability polynomial input of the block-diagonal criterion, which gives a positive Binder deficit if $R^\mu$ approaches within $R^\gamma$ in cells separated by $R^\sigma$ occur with fixed probability and $\mu>\gamma$, $\sigma>\gamma$, $\mu+6\sigma>8\gamma$. Likewise, with $g\le M^A$, $s\asymp R/M$, $M=R^{o(1)}\to\infty$, a fixed positive probability of $\zeta M$ packed near approaches requires $J_R\ge M^{1-o(1)}$.

* 条件：Square-marginal branch and the cold-side length input (T2) $L(\beta_ce^{-v})=v^{-2/3+o(1)}$ (proved conditionally in ising-model-cache), through the one-site cooling inequality (T1).
* 范围：Excludes only the polynomial-rate supply; the slow-diagonal criterion with subpower many cells is not decided, and the finite weighted witness still applies to actual lists.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/near-approach-count.md#an-upper-bound-from-both-local-path-masses](https://github.com/ACACIA0047/research-atlas-cache/blob/fa70b87b2d235d638ae739e254ef38aedca28b23/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/near-approach-count.md#an-upper-bound-from-both-local-path-masses)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/block-diagonal-connection.md#a-polynomial-scale-consequence](https://github.com/ACACIA0047/research-atlas-cache/blob/6257a896b4e1aad8243658a213cb6bb851f67a64/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/block-diagonal-connection.md#a-polynomial-scale-consequence)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### Positive implementations of two crossing wires need the full label count

`positive-crossing-rank-obstruction` · 已排除的路线 · 候选

Let $P$ be the normalized tensor of two opposite wires with alphabet sizes $m,n$, $P(x_+,x_-,y_+,y_-)=\mathbf 1\{x_+=x_-,y_+=y_-\}/(mn)$. If a probability tensor $Q=\sum_kA_k$ with entrywise nonnegative summands satisfies $\|Q-P\|_{\rm TV}\le\varepsilon$, and $r_k$ is the matrix rank of $A_k$ in either of the two alternate crossing flattenings assigned to it, then $\sum_kr_k\ge(1-2\varepsilon)_+mn$ (exactly $\ge mn$ when $\varepsilon=0$). Hence the algebraic exponent $\sqrt{t^2+u^2}$ of the tensor-network paper cannot replace $t+u$ in any universal positive implementation with small error.

* 范围：A statement about the fixed colour-wire basis with nonnegative summands, not a lower bound for all partition encodings; for nonuniform label masses the count is replaced by the smallest support carrying mass $1-2\varepsilon$.
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/euclidean-price-audit.md#2-exact-positive-crossing-requires-the-full-label-count](https://github.com/ACACIA0047/research-atlas-cache/blob/eaf13e7de25d9f435e918a184232b8c76aaaf81f/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/euclidean-price-audit.md#2-exact-positive-crossing-requires-the-full-label-count)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/euclidean-price-audit.md#3-small-total-variation-error-does-not-remove-the-obstruction](https://github.com/ACACIA0047/research-atlas-cache/blob/eaf13e7de25d9f435e918a184232b8c76aaaf81f/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/work/euclidean-price-audit.md#3-small-total-variation-error-does-not-remove-the-obstruction)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:27:47+08:00

### 每条切线的严格负四阶累积量

`strict-fourth-cumulants` · 候选

在三维最近邻临界零场无限格自由态中，取非零非负 Schwartz 参考窗 ψ，以 M_R(f)=∑_z f(z/R)σ_z 定义 X_R(f)=M_R(f)/√Var M_R(ψ)。对任意四个非零非负实 Schwartz 窗 f₁,…,f₄，负联合四阶累积量 −κ₄(X_R(f₁),…,X_R(f₄)) 有严格正的下极限。因此每条方差归一磁场切线在这些窗上都有严格负的联合四阶累积量。

* 范围：覆盖任意实尺度列的方差归一切线，也覆盖支撑彼此分离的非负紧支窗。有号混合窗的严格性未断言。原文注明前次文本固定于仓库版本 b70dac2。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/paper/statement.tex](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/paper/statement.tex)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 严格幂分支上常数四点缺口的见证尺度有正上密度

`strict-power-branch-dense-four-point-witness` · 候选 · 条件性

记 $q(s)=G(\lfloor s\rfloor e_1)$ 为轴向二点，$p_*=\liminf_{s\to\infty}[-\log q(s)]/\log s$。若 $p_*<3/2$，则在上一条共同尺度结论中 $1/\log R$ 可换成正常数，且所用见证尺度在二幂指标中有正的上自然密度。在这些尺度上取方差归一磁化场的紧子列，四个固定、支撑两两分离的光滑测试的混合四阶缺口仍为正，即得非高斯子列。

* 条件：$p_*<3/2$ 只是分支前提，未证明原模型落在此分支。以 ising-model-cache 的有限图四端首碰换源不等式 (14)（marked-arm-recoloring.md）以及仓内方差归一场的紧性与混合矩传递（critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md）为输入。
* 范围：只覆盖 $p_*<3/2$ 分支。该分支的非高斯性仓内已有证明，本结论新增的是见证尺度的正上密度及对每个分离构形的统一量词。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/four-point.md#共同尺度的结论](https://github.com/ACACIA0047/research-atlas-cache/blob/bbd139df4a73d7461fafedbc2e411e5bea9efb48/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/four-point.md#共同尺度的结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/four-point.md#选尺及证明](https://github.com/ACACIA0047/research-atlas-cache/blob/bbd139df4a73d7461fafedbc2e411e5bea9efb48/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/four-point.md#选尺及证明)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:23:22+08:00

### 非退化四面体的第六边四点单调性

`tetrahedron-four-point` · 候选 · 条件性

在任一实际磁切线上，令 U=−κ₄ 为负的四点截断矩。固定非退化四面体的其余五边，第六边 r=|x−y| 满足 0<−∂_rU≤−S₂′(r)S₂(u,v)，其中 S₂ 是真实磁单位的二点函数，u,v 为另两点。

* 条件：采用非退化四面体形状公式的候选推导，无需尺度律。
* 范围：单条实际切线、非退化构形及真实磁单位。方差归一的无量纲四点比值尚无此定号。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 整个方差比例区间上四个分离探针的逆对数缺口

`thermal-curve-separated-four-point-inverse-log` · 候选 · 条件性

固定 $0<\theta<1$。存在四个支撑两两分离、落在主窗 $w$ 正平台内的非负光滑探针 $f_i$，令 $M_i=\sum_xf_i(x/R)\sigma_x$，$d_n=\inf\{-\kappa_{4,\beta}(M_1,M_2,M_3,M_4)/V_c(R)^2:\ 0\le\beta\le\beta_c,\ V_\beta(R)\ge\theta V_c(R)\}$，$R=2^n$，$B_c(R)=\sum_{|x|_\infty\le R}G_c(x)^2$。则对充分大 $N$，$\sum_{n\le N}d_n\ge c_{\theta,w}\log B_c(2^N)-C_{\theta,w}\ge c'_{\theta,w}\log N-C'_{\theta,w}$。特别在同一列无穷多个 $R$ 上，四个分离探针在整个方差比例区间 $[\theta,1]$ 内都有 $c_{\theta,w}/\log R$ 的缺口（以临界方差为单位），允许二点任意振荡。

* 条件：以 ising-model-cache 的有限图首碰换源不等式 (14)（marked-arm-recoloring.md）及 four-source-bubble 的选尺证明 (3) 为输入。
* 范围：只在一条无穷尺度列上，逆对数阶，不给常数缺口。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/thermal-four-point.md#在同一尺度上改变方差比例](https://github.com/ACACIA0047/research-atlas-cache/blob/f1e61975286bc9db9723cbd94d6f5ef90560b4f0/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/thermal-four-point.md#在同一尺度上改变方差比例)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:25:10+08:00

### 三个正外场的磁化差分比与 4 的距离等价于高温四点振幅

`three-field-magnetization-ratio-criterion` · 候选 · 条件性

高温无限自由态，$m(h)$ 为均匀无量纲场下单站磁化，$f(s)=m(s)/s$，$z=\chi/u_r$，$g=D/(r^3\chi^2)$，$A=gz^2$，$h_0=\sqrt\chi/(r^{3/2}u_r)$，$\ell(x)=1+\log_+(1/x)$，记号同高温零动量振幅判据。对固定 $\lambda>0$、$h=\lambda h_0$，比值 $\mathcal R_\beta(h)=[f(2h)-f(4h)]/[f(h)-f(2h)]$ 满足 $1/4\le\mathcal R\le4$ 与 $c_\lambda A\le4-\mathcal R_\beta(h)\le C\lambda^2z^2\sqrt g\,\ell(g)^{3/2}$，故 $A\to0$ 当且仅当 $\mathcal R_\beta(\lambda h_0)\to4$，沿子列 $\mathcal R\le4-\eta$ 即可提取临界非高斯见证；损失 $L(h)=1-m(h)/(h\chi)$ 满足 $1/(1+C\lambda^2z^2\sqrt g\,\ell(g)^{3/2})\le6L(\lambda h_0)/(\lambda^2A)\le1$。基础是统一于温度的六点积分界 $\tfrac{10}{3}g^2\le D_6/(r^6\chi^3)\le Cg^{3/2}\ell(g)^{3/2}$，$D_6=m^{(5)}(0)$。在正则对数分支 $q_c(n)\asymp n^{-3/2}(\log n)^a$ 上，$4-\mathcal R_\beta(\lambda h_0)\gtrsim_\lambda z^4/\log r\gtrsim(\log r)^{-1-8a}$。另一判据只用分位量：令 $\rho$ 为使 $\sum_{Q_\rho}G_\beta\ge3\chi/4$ 的最小半径，$s$ 满足 $m_\beta(s)=s\chi/2$，若 $\liminf_{\beta\uparrow\beta_c}s\rho^{3/2}u_\rho/\sqrt\chi<\infty$，则临界场有非高斯子列。

* 条件：传回临界依赖高温零动量振幅判据（同其输入）。$(\log r)^{-1-8a}$ 下界以 ising-model-cache 的反泡图估计 $D\ge\chi^4/(16\sum G_\beta^2)$（marked-arm-recoloring.md）为输入，并设正则对数振幅。
* 范围：比值与 4 保持固定距离、或分位判据左端有界，均未对原三维模型证明。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md#三个外场的判据](https://github.com/ACACIA0047/research-atlas-cache/blob/d6108c5457459b6488c6ec80eb115a2bed94401a/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md#三个外场的判据)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md#六点积分的空间估计](https://github.com/ACACIA0047/research-atlas-cache/blob/d6108c5457459b6488c6ec80eb115a2bed94401a/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md#六点积分的空间估计)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md#用磁化率的分位半径选择尺度](https://github.com/ACACIA0047/research-atlas-cache/blob/d6108c5457459b6488c6ec80eb115a2bed94401a/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/cubic-response.md#用磁化率的分位半径选择尺度)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:25:10+08:00

### 逐簇揭露后线性预测重新拟合的平方增量恒等式

`vacuum-deletion-refit-gain-identity` · 候选 · 条件性

固定有限自由宿主 $H$，非负磁窗 $f$，$F=Gf$，$V=f^{\mathsf T}Gf$。蓝端按 $f_af_bG(a,b)/V$ 抽取，$K$ 为其有源电流并独立真空后含端点的分量；对靶 $T$ 令 $L_H(T)=V\Pr(K\cap T\ne\varnothing)$，$P_H(T)=F_T^{\mathsf T}G_{TT}^{-1}F_T$（在靶上观测自旋线性预测 $M_f$ 所能解释的未归一方差）。在另一份独立双真空中按任意（可依已揭报告选择的）次序逐个揭出靶点的分量并整簇删去，则 $L_H(T)-P_H(T)=E_{00}\sum_{\rm 步}\Delta_D$，$\Delta_D$ 为每次揭露后重新拟合系数的平方增量（在余图二点度量下）；等价地 $L-P=E\sum_{\rm 步}[(G_D(f-\alpha))(z)]^2$，$\alpha$ 为冻结的初始系数。在三维最近邻临界格的宽窗内平台上，最近邻两点靶已有 $c\chi_R^2\le L_H-P_H\le C\chi_R^2$。对原宽窗与同窗抽取的普通本色根靶 $S$，$d_R/3-CJ_R/B_R\le V^{-1}E\sum\Delta_D\le d_R$（$d_R=-\kappa_4(M_f)/V^2$），故在剩余分支找到一列尺度使可辨认的揭露阶段贡献 $V$ 的正比例，就足以得到非高斯子列。

* 条件：以 ising-model-cache 的有序清除秩一公式 (8)（reflected-root-contact.md）、整根线性预测与命中差额 (1)、(3)（root-magnetic-linear-prediction.md）及本色根直接相交（marginal-cell-fusion.md）为输入；最后一句的 $-CJ_R/B_R$ 估计另设剩余平方边际 $q(r)=r^{-3/2+o(1)}$。
* 范围：恒等式为有限图结论；两点靶增益是单个局部靶。多站靶上的局部屏蔽下界可相加，但在剩余边际归一后趋零；能否在多站相互屏蔽后留下宏观份额仍开放。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/deletion.md#每次揭露后的精确增量](https://github.com/ACACIA0047/research-atlas-cache/blob/d5c0cddf17cf662d56b7a57e389f136b687e7949/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/deletion.md#每次揭露后的精确增量)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/deletion.md#相邻二点已出现与一访同阶的严格增益](https://github.com/ACACIA0047/research-atlas-cache/blob/d5c0cddf17cf662d56b7a57e389f136b687e7949/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/deletion.md#相邻二点已出现与一访同阶的严格增益)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/deletion.md#一枚红根上能相加的部分](https://github.com/ACACIA0047/research-atlas-cache/blob/d5c0cddf17cf662d56b7a57e389f136b687e7949/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/deletion.md#一枚红根上能相加的部分)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:23:22+08:00

### 按块方差选温的高温四阶缺口单调传回临界

`variance-matched-temperature-cumulant-transfer` · 候选 · 条件性

三维最近邻零场 Ising 无限体积自由态。取固定光滑非负紧支窗 $w$（在某开盒内有正下界，支撑直径小于 1），$S_R=\sum_xw(x/R)\sigma_x$，$V_\beta(R)=\langle S_R^2\rangle_\beta$，$b_\beta(R)=-\kappa_{4,\beta}(S_R)/V_\beta(R)^2$。固定 $0<\theta<1$，对充分大 $R$ 存在 $\beta_R<\beta_c$ 使 $V_{\beta_R}(R)=\theta V_c(R)$，并且对任一这样的解有 $b_c(R)\ge\theta^2b_{\beta_R}(R)$，两边各用自己温度的方差。证明是对含重复指标的 $-u_4$ 用 Camia–Jiang–Newman 的铁磁耦合单调性（按 arXiv:2611.09151 勘误后的证明），逐四端乘非负窗权求和后取自由边界极限。因此沿一列 $R$ 若选温高温态有常数归一四阶缺口，临界同一窗也有，再经方差归一场的紧性与矩传递得非高斯子列。

* 条件：最后一步（常数见证给非高斯子列）以仓内方差归一场紧性与矩传递（ising-model-cache 的 critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md）为输入。
* 范围：比较在同一窗 $w$、同一 $R$ 上进行；本身不给 $b_{\beta_R}(R)$ 的常数下界。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/ATTEMPT.md#选温与传回](https://github.com/ACACIA0047/research-atlas-cache/blob/9791db76c632ae58019b17da943d5e9fc67d48d8/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/ATTEMPT.md#选温与传回)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:25:10+08:00

### 零场 FK 根簇体积尾与真实场中键图重排的差额

`zero-field-fk-root-cluster-field-scale` · 候选 · 条件性

在剩余分支 $p_*=3/2$ 上，$X=|C(0)|$ 为零场无限体积自由 FK-Ising 原点簇体积，$\rho=\min\{n:\sum_{Q_n}G_\beta\ge3\chi/4\}$，按 $X/\chi$ 加权的根簇律记 $\phi^*_\beta$。则对每个 $\epsilon>0$ 有 $\phi^*_\beta\{\rho^{9/4-\epsilon}\le X\le\rho^{9/4+\epsilon}\}\to1$，临界 $\phi_c\{X\ge v\}=v^{-1/3+o(1)}$，临界自由一臂 $\pi(R)=R^{-3/4+o(1)}$。令 $F_\beta(h)=E_\beta\tanh(hX)/(h\chi)$，$T_\beta(h)=[m_\beta(h)-E_\beta\tanh(hX)]/(h\chi)\ge0$（真实场中键图按 $\prod_C\cosh(h|C|)$ 重排的贡献），$L(h)=1-m_\beta(h)/(h\chi)$。在 $F_\beta(s_\beta)=1/2$ 的剂量 $s_\beta=\rho^{-9/4+o(1)}$ 上有精确等式 $L(s_\beta)=1/2-T_\beta(s_\beta)$；若沿子列 $s_\beta/h_0$ 有界且 $T_\beta(s_\beta)\le1/2-\eta$，则 $A$ 有正下界，临界非高斯见证随之成立。键图重排后三阶响应的保留比例满足 $D/(2E_\beta X^3)\ge cg/(1+\log r)^3$，且 $L(\lambda h_0)/(1-F_\beta(\lambda h_0))\ge c_\lambda g/(1+\log r)^3$。

* 条件：$p_*=3/2$ 分支前提。以 ising-model-cache 的正边界磁化界 $w(R)\le CR^{-3/4}B_c(R)^{9/4}$（critical-3d-ising-yang-mills-transfer/work/boundary-marginal.md 式 (1)）为输入。
* 范围：保留比例下界可趋零；在 $p_*=3/2$ 时只排除键图重排把损失再缩小固定幂次，不足以在 $h_0$ 读到常数缺口。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/fk-field-scale.md#三场强转折处的零场-fk-簇](https://github.com/ACACIA0047/research-atlas-cache/blob/9791db76c632ae58019b17da943d5e9fc67d48d8/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/fk-field-scale.md#三场强转折处的零场-fk-簇)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/fk-field-scale.md#外场改变了哪一项](https://github.com/ACACIA0047/research-atlas-cache/blob/9791db76c632ae58019b17da943d5e9fc67d48d8/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/fk-field-scale.md#外场改变了哪一项)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/fk-field-scale.md#同一温度下键图重排最多能抵消多少三阶响应](https://github.com/ACACIA0047/research-atlas-cache/blob/9791db76c632ae58019b17da943d5e9fc67d48d8/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/fk-field-scale.md#同一温度下键图重排最多能抵消多少三阶响应)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:25:10+08:00

## 全律

### 选出长格环后的平均收缩判据

`averaged-lattice-annulus-selection` · 候选 · 条件性

在三维临界 Ising 无限格自由态的欧氏格球面上，令 H_s 为均值零、翻号偶、立方群不变的 L² 子空间，T_{s,ks} 为向外球面的条件传递。令 Q_{ks} 扣除中心平均短键能量在外球面上的归一条件投影，m_s(k)=‖Q_{ks}T_{s,ks}:H_s→H_{ks}‖。若某个固定 k>1、η>0 和某些 s_i→∞、n_i→∞ 满足 n_i^{-1}∑_{j<n_i}max{−1,log(k³m_{k^j s_i}(k))}≤−η，则方差归一全律唯一。在所用输入下，这等价于存在一条尺度协变切线，其均值零、翻号偶、立方不变径向子空间在 (0,3] 的谱投影至多一维。

* 条件：沿用单切线径向选择的工作输入及格环传递。所需的负平均仍待证。
* 范围：真实无限自由态的格球面边际。收缩只要求在选出的长区间平均成立。使用该原格表述时无需先假定有尺度协变切线。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L49](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L49)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/shell/annulus.md](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/shell/annulus.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 轴向二分复制放大共同极值缺口

`axial-source-replication` · 候选 · 条件性

在紧支窗强度积分定标的三维临界 Ising 切线族中，令 G_*(L) 为所有切线在轴距 L 的二点平方根的最大值。沿长度 L 的轴向线段作二分布置，可放 N≍1/G_*(L) 份同形非负紧支源，使每份平均磁荷合并损失任意小。若全律唯一性失败，可选固定两源，使复制后的共同上极值缺口至少为 c/G_*(L)≥c′L^a，其中 a>1/2，缺口是各自磁荷最大值之和减去磁荷之和的最大值。因而若同样布置在某列 L→∞ 上有 O(√L) 的缺口上界，即可得到全律唯一。

* 条件：采用紧支窗强度积分定标及其候选输入、滑动磁幂、非负源合并和同异号场比较 (4)。
* 范围：复制份数与中心依赖 L。先固定有限 L 取原格极限，再让 L 增长。单位损失的任意小上界通过选取布置常数得到，平方根缺口上界仍待证。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L43](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L43)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/array.md](https://github.com/ACACIA0047/research-atlas-cache/blob/be9e7ac1fdebb9290ca5c08ef8490582507d1cfb/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/array.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 每个选定偶阶只读一只球帽内的相对权重

`cap-law-geometric-selection` · 候选 · 条件性

任选无界偶数集 $\mathcal N\subset\{4,6,\ldots\}$。对每个 $n\in\mathcal N$，在 $S^{3n-1}$ 任取闭包避开站点重合的非空开球帽。对全体 $n$ 站组成的向量 $\mathbf x$，在 $R\le|\mathbf x|<2R$ 且方向落入该帽时，用自由半空间底键与自旋乘积在全部允许平移下的协方差总和 $U_n(\mathbf x)$ 加权，归一成方向概率。每阶的方向概率沿二幂、三幂整列分别弱收敛，等价于正高斯窗归一的全尺度场律唯一。

* 条件：采用原格全尺度紧性、表面键总响应与全格矩的一致比较、滑动幂界、Wick 上盖、分离点解析性及远隔混合。
* 范围：保留第一枚站的坐标。共同平移补足一个径向自由度，解析延拓和向零求和消去壳积分，远隔窗对消去各阶的比例常数。球帽内密度有界或解析仍允许不同极限，方向概率的收敛待证。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/comparison/angle.md#L7-L23](https://github.com/ACACIA0047/research-atlas-cache/blob/7c23033755bf080dc40073b9b228779c73afa9c6/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/comparison/angle.md#L7-L23)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/comparison/angle.md#L25-L61](https://github.com/ACACIA0047/research-atlas-cache/blob/7c23033755bf080dc40073b9b228779c73afa9c6/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/comparison/angle.md#L25-L61)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/comparison/point.md#L3-L17](https://github.com/ACACIA0047/research-atlas-cache/blob/7c23033755bf080dc40073b9b228779c73afa9c6/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/comparison/point.md#L3-L17)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:31:16+08:00

### 有远点时内部位置的线性小窗上盖

`centroid-small-window-with-far-samples` · 候选 · 条件性

在一条实际三维临界 Ising 切线的内部位置概率 μ 上，取固定推进 Gaussian 测试 x 或其有限复线性组合，用固定正紧带 I 和有界横区间 K 截成 u=1_{b∈I,Y∈K}x。这里 b 为光向标架变量，Y 为横位置算子。以 ⟨u,·u⟩ 为未归一期望，则 ⟨u, μ{|t−z|<h} μ{|t−z|>H}² u⟩≤ChH^{-3/2}。z=0 即质心小窗。固定 H,z 时首因子可换成近 z 的 Borel 集 B 的质量，右侧相应取 C|B|H^{-3/2}。

* 条件：采用内部质量型、移频壳和移回单切线壳的候选前提，限三者共同适用的扇区。一般向量版本要求 u∈Dom M² 并满足原文的内部质量型控制。
* 范围：单条实际切线、固定测试和截断盒。0<H≤1、h>0，z 在固定紧段。常数可依赖测试、盒及紧段。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L25](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L25)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/law/center.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/e33c9637549e7e8421b1c432dc4802e307006933/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/law/center.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 单面磁荷变分比例等价于整场尺度律

`charge-proportionality-scale-law` · 候选 · 条件性

给定实数 λ，取同一实际三维临界 Ising 磁切线 X_bulk 在同一平面上的两份独立线性迹 X、Y。将各自远端泛函归一为在磁窗上返回窗积分，并令 ℒ_±H=ℒ_X(E_Y H)±ℒ_Y(E_X H)。设 S=X+Y、D=X−Y、D_s(z)=X(e^s z)−Y(e^{−s} z)，B(G)=∂_s|₀ ℒ_+G(D_s)，R(G)=ℒ_-G(D)−ℒ_+[S(∇G(D))]，其中 ∇G 为柱函数的一阶变分密度。则对差场的所有柱多项式 G 有 B(G)=λR(G)，当且仅当对所有实 s 有 e^{λs}X_bulk(e^s·) 与 X_bulk 同律。

* 条件：保留平面迹、单面决定整场、远端泛函 (2)–(3)、分离磁核与欧氏性及短点对输入各自的候选核验状态。单面决定整场采用其原文的单面分隔、片迹条件资料、局部投影及其全部输入，以及完整 OS 重构输入，其中用到平移谱包含于前向光锥。短点对输入为固定正距缓冲外读数下中心化短磁对的绝对幂误差和固定外壳表示。另用 Wick 与面内二点可积上界、平面线性迹控制窗微分的高斯型矩上界及指数矩。
* 范围：一条实际磁切线及同一平面上的两份独立迹。允许场共同乘以任意已固定的正常数。比例检验遍及实光滑紧支窗的全部柱多项式，整场尺度律遍及全部实 s。无预设尺度律。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L31](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L31)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L33](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L33)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L34](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L34)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L7-L19](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L7-L19)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L36-L41](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L36-L41)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L47-L52](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L47-L52)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L54](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L54)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:53:43+08:00

### 两种倍率的共同质量判据

`common-mass-selection` · 候选 · 条件性

固定三维最近邻临界零场自由态，两层按各自高斯参考窗的真实标准差归一，并各用同一非零非负光滑紧支源作正负倾斜。共同量可取完整原格耦合中按粗胞聚合的最优共同正差、按共同磁单位校准的二值仪器最优同翻，或只要求校准粗叶保序的字典序费用。倍率 2、3 各有正的共同量上极限时，每条实际切线各有伸缩律。再有无界倍率的次幂下盖时，全部正实格宽切线同律。两步可用不同实验。

* 条件：采用原格比较、局部预测、磁响应恢复与固定倍率保序分解的工作输入。待证的是对 k=2,3 分别有 limsup_{R→∞}J(R,k)>0，并存在一列 R→∞ 使 liminf_{k→∞}J(R,k)≥R^{-o(1)}。
* 范围：无界倍率先固定粗层格宽分母 R，再让整数倍率 k 趋于无穷。允许慢变振幅。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L7](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L7)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/README.md#怎样从共同变化读出整场](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/README.md#怎样从共同变化读出整场)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 共同最大硬钉容量的伸缩与全律判据

`common-maximal-cube-calibration` · 候选 · 条件性

把每条三维临界 Ising 磁切线的单位立方全正硬钉磁荷定为一。若某场 W 同时最大化所有允许立方并的硬钉磁荷，则 W 具有尺度律，全族单位立方伸缩后的容量均为同一个 r^Δ，1/2<Δ<3/4。W 同时支配所有非负光滑紧支源的磁荷。固定非零非负光滑紧支窗 v，令 S_Z=∫₁²Q_Z(tv)dt/t。全律唯一等价于存在上述 W 同时最小化 S_Z，也等价于有某场同时最大化各立方并 D 的 C_Z(D)−S_Z。

* 条件：采用同题另一端的同尺寸全正立方容量与硬钉可加性、正源有序替换及强度积分高阶接触。共同最大容量仍是前提。
* 范围：D 为有限枚同尺寸、两两有正距、顶点有理的坐标立方之非空并集，各图样尺寸可不同。共同最大点自身有尺度律，公共容量幂适用于全族。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L46](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L46)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/cube.md#归一化及结论](https://github.com/ACACIA0047/research-atlas-cache/blob/53550e6324b02e056b339bef78e6358c904d55a4/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/cube.md#归一化及结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 一枚公共平移读数即识别两份场律

`common-translation-readout-identifies-law` · 候选 · 条件性

令 $X,Y$ 为题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）按同一探针方差一归一的实际磁切线，$\mathcal M_X,\mathcal M_Y$ 为各自全部实 Schwartz 窗读数在全空间的闭线性张成，$\tau_z$ 为位置平移。下列条件等价：(1) $X,Y$ 同律；(2) 有非零 $A\in\mathcal M_X$、$B\in\mathcal M_Y$ 使平移过程 $(\tau_zA)_z$ 与 $(\tau_zB)_z$ 的全部有限维分布相同；(3) 存在一份同时平移不变的两层耦合使 $\mathcal M_X\cap\mathcal M_Y\ne\{0\}$；(4) 在用同一份白噪声的共同强实现中 $\mathcal M_X\cap\mathcal M_Y\ne\{0\}$；(5) 在 (4) 中对一枚固定非零实 Schwartz 窗 $f$ 有 $X(f)\in\mathcal M_Y$。读数可为广义源，甚至只在 Fourier 空间正测度可测集上有支撑；证明经平移过程得谱乘子 $|a|^2k_X=|b|^2k_Y$，再用强场稿识别卷积乘子。

* 条件：采用本单元 intertwine/momentum.md (2)、(8) 的动量解析与 pressure.md 强场稿的前提，另需 20261211-tangent-uniqueness 单元的锐时间面 Markov 性及谱锥、有号次高斯；共同强实现用 intertwine/realize.md (1)，依赖实际后验与该单元的逐站屏蔽、强密度和接线臂。
* 范围：不要求本来有场的耦合，也不假设读数在有界域内。共同白噪声实现只给跨层磁二点与两层磁二点几何平均可比，正跨层磁相关尚未提升为一枚精确相等的公共读数，故未得 C。作者复读了共同驱动的紧域收敛、动量部分和的正则区与例外区、相位消除及非紧支强场极限，未经独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/intertwine/multiplier.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/6664da50d13c5bec8a2f7fba3c27601a2eaaf5ad/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/intertwine/multiplier.md#结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### C 失败时非尺度切线上有总迹积分为一的伸缩不变 Radon 测度

`comparator-c-failure-invariant-radon-measure` · 候选 · 条件性

在实际磁切线紧集 $\mathcal K$ 中记尺度协变切线为 $\mathcal F$，$\mathcal U=\mathcal K\setminus\mathcal F$，伸缩流为 $\sigma_t$，$B(X)=b_X(1)$ 为切线 $X$ 的应力迹二点（单位距离）。若 Comparator C 失败，则存在支在 $\mathcal U$ 上、非零、伸缩不变、$\sigma$ 有限的正 Radon 测度 $\mu$ 及常数 $0<r<1$，使 $\int_{\mathcal U}B\,d\mu=1$、$\int_{\mathcal U}B^{r/2}d\mu<\infty$，且对有限组分离磁矩的任意 $C^1$ 函数 $G$，轨道导数 $\dot G$ 满足 $\int(|\dot G|+|\dot G|^r)\,d\mu<\infty$ 与 $\int\dot G\,d\mu=0$（这一项包含入口与出口的平衡）。测度给 $\mathcal F$ 零质量，但可在 $\mathcal F$ 的每个邻域有无穷质量；若全部不变概率都集中在 $\mathcal F$，则 $\mu$ 必有无穷总质量。不用固定倍率的 Lipschitz 加强时，仍有某个 $1<r<2$ 的弱版本（不含 $\dot G$ 的两项）。

* 条件：依赖本单元排慢漂稿（per-tangent-scale-law-implies-comparator-c，用于 $\mathcal U$ 为空时给出 C）及其全部上游候选输入，以及局部停留 (orbit/length.md)、单倍率控制 (orbit/trace.md) 与固定倍率 Lipschitz 加强 (orbit/regular.md)。
* 范围：只控制应力的标量迹；平坦剪切的平均可为无穷，不能在已有的概率平均公式中把全部应力分量同时替换。没有证明这样的测度不存在。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/orbit/average.md#主张](https://github.com/ACACIA0047/research-atlas-cache/blob/9c114f52ea08eb0c4f3288e2c0d88866dfe12fa0/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/orbit/average.md#主张)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/orbit/average.md#二择](https://github.com/ACACIA0047/research-atlas-cache/blob/9c114f52ea08eb0c4f3288e2c0d88866dfe12fa0/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/orbit/average.md#二择)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 用远距衰减与磁化率发散恢复临界磁律

`critical-law-from-correlation-criterion` · 候选 · 条件性

给定三维零场最近邻铁磁 Ising 的一份可实现自由对称磁律 Y=μ_κ，用 Y 自身的截顶磁平方倾斜并让改温盒耗尽，得到齐次轨道 Y[q]=μ_{κ+q/D_{X,κ}}，其中 q 是按 Y 内在标尺表示的逆温增量，D_{X,κ}>0 是该标尺的换算因子。任取非负光滑紧支概率窗 η，记 B_q(y)=E_{Y[q]}[Z(η)Z(η(·−y))]，Z 为轨道上的磁场。恰有一个 q_* 使 B_{q_*}(y) 在 |y|→∞ 时趋零且 ∫_{ℝ³}B_{q_*}(y)dy=∞。此时 q_*=−κD_{X,κ}，Y[q_*] 就是原临界磁律 X。

* 条件：采用单份磁律双侧齐次轨道的全部输入，包括实际原格序列的临界磁切线与混合矩收敛、原临界磁单位和固定窗热单位、候选局部条件估计、滑动幂、热秩一与热荷、分离热插入、磁平方标尺、真实有限增量和双侧盒耗尽比较。判别另用升温侧磁化率有限、降温侧正支磁化严格正及 FKG，以及临界磁幂与反射夹逼给出的远距界 c|y|⁻²ᵝ≤B_{q_*}(y)≤C|y|⁻²ᵅ，其中 1/2<α≤β<3/4。降温选相采用正斜率、自由薄膜有序及其候选输入。
* 范围：针对一份自由对称磁律及其同一条实际原格序列上的双侧齐次轨道。先取固定盒的格距极限，再扩大改温盒。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L16-L28](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L16-L28)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L7-L14](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L7-L14)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/limit.md#全空间积分](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/limit.md#全空间积分)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/selection.md#L3-L10](https://github.com/ACACIA0047/research-atlas-cache/blob/49a94064b0e3bbf08351ce3b1443867b0b465a99/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/selection.md#L3-L10)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 升温磁律的磁化率首次发散处恢复临界律

`critical-law-from-first-susceptibility-divergence` · 候选 · 条件性

从三维零场最近邻铁磁 Ising 的升温自由磁律 Y=μ_{−t}（t>0）出发，用由 Y 自身读出的截顶磁平方标尺作倾斜，令改温盒耗尽，沿非负逆温增量 q 考察所得齐次磁律。磁化率首次发散处的磁律就是原临界磁律 X。

* 条件：只需齐次轨道及其存在性覆盖升温起点到临界的参数段。采用同一实际原格序列的磁切线与混合矩收敛、原磁单位和固定窗热单位、候选局部条件估计、滑动幂、热秩一与热荷、分离热插入、磁平方标尺、真实有限增量及目标逆温至多为临界值时的正负壁耦合。判别用升温侧磁化率有限，以及临界磁幂和反射夹逼给出的磁化率发散。此版本无须降温选相或降温边界结论。
* 范围：只用于一条实际原格序列上的升温输入，沿 q≥0 走到临界为止。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L16-L28](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L16-L28)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/hot.md#截断的代价](https://github.com/ACACIA0047/research-atlas-cache/blob/36958900adeace991e50093971d2db2d9061ed46/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/hot.md#截断的代价)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/limit.md#全空间积分](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/limit.md#全空间积分)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 非零三次标量外响应的反射型惯性无穷（排除外响应的必要障碍）

`cubic-exterior-response-infinite-inertia` · 已排除的路线 · 候选 · 条件性

对 20261211-scale-rigidity 的三次标量外响应（实际切线上的大球三次外响应），任一非零响应在任意镜球对上的局部反射型正、负方向数都是无穷，固定三阶差分见证可稀疏复制到任意面积；加减任意固定倍数的真空反射型后两种惯性依旧无穷；可先对全部实际切线和响应选同一个确切奇次。若上游成立而 C 失败，则在原格任意大三球窗口上有支撑与镜面事先固定的统一有限正弦表，全部标准化反例在其上都有两种严格惯性；任意有限个线性无关的大球三次外响应，局部反射型一端的二次像可同时逼近任意目标，因此每条非零行对真空预测范数都无界。所以只有对某个固定倍数和有限余维取得相对真空反射型的单侧上盖，才可能排除外响应，再接周期稿与消漂移复核完整 C。

* 条件：以 20261211-scale-rigidity 的三次外响应与三球判据，以及各页指定的切线紧性、分离解析性、严格偶混合、平移微分、开壳分隔与压缩等候选输入为前提；惯性与真空补偿部分与 20261211-ising-c4-03-even-channel 的 algebra/index、support/magnetic 重合。
* 范围：这是排除外响应路线的必要障碍，不是 C 的证明，也不是 Ising 反例；未给出确切奇次的数值。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/lattice/README.md#三次外响应的局部反射型](https://github.com/ACACIA0047/research-atlas-cache/blob/e6a49916f5d1e1ab31a02e3a7cab13daa4a5d4c0/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/lattice/README.md#三次外响应的局部反射型)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 三点型的二维及高维全律判据

`cubic-form-selection` · 候选 · 条件性

若全部实际切线各有尺度律，一处能量三偶标量空间 M_X 恰为二维且三点型 C_X 非零，就足以得到完整全律唯一性。更一般地，在重数局部不变时，若三点型第一槽核 K 一维，且 y∈K⊥ 中 C_X(y,y,·)=0 只可能 y=0，也得到完整全律唯一性。

* 条件：全部实际切线各有尺度律。采用局部坐标与法向速度、一步二次式及二维定号或三次型单调函数的候选推导。高维核另需内部图条件。实际谱满足这些条件待证。
* 范围：判据以一处实际切线的局部谱和邻域为输入，结论针对原格完整 Comparator C。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#原格的二阶变化](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#原格的二阶变化)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 保持边际的对角配分差判据

`diagonal-partition-gap-criterion` · 候选 · 条件性

固定盒 D=(-1,1)³，在两张方差归一网格上以 exp(λ∫_Dxy) 作正核并缩放两边际，使交叉配分为一且耦合保持原场边际。令 Δ_λ 为两份缩放边际自配分的对数平均，M_λ 为两格独立加密的 Δ_λ 上极限，P_λ 为未缩放单格双层对数配分上极限。全网格唯一时各固定 λ 有 M_λ=0。异律时充分大 λ 有 cλ^{3/(3−2a)}≤c′P_λ≤M_λ≤CP_λ≤C′λ^{3/(3−2b)}。所以 liminf_{λ→∞}M_λ/P_λ=0 或 liminf_{λ→∞}M_λ/λ^{3/(3−2a)}=0 各与全网格唯一等价。

* 条件：使用全尺度平方泡、严格滑动幂 1/2<a≤b<3/4、双层压力及全矩核强收敛的工作输入。两项强耦合消失检验均待证。
* 范围：固定盒，先固定 λ 取网格极限，再取强耦合极限。最大值中的切线对可随 λ 变化。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L55](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L55)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/diagonal.md#只在一枚固定盒内缩放正核](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/diagonal.md#只在一枚固定盒内缩放正核)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 立方内线性读数空间的保分布满射同构决定场律

`distribution-preserving-readout-isomorphism-recovers-law` · 候选 · 条件性

取 $D=(0,1)^3$，$X,Y$ 为题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）的两条实际磁切线（各可乘正常数），$\mathcal M_X(D)$ 为 $X(f)$（$f\in C_c^\infty(D)$）在零场概率空间 $L^2$ 中的实闭线性张成，只保留这个抽象向量空间与每个向量的单变量分布，忘掉测试函数的标号、位置和符号。若有从 $\mathcal M_X(D)$ 到 $\mathcal M_Y(D)$ 的满射实线性映射保持每个向量的分布，则必有常数 $c\ne0$ 与保持立方的欧氏等距 $F$，使该映射在普通测试上恰为 $X(f)\mapsto Y(cf\circ F)$；故 $X$ 的全空间律等于 $|c|Y$ 的律，高斯探针方差均为一时 $|c|=1$，反向显然。映射不需局部、不需保正锥、也不需在 $L^2(D)$ 测试上有界，保分布自动给方差等距。于是 C 所需条件可换为：任两条切线的局部闭线性读数空间之间存在保分布的满射线性映射（充分且必要）。

* 条件：在本单元 pressure.md (1)–(7) 强场变分极限的模型与输入上（有号次高斯、正场估计、分离密度比），另用实际切线的欧氏不变性、分离磁矩的实解析性与 Wick 上盖（见 20261211-tangent-uniqueness 单元 rigidity/order.md 的引用）。
* 范围：不预设两张协方差相同；按单位立方作满射至关重要，小立方的限制一般只给嵌入。尚未得到跨格距对应的存在性，无限维 Hilbert 空间等距只自动匹配二矩。作者已检查方差完备化中的恢复列、可测集作用、边界延拓与三维微分恒等式，未经独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/congruence.md#命题](https://github.com/ACACIA0047/research-atlas-cache/blob/6a2ec11281bb85648b356a3ef66c56e1d72d57c9/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/congruence.md#命题)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/congruence.md#尚缺的输入](https://github.com/ACACIA0047/research-atlas-cache/blob/6a2ec11281bb85648b356a3ef66c56e1d72d57c9/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/congruence.md#尚缺的输入)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 全律漂移需要二点不可见的边际方向

`drift-marginal-obstruction` · 已排除的路线 · 候选 · 条件性

若所有实际磁切线各有尺度律而固定探针方差归一的完整全律唯一性仍失败，则每条切线的翻号偶 O(3) 标量径向能量三空间 M_X 非零，而且至少一条切线有非零 v∈M_X 与所有两磁点态正交。

* 条件：所有实际切线各有尺度律。采用原格幂精度、孤立判据及能带所列原格、共形、球面候选输入。
* 范围：M_X 非零的量词覆盖所有实际切线。不可见方向的量词是至少一条切线，且不可见性限于两磁态。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 共同坐标和磁幅下变温同律推出原临界同律

`equal-thermal-laws-recover-equal-critical-laws` · 候选 · 条件性

对三维零场最近邻铁磁 Ising 的两条实际原格序列，若在同一坐标和共同磁幅下齐次变温磁律 μ¹_{κ₁}、μ²_{κ₂} 全律相同，则原临界磁律 X¹、X² 全律相同。两边热荷用同一窗 φ 定义时，亦有 κ₁=κ₂。若变温场分别作过正振幅换算，原场也须作各自对应的换算后再比较。磁单位 u_R 乘 a>0 时，热单位 λ_R 乘 a²，热参数除以 a²。若两原场本来均按同一窗方差一标定，恢复后统一作该归一化即可消去未知振幅。

* 条件：两份输入都是可实现的零场自由对称齐次磁律，采用各自实际原格序列的临界磁律恢复和固定原场时的热参数分离及其输入。双侧恢复采用磁平方标尺、真实有限增量、双侧盒耗尽、升温磁化率有限、降温正支磁化严格正和临界磁幂及其候选前提。热参数相等要求热荷按同一 φ 定义。
* 范围：两条给定的实际原格序列，允许它们不同。坐标相同，磁幅按两输入的共同单位或相应换算后的单位比较。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L34](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L34)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L16-L28](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L16-L28)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L30](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L30)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 用较大热荷统一倾斜比较两份升温磁律

`equal-warming-laws-recover-equal-critical-laws` · 候选 · 条件性

三维零场最近邻铁磁 Ising 的两条实际原格序列若在正升温差 t₁,t₂ 下给出同一磁律 Y，则两条序列的原临界磁律相同。两边取由同一 Y 定义的共同截顶磁平方 U_ρ，其原临界热荷分别为 ℓ_{i,ρ}。用两枚中较大的热荷统一归一，沿一条 ρ↓0 子列令 ℓ_{i,ρ}/max_jℓ_{j,ρ}→a_i，则 a_i≥0 且 max_i a_i=1。共同倾斜在两边分别对应逆温增量 q a_i。改温盒耗尽后，两边到 q₀=min_{a_i>0}t_i/a_i 为止仍为同一磁律。此处两边同时达到临界，否则两边的磁化率将一边有限、一边发散。该比较无需选取磁律的协方差标尺，也无需先验假定两枚热荷可比。

* 条件：两边正升温差下的全律相同，以同一 Y 的窗平方方差归一并共同截顶。采用各自实际原格序列、原临界磁单位与热荷、磁平方替换及真实有限增量在有界系数下的一致性。还用达到临界为止的盒耗尽、升温侧磁化率有限和临界磁化率发散。
* 范围：两条给定的实际原格序列，比较只从各自升温点走到临界。热荷比的收敛沿选出的 ρ↓0 子列。共同倾斜先在固定盒内辨认为真实增量，再令盒耗尽。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L60](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L60)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#一枚可测的标尺](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#一枚可测的标尺)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L72-L80](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L72-L80)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 远离固定集的迹二点积分受全空间热波夹角控制

`exterior-heat-angle-estimate` · 候选 · 条件性

设 $m$ 为实际磁切线上的伸缩不变正测度，单位距应力迹二点 $b$ 可积，$F=\{b=0\}$。对任意开邻域 $\mathcal O\supset F$，有 $\int_{\mathcal O^c} b\,dm\le C_{\mathcal O}\int E_1\,dm$，其中 $E_1$ 为单位尺度两热波夹角正切平方。

* 条件：采用热半群五项式、全尺度范数界和单份波形分离等候选。反证须按外部质量选点，原稿第一步的归一化修正见 exterior-mass-normalization-correction。
* 范围：允许无穷总质量。常数依赖所选邻域，无须排除维数三标量。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/dilation-spectral-concentration.md#unconditional-exterior-pure-angle-bound](https://github.com/ACACIA0047/research-atlas-cache/blob/1623f7b71e6131298bd6b7f74519b5527d3a9f79/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/dilation-spectral-concentration.md#unconditional-exterior-pure-angle-bound)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:10:02+08:00

### 单向二点商的有限负指数判据

`finite-negative-index-uniqueness` · 候选 · 条件性

把稠密序列中的每枚非负小窗以 t_j=2^{-j} 重复放 j 次，位置为 ae^{(j+1)²}e₁、1≤a≤j，得到单一预置光滑可积正源 h。任两条异律实际切线 X,Y 的未中心化二点商 K_Y^h/K_X^h，在紧支光滑实测试上有无穷负指数，次序任取。有限网格上将此二点商加高斯空间权、置零对角得矩阵 B(R,k)。若 s_p^-(B) 是第 p 大负本征值的绝对值，缺项补零，则存在固定有限 p 使 liminf_{R→∞}limsup_{k→∞}s_p^-(B)/‖B‖_F=0，与全律唯一等价。

* 条件：采用单源二点商规范、离对角极限、积分算子收敛、粗细取整及两组标号不等式的候选输入。稠密窗每项反复出现并满足支撑及范数增长限制。实际网格的谱条件待证。
* 范围：一个比较方向和一列成功粗网格即可。内层取任意充分大的整数倍率，前 p−1 个负本征值可失控。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L60](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L60)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-index.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/6cb89dfb6cdba7ff9fb1272be88afdc3b0ad9b5d/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-index.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### C 失败时同一有限表行在两种分辨率间出现两侧固定差

`finite-table-two-resolution-row-difference` · 候选 · 条件性

固定支在最大范数单位球的非负光滑概率窗 $p$（$\operatorname{Var}X(p)=1$），$T_r$ 为重新归一的放大，$\phi_t=T_{e^t}$。行 $i=(k_i,\mathbf z_i)$ 由 $k_i\in\{2,3\}$ 与有限非空有理三维向量表 $\mathbf z_i$（连同零两两最大范数间距大于三）组成，$w_i=\sum_{z\in\mathbf z_i}\tau_zp$，$f_i(X,s)=b_X(sw_i)[p]$ 为远端磁荷梯度在探针 $p$ 上的读数，$a_{ij}(X)=[s^{2j}]f_i(X,s)$，$g_{ij}(X)=a_{ij}(T_{k_i}X)-a_{ij}(X)$。存在有限非空行表 $I$ 与有限整数 $m\ge1$（每行至多 $2m$ 个平移），使若 Comparator C 失败，则有同一个 $i\in I$、$1\le j\le m$、两条实际切线 $X^\pm$ 与 $c>0$：所有更低阶 $g_{hl}(\phi_tX^\pm)$ 沿整条轨道为零，而 $g_{ij}(X^+)\ge2c$、$g_{ij}(X^-)\le-2c$；从而对所有充分小的同一正剂量 $s$，$\pm[f_i(T_{k_i}X^\pm,s)-f_i(X^\pm,s)]\ge cs^{2m}$。有限距离原格版只用同一张有限表、一个固定非零剂量与一个固定远窗距离，也可直接用零场矩。

* 条件：保留本单元 packet/translate.md 的磁荷与实际切线，以及 20261211-ising-c4-07-radial-comparison 单元 orbit/length.md 的停留图表（靠近固定点集的区间）与 drift/length.md、20261211-ising-c4-10-replica-coupling 单元 hinge/exit.md 的首次退出等候选输入；只在全倍率固定点处用 07 单元 sphere/conjugacy.md 的有限阶共轭，未另行复核上游。
* 范围：表的大小、阶数与余量只知存在，没有数值；原格读数的单向符号仍待证明。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/packet/table.md#有限表](https://github.com/ACACIA0047/research-atlas-cache/blob/71cd759d1ac96452e416cf05ffbcd8f5231cb1b5/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/packet/table.md#有限表)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 大盒 Fisher 密度的纵横二次矩不等式，取等恰为尺度律

`fisher-density-moment-inequality-scaling-equality` · 候选 · 条件性

对题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）任一实际磁切线 $X$ 加独立标准白噪声，取局部速度与增益变形 $(v,a)$ 的得分 $S(v,a)$，用一枚径向光滑紧支概率密度 $\chi$ 构造平移核 $M_{ij}(z)=E[U_i(0)U_j(z)]$、$N_i(z)=E[U_i(0)V(z)]$、$P(z)=E[V(0)V(z)]$（$U_i=S(\chi_ze_i,0)$，$V=S(0,\chi_z)$），并令 $l=-\tfrac12\int z_1^2M_{11}$、$h=-\tfrac12\int z_1^2M_{22}$、$b=-\tfrac13\int z\cdot N$、$k=\int P$（均不依赖 $\chi$）。则对任意实三阶方阵 $H$ 与实数 $c$，仿射变形 $(Hx,c)$ 的得分二阶矩除以 $|D_L|$ 的极限为 $2h|(\operatorname{sym}H)^0|^2+(l-\tfrac43h)(\operatorname{tr}H)^2+2bc\operatorname{tr}H+kc^2$；且 $h>0$、$k>0$、$l\ge\tfrac43h+b^2/k$，末式取等当且仅当 $X$ 有尺度律，此时场维数为 $-3b/k$。等价地，只调场单位时伸缩 Fisher 信息的最小体积密度为 $\inf_c\lim_LJ_L(X,-cI)/|D_L|=9(l-\tfrac43h-b^2/k)$。

* 条件：输入同本单元 fisher/innovation.md 与 fisher/volume.md 的条件证明（局部得分、屏蔽与动量等同题候选前提）；与 C 的等价另用 20261211-ising-c4-07-radial-comparison 单元 sphere/conjugacy.md 的消漂候选链。
* 范围：在消漂候选链下，Comparator C 等价于全部实际切线上 $l=\tfrac43h+b^2/k$ 取等；尚未证出取等。四个空间矩只用紧支速度、时间取一；左端只读盒内仪器，右端读整个空间。子任务条件证明，未经独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/fisher/density.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/72623529e7e5841662a59aee0447532e1229c6c9/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/fisher/density.md#结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 固定观测盒中一站后验磁化符号的 C 等价判据

`fixed-box-single-site-posterior-sign-criterion` · 候选 · 条件性

固定 $D=[-1,1)^3$、原点、任意 $\tau>0$ 与 $D$ 上一份标准物理白噪声 $W$。对正整数 $R$，令 $A_R^2$ 为原格自旋对固定正高斯探针的真实方差，把 $W$ 在边长 $1/R$ 的格胞 $B_{R,j}\subset D$ 上的积分作为有限支撑外场施于题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态），读一站后验磁化的符号 $B_R(W)=\operatorname{sgn}E_\nu[\sigma_0\exp(\tau\frac{R^3}{A_R}\sum_jW(\mathbf 1_{B_{R,j}})\sigma_j)]$，两次网格共用同一份白噪声（$R,S$ 不必整除）。则 Comparator C 成立当且仅当 $\lim_{N\to\infty}\sup_{R\ge N,\,S\ge NR}\Pr\{B_R(W)\ne B_S(W)\}=0$；条件 $S\ge NR$ 可换成 $S\ge\max\{N,\Phi(N,R)\}$（$\Phi$ 任意预定）或仅 $S\ge N$。连续版：对两条实际切线 $X_1,X_2$（各乘正常数）以同一纯白噪声为输入，$D$ 内同律当且仅当中心一站后验磁化几乎必然相等，当且仅当其符号几乎必然相同；局部律不同时两份后验磁化点值的联合律关于二维 Lebesgue 测度绝对连续。

* 条件：依赖全尺度严格磁幂和热臂等候选原格结果：20261211-conformal-locality 单元 field/base.md (5) 的固定域报告及插入、stress/local.md 不假设尺度律的约定；20261211-tangent-uniqueness 单元 entropy/mismatch.md 的固定盒密度负矩、rigidity/square.md (3) 的中心化平方、higher/signed.md (2) 的有号投影及全正臂、严格滑动幂与固定盒收敛；本单元 affine/family.md 的空间连续性、affine/contact.md (1)、(5)–(6)、affine/point.md (2)、affine/grid.md 的正实半径衔接；20261211-ising-c4-09 单元 third.md (6) 的三窗界。
* 范围：免去大观测盒、非尺度轨道、消漂链、跨网格共同二点与额外增长率假设；结论覆盖全部正实格距、全部混合矩与任意确定正归一化（沿用 research-task 唯一性量词复评的换单位论证），不要求纯幂。判据右侧（原格上的符号一致）尚未得到。作者端复读了由局部符号恢复全律与两列均趋无穷的量词，未经独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/affine/finite.md#判据](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/affine/finite.md#判据)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/affine/finite.md#由格上符号到-comparator](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/affine/finite.md#由格上符号到-comparator)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 固定两枚异号钉点的符号稳定判据

`fixed-dipole-sign-stability` · 候选 · 条件性

在三维临界零场无限格自由 Ising 态中，始终给定同一个条件 σ_{e₁}=+1、σ_{−e₁}=−1。预定任意无界的正奇数集，对其中每个 m 和每组互异非零点 a₁,…,a_m，令 W_R=E[∏_iσ_{⌊Ra_i⌋}∣σ_{e₁}=+1,σ_{−e₁}=−1]。任意两条正实网格列给出同一方差归一极限全律，等价于对所选每个 m 和 Lebesgue 几乎每组 a_i，W_R 沿整数 R→∞ 最终有固定的严格符号。

* 条件：采用固定偶极稿的前提，包括两钉稿的分离核、共形提升与径向输入，另用镜奇投影 (1)–(3) 的磁项、两钉稿 (5)–(7) 的混合 Hessian 和对称双光锥 (1)。原格上的符号稳定仍待证。
* 范围：固定一对原格钉点和同一个无限体积条件律，变化的是整数 R 与测量点。各点表可以有不同的起始半径。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/ATTEMPT.md#同一条件律上的符号判据](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/ATTEMPT.md#同一条件律上的符号判据)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/dipole.md](https://github.com/ACACIA0047/research-atlas-cache/blob/6cb89dfb6cdba7ff9fb1272be88afdc3b0ad9b5d/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/dipole.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 固定一层的双副本配分判据只在外层取二幂和三幂

`fixed-layer-partition-two-geometric-grids` · 候选 · 条件性

用两个独立的临界自由态，记 $B_R$ 为半径 $R$ 立方盒内磁二点的平方和，$V_R(u)=(R^3/B_R)^{1/4}\sigma_{\lfloor Ru\rfloor}$。固定任意 $t>0$，令 $Z(R,S)=E\exp(t\int e^{-|u|^2}V_R(u)V'_S(u)\,du)$。对每个充分大的固定 $n\in\{2^j,3^j:j\ge1\}$，若 $Z(n,kn)$ 在整数 $k\to\infty$ 时有极限，则方差归一的磁场全尺度同律且混合矩收敛。反向亦成立。

* 条件：采用临界磁幂改进、全尺度比较、双层压强控制与非集中尺度的恢复论证。
* 范围：还可将前件换成沿同一外层集合的 $\limsup_n[Z(n,n)-\liminf_k Z(n,kn)]\le0$。内层先固定 $n$ 再让 $k$ 遍历全部正整数，极限可随 $n$ 改变。两个前件均未从原格证明。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/core/selection.md#L3-L20](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/core/selection.md#L3-L20)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/core/selection.md#L49-L53](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/core/selection.md#L49-L53)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/core/response.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/core/response.md#L3)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:34:18+08:00

### 伸缩固定集附近的偶振子低谱至多保留一个方向

`fixed-neighborhood-oscillator-isolation` · 候选 · 条件性

在伸缩固定的实际磁切线上，翻号偶去真空振子 $T=(M^2+\Lambda^2)/2$ 满足 $T\ge1/2$，半阶本征空间恰为两热波 $V=e^{-\Lambda^2/2}\zeta$ 与 $W=e^{\Lambda^2/2}e^{-M^2/4}U$ 所张的同一条直线。固定集有一个开邻域，在其中对垂直于 $V$ 或垂直于 $W$ 的向量，振子二次型有统一的 $1/2+\epsilon$ 下界。

* 条件：采用固定点真实群、双向热传递、弱零严格余量、低谱秩及跨中心连续性候选。
* 范围：固定点外只控制指定正交补上的二次型。不得据此给所有非固定切线的振子加半阶下界。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/isolate.md#L3-L15](https://github.com/ACACIA0047/research-atlas-cache/blob/365c368e34f702ad89b4644cf7021bc77a974100/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/isolate.md#L3-L15)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/isolate.md#L35-L46](https://github.com/ACACIA0047/research-atlas-cache/blob/365c368e34f702ad89b4644cf7021bc77a974100/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/isolate.md#L35-L46)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:24:07+08:00

### 单条切线的偶磁窗余项判据

`fixed-window-even-remainder` · 候选 · 条件性

对一条轴距一处二点归一的三维临界 Ising 磁切线 X，令 X_[r](x)=X(rx)/√E[X(0)X(re₁)]。取固定立方平均的非零非负光滑窗 φ、ψ，分别支撑在 B_{1/8} 和 2<|x|<3，令 A_r=X_[r](φ)²、B=X(ψ)²。P_r 为 X_[r] 上支撑在 B₂ 内的固定偶磁窗多项式，G 为 X 上支撑在 |x|>1 的固定偶磁窗多项式，两者作立方群平均。若对所有这样的测试，在 r=2^{-n} 上 Cov(P_r,G)−Cov(P_r,B)Cov(A_r,G)/Cov(A_r,B)=o(r³)，则方差归一全律唯一。在所用输入下，该条件等价于同一条切线尺度协变且其均值零、翻号偶、立方不变的径向能量不超过三的子空间至多一维。

* 条件：采用单切线选择、热首项、开壳条件独立及同题另一端一般切线上的分离应力等工作输入。
* 范围：只需在一条实际切线、二幂小尺度和固定内外测试上检验。无需预设该切线有尺度律。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L49](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L49)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/shell/pair.md](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/shell/pair.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 固定全正接线图样的变号判据

`fixed-wiring-sign-criterion` · 候选 · 条件性

取一张由有限枚同尺寸、顶点有理、相互分离的坐标立方组成的固定图样 D，避开前两张坐标面，并满足 (1+θ₂)(1−θ₁)1_D=0，θᵢ 为第 i 张坐标面的反射。把放大后 RD 内的格点收缩为零场自由 FK–Ising 图上的同一自由点 b，令 p_R± 为 ±e₁ 到 b 的连接概率。三维方差归一磁场全律唯一等价于对每张允许图样，R(p_R+−p_R−)/(p_R++p_R−) 不出现下极限严格负、上极限严格正。

* 条件：采用非负磁窗双镜布置、同题另一端的同尺寸正钉容量及镜奇磁投影。
* 范围：同一固定几何整体放大，可仅用顶点公分母的整数倍 R。须排除的是两种具有严格归一余量的符号。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L47](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L47)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/wired.md#可直接比较的概率](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/wired.md#可直接比较的概率)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 高斯窗磁荷定标的双侧共同极值

`gaussian-charge-extrema` · 候选 · 条件性

把每条三维临界自由 Ising 磁切线乘正数，令其高斯窗 ψ(x)=e^{−|x|²} 的远端磁荷 Q_Z(ψ) 等于 ½∫ψ。方差归一全律唯一等价于这个定标族在全部非负光滑紧支源的磁荷偏序中同时有最大场与最小场。也等价于每对源的磁荷上极限可在同一尺度列同时逼近，且下极限另可在一条尺度列同时逼近。

* 条件：使用远端磁响应与恢复、非负两团合并 (2)、短点平方及同题另一端从尺度律推出反演的候选输入。
* 范围：各源对可以分别选取自己的尺度列，上、下极限可用不同列。可仅考察支撑有正距的源对。原格共同极值仍待证。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L44](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L44)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/envelope.md#只问两枚正源的极值](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/envelope.md#只问两枚正源的极值)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 二、三倍率上的单向硬钉梯度序等价于 C

`hard-pin-one-way-gradient-order-criterion` · 候选 · 条件性

对题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）的实际切线 $X$（可乘正常数），$D$ 取有限非空、等边长、两两正距、有理顶点的坐标立方并，$Q_X$ 为远端磁荷，$B_X(D;f)=\lim_{t\to\infty}DQ_X(t\mathbf1_D)[f]$ 为硬钉梯度读数（与场单位无关），$C_X(D)=\lim_{t\to\infty}Q_X(t\mathbf1_D)$ 为硬钉磁荷，$T_rX$ 为 $X(r\cdot)$ 按固定高斯窗方差一换回的归一伸缩。在候选输入下，Comparator C 当且仅当对每条实际切线 $X$、$k=2,3$ 及任意 $D$ 与非负光滑紧支 $f$（支撑可要求与 $D$ 正距）有 $B_X(D;f)\le B_{T_kX}(D;f)$。核心强制关系是单条轨道上 $k^{\Delta_-}\le C_X(kD)/C_X(D)\le k^{\Delta_+}$，$\Delta_\mp$ 为短端、长端唯一聚点的尺度维数；只看硬钉荷的上下可比不足以给出结论。

* 条件：用本单元 polar/recover.md 的非负梯度与零面、slope.md (2) 的磁荷斜率、20261211-ising-kac-fold 单元 extremal/capacity.md 的硬钉磁荷及小胞替换 (1)–(7) 与 amplitude.md 的正场远端 (1)、20261211-tangent-uniqueness 单元 transport/charge.md 的远端磁荷；从端点选择回原格用 20261211-ising-c4-10-replica-coupling 单元 hinge/exit.md 的首次退出 (1) 及其所引 20261211-ising-c4-07-radial-comparison 单元 sphere/conjugacy.md 的固定点附近长度候选。
* 范围：实际硬钉响应的膨胀序仍待证。原稿单条轨道两端经三倍算子的二重极限已补入并重读；核验只覆盖新增推导，未独立核验 07、10 单元的上游。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/polar/order.md#条件定理](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/polar/order.md#条件定理)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 单凭单调性与低阶变分上盖不能排除硬钉变分的全部近极值

`hard-pin-variation-monotonicity-insufficient` · 已排除的路线 · 候选 · 条件性

本单元的硬钉变分路线：若二、三倍率上的单向硬钉梯度序被违反，则对实际切线 $X$ 与 $Y=X(k\cdot)$、分离探针 $f$，变分值 $M_t=\sup_{g\ge0}[B_X(g/t)-D_Y(g)-\delta|g|]$ 在 $t\downarrow0$ 有正极限，其中 $B_X(h)=b_X(h)[f]-\epsilon(Q_X(h)+m_X(h)[f])$，$D_Y(g)=b_Y(g)[f]$，$b=DQ$ 为远端磁荷梯度，$m$ 为实倾斜磁均值；路线试图由 $M_t$ 的单调性与低阶变分上盖导出矛盾。此路不足：20261211-ising-kac-fold 单元的对数剂量反测（charge/escape.md (2)、(6)）表明，加入带阈值的对数剂量积分代价后原联合紧化会强迫细端逃逸；本单元进一步指出，把 $B_X$ 换为 $1-\epsilon Q_X$ 并取 $X=Y$ 的替代问题同样可有变分值正下界。因此单凭单调性和低阶变分上盖不能排除所有近极值，下一步须用两侧同一探针的具体关系，或能区分这个替代问题的其它输入。

* 条件：变分框架依赖 polar/order.md 与 polar/variation.md 的候选前件（20261211-ising-kac-fold 单元的硬钉磁荷与小胞替换、10 单元首次退出、07 单元局部长度等候选链）。
* 范围：排除的是只用单调性与低阶变分上盖的论证，不否定硬钉序本身，也不影响相关单元原有命题的量词。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/ATTEMPT.md#第十二批](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/ATTEMPT.md#第十二批)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/FORUM.md#精确三次幂和一层替换](https://github.com/ACACIA0047/research-atlas-cache/blob/fd81b9769759aef4427cefc4b7c2de2ae40c1de9/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/FORUM.md#精确三次幂和一层替换)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/polar/variation.md#变分值](https://github.com/ACACIA0047/research-atlas-cache/blob/792f2b43a607e66027f98f5f9d2bf6f9dc1ce93a/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/polar/variation.md#变分值)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 从一份磁律读出双侧齐次温度轨道

`homogeneous-orbit-from-one-law` · 候选 · 条件性

在三维零场最近邻铁磁 Ising 模型的一条实际原格序列上，记临界磁律为 X，原磁单位下逆温 β_c+κλ_R/(3R³) 的齐次自由对称磁律为 Y=μ_κ。由 Y 构造截顶磁平方 U_ρ(z)：把中心在 z、尺度为 ρ 的光滑概率窗读数的平方除以其 Y 方差，再在充分大的固定 L 截顶。取固定的分离体窗 f、g，令 d_Y(ρ)=Cov_Y(U_ρ(0),Y(f)Y(g))。记 ℓ_ρ 为同一 U_ρ 按原临界 X 所取的热荷，D_{X,κ}=lim_{ρ↓0}d_Y(ρ)/ℓ_ρ∈(0,∞)。对每个实数 q，先以 exp(q∫_{[-M,M]³}U_ρ(z)dz/d_Y(ρ)) 对 Y 作归一化倾斜，取 ρ↓0 的极限，再令 M→∞，所得 Y[q] 等于 μ_{κ+q/D_{X,κ}}。收敛包括 Schwartz 分布弱收敛和混合磁矩收敛。倾斜只需 Y 的读数。

* 条件：沿实际原格序列假定 X_R 在 Schwartz 分布空间弱收敛且全部混合矩收敛至 X。采用原磁单位 u_R≍g_R⁻¹ 和由固定非负光滑紧支概率窗 φ 定义的热单位 λ_R=L(X_R(φ)²)≍1/p_R。采用上游候选输入中的局部条件估计（偶 p_l/p_r、奇 g_l/g_r、条件一阶矩上界与全正臂前提）、滑动幂（1/2<α≤β<3/4、3/2<d<2、γ>0）、热秩一及热荷、分离热插入及其一致性。磁平方标尺采用双侧局部比较、偶混合、同一锐窗替换和充分大的截顶值。有限增量采用同列真实自由模型的替换结论。盒耗尽在目标逆温参数非正时用正负壁耦合，在目标为正时用偶相对比较及其无例外选相输入（正斜率、自由薄膜有序及其候选输入），外图为零场铁磁。温度紧段内的统一矩上盖采用局部上盖和 Wick，局部上盖采用真实升温下界、滑动幂和候选真实温度窗的全正臂上盖。
* 范围：同一最近邻模型、同一条实际原格序列、原临界磁单位和所选热单位下的零场自由对称态。先取固定盒内真实改温模型的格距极限，再令盒半宽趋于无穷。目标可位于临界两侧。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L7-L14](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L7-L14)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#一枚可测的标尺](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#一枚可测的标尺)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L3-L16](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L3-L16)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/input.md#证明所需的量词](https://github.com/ACACIA0047/research-atlas-cache/blob/36958900adeace991e50093971d2db2d9061ed46/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/input.md#证明所需的量词)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 不变平均下纯夹角控制迹二点，无须预先排除维数三偶标量

`invariant-excursion-pure-angle` · 候选 · 条件性

在三维临界 Ising 实际磁切线的非固定集 $S$ 上，设 $b$ 为单位距应力迹二点，$E_1$ 为两热波单位尺度夹角正切平方。存在固定紧集 $D'\subset S$，使所有伸缩不变正测度 $m$ 在 $0<\int b\,dm<\infty$ 时同时满足 $\int b\,dm\lesssim\int\sqrt b\,dm\lesssim\int_{D'}E_1\,dm\le\int E_1\,dm\lesssim\int b\,dm$。

* 条件：依赖固定点与零迹等价、热波全尺度估计、单份波形分离、任意长停留段的迹幅积分界和非固定轨道不能整条困在固定集小邻域等候选。按最近过去或首次未来访问分解。
* 范围：允许无穷总质量、只访问一次的轨道和局部维数三方向。无须端点平衡。该比较不能独自排除非固定切线。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/excursion.md#命题与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/a47b707a1e0ed654d930c4bf98745a0d592beec3/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/excursion.md#命题与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/excursion.md#把停留段归到访问点](https://github.com/ACACIA0047/research-atlas-cache/blob/a47b707a1e0ed654d930c4bf98745a0d592beec3/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/excursion.md#把停留段归到访问点)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/ATTEMPT.md#lacia-的判断](https://github.com/ACACIA0047/research-atlas-cache/blob/4f318815312b06ff7691b55e8475c8418a97a573/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/ATTEMPT.md#lacia-的判断)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:11:16+08:00

### 不变平均下的迹二点与两热波夹角及单次热时读数

`invariant-trace-heat-angle-identity` · 候选 · 条件性

在实际磁切线上取伸缩不变测度 $m$，单位距应力迹二点满足 $0<\int b\,dm<\infty$。令 $H=M^2,Q=\Lambda^2$，$U$ 为全偶首项，$c_X$ 为其系数，$\zeta$ 为对偶代表，$V=e^{-Q/2}\zeta,\ W=e^{Q/2}e^{-H/4}U$。则 $\int b\,dm\asymp\int(\|V\|^2\|W\|^2-1+|4c_X(Qe^{-H/4}U)-2|^2)\,dm$。

* 条件：采用两种波、压力、谱隔离、单份下界、图传递及各自的候选上游。
* 范围：允许测度总量无穷。只是同一伸缩不变测度的积分比较，没有证明右端为零。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/angle.md#L3-L20](https://github.com/ACACIA0047/research-atlas-cache/blob/991dc17b9015ea259c3af7383690dbd6808ebdda/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/angle.md#L3-L20)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/angle.md#L22-L31](https://github.com/ACACIA0047/research-atlas-cache/blob/991dc17b9015ea259c3af7383690dbd6808ebdda/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/angle.md#L22-L31)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:24:07+08:00

### 唯一性若失败，显著夹角与严格低于半阶的实际本征波在同一批切线上出现

`joint-angle-physical-low-mode` · 候选 · 条件性

若三维临界 Ising 全格距唯一性 C 失败，则在按单位距迹二点 $\int b\,dm=1$ 归一的回归平衡测度上，存在统一正数 $\epsilon,q,\eta,\rho,c_0$，至少 $c_0$ 质量的实际切线同时满足 $b(X)\ge\epsilon$、热波夹角正切平方 $E_1(X)\ge q$，且偶内部振子 $T_X=(M^2+\Lambda^2)/2$ 有单位本征波 $e_X$，$0<\lambda_X\le1/2-\eta$、$|\langle V_1,e_X\rangle|^2\ge\rho$。$V_1$ 是对偶热波。

* 条件：依赖端点平衡测度、低次幂停留段积分、负部谱矩下界和指数包络上界、夹角小值集估计、统一有限秩与无零质量原子等候选。
* 范围：加强 nonfixed-recurrence-actual-low-oscillator 的选集结论。只在所选集合上有统一缺口，未断言两束波检出同一本征态。弱零列下界不约束这批真实本征向量。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/spectrum.md#同一批实际低波](https://github.com/ACACIA0047/research-atlas-cache/blob/a47b707a1e0ed654d930c4bf98745a0d592beec3/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/spectrum.md#同一批实际低波)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/ATTEMPT.md#L44-L52](https://github.com/ACACIA0047/research-atlas-cache/blob/4f318815312b06ff7691b55e8475c8418a97a573/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/ATTEMPT.md#L44-L52)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:11:16+08:00

### 一张非高斯格边累积量表在二、三倍率下的余弦检验 C

`lattice-edge-table-two-multiplier-cosine-criterion` · 候选 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）原格上，取偶数 $m\ge2$，$T=T_{3m}$ 为从格边差矩母函数扣去二、四阶累积量指数后取导数得到的 $3m$ 阶表。对 $R=2^j$、$d=\lfloor\sqrt R\rfloor$，令 $\Gamma_R$ 为首端都在 $(-R,R)^3$ 内、按 $|x_i-x_j|_\infty\le d$ 连接后每个连通分量恰含三枚标号且各分量锚点（最小标号首端）相距大于 $10d$ 的 $3m$ 元正向格边组；$D_k\mathbf e$ 把每个分量的三条边同步平移 $(k-1)x$（$x$ 为锚点，$k=2,3$）。令 $c_m(R,k)=\sum_{\Gamma_R}T(\mathbf e)T(D_k\mathbf e)/(\sum T(\mathbf e)^2\sum T(D_k\mathbf e)^2)^{1/2}$。则存在有限偶数 $m_0$，对任意固定偶数 $m\ge m_0$，Comparator C 当且仅当 $\lim_{j\to\infty}(c_m(2^j,2)+c_m(2^j,3))=2$。该检验无需选磁场单位，也不需预先找出远磁荷非零的三边图样。

* 条件：沿用本单元 screen/cluster.md (1)–(3) 三边组集中的候选输入；有限阶充分性依赖 20261211-conformal-locality 单元 choice/variation/speed.md (1) 的有限阶速度、20261211-ising-c4-07-radial-comparison 单元 sphere/conjugacy.md 的有限阶共轭与 drift/length.md 的消漂候选链。
* 范围：$m_0$ 为速度稿有限表内最大磁阶与二的最大值，未给显式数值；由 C 推余弦趋二的方向不用有限阶速度或消漂。尚未取得余弦的原格下盖，也未证明余弦趋一。子任务条件推导，作者端未作全链独立核验。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/screen/cosine.md#原格量](https://github.com/ACACIA0047/research-atlas-cache/blob/034c4adec29c4f31cfc12f4260af7fbe87432f76/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/screen/cosine.md#原格量)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/screen/cosine.md#返回原格](https://github.com/ACACIA0047/research-atlas-cache/blob/034c4adec29c4f31cfc12f4260af7fbe87432f76/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/screen/cosine.md#返回原格)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### C 失败时分层询问差表的有号读数随层数指数增长

`layered-query-difference-table-exponential-growth` · 候选 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）原格上，若有一条无尺度律的实际切线 $X$ 及实现它的整数半径列，则可固定四枚质量任意小的非负小面窗，以两份独立原格自旋之差在这些窗上的归一读数 $z_{R,i}$ 为输入，按半径由大到小分层询问，构造有序圈测试 $L_d$：在任意预置宽度 $H>0$ 的复管域 $|\operatorname{Im}z_{R,i}|\le H$ 中 $\sup|L_d|\le C_He^{-\alpha d}$，且各固定阶 $l$ 的逐输入导数绝对和至多 $C_{H,l}(1+d)^le^{-\alpha d}$，而在真实差表的有号测度 $\nu$ 上 $\langle\nu,L_d\rangle_*\ge b_0e^{\beta d}$ 随询问层数 $d$ 指数增长；另有按对数层数分组询问、有号读数随总圈数线性增长的版本。按候选输入，C 等价于：对每一列和固定模板的这类有序圈测试，复管内一致趋零蕴含有号读数极限有界。

* 条件：沿用本单元 bias/station.md (1)–(3) 的原站法向、bias/cycle.md 的两环互换、bias/observable.md (1)–(3) 的真实差表与所引实际模型候选输入，尤其 20261211-ising-c4-07-radial-comparison 单元的固定点选择。
* 范围：这是否定 C 时的必要结论；所缺的是在真实原格有号测度上证明这种有界性，尚不能把复管的逐输入上盖换为逐圈的独立上盖。若各圈可分别挑选不同输入，绝对和上盖会随层数指数增大。分层读数新增推导作者端独立核对。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/search.md#输入和量词](https://github.com/ACACIA0047/research-atlas-cache/blob/5c3f0bba55d7ab2ba07c32971954c1cd817fc3d3/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/search.md#输入和量词)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/search.md#复管域上一致小的读数](https://github.com/ACACIA0047/research-atlas-cache/blob/5c3f0bba55d7ab2ba07c32971954c1cd817fc3d3/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/search.md#复管域上一致小的读数)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 小非负源的远端磁响应恢复局部全律

`local-law-from-magnetic-charge` · 候选 · 条件性

取一条三维临界 Ising 方差归一磁切线 X 或其固定正倍数。固定两个非负光滑紧支概率窗 φ、ρ，令 ρ_y=ρ(·−y)，并用 e^{X(f)} 倾斜定义 E_f。磁响应 L_X(f)=lim_{|y|→∞}E_f X(ρ_y)/E[X(φ)X(ρ_y)] 存在。对有界开集 D，知道所有支撑紧含于 D、振幅充分小的非负光滑源 f 的 L_X(f)，即唯一决定 X 在 D 内的场律。

* 条件：沿用局部读数的全尺度输入和有号图样磁首项。
* 范围：逐条实际切线或其固定正倍单位，恢复范围为源所遍历的有界开集。无需预先识别二点核随距离的形状。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L50](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L50)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/charge.md](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/charge.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 由截顶磁平方读出体温度形变

`magnetic-square-temperature-deformation` · 候选 · 条件性

设 $Y$ 是沿原格列、用原磁单位取得的齐次零场自由模型 $J=\beta_c+\kappa\lambda_R/(3R^3)$ 的磁场律。取单位球内的非负光滑概率窗 $\psi$，令 $Z_\rho(z)=Y(\rho^{-3}\psi((\cdot-z)/\rho))$、$U_\rho(z)=\min\{Z_\rho(z)^2/E_Y Z_\rho(z)^2,L\}$。取分别支在 $\pm e_1/8$ 附近半径 $1/100$ 球内、在各自中心邻域严格正的非负光滑概率窗 $f,g$，令 $d_Y(\rho)=\operatorname{Cov}_Y(U_\rho(0),Y(f)Y(g))$。对任意实有界紧支三维表 $h$，以 $\exp\{\int h(z)U_\rho(z)\,d^3z/d_Y(\rho)\}$ 倾斜 $Y$ 并除以其 $Y$ 期望，所得概率律在 $\rho\downarrow0$ 时于 $\mathcal S'$ 上弱收敛，所有 Schwartz 磁矩也收敛。其值是同列真实零场自由模型 $J_e=\beta_c+\lambda_R(\kappa+h_R(i(e))/D_{X,\kappa})/(3R^3)$ 的磁极限，其中 $i(e)$ 为键的起点，$h_R$ 为格胞平均，$D_{X,\kappa}=\lim_R E_J[\lambda_R(\sigma_i\sigma_j-E_J\sigma_i\sigma_j)X_R(f)X_R(g)]\in(0,\infty)$ 取原点起始的键。

* 条件：使用磁平方标尺及其局部替换：原文要求某一实际磁切线 $X$ 的输入、双侧局部比较、偶混合与同一锐窗替换所用的格点和磁场输入，并使用真实齐次零场自由态 $Y=\mu_\kappa$ 在原磁单位下的存在性。若起点为降温单支，先和其翻号取等权和。用原临界律 $X$ 的热荷 $\ell_\rho=\Lambda_X(U_\rho)$，其中截顶读数的方差分母仍取 $Y$ 的方差，且 $d_Y(\rho)/\ell_\rho\to D_{X,\kappa}\in(0,\infty)$。采用充分大的固定截顶 $L$，也可最后令 $L$ 趋于无穷。
* 范围：沿给定实际磁切线的同一原格列，使用三维体磁窗。磁探针与改温区可完全重叠，未要求两边的三维场律局部绝对连续。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L3-L16](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L3-L16)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#一枚可测的标尺](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#一枚可测的标尺)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#换用新方差](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#换用新方差)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 带标磁隙一阶导数的平面律判据

`marked-gap-derivative` · 候选 · 条件性

在周期柱 C_a×C_{a²} 上，令 W(t)=e^{tF/2}We^{tF/2}，D(F) 为首两传递本征值对数比在零处的导数乘以 −⌊b/a⌋，其中 b=a²。取沿长轴约在 ±b/3 的两枚标记自旋 σ_u,σ_v，D(Aσ_uσ_v)/D(σ_uσ_v) 以一致指数小的相对误差读出中央的翻号偶记录 A 的期望。取 a=N²、b=N⁴，在中央用宽 N 的实光滑紧支磁窗求和。所有偶阶带标矩在固定非零非负窗下方差归一后都有极限，等价于三维方差归一磁场全律唯一。

* 条件：采用零动量谱隙及其全部输入，读出全律另用单面重建的全部输入、原格赔率比较、翻号偶比较、Wick 上界和单面迹。
* 范围：磁隙导数取零扰动。标记与中央区域相隔许多短周期，唯一性判据沿指定的柱尺度 a=N²、b=N⁴。各偶阶比值的收敛仍待证。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/harnack/slope.md#与全律唯一性的等价](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/harnack/slope.md#与全律唯一性的等价)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 同一临界原场的质量一磁律重复判据

`mass-one-law-repetition-and-stabilizer` · 候选 · 条件性

设 X 为三维零场最近邻铁磁 Ising 的一条实际临界磁切线，X_t=μ_{−t} 为其升温磁场，m_X(t) 为其轴向指数质量。记 φ_r=r⁻³φ(·/r)，定义质量一磁律 S_X(t) 为 X_t(·/m_X(t))/√E[X_t(φ_{1/m_X(t)})²] 的律。对 t₁,t₂>0，S_X(t₁)=S_X(t₂) 当且仅当 s=m_X(t₁)/m_X(t₂) 属于原临界场的尺度稳定子，即将 X(s·) 按同一窗 φ 重新标为方差一后与 X 同律。

* 条件：原临界场和热单位均按同一窗 φ 标定。采用变温全律换算的充要条件及其输入、正的轴向指数质量和质量尺度变换。充分性采用升温质量的严格正斜率，其输入包括极点解析、变温热差及其输入，原文明列所用的谱等前提，特别是相应的欧氏性。
* 范围：同一个原临界场、同一条实际磁切线的两个升温参数。等式指质量与磁幅归一后的全律。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L51-L56](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L51-L56)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L36-L47](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L36-L47)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/limit.md#由热臂直接得到的尺度关系](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/limit.md#由热臂直接得到的尺度关系)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/slope.md#L3-L10](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/slope.md#L3-L10)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 二次位置时钟首态在缩小半径下回到面磁迹，对全部切线一致

`near-surface-first-state-surface-trace` · 候选 · 条件性

对每一枚实际磁切线 $X$（按其轴距一二点定磁单位，$g_X(t)=\sqrt{K_X(t)}$，$c(r/R)^\beta\le g_X(R)/g_X(r)\le C(r/R)^\alpha$，$1/2<\alpha\le\beta<3/4$），令 $v_r^x$ 为二次位置时钟（速率 $r+|y|^2/r$）的正取向单位非真空首态沿面平移到 $x$，$P_t=e^{-tA}$ 为真面热半群，$\xi_X$ 为面磁迹。固定非负光滑紧支面窗 $\psi$，令 $Z_X(r)=\|v_r(\psi)\|/\|\xi_X(\psi)\|$，$v_r(f)=\int f(x)v_r^x\,d^2x$。则对每个实光滑紧支面窗 $f$，$\lim_{r\downarrow0}\sup_X\|v_r(f)/Z_X(r)-\xi_X(f)\|=0$，$c\le Z_X(r)g_X(r)\le C_\varepsilon r^{-\varepsilon}$；固定正高度的物理预测也逐点收敛，$\sup_X\|P_tv_r^0/Z_X(r)-u^0_{X,t}\|\to0$，$u^0_{X,t}$ 为原磁点的预测。另有：任一列切线上两份递增近本征列合并（差及 $B^{1/2}$ 差趋零），首态谱投影秩一，热流归一后一致趋于首态，且切线收敛时谱底与首态强连续。

* 条件：以本单元弱局部性 (exterior/boundary.md)、分离估计与强极限 (exterior/time.md)、梯度比与联合平均 (ground/picone.md、ground/average.md) 及二次时钟稿等候选为输入，另用 20261211-ising-c4-05 的清洁中转 (1)、20261211-tangent-uniqueness 的有号首项、局部余项、滑动幂与计数；结论经与 20261211-tangent-uniqueness、20261211-scale-rigidity 两端交叉核对。
* 范围：每枚切线的首态陈述，常数对切线一致；不要求首态射线按 $P_t$ 传递，也不要求尺度律。左边的 $v_r$ 并未换成磁点：缩到边界后的强收敛尚不能把正半径首态替换为磁点，这需要射线关系（见 first-state-ray-transport-power-kernels）。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/exterior/record.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/1c567d9e8a9ee5e43d82116b099a7f7830a98521/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/exterior/record.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ground/strong.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/1c567d9e8a9ee5e43d82116b099a7f7830a98521/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ground/strong.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#近面首态与正高度](https://github.com/ACACIA0047/research-atlas-cache/blob/41bcf38ea8aa95639c9071cb492741d00c2ca24e/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#近面首态与正高度)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 单个非偶阶倒根幂和决定全律并给出 C 的等价判据

`non-even-reciprocal-root-power-sum-determines-law` · 候选 · 条件性

取实数 $p>4/3$ 且 $p$ 不是偶整数。对题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）的实际切线 $X$ 与非零非负光滑紧支窗 $f$，令 $r_j(X,f)$ 为 $Ee^{itX(f)}$ 的全部正根（按重数），$S_{p,X}(f)=\sum_jr_j(X,f)^{-p}$。若两条实际切线满足 $S_{p,Y}(f)=cS_{p,X}(f)$ 对所有这样的窗成立（$c>0$ 固定），则 $Y\overset{\rm law}{=}c^{1/p}X$。因此对任一固定参考概率窗 $f_0$，以原格未定标的格胞权形成 $S_{p,R}$，Comparator C 等价于：对每一非负光滑紧支概率窗 $f$，$\lim_{R\to\infty}S_{p,R}(f)/S_{p,R}(f_0)$ 存在；例如可单取 $p=3$。偶整数被排除，因为偶整数阶幂和恰是单个有限阶累积量（$p=2$ 为二点，$p=4$ 为四阶累积量）。

* 条件：采用本单元 coefficient/entropy.md（磁荷对数积分稿）的候选输入，包括 20261211-tangent-uniqueness 单元 transport/charge.md (2)–(5) 的局部磁端与全律恢复、field/rayleigh.md (5) 的严格亚二次增长，以及 20261211-scale-rigidity 单元 response/cubic.md (2) 的两窗三次式。
* 范围：不要求尺度协变或二点同律；不证明判据右边。$4/3<p\le4$ 时另有幂和凸性（coefficient/fraction.md）。候选推导，未独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/coefficient/power.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/1576e5778a1b2a94cd33ba1fb63e6b4d1d1d368f/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/coefficient/power.md#结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 非尺度切线的伸缩 Fisher 信息在任意线性修正后仍有体积下界

`non-scaling-dilation-fisher-volume-lower-bound` · 候选 · 条件性

对题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）的实际磁切线 $X$，在 $D_L=(-L,L)^3$ 内观察 $Y=X+W$（$W$ 为独立标准白噪声），$J_L(X,A)$ 为无穷小空间伸缩 $X(e^s\cdot)$ 与线性变形 $X+sAX$ 在 $s=0$ 对报告律一阶响应之差的 Fisher 量（对盒内柱多项式 $F$ 取 $|d(F)-d_A(F)|^2/\operatorname{Var}F(Y)$ 的上确界），$A$ 为 $L^2(D_L)$ 上任意有界实算子。若 $X$ 无尺度律，则存在 $c_X>0$，使所有充分大 $L$ 有 $\inf_{\|A\|_{\rm op}\le c_XL}J_L(X,A)\ge c_XL^3$（早先面积稿给 $c_XL^{4a}$，$1/2<a<3/4$ 为全尺度磁指数下界）；若 $X$ 有维数 $\Delta$ 的尺度律则 $J_L(X,-\Delta I)=0$。因此只要每条切线各有一列 $L\to\infty$ 与 $\|A_L\|=o(L)$ 使 $J_L(X,A_L)=o(L^3)$，即排除所有非尺度切线；再接消漂候选链，该条件与 Comparator C 等价。

* 条件：依赖本单元 area.md (4)–(7) 的磁矩见证及其输入：intertwine/momentum.md (2)、(6) 的动量正则区、intertwine/multiplier.md (3)–(5) 的全空间乘子，20261211-tangent-uniqueness 单元 fk/mixing.md 的两盒混合与 fk/even.md 的偶读数平方增益；seam/peak.md (1)–(9)（真场开壳分隔、有限字母观测、翻号偶混合与紧性）、seam/frequency.md (1)–(8)（外侧单磁腿导数、动量谱比较）、fisher/carrier.md (3)–(8)（奇投影、严格三近一远、磁荷换元）。与 C 的等价另用 20261211-ising-c4-07-radial-comparison 单元 sphere/conjugacy.md 的有限阶共轭与 drift/length.md 的原格轨道长度候选链。
* 范围：$A$ 无须是乘法、卷积、自伴或局部算子，也不要求有极限；不用消漂链时只刻画每条切线是否有尺度律。反向的次体积上盖尚未取得。作者端复读了峰、频率、三窗融合等新增步骤，依赖各稿注明的候选前提，未经独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/seam/volume.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/034c4adec29c4f31cfc12f4260af7fbe87432f76/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/seam/volume.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/area.md#结论和输入](https://github.com/ACACIA0047/research-atlas-cache/blob/1f6b26969bbc0751956546fd34b22600d768b615/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/area.md#结论和输入)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 非固定回归若完全靠近固定集则有号压力矩严格为正

`nonfixed-near-fixed-set-signed-pressure` · 候选 · 条件性

在三维临界 Ising 手稿的同一份回归平衡测度 $m$ 上，以 $b$ 表单位距迹二点、$\Phi$ 表迹质量的有号测度，$I=\int (u^2-1)\,d\Phi(u)$。两热波振子交叉项的平均为 $-I/4$，且 $|I|\le C\int b\,dm$。若测度支撑在谱隔离稿指定的固定集邻域，且有非固定回归，则 $I>0$。

* 条件：采用迹质量、两波传递、高斯余项、对偶关系和固定集谱隔离的候选链，保留 $\int b\,dm<\infty$ 及 $\int b^{\theta/2}dm<\infty$ 的可积条件，$0<\theta<1$。
* 范围：仍缺压力矩的相反符号或其它矛盾，未证明回归支撑必在该邻域。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/pressure.md#L3-L20](https://github.com/ACACIA0047/research-atlas-cache/blob/acfda27acf49da104ab3591406c6c0381ce0d431/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/pressure.md#L3-L20)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/isolate.md#L52-L64](https://github.com/ACACIA0047/research-atlas-cache/blob/365c368e34f702ad89b4644cf7021bc77a974100/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/isolate.md#L52-L64)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:24:07+08:00

### 唯一性若失败，实际偶空间必有严格低于半阶的本征波

`nonfixed-recurrence-actual-low-oscillator` · 候选 · 条件性

对三维最近邻临界零场 Ising 自由态，若全格距唯一性 C 失败，可选非固定磁切线的回归平衡测度 $m$，单位距应力迹二点 $b$ 满足 $0<\int b\,dm<\infty$ 和 $\int\sqrt b\,dm<\infty$。在正测度的一族实际切线上，翻号偶内部振子 $T_X=(M^2+\Lambda^2)/2$ 有本征值 $0<\lambda_X<1/2$，相应本征波可取横反射偶，且与全偶首项的对偶热波 $V=e^{-\Lambda^2/2}\zeta_X$ 不正交。$M$ 为质量，$\Lambda$ 为内部长度。

* 条件：依赖高斯余项、单余弦差、弱零严格余量、低谱秩、回归二择的端点论证及回归平衡等候选。
* 范围：无须假定双迹远端核为零。没有得到统一的本征值缺口，也没有排除实际低谱。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/below.md#L3-L35](https://github.com/ACACIA0047/research-atlas-cache/blob/c4d1f0563f8d4ece023439124d1423232973fb10/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/below.md#L3-L35)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/gaussian.md#L3-L14](https://github.com/ACACIA0047/research-atlas-cache/blob/c4d1f0563f8d4ece023439124d1423232973fb10/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/gaussian.md#L3-L14)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:24:07+08:00

### 离对角偶矩商的渐近半正定判据

`off-diagonal-moment-ratio-criterion` · 候选 · 条件性

令 M_R(A) 为按高斯窗方差一的格胞规范归一的偶点矩。在一枚固定有内点的开盒内取任意多个 l 点表 A_i，全部物理点互异。矩阵非对角项 Q_{ij}=M_{kR}(A_i∪A_j)/M_R(A_i∪A_j)。全律唯一等价于对每个固定 l 存在 C_l，使所有这些表及实权 v 都有 liminf_{R→∞}inf_{k≥1}∑_{i≠j}v_iv_jQ_{ij}≥−C_l∑v_i²。C_l 与点数和最小间距无关。只取 l=1 足以检验二点唯一。

* 条件：采用分离点矩极限、GKS、Wick 及粗细网格可以任一次序实现两条切线的工作输入。原格所需的矩商下界待证。
* 范围：有理点与有理权足够，k 为整数，检验在固定开盒及各个固定点数阶上进行。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L62](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L62)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-ratio.md#两种有限表](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-ratio.md#两种有限表)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 一侧正场掩码缺口等价于全律选择

`one-mask-pressure-selection` · 候选 · 条件性

任取正场读数 J=L 或 B，L_Z(h)=E_hZ(h)−Var_h Z(h)，B_Z(h)=2log E e^{Z(h)}−E_h Z(h)。在增长物理盒 Ω_R 内，取所有粗胞合集 A 和正整数 n，令 D_J(R,k) 为 [J_{X_R}(n1_A)−J_{X_{kR}}(n1_A)]/(n²|Ω_R|) 的上确界。若两网格趋向同律切线则 D_J→0，异律则下极限严格为正。全律唯一等价于 liminf_{R→∞}limsup_{k→∞}D_J(R,k)=0，一个比较方向足够，也可统一取反方向。

* 条件：采用格胞方差规范、严格幂、全正边界臂、GHS、Wick、固定盒传递与局部化工作输入。实际网格的一侧体积次阶缺口仍待证。
* 范围：增长物理盒、单个粗胞合集和单一正整数强度，格宽分母 R、kR，内层取整数倍率。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L58](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L58)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-current.md#只在一枚增长盒内放置掩码](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-current.md#只在一枚增长盒内放置掩码)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 单侧压强缺口定量控制高斯窗矩

`one-sided-pressure-gap-moment-control` · 候选 · 条件性

方差归一网格 X_R 与 X_{kR} 上，用 B_Z(h)=2log E e^{Z(h)}−E_h Z(h)。令 D_B 为正整数 n 乘同一粗胞合集指示的单侧 B 差除以 n² 和盒体积的上确界。写 ε=max(D_B,R^{-1},L_R^{-1})，L_R 为增长盒边长。系数和至多一、平移量至多一的非负高斯窗组合上，压力差至多 Cε^{1/40}。任意固定 m 阶的这些平移高斯窗联合矩差至多 C_m ε^{1/80}，常数与整数倍率无关。可取两个方向中较小的缺口。

* 条件：采用单掩码比较、严格幂、全正边界臂、GHS 与 Wick 的工作输入。若截断强度 n≤N，在 ε 中另加入充分大常数乘 N^{-8}。原格缺口自身的趋零待证。
* 范围：有限网格，固定矩阶，使用高斯参考窗及其指定范围的平移。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L61](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L61)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-rate.md#一侧压强缺口控制有限网格的全部高斯窗矩](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-rate.md#一侧压强缺口控制有限网格的全部高斯窗矩)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 固定耦合方向下的轨道端点维数排序

`one-way-orbit-endpoint-order` · 候选 · 条件性

设 X 遍历三维临界 Ising 的实际磁切线，切线用固定高斯窗归一为方差一。记 A_X(r) 为参考窗在尺度 r 的标准差，D_sX 为倍率 s 下的方差一伸缩。对每条 X，只对 (X,D_sX) 在 s=2,3 时要求同向的低阶局部联合律，即可使其伸缩轨道在 r→0 和 r→∞ 两端的所有聚点均有尺度律。当方向统一为 X 输入、D_sX 输出时，若 X 不是固定点，至少一个 s∈{2,3} 满足 lim_{r↓0} A_X(sr)/A_X(r) > lim_{r→∞} A_X(sr)/A_X(r)。因此每对小尺度端点 U 和大尺度端点 V 的维数满足 Δ_U<Δ_V。维数在尺度固定点上连续，可由固定参考窗的二倍标准差比读出。统一采用反向联合律时，−Δ 从小尺度端点到大尺度端点严格增加。

* 条件：沿用同轨道换算 (3) 与低阶两端比较 (1) 及其候选输入，包括固定尺度标准差的共同正上下界、两端标准差可比性和取等推出当前真实边际同律的判据。对每条实际切线 X 及 s=2,3，假定存在方向统一的平移不变联合律，且有一对磁窗的跨层配对非零。给定输入时，输出的任一局部实磁窗的一次、二次、四次条件矩只读同一区域的输入。尚未为真实格距构造该联合律。
* 范围：逐条实际切线的方差一伸缩轨道及其两端聚点。只在二倍和三倍上要求耦合。维数的严格排序适用于非固定轨道的每一对两端聚点。已经各自尺度协变的两条场之间无需另设耦合。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/hinge/exit.md#在低阶单向判据中的应用](https://github.com/ACACIA0047/research-atlas-cache/blob/0be3a14577a1033a795a9cdb1c7f0ff861a91b5b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/hinge/exit.md#在低阶单向判据中的应用)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/hinge/four.md#L3-L12](https://github.com/ACACIA0047/research-atlas-cache/blob/0be3a14577a1033a795a9cdb1c7f0ff861a91b5b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/hinge/four.md#L3-L12)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/hinge/order.md#同一条伸缩轨道](https://github.com/ACACIA0047/research-atlas-cache/blob/0be3a14577a1033a795a9cdb1c7f0ff861a91b5b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/hinge/order.md#同一条伸缩轨道)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:53:43+08:00

### 弱零下界以下的振子谱投影秩一致有界

`oscillator-uniform-low-rank` · 候选 · 条件性

在三维临界最近邻零场 Ising 自由态的实际磁切线上，设质量与内部长度分别为 $M,\Lambda$，$\mathfrak h_s=(s^{-2}M^2+s^2\Lambda^2)/2$。若在变动切线的谱紧超积中去掉强副本后有共同下界 $\lambda_*$，则每个 $0<\lambda<\lambda_*$ 有 $\operatorname{rank}\mathbf1_{\mathfrak h_s\le\lambda}\le k_\lambda<\infty$，对所有切线和 $s>0$ 一致。

* 条件：用热传递、点源计数、低带、正代表递推和强副本等候选。取 $\lambda_*>1/2$ 时另需正规部分的严格余量。
* 范围：作用于两种翻号对称性的正质量内部空间。秩有限不排除实际低谱。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/track/volume.md#L1-L14](https://github.com/ACACIA0047/research-atlas-cache/blob/beb99bac923a8ea707c68937a116b23ff7bd6e7a/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/track/volume.md#L1-L14)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:24:59+08:00

### 同一重叠的单向预测方差判据

`overlap-prediction-variance-criterion` · 候选 · 条件性

两份独立格胞场 X_R、X_{kR} 在增长盒内以同一个粗胞集 A 的指示源分别正倾斜。取 E⊂A，将同一粗胞的两层平均场乘积在 E 内积分为 U_E。记 D(R,k) 为 Var(E[U_E∣X_R])−Var(E[U_E∣X_{kR}]) 在所有嵌套粗胞集上的最大值除以盒体积，则 0≤D≤C。两格趋向同律切线时 D→0，趋向异律切线时 D 的下极限严格为正。因此全律唯一等价于 liminf_{R→∞}limsup_{k→∞}D(R,k)=0。

* 条件：采用格胞方差规范、分离点矩与严格幂、全正边界单臂上盖、GKS、GHS、Wick 及粗细取整的工作输入。实际原格的方差缺口消失待证。
* 范围：只需一个差的方向和一列粗格成功，内层为充分大整数倍率。盒边长可按任意指定方式趋于无穷。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L64](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L64)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-variance.md#两层各自知道的重叠](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-variance.md#两层各自知道的重叠)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 若每枚实际切线各有尺度律则得 Comparator C（排除慢漂移的条件主稿）

`per-tangent-scale-law-implies-comparator-c` · 候选 · 条件性

对固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态，主张：若每一枚实际归一磁切线都各自具有尺度律，且下列工作稿前提成立，则 Comparator C 成立，即按格距确定的正归一化在全部正实格距下有非零弱极限且全部混合矩收敛，任意确定正单位所得的非零弱子列极限只差正常数，无需纯幂定标，也不预设边际重数或三点、四点型的非退化。证明链为：对每一枚有尺度律的切线 $X$，在固定的同一解析分块映射 $T$ 与任意给定阶 $n$ 下，用球面源流的局部插入、形式梯度与有限程代表构造形式共轭 $T(\widetilde q(g))=\widetilde q(B_{\log b}g)$（至 $n$ 阶），核方程由二次范数仪器收缩解出；整闭包与 Artin 逼近给实际解析势 $H$ 的相对梯度估计；有限维约化与双曲补给局部函数 $E$ 及短路径估计 $\sum_j\|z_{j+1}-z_j\|\le C(|E(z_0)|^{1-p}+|E(z_k)|^{1-p})$；若场聚点不唯一，$X$ 附近的轨道段两端字母状态趋于 $q(X),q(X')$ 而路程趋零，与不动点编码的单射矛盾。

* 条件：前提一：每一枚实际归一磁切线各自有尺度律。这是主张的出发假设，未证明。前提二：所引工作稿全部成立，包括 20261211-tangent-uniqueness 的整核收敛、交叉比、严格滑动幂、有号首项、局部读数、选择条件与局部漂移；20261211-conformal-locality 的共形提升（ward/sum，使用单枚切线的尺度律）、球面空间、低能谱、无穷远读数、实际原格速度与一步二次式；20261211-scale-rigidity 的周期逼近；以及本单元有限字母报告、解析映射、谱识别、精确报告、局部插入、换元、球面恒等式、有限程代表、单胞修正、解析读出、整闭包与 Artin 逼近、有限维约化等候选步骤。前提三：混合矩、非零性与换单位由 ising 协调区的量词归约（review/uniqueness/README.md）接上。
* 范围：从“每枚切线各有尺度律”到 C 的这一步本身是有条件的，依赖上列候选前提；新增长链只经同端三份子任务的条件审读（见 FORUM.md 的“独立审读”节），未重核上游长链，未作形式化。只找到一枚有尺度律的切线不够，存在一枚这样的切线也不排除轨道进出；含非尺度协变切线的情形未处理，未建立全局单调函数，也未证明每枚切线有尺度律。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md#球面源流与原格解析分块的有限阶共轭](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md#球面源流与原格解析分块的有限阶共轭)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md#推论和边界](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md#推论和边界)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/drift/length.md#对实际原格轨道的应用](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/drift/length.md#对实际原格轨道的应用)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#排除慢漂移的条件主稿](https://github.com/ACACIA0047/research-atlas-cache/blob/41bcf38ea8aa95639c9071cb492741d00c2ca24e/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#排除慢漂移的条件主稿)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 两次正源的压强曲线只需控制正向简单穿越次数

`positive-profile-crossing-count` · 候选 · 条件性

固定三维最近邻临界零场自由态，任取固定非负非零光滑紧支窗的有理平移与正有理系数有限和 $f$，峰值小于预设的 $\epsilon>0$。设 $p_i$ 为尺度 $R$ 下的格胞积分，以恒场 $h$ 的磁化 $m(h)=e^{-u}$ 定义 $B_R(f,u)=\log E_h\exp(e^u\sum_i p_i\sigma_i)-\int f$。调 $u_R$ 使 $B_R(f,u_R)=1$，记 $W_R=B_R(2f,u_R)$。全律唯一性 C 等价于每个这样的 $f$ 的 $W_R$ 有极限，也等价于几乎每个 $\ell\in(2,4)$ 上每个给定窗的正向简单穿越只有有限次。

* 条件：使用单窗反演、正实恒场传递、伸缩紧性与换单位等候选。
* 范围：对每个窗分别取几乎处处水平。若唯一性失败，则有固定窗在某开区间内几乎每个水平上都双向穿越无穷多次。未证实际穿越的上界，无需先假设尺度律。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/shear/crossing.md#L3-L23](https://github.com/ACACIA0047/research-atlas-cache/blob/da120a7e3b87cbeeb319dbbead80fecaf1ccc4fa/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/shear/crossing.md#L3-L23)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/shear/crossing.md#L25-L45](https://github.com/ACACIA0047/research-atlas-cache/blob/da120a7e3b87cbeeb319dbbead80fecaf1ccc4fa/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/shear/crossing.md#L25-L45)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/shear/recover.md#L3-L12](https://github.com/ACACIA0047/research-atlas-cache/blob/da120a7e3b87cbeeb319dbbead80fecaf1ccc4fa/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/shear/recover.md#L3-L12)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:26:51+08:00

### 一枚非负源分离紧切线集

`positive-source-compact-family-separation` · 候选 · 条件性

用高斯方差归一的正场读数 J=L 或 B，其中 L_Z(h)=E_hZ(h)−Var_hZ(h)，B_Z(h)=2log E e^{Z(h)}−E_hZ(h)。对单条切线和不含它的紧切线集，分别存在一枚非负光滑紧支源在所选方向给出严格间隔，两种方向均可。加入磁荷异号及两源展开后，对任意两个非空不交紧切线集，可用一枚非负光滑紧支源的 J 在两族之间给严格间隔，且源可取立方对称或正整数乘有限有理小立方合集指示。

* 条件：单切线与紧集的结论采用平方的局部迹、正场读数强度积分及远源局部化工作输入。任意两族版本另采用磁荷符号与两源乘积展开的候选输入，特别是热通道快于两条磁腿的严格幂。
* 范围：实际方差归一切线的紧集，使用各自原高斯单位。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L58](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L58)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-current.md#单枚非负源分离一条切线与紧集](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-current.md#单枚非负源分离一条切线与紧集)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-current.md#额外输入下分离任意两族](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-current.md#额外输入下分离任意两族)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 预置正场的二点商负谱判据

`preset-source-negative-spectrum` · 候选 · 条件性

取在各紧支盒内稠密且每项重复出现的非负光滑窗序列 f_j，以强度 2^{-j} 放在 e^{(j+1)²}e₁，组成单一光滑有界可积源。两网格施加相同物理截断源。把细格与粗格的未中心化二点商乘高斯空间权的几何平均，置零对角，得 B(R,k)。全律唯一等价于 R→∞ 时对所有正整数 k 一致地有 ∑_{λ(B)<0}λ(B)²/‖B‖_F²→0。也可只用最小本征值负部平方作分子。

* 条件：采用高斯方差归一、分离点矩与严格幂、GKS、GHS、Wick 和粗细网格取整工作输入。预置窗支撑及各阶导数满足原文的增长条件。实际模型的负谱消失待证。
* 范围：只施加单一预置源的一种强度，截断盒半边长 log(2+R)，矩阵使用未中心化二点。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L63](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L63)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-source.md#有限矩阵](https://github.com/ACACIA0047/research-atlas-cache/blob/6cb89dfb6cdba7ff9fb1272be88afdc3b0ad9b5d/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-source.md#有限矩阵)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 退化三点型时的四点全律判据

`quartic-form-selection` · 候选 · 条件性

若所有实际磁切线各有尺度律，一条切线有二维能量三偶标量空间、三点型恒零而球有限部分四点型 D_X 非零，则完整全律唯一。因而在同一总前提下，若全律唯一性失败，任一二维边际切线的三点型和四点有限部分均为零。多维版本在边际重数局部不变、邻域三点型恒零、四点型第一槽核一维且去核后无非零临界方向时，同样给出完整全律唯一性。

* 条件：所有实际切线各有尺度律。采用邻近切线割线、三次外圈及其候选输入，尤其单格二阶识别、逐格三次变化、低阶配平。多维版本要求邻域内重数不变及三点型恒零。高维核另需内部图条件。二维判据不需自旋二单纯性。
* 范围：四点型取球挖孔有限部分。判据仍容许三点型与四点型同时退化。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/beta/exclude.md#二维边际空间下的四点判据](https://github.com/ACACIA0047/research-atlas-cache/blob/3a34685b20362ecf03b6ef62b956faae44a76c25/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/beta/exclude.md#二维边际空间下的四点判据)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 单条切线径向偶谱的唯一性判据

`radial-even-spectrum-selection` · 候选 · 条件性

对三维临界 Ising 的实际磁切线，以 D 表示尺度协变时的径向生成元，以 H_c 表示球面资料中均值零、翻号偶且立方群不变的实子空间。若有一条尺度协变切线满足 dim 1_{(0,3]}(D)H_c≤1，则方差归一全律唯一。若每条切线都已尺度协变，只需至少一条满足 1_{ {3} }(D)H_c=0。

* 条件：采用格上坐标微分、远端投影、径向收缩、分离磁矩等候选推导。尺度协变时还采用同题另一端的共形提升与球面径向传递。两种谱前提在实际模型中均待证。
* 范围：第一种条件只查一条协变切线。第二种条件要求每条切线各自协变，谱检查仍只需一条。谱计数限于所定义的均值零偶标量子空间。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L49](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L49)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/shell/selection.md](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/shell/selection.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 随机符号全矩表给出矩商正性

`random-sign-moment-factorization` · 候选 · 条件性

对有序切线对 X,Y 和正数 c，在任一有限标集上定义 r(∅)=1、奇数子集 r=0、非空偶子集 r(I)=c^{|I|}M_Y(I)/M_X(I)。若按对称差组成的矩阵 [r(I△J)] 半正定，则 r 是随机符号图样的全矩表。若每个有限标集都满足此条件，互不相交的 l 点组的矩商在切线极限上满足统一对角补偿 C_l=c^{-2l} 的正性检验。

* 条件：假定所述对称差矩阵在全部有限标集上半正定。矩为互异点的归一切线矩。
* 范围：指定有序切线对的充分条件。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L62](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L62)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-ratio.md#两种有限表](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-ratio.md#两种有限表)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### C 失败时相对位移谱在伸缩不变测度上有严格正的上积分

`relative-displacement-orbit-average-necessary-condition` · 候选 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）的实际磁切线上取压强单位 $P_X(1)=1$，$P_X$ 为同一切线两份独立副本以竖键剂量耦合的双层压强。若 Comparator C（全部正实格距收敛到同一非零场律、全部混合矩收敛、任意确定正归一化的弱切线只差正常数）失败，取无尺度律开集 $\mathcal U$ 上的非零伸缩不变 Radon 测度 $\mu$（允许 $\mu(\mathcal U)=\infty$）。在剂量一上记 $E=P'_-(1)$，$e,p$ 为相对位移纵向、横向谱测度的总质量。则 $\overline{\int}_{\mathcal U}[1-(1+e+4p/3)/E]\,d\mu>0$，正部不可积时上积分取 $+\infty$。若正部可积，则被积函数绝对可积，并有分解 $\int g(W-1)d\mu=\int g(W-g/m_a)d\mu+\tfrac19\int(dT/dm)^2dm$（$g=1/P'_+(1)$，$W=E-e-4p/3$），其中第一项被积函数几乎处处严格为正，第二项含斜率测度奇异部分的全部质量。因此若能把该上积分压到零，就推出完整 C。

* 条件：沿用本单元 relative/affine.md (1)–(3)、slope.md (1)–(10) 及其中所引候选输入；伸缩不变测度来自 20261211-ising-c4-07-radial-comparison 单元 orbit/average.md (1)–(2) 的非定常轨道测度，并依赖该单元消漂候选链（sphere/conjugacy.md、drift/length.md）；另用本单元前批的严格夹角前提（gradient/unitary.md、gradient/angle.md）与 gradient/flow.md (7) 的单位压强。
* 范围：这是 C 失败的必要条件，尚无反向不等式（等价的目标符号为 $W\le P$）；$\mu$ 无穷时不可把分式拆开分别积分。未经独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/average.md#必要条件](https://github.com/ACACIA0047/research-atlas-cache/blob/854e45b690b98ea376f0bd673ee5d648bb04d96c/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/average.md#必要条件)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/average.md#消去导数](https://github.com/ACACIA0047/research-atlas-cache/blob/854e45b690b98ea376f0bd673ee5d648bb04d96c/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/average.md#消去导数)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 归一远端磁响应确定局部全律

`remote-magnetic-response-law-recovery` · 候选 · 条件性

取实际方差归一磁场切线 X 或其固定正倍数。对固定非负光滑紧支概率窗 φ、ρ，令 ρ_y 为 ρ 平移至 y，读数 L_X(f)=lim_{|y|→∞} E_f X(ρ_y)/E[X(φ)X(ρ_y)]，E_f 是 e^{X(f)} 倾斜期望。极限存在，分母近端平均的选择不影响它。对任一有界开集 D，知道所有支撑紧含于 D 的非负光滑小源 f 的这个读数，便唯一决定 X 在 D 内的律。

* 条件：沿用局部读数的全尺度输入、有号图样首项、二点相对连续性与一致指数矩的工作输入。
* 范围：每条切线分别成立，读数是同一个远端响应泛函在一族小源上的值。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L51](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L51)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/charge.md#由一个远端磁响应恢复完整场律](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/charge.md#由一个远端磁响应恢复完整场律)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 反向伸缩最优夹角在无尺度律处恰为二阶及 C 失败的轨道平均条件

`reverse-dilation-coupling-defect-orbit-average` · 候选 · 条件性

对题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）的实际磁切线 $X$，取压强单位 $P_X(1)=1$，$U_hX(x)=e^{3h/2}X(e^hx)$，$P(A,B;t)$ 为两独立信号以 $t$ 竖向耦合的单位体积对数配分，$A_h(X)=\min_{v\in\mathbb R}\tfrac12[e^{3h}P_X(e^v)+e^{-3h}P_X(e^{-v})]-P(U_hX,U_{-h}X;1)$。若 $X$ 无尺度律，则对充分小 $|h|>0$ 有 $c_Xh^2\le A_h(X)\le Ch^2$（同类量 $R_h$ 亦然），$C$ 对全部切线一致；有尺度律时两量恒为零。若 Comparator C 失败，在无尺度律开集 $\mathcal U$ 上的非零伸缩不变测度 $\mu$ 下，$\liminf_{h\to0}h^{-2}\overline{\int}_{\mathcal U}\log\lambda(U_hX,U_{-h}X)\,d\mu>0$，其中 $\lambda(A,B)$ 为使 $P(A,B;\lambda)=1$ 的正耦合强度。故若能对该测度沿任意一列小伸缩把左端压到零，即证完整 C。

* 条件：接本单元 slope.md (1)–(7)，另用 gradient/unitary.md (1) 的保正酉换元、gradient/input.md 的混合输入、gradient/exterior.md 的外相容响应与 gradient/flow.md (6)–(8) 的单位压强；轨道平均部分依赖 20261211-ising-c4-07-radial-comparison 单元 orbit/average.md (1)–(2) 的非定常轨道测度及其前提。
* 范围：不要求压强在剂量或伸缩方向可微；单条无尺度律轨道上 $\log\lambda$ 允许为负，结论只论指定的轨道平均。是否存在使两量严格正的实际切线、以及所需的反向上盖均未得。比 gradient/flow.md 的有限步判据放宽为容许小于二阶的误差，且无需两步不可公度。作者端复读了变元替换与压强单位换算，未经独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/defect.md#反向伸缩的最优夹角在无尺度律处恰为二阶](https://github.com/ACACIA0047/research-atlas-cache/blob/9e636f5247c36403d75b67e1be954441e6712734/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/defect.md#反向伸缩的最优夹角在无尺度律处恰为二阶)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/defect.md#平均上的符号](https://github.com/ACACIA0047/research-atlas-cache/blob/9e636f5247c36403d75b67e1be954441e6712734/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/defect.md#平均上的符号)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 真键形变与截顶磁平方倾斜的同列极限

`same-sequence-magnetic-tilt-limit` · 候选 · 条件性

设 $Y$ 是沿给定原格列、用原磁单位取得的齐次零场自由模型 $J=\beta_c+\kappa\lambda_R/(3R^3)$ 的磁场律。对实有界紧支温度表 $h$，把 $Y$ 以 $\exp\{\int h(z)U_\rho(z)\,d^3z/d_Y(\rho)\}$ 倾斜并归一化，其中 $U_\rho$ 是用 $Y$ 方差归一化的截顶体磁窗平方，$d_Y(\rho)$ 是该平方在原点与一对固定分离磁探针之积的协方差。此倾斜在 $\rho\downarrow0$ 时存在外极限，与真实零场自由模型 $J_e=\beta_c+\lambda_R(\kappa+h_R(i(e))/D_{X,\kappa})/(3R^3)$ 的同列磁极限相同，其中 $h_R$ 为格胞平均，$D_{X,\kappa}$ 为磁平方标尺给出的正热单位换算常数。磁参数上的全纯紧集一致给出所有紧支混合矩。单位平移窗上各固定阶磁矩有与位置无关的上界，并得到 $\mathcal S'$ 紧性、弱收敛与所有 Schwartz 磁矩收敛。

* 条件：采用磁平方标尺所需的给定实际磁切线输入、双侧局部比较、偶混合及同一锐窗替换所用的格点和磁场输入，并使用齐次零场自由态 $Y=\mu_\kappa$ 的存在性及联合磁矩收敛。若起点为降温单支，先和其翻号取等权和。使用充分大的 $L$ 的截顶有界性、$d_Y(\rho)/\ell_\rho\to D_{X,\kappa}\in(0,\infty)$、带磁配对的紧集一致界、各自零磁表归一化后的热标签替换，以及条件候选体温度形变稿的 Schwartz 尾部论证。
* 范围：唯一性沿给定的同一原格列。固定 $\rho$ 先传格距极限，再取磁窗尺度外极限。单位平移窗的上界逐固定阶成立，常数由表幅度及支撑大小和固定热支撑控制。
* 与 `magnetic-square-temperature-deformation` 为同一结果
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L82](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L82)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L3-L16](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L3-L16)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L80](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L80)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/volume.md#非平凡性与尾部](https://github.com/ACACIA0047/research-atlas-cache/blob/0f58b7c0520c23b7d810d5bbce8f392b1d61fbdb/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/volume.md#非平凡性与尾部)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### b 倍不变的实际切线编码为解析映射的不动点及非孤立障碍

`scale-covariant-tangent-fixed-point-encoding` · 候选 · 条件性

记 $\mathcal K$ 为全部实际归一磁切线的紧集，$D_bX$ 为放大长度 $b$ 后按固定窗 $p$ 重新取标准差一的律。对校准的每一份图表，在其稍小邻域内有连续单射 $X\mapsto q(X)\in\mathcal B_\alpha$，定义在满足 $D_bX=X$ 的每一枚实际切线上，且 $\mathcal R_{b,j}q(X)=q(X)$；字母条件比在 $\mathcal B_\alpha$ 的收敛与实际字母律的收敛等价。若所有实际切线各自有尺度律而 Comparator C 失败，则在每一枚这样的 $q(X)$ 处，$\mathcal R_{b,j}$ 的相容实状态不动点集含经过该点的非平凡实解析弧，局部不动点由一个有限维实解析方程给定，并有 $\operatorname{dist}_\alpha(q,\operatorname{Fix}\mathcal R_{b,j})\le C\|\mathcal R_{b,j}q-q\|_\alpha^\vartheta$；此时实际字母轨道在某一固定解析映射下有任意长的停留段，并以不同的不动点为极限。

* 条件：第二部分以“所有实际切线各自有尺度律”为前提，未证明。依赖紧解析分块、增益校准、仪器收缩及 20261211-tangent-uniqueness 的局部读数 (3)，均为候选推导。
* 范围：单射对每一枚满足 $D_bX=X$ 的切线逐枚成立，一枚 $b$ 不动的场不要求对其他倍率不动，也不推出其他切线的性质。零弧在相容实条件比空间中，未证明弧上每点都是实际切线；距离界测的是到全部相容不动点的距离，不控制到实际切线集的距离或沿该集的路程。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/flow/fixed.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/flow/fixed.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#解析分块](https://github.com/ACACIA0047/research-atlas-cache/blob/41bcf38ea8aa95639c9071cb492741d00c2ca24e/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#解析分块)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 非尺度协变蕴含非零标量外响应

`scale-failure-scalar-response` · 候选 · 条件性

若紧集中的单位轴距二点归一实际磁场切线有一枚非尺度协变，则至少有一枚实际切线 X 带有非零线性外响应 H。H 定义在所有有界区的平方可积读数上，中心化，且在翻号、平移和正交变换下不变。对读自任意球 B_R 的 F，设 ℰ_R 为开球外资料，则 H(E[F | ℰ_R])=H(F)，且对所有 R>0 有 |H(F)|≤C_H R³ E|F|，其中 C_H 与球及 F 无关。

* 条件：实际磁场切线集在单位轴距二点归一下紧，存在非尺度协变的实际切线。使用开壳分隔和无穷远解析性，后者给出分离磁点矩阵元的实解析性。
* 范围：非零外响应仅要求在切线集中存在一枚，承载它的切线可以与非尺度协变的见证不同。该外响应的存在是全律选择失败的必要条件，原文也允许全律已唯一而该空间仍非零。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/mirror/cycle.md#判据](https://github.com/ACACIA0047/research-atlas-cache/blob/aa94006568a805e6b35d44abca197fed9d641195/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/mirror/cycle.md#判据)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/mirror/infinity.md#设定和结论](https://github.com/ACACIA0047/research-atlas-cache/blob/a3d41afed32eb4f774d8b604e1634622c147895a/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/mirror/infinity.md#设定和结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:05:47+08:00

### 质量一磁律的重复比推出伸缩对称

`scale-invariance-from-repetition-ratios` · 候选 · 条件性

在三维零场最近邻铁磁 Ising 的一条实际临界磁切线 X 上，使 X 经过坐标伸缩并按同一窗 φ 恢复方差一后仍与自身同律的正尺度构成闭子群。若同一 X 的升温场在归一到质量一和同窗方差一后出现全律重复，重复所对应的质量比属于该群。若有任意接近 1 的非 1 重复比，或有两个重复比的对数不可公度，则 X 在所有正尺度下都具有这种伸缩不变性。一次不同温度的重复只给出离散伸缩对称。原文记载尚无这种重复的证据。

* 条件：采用同一原临界场的质量一磁律重复判据及其输入，包括同窗方差一的单位、质量尺度变换、严格正斜率所用的极点解析、变温热差、谱前提和相应欧氏性。推出所有尺度不变还要求实际存在任意接近 1 的非 1 重复比，或两个对数不可公度的重复比。
* 范围：结论限于发生所述重复的单条实际磁切线。尺度对称指对临界场伸缩后按同一窗重新归一所得的全律相同。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L51-L56](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L51-L56)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/limit.md#由热臂直接得到的尺度关系](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/limit.md#由热臂直接得到的尺度关系)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/slope.md#L3-L10](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/slope.md#L3-L10)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 非零割线的三点约束与一维消漂判据

`secant-cubic-kernel` · 候选 · 条件性

在能量三偶标量重数局部最小的共同极限 Z，邻近两条不同尺度协变实际切线的分离磁矩差商沿所选子列由同一个非零 v∈M_Z 的有限部分表示，且三点型 C_Z(w,v,w′)=0 对所有 w,w′∈M_Z 成立。若每条实际切线都具尺度律，只需一处 dim M_Z≤1，即得到固定探针方差归一的完整全律唯一性。

* 条件：两条不同切线采用所选非零割线窗口、预解式极点界及三点有限部分。一维消漂另采用原格对切线的割线比较及一维消漂稿。全部实际切线的尺度律和所需重数界待证。
* 范围：三点核约束沿选出的两切线割线子列。一维判据同时使用两切线间与原格对切线的比较。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#邻近切线的谱比较](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#邻近切线的谱比较)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 逐切线开段无缺陷足以选择整场

`segment-selects-law` · 候选 · 条件性

三维最近邻单位耦合临界零场无限体积自由态中，若每条单位轴距二点归一的实际切线的线段缺陷在所有开段内消失，则固定探针方差归一的整场沿全部正实格距收敛，全部混合矩收敛，其他正确定单位下的非零切线只差正常数。可将开段消失放宽为每条切线的截锥长度型 ‖Λ_XJ_Xf‖² 不小于真实磁质量导数能量 ∫|f′|²dρ_X。

* 条件：上述两个充分条件均待证。采用单条线段公式、单磁谱支撑、对数条带、02 的端点回归、标量支撑和平衡，以及 07 的全体有尺度律时排慢漂移并选定整场的候选桥梁。
* 范围：型不等式对每条实际切线及偶 Schwartz 测试。无需事先证明磁权概率的支撑覆盖全部切线，也无需预先知道各切线的磁维数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#本轮研究](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#本轮研究)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/light/selection.md#每条线段内部无缺陷足以选择整场](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/light/selection.md#每条线段内部无缺陷足以选择整场)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 尺度律下全律选择失败的外响应维数下界

`selection-failure-scalar-dimension` · 候选 · 条件性

若单位轴距二点归一的实际磁场切线各自有尺度律，而实际切线的全律选择仍失败，则每枚切线 X 的标量外响应空间至少二维。该空间由定义在有界区平方可积读数上的中心化线性泛函 H 构成，要求 H 在翻号、平移和正交变换下不变，对球内读数 F 满足 H(E[F | ℰ_R])=H(F)，并以同一 C_H 对所有球半径 R>0 满足 |H(F)|≤C_H R³ E|F|。ℰ_R 是相应开球的外部资料。

* 条件：全部实际切线各有尺度律，但全律选择失败。使用开壳分隔、无穷远解析性、一维消漂给出的维数三偶标量空间至少二维，以及径向态在无穷远的代表。
* 范围：在所述条件下适用于每枚实际切线。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/mirror/cycle.md#判据](https://github.com/ACACIA0047/research-atlas-cache/blob/aa94006568a805e6b35d44abca197fed9d641195/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/mirror/cycle.md#判据)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:05:47+08:00

### 离开源支撑的磁荷二阶自平均

`separated-charge-second-variation` · 候选 · 条件性

设 X 是一条实际磁切线的平面线性迹，g 为实光滑紧支面源。记 M(g)=E exp X(g)，L(g)=ℒ_X(exp X(g))/M(g)，其中 ℒ_X 是在磁窗上返回窗积分的远端泛函。令 x 与 g 的支撑相隔正距，ρ_{h,x} 为 x 周围半径 h 的光滑概率窗，m_g(x)=D log M(g)[δ_x]，s_g(x)=DL(g)[δ_x]。按 g 的每个固定阶泰勒系数取极限，有 lim_{h↓0} D²L(g)[ρ_{h,x},ρ_{h,x}]=−2s_g(x)m_g(x)。两次微分中的近点平方项减去窗读数的方差后，在普通期望和带远端泛函的读数中均逐阶趋零。

* 条件：保留平面迹、分离磁核与欧氏性、远端泛函及其有号投影输入的候选状态。采用短磁对在固定正距缓冲外任意归一化 L¹ 外读数下的中心化误差 O(|z−w|^ξ)，ξ>0。远腿可投影到包住全部局部窗的固定厚开壳且上确界一致有界。另用固定窗矩的统一上盖、分离点连续性或固定小壳投影，以及面内二点可积性。
* 范围：同一条实际磁切线的一张平面。额外点与源的支撑固定分离。等式在窄窗极限中按源的各固定阶泰勒系数成立。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L47-L52](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L47-L52)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L21-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L21-L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L36-L41](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L36-L41)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:53:43+08:00

### 任意有号窗的远端严格 Rayleigh 界

`signed-window-remote-rayleigh` · 候选 · 条件性

在三维最近邻、单位耦合、精确临界、零场无限自由态中，取任一实际磁切线 X。对实光滑紧支窗 v，设 M(v)=E[e^{iX(v)}]、H(v)=ℒ_X(sin X(v))，远端磁响应按 ℒ_X(X(g))=∫g 定标。对固定有界盒 A，以及支撑在 A 内的非负光滑紧支方向 g，有 c_{A,v}∫g≤M(v) DH(v)[g]−H(v) DM(v)[g]≤∫g，其中 D 表示方向导数且 c_{A,v}>0。因此对任意有号窗 v，M(v) 和 H(v) 不同时为零。

* 条件：使用严格 Rayleigh 稿和远端磁响应定标。引用的全尺度和电流推导按工作稿使用。探针方差固定为一，或乘一个限在正紧集中的系数。
* 范围：逐枚实际切线成立，下界常数对所述全部切线以及支撑和振幅有共同上界的 v 一致。允许高根和一般有号场的零集。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/zero/remote.md#L3-L12](https://github.com/ACACIA0047/research-atlas-cache/blob/a3d41afed32eb4f774d8b604e1634622c147895a/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/zero/remote.md#L3-L12)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/zero/remote.md#L16-L21](https://github.com/ACACIA0047/research-atlas-cache/blob/a3d41afed32eb4f774d8b604e1634622c147895a/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/zero/remote.md#L16-L21)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:05:47+08:00

### 任意小正磁窗加场一次的方差反向次序判据

`single-addition-weak-window-variance-order` · 候选 · 条件性

固定三维临界零场最近邻 Ising 自由态和任意 $\epsilon>0$。取非零非负光滑紧支窗 $f$，以 $p_i$ 表各格胞上的积分，$T=\sum_i p_i\sigma_i$。在正恒场 $h$ 下以单站磁化 $m(h)$ 解 $\operatorname{Var}_h T=m(h)^2$，读 $Q_R(f)=\operatorname{Var}_{h+p/m(h)}T/m(h)^2$。对每个峰值小于 $\epsilon$ 的固定窗对 $f,g$，只在两窗的两尺度读数全大于 $1-\epsilon$ 时计 $[Q_R(f)-Q_S(f)]_+[Q_S(g)-Q_R(g)]_+$，其余置零。全律唯一性 C 等价于此量在 $R\ge N,S\ge NR$ 上的上确界随 $N\to\infty$ 趋零。

* 条件：依赖三阶偏斜、正窗刚性、配平、高阶与撤场传递、原格正源传递及全格距紧性等候选输入。
* 范围：每个窗各自校准。允许取任意大而有限的支撑，也可取逐盒可数稠密表。尚未证明反向次序的乘积趋零。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/shear/small.md#L3-L20](https://github.com/ACACIA0047/research-atlas-cache/blob/bc0fb22e5da5b32a7502334bad845a87c196bc9d/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/shear/small.md#L3-L20)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/shear/small.md#L46-L73](https://github.com/ACACIA0047/research-atlas-cache/blob/bc0fb22e5da5b32a7502334bad845a87c196bc9d/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/shear/small.md#L46-L73)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:26:51+08:00

### 完整单面迹律决定整场

`single-plane-law-reconstruction` · 候选 · 条件性

若两条三维临界自由 Ising 磁切线在同一张坐标平面上的全部线性片迹联合律相同，则整场律相同。若两张面迹的律相差一个正倍数，则整场律也相差同一个正倍数。固定参考窗方差一后，该倍数由归一化确定。

* 条件：采用单面分隔、片迹条件资料、局部投影及其全部输入，另采用完整 OS 重构中平移谱包含于前向光锥的输入。
* 范围：需要一张面的完整联合律。单面律的跨格选择仍待证。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/fk/single.md](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/fk/single.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 单个正场读数一致逼近连续函数

`single-positive-source-density` · 候选 · 条件性

在实际方差归一切线的紧族上，任意连续实函数可由 A J_X(h)+b 一致逼近，A>0，h 为单个非负光滑紧支源，J 为 E_hX(h)−Var_h X(h) 或 2log E e^{X(h)}−E_hX(h)。源可取立方对称，也可改为正整数乘立方对称的有限有理小立方合集指示。这类紧族上，若两份概率平均的单源读数逐一有序，则两份概率相同。

* 条件：采用正场平均的压力恢复、磁荷和两源三次项候选输入。另要求存在无界整数距离列 r_j 和 U_j>0，使 c≤K_X(r_je₁)/U_j≤C 在紧族上一致；或在二幂距离有共同 U_j>0、ζ>0 及连续 a_X,c_X、c_X>0，使 K_X(2^je₁)=U_j 2^{-ja_X}(c_X+O(2^{-ζj})) 一致成立。
* 范围：只在满足所述远处轴向二点条件的紧族上，使用原高斯方差单位。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L59](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L59)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-density.md#条件和结论](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-density.md#条件和结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-density.md#只在一条无界列上可比](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-density.md#只在一条无界列上可比)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 逐切线中点或一阶调和矩的整场判据

`single-readout-selection` · 候选 · 条件性

若每条实际磁切线的线段缺陷双原函数在单位长度的中点非正，或每条实际切线的一阶调和矩非正，则完整 Comparator C 成立。

* 条件：采用单读数选择或一阶调和矩的候选推导及选定整场的上游桥梁。两种符号条件均待证。
* 范围：符号必须逐条实际切线成立。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 一站、一种强度与固定小开集的互信息选择判据

`single-site-mutual-information-selection-criterion` · 候选 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）原格上，以精度 $s$ 的弱格边报告（每条正向格边的自旋差加独立高斯误差）观测，记 $I(\sigma_0;\mathcal U_s)$ 为原点真自旋与全部报告的互信息，$v(s)=2[I(\sigma_0;\mathcal U_s)-c_1s-c_2s^2]$（$c_1,c_2$ 为单站稿的固定常数），$r(s)=(s^3v(s))^{-1/3}$；$s\downarrow0$ 时 $v>0$ 连续且 $r\to\infty$。固定任一有界非空开集 $O$（$0\notin\overline O$），对 $O$ 内任意有限个闭有理立方之并 $A$，令 $\mathcal U_s(A)$ 只给正向格边首站满足 $x/r(s)\in A$ 的报告，$J_s(A)=2I(\sigma_0;\mathcal U_s(A))/v(s)$。则 Comparator C 等价于：对每个固定 $A$，$\lim_{s\downarrow0}J_s(A)$ 存在。所有互信息都对同一枚真自旋；$A$ 可收窄到有理二幂网格中的有限并；$r(s)$ 的定义不使用场单位或临界指数。

* 条件：取 screen/entropy.md 单站稿的原格先验、格边报告与全部条件，其格边链依赖 20261211-tangent-uniqueness 单元的严格滑动幂、格梯度、真图样相对混合与白报告估计及 20261211-conformal-locality 单元的自由半空间接线臂；另用 20261211-tangent-uniqueness 单元 entropy/mismatch.md (4)–(6) 的固定域报告密度、field/zero.md (2) 的 Lee–Yang 配对乘积，20261211-conformal-locality 单元 stress/kernel.md 的分离磁矩实解析性，以及本单元 annulus.md (7)、transfer.md (9)–(10) 的格边环带与转移估计。
* 范围：所需的原格极限仍待证明；判据只用单条切线上的结论，无需预先的全格距选择。子任务条件证明，作者端复读了局部误差、二元熵与首个不同累积量平方差的证明，未经独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/screen/profile.md#原格判据](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/screen/profile.md#原格判据)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 原格稀疏正钉点表的单向有限常数比较足以决定 C

`sparse-pin-one-way-finite-constant-criterion` · 候选 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）原格上，对有限正硬钉站集 $H$（$0\notin H$），令 $b_0(H)=\lim_{|z|\to\infty}\operatorname{Cov}_H(\sigma_0,\sigma_z)/G(0,z)\in[0,1]$，$kH=\{kx:x\in H\}$。对任意 $\epsilon>0$ 与大整数 $L$，只考察 $H\cup\{0\}$ 两两站距至少 $L$ 且每站对其余站的二点行和至多 $\epsilon$ 的点表。若在 $k=2,3$ 上各有有限常数 $A_k$ 使 $b_0(H)\le A_kb_0(kH)$ 对这些点表成立（两个倍率上的方向也可都反过来），则 Comparator C 成立；只需检验由同一固定立方图样组成、组间尺度任意拉开的多组点表，系数可依图样与组数 $m$ 只要对数上盖为 $o(m)$，硬钉也可换成每站强度 $R^{-1/4}$ 的正软场。能量版：对原格支撑有限的正软场 $h$，$E(h)=\sum_{i\ne j}h_ih_jG(i,j)$，$k_*h$ 把站 $i$ 的剂量搬到 $ki$，$R_k(t)=\lim_{M\to\infty}\sup_{E(h)\ge M}[\log b_0(h)-\log b_0(tk_*h)]_+/(t^2E(h))$（只在规定点表中取），则 $0\le R_k(t)\le1$，若 C 失败则某个 $k\in\{2,3\}$ 有 $\inf_{0<t\le1}R_k(t)>0$。

* 条件：采用本单元 polar/order.md (1)–(6) 的单向硬钉序及其候选前件（含 20261211-ising-c4-10-replica-coupling 单元首次退出、20261211-ising-c4-07-radial-comparison 单元固定点附近长度候选链），以及 20261211-ising-kac-fold 单元 cutoff.md 的逐层乘法 (5) 与 extremal/screen.md 的稀疏单站磁荷 (5)–(6)。
* 范围：本页不声称 C 蕴含该单向比较，所需单向界未证。能量版的极限次序是先固定 $t$ 再令 $M\to\infty$，并要求 $\max_ih_i\le\epsilon$ 与 $\sum h_i^2\omega(h_i)\le\epsilon$。前两稿局部推理作者端独立重读通过。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/polar/comparison.md#判据](https://github.com/ACACIA0047/research-atlas-cache/blob/1576e5778a1b2a94cd33ba1fb63e6b4d1d1d368f/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/polar/comparison.md#判据)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/polar/energy.md#有限原格定量判据](https://github.com/ACACIA0047/research-atlas-cache/blob/1576e5778a1b2a94cd33ba1fb63e6b4d1d1d368f/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/polar/energy.md#有限原格定量判据)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 紧支窗强度积分与单侧共同极值

`strength-integral-extremum` · 候选 · 条件性

对三维临界自由 Ising 的实际磁切线，令 Q_Z(f) 为以 e^{Z(f)} 倾斜后的归一远端磁响应。固定非零非负光滑紧支窗 v，把每条切线乘正数使 ∫₁²Q_Z(tv)dt/t=½∫v。在所得场族中，两条不同律不能在全部非负光滑紧支源上按磁荷比较出一致大小。只在 {v>0} 内比较也足以由有序推出同律。方差归一全律唯一等价于每对非负光滑紧支源的磁荷上极限可以在同一尺度列上同时逼近，也等价于普遍可同时逼近下极限。

* 条件：采用远端磁荷、短点平方的全阶自平均、有号磁首项、正窗整函数阶数、同题另一端的远端严格 Rayleigh 界 (1) 及分离核实解析。均为候选输入。
* 范围：局部比较用于识别同律。由成对极值到全体共同极值的判据用全空间源，成对测试可要求支撑相隔任意预设距离。原格同时逼近仍待证。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L42](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L42)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/touch.md#判据](https://github.com/ACACIA0047/research-atlas-cache/blob/54994a123d69ae446064809dbadcda21fb483918/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/touch.md#判据)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 单条切线上次乘立方容量必为纯幂

`submultiplicative-cube-capacity` · 候选 · 条件性

在任一三维临界 Ising 实际磁切线 Z 的固定正单位中，令 C_Z(A) 为 A 上全正硬钉的远端磁荷，B 为单位坐标立方，归一到 C_Z(B)=1。若 C_Z(rsB)≤C_Z(rB)C_Z(sB) 对全部 r,s>0 成立，则存在 Δ 使 C_Z(rB)=r^Δ 对全部 r>0 成立。

* 条件：采用 GHS、硬钉传递与平移不变性。次乘前提须同时覆盖正向与反向伸缩。
* 范围：单条实际切线上的立方容量。无需硬立方动边界可微。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L46](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L46)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/box-slope.md#盒容量](https://github.com/ACACIA0047/research-atlas-cache/blob/ddffe41eb99ffde528d266e95b1d2407bc5e04a2/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/box-slope.md#盒容量)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 距离与磁幅换算下变温全律相同的充要条件

`thermal-law-equivalence-under-rescaling` · 候选 · 条件性

设 X¹、X² 为三维零场最近邻铁磁 Ising 的两条实际原格序列的临界磁律，均用同一窗 φ 标为方差一，μⁱ_{κᵢ} 为相应的齐次自由对称变温磁律。对 s>0，记 φ_s=s⁻³φ(·/s)、c_X(s)=(E[X(φ_s)²])⁻¹ᐟ²、X^{[s]}=c_X(s)X(s·)，并记 L_X(s)=c_X(s)²Λ_X(X(φ_s)²)，其中 Λ_X 是原临界律的热荷。对任意 s,a>0，μ²_{κ₂} 与 aμ¹_{κ₁}(s·) 同律，当且仅当 X² 与 (X¹)^{[s]} 同律、a=c_{X¹}(s)，且 κ₂=κ₁s³/L_{X¹}(s)。对随机分布，坐标缩放 Z(s·) 在测试窗 η 上的读数为 Z(s⁻³η(·/s))。

* 条件：两原场按同一 φ 方差一归一，热单位也由该窗定义。采用实际原格序列上的尺度关系（含候选热荷传递、λ_{sR}/λ_R→L_X(s)>0）、临界磁律恢复及其双侧轨道输入、固定原场时的严格热参数分离。降温换尺采用正参数趋于给定正参数时的同列收敛，依赖无例外选相、正斜率、自由薄膜有序及其候选输入。
* 范围：两条实际原格序列之间，对每个固定的 s,a>0 作比较。尺度换算在第一列同一张改温格上以 R 改为 sR 实现。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L36-L47](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L36-L47)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/limit.md#由热臂直接得到的尺度关系](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/limit.md#由热臂直接得到的尺度关系)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/selection.md#L3-L10](https://github.com/ACACIA0047/research-atlas-cache/blob/49a94064b0e3bbf08351ce3b1443867b0b465a99/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/selection.md#L3-L10)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 固定原临界律后反读热参数

`thermal-parameter-from-fixed-critical-law` · 候选 · 条件性

固定三维零场最近邻铁磁 Ising 的原临界磁律 X、原磁单位和热单位后，逆温 β_c+κλ_R/(3R³) 的齐次磁律 μ_κ 唯一确定 κ。在任一给定的有限实参数紧段上，可取两枚支撑互离的体磁窗 f、g，使 E_{μ_κ}[Z(f)Z(g)] 随 κ 严格递增，其中 Z 是 μ_κ 下的磁场。若已知输入来自降温单支，先与翻号律取等权平均来读 κ，支的符号另由均值读出。

* 条件：采用同一实际磁切线的磁单位与热单位，以及真实齐次零场模型在相关参数段上的磁律极限。对两枚固定正探针采用真热键的正下盖及其已变温盒热差、行列式比较输入。对参数间紧段，中心一小盒内方向固定的热键下界常数可取一致。
* 范围：固定原临界磁律及单位，严格递增由体窗检验，热参数比较在任意给定有限紧段上。单支分辨限于已知输入来自某单支的情形。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L30](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/orbit.md#L30)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#同一对固定探针给正下盖](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#同一对固定探针给正下盖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/disjoint.md#不同温度在同一磁平面上也可分](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/disjoint.md#不同温度在同一磁平面上也可分)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 已有热秩一余量不足以达到三次阈值

`thermal-remainder-threshold-obstacle` · 已排除的路线 · 候选 · 条件性

三维临界 Ising 的已有候选热秩一估计在热首项之外只给一个严格正幂余量。仅凭该余量与热方向严格领先，无法达到偶标量唯一性判据要求的半径比三次小量，也无法推出均值零、翻号偶、立方不变的径向能量区间 (0,3] 中至多一维。

* 条件：障碍以已有热秩一正幂余量为输入。径向谱表述沿用共形提升与径向传递的候选输入。
* 范围：针对单靠已有余量的路线。所需谱阈值和三次小量仍待证。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L49](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L49)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/shell/selection.md](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/shell/selection.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 热首项排除于三次增长的外响应空间

`thermal-response-exclusion` · 候选 · 条件性

实际磁场切线的热首项不属于如下标量外响应空间：其元素是有界区平方可积读数上的中心化线性泛函，在翻号、平移和正交变换下不变，保持开球外条件期望下的配对，并对任意半径 R>0 的球内读数 F 以同一常数 C_H 满足 |H(F)|≤C_H R³ E|F|。

* 条件：使用热尺度在 R↓0 时的严格幂界，即热定标、热双臂和准乘性给出的热响应尺度上界指数严格小于 3。
* 范围：排除的是热首项，所用限制是三次增长界必须成立到任意小球。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/mirror/cycle.md#判据](https://github.com/ACACIA0047/research-atlas-cache/blob/aa94006568a805e6b35d44abca197fed9d641195/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/mirror/cycle.md#判据)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/mirror/scalar.md#L30-L38](https://github.com/ACACIA0047/research-atlas-cache/blob/a5f6593d6da60aa1421ce76c5f9fcb943abb1111/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/mirror/scalar.md#L30-L38)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:05:47+08:00

### 三次平移的三个奇偶约束判据

`three-shift-parity-sign` · 候选 · 条件性

在三维临界零场无限格自由 Ising 态中，取任意预定无界正奇数集中的 m 个有理点，要求向 (x₂,x₃) 平面的投影互异且非原点。取互异有理数 t₁,t₂,t₃，把这组点沿 e₁ 分别平移 t_j，在同一整数尺度 R 上读三组自旋乘积 B_j(R)。令 m_ε(R)=E[σ₀∣B_j(R)=ε_j, j=1,2,3]。方差归一全律唯一等价于每张允许的表都排除比值 m_{+--}(R)/m_{+++}(R) 的下极限严格负且上极限严格正。

* 条件：采用三次平移稿的候选设置，原格符号能否稳定仍待证。原文的无分母、几乎处处最终定号版本另用分离核实解析输入。
* 范围：三组奇偶约束、同一个尺度，无需另选远端。整数 R 可限于该表公分母的倍数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/ATTEMPT.md#同一条件律上的符号判据](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/ATTEMPT.md#同一条件律上的符号判据)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/triple.md#原格实验](https://github.com/ACACIA0047/research-atlas-cache/blob/6cb89dfb6cdba7ff9fb1272be88afdc3b0ad9b5d/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/triple.md#原格实验)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 倾斜远端磁荷决定整张平面的迹律

`tilted-charge-determines-plane-law` · 候选 · 条件性

设 X 是一条实际磁切线的平面线性迹，ℒ_X 是按 ℒ_X(X(g))=∫g 归一的远端泛函。所有实光滑紧支面源 g 的倾斜磁荷 L(g)=ℒ_X(exp X(g))/E exp X(g) 决定整张平面的迹律。在源支撑外，利用 DL(0)[δ_x]=1 和分离窄窗二阶变分恒等式，可逐阶恢复 D log E exp X(g)[δ_x]。这给出任意有限组两两分离面窗的全部联合累积量及分离点核。Wick 界与面内二点可积性排除重合超平面上的额外质量，再由指数矩确定全平面迹律。

* 条件：以分离窄窗二阶变分恒等式及其候选输入为前提，包括平面迹、分离磁核与欧氏性、远端泛函及固定外壳有号投影，以及短磁对在固定分离外读数下的绝对幂误差。另用远端泛函的磁窗归一化、Wick 界、面内二点可积性和指数矩。
* 范围：同一条实际磁切线的一张完整平面。窄窗恢复先在插入点与源支撑分离时逐阶进行，最终决定所有面窗的联合律。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L54](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L54)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L36-L41](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L36-L41)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L47-L52](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L47-L52)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:53:43+08:00

### 非零迹且双迹核为零时的模谱尾与单腿逼近代价

`trace-subnet-modular-tail-fourth-power` · 候选 · 条件性

在同一实际磁切线上设应力迹 $\Theta\ne0$ 且双迹远端核 $G_X\equiv0$。半径 $L\ge1$ 的菱形内取光壳首项非零的局域偶元或两腿图元素 $T$，真空为 $\Omega$。对真实迹子网的 Tomita 算子 $S_L$ 和 $\Delta_L=S_L^*S_L$，有 $\|\mathbf1_{\log\Delta_L>t}T\Omega\|^2\ge c_T[L(L+t)]^{-1/2}$，$t\ge0$。固定 $L$ 时，单腿误差 $\epsilon\to0$ 迫使伴随腿范数至少按 $\exp(c_L/\epsilon^4)$ 增长。

* 条件：采用真子网、单腿及全动量稿的候选前提。
* 范围：此为反例分支上的必要代价。带物理近光锥频宽限制的版本不能直接替换指数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/filtration.md#L3-L16](https://github.com/ACACIA0047/research-atlas-cache/blob/9953bba0869fbd830f203e4e312fecf6b6ace965/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/filtration.md#L3-L16)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:24:59+08:00

### 二幂列和三幂列各自收敛即得全尺度同律

`two-geometric-sequences-full-law` · 候选 · 条件性

把原格磁场 $X_R$ 在同一正高斯参考窗 $\psi$ 上归一到方差一。若 $X_{2^j}$ 与 $X_{3^j}$ 分别沿所有整数 $j\to\infty$ 依律收敛到 $X,Y$，则 $X=Y$ 且 $X_R$ 沿全体实半径 $R\to\infty$ 收敛到该律。两底数可换成对数比无理的任意两个大于一的实数。

* 条件：格胞伸缩与原格测试的误差趋零。沿 $X_{R_j}\Rightarrow X$、$s_j\to s>0$ 有 $X_{s_jR_j}\Rightarrow D_sX$，其中 $D_sX$ 是 $X(s\,\cdot)$ 再按同一窗归一。
* 范围：比值 $3^j/2^{\lfloor j\log_2 3\rfloor}$ 的每个尾段在 $[1,2]$ 稠密，故每个 $s\in[1,2]$ 都有 $Y=D_sX$。取 $s=1$ 得同律。还须证明两条整列各自收敛。只在好尺度中再抽收敛子列不足以取得全部比值。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/comparison/angle.md#L63-L69](https://github.com/ACACIA0047/research-atlas-cache/blob/7c23033755bf080dc40073b9b228779c73afa9c6/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/comparison/angle.md#L63-L69)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/mesh.md#L7-L16](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/mesh.md#L7-L16)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:31:16+08:00

### 两种热波各自检出半阶以下的实际谱

`two-heat-tests-detect-subhalf-spectrum` · 候选 · 条件性

设 $U$ 为翻号偶应力首项，$\zeta$ 为其对偶代表。令 $T=(M^2+\Lambda^2)/2$，$V=e^{-\Lambda^2/2}\zeta$，$W=e^{\Lambda^2/2}e^{-M^2/4}U$。对非固定磁切线的回归平衡测度 $m$，若单位距迹二点 $b$ 满足 $0<\int b\,dm<\infty$、$\int\sqrt b\,dm<\infty$，则 $Z=V,W$ 各有 $\int\langle Z,(1/2-T)_+ Z\rangle\,dm\ge c\int b\,dm$。

* 条件：采用高斯余项、严格低谱、两槽与跨尺度热传递的全偶改写及其候选前提。
* 范围：两种检测在同一测度上，未要求发生在同一条切线或同一本征态上。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/both.md#L3-L37](https://github.com/ACACIA0047/research-atlas-cache/blob/bb03ee65f48115692bbdf8ff93eff4e810df1b48/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/ray/both.md#L3-L37)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:24:07+08:00

### 两格共同变化的两级选择判据

`two-mesh-common-change` · 候选 · 条件性

取格宽 1/R 与 1/(kR) 的两份独立三维临界自由 Ising 原格，分别按同一正高斯窗真实标准差归一，各以固定非零非负光滑紧支源的正负倾斜构成两个产品端点。令 I_*(R,k) 为端点耦合中在各粗格胞比较两层真实正磁化差所得的最优共同量。若 k=2,3 各有 limsup_{R→∞}I_*(R,k)>0，则每条实际切线都尺度协变。若另外存在一列 R→∞，使内层先固定 R 时 liminf_{k→∞}I_*(R,k)≥R^{-o(1)}，则方差归一极限全律唯一。另一充分条件是所有整数倍率的该上极限有共同正下界。

* 条件：采用固定倍率分解及原格共同变化估计。固定倍率成功子列与无界倍率下界均是待证的原格输入。输运入口亦允许在相应校准前提下使用同权仪器或粗站一枚叶的共同变化量。
* 范围：R 可为正实数，k 为正整数。2、3 两个倍率可用不同子列。无界倍率条件只需选出一列 R，内层先固定 R。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L48](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L48)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/README.md#怎样从共同变化读出整场](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/README.md#怎样从共同变化读出整场)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 两个正场读数的仿射商一致逼近

`two-positive-source-ratio-density` · 候选 · 条件性

在任意实际高斯方差归一切线紧族上，可用 (A₁J_X(h₁)+b₁)/(A₂J_X(h₂)+b₂) 一致逼近任意连续实函数。J 为正场的磁化减方差读数或两倍压力减磁化读数，A_i>0，h_i 为非负光滑紧支源，分母在紧族上有严格正下界。源可取立方对称，或用正整数乘立方对称的有限有理小立方合集指示。

* 条件：采用正场多标读数、两源压力交叉式、两源三次项及共同正因子逼近的候选输入。
* 范围：任意紧切线族，无需额外的远处轴向二点比较假设。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L59](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L59)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-density.md#没有二点比较时可以取两个读数之商](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-density.md#没有二点比较时可以取两个读数之商)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 固定表面键的总响应比等价于整场选择

`wall-response-selector` · 候选 · 条件性

在固定自由半空间内，以一条固定表面键 ε₀ 定 U_{n,R}(f)=∑_{h≥0,i∈ℤ²}Cov_H(ε₀,A_R^{i,h}(f)ⁿ)，A_R^{i,h}(f) 是平面窗的未归一自旋和，移到高度 h 并水平平移 −i。固定非负非零参考平面窗 ψ。完整全律唯一性等价于对每个固定偶阶 n≥2 和非负紧支平面窗 f，U_{n,R}(f)/U_{2,R}(ψ)^{n/2} 随正实 R→∞ 收敛。

* 条件：采用逐层公式的复参数版、Wick 矩决定性、平面迹二阶逼近及整张单面的联合律重建整场的候选输入。响应比收敛待证。
* 范围：同一张自由半空间原格和同一固定表面键。要求全部偶阶及全部正实观测宽度。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/selector.md#不用原格二点定标的一条表面键判据](https://github.com/ACACIA0047/research-atlas-cache/blob/bbd82266a4a761c02ece3588a5e8f85e55be7a9c/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/selector.md#不用原格二点定标的一条表面键判据)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 弱环带最差膨胀比常数取一等价于 C

`weak-annulus-worst-expansion-ratio-criterion` · 候选 · 条件性

对 $k=2,3$，令 $a_k=\sup_{X,D}C_X(kD)/C_X(D)$（$X$ 遍历题定模型的实际切线，$D$ 为坐标平行、有理顶点、等大且两两正距的有限立方并，$C_X$ 为全正硬钉磁荷），$l_k=\sup_XK_X(k)/K_X(1)$，$d_k$ 为最差比稿的二次型常数，$A_\infty(k,t)$ 为原格锐式中原点及站间距趋于无穷的最差比（$0<t\le1$ 为膨胀后剂量比）。则 $1\le a_k^2l_k\le a_k^2d_k\le A_\infty(k,t)^2d_k$，且在候选输入下 Comparator C $\iff a_k^2l_k=1\ (k=2,3)\iff a_k^2d_k=1\ (k=2,3)$。若 C 失败，则有固定 $k\in\{2,3\}$ 与 $\eta>0$，使对每个固定 $0<t\le1$、任意大的站距与原点距离门槛、任意小的每环 $g_jQ(h_j)$ 上盖及任意大的总对数损失下盖，都存在原格正表 $h$ 满足 $-\log b_0(tk_*h)\ge(1+\eta)(-\log b_0(h))$（$b_0$ 为原点到无穷远的截断二点与零场二点之比），且每站强度可任意小。

* 条件：沿用本单元 cosine/worst.md (1)–(2)、20261211-ising-kac-fold 单元 extremal/capacity.md 的全硬钉识别 (1) 与 extremal/screen.md 的稀疏硬钉 (5)–(6)；从实际切线得到 C 时用该单元 select.md 的标量选择 (1)–(3) 及其中 10 单元首次退出、07 单元局部长度等候选输入。
* 范围：尚未证明 $A_\infty^2d_k\le1$，也未证明 $A_\infty=a_k$；$d_k<1$ 由三边伸长保证，尚不能抵掉 $A_\infty^2$。所需长链未在本单元独立核验。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/cosine/selection.md#常数](https://github.com/ACACIA0047/research-atlas-cache/blob/5c3f0bba55d7ab2ba07c32971954c1cd817fc3d3/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/cosine/selection.md#常数)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/cosine/selection.md#必要与充分](https://github.com/ACACIA0047/research-atlas-cache/blob/5c3f0bba55d7ab2ba07c32971954c1cd817fc3d3/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/cosine/selection.md#必要与充分)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 弱零列的半阶严格余量只约束逃逸部分

`weak-escape-strict-oscillator-margin` · 候选 · 条件性

在三维临界最近邻 Ising 零场自由态的实际磁场极限列上，记 $\mathcal K_c$ 为质量和真长度分别谱紧的内部超积，$\mathcal K_X$ 为目标的强副本。存在统一 $\kappa>0$，使所有 $s>0$ 和 $w\in\mathcal K_c\ominus\mathcal K_X$ 满足 $(s^{-2}\|M_* w\|^2+s^2\|\Lambda_* w\|^2)/2\ge(1/2+\kappa)\|w\|^2$。

* 条件：采用共同空环、纵动量分配、原网严格余量、追踪到正规支撑、两点选取和纵位两端等候选输入，需内腿的真实二次矩。
* 范围：下界限于强副本以外的弱零列。它不排除物理空间内严格低于半阶的本征态。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/lane/bound.md#L52-L64](https://github.com/ACACIA0047/research-atlas-cache/blob/47e4d539544088f4c07f047334791923e1dc38b3/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/lane/bound.md#L52-L64)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/lane/bound.md#L1-L5](https://github.com/ACACIA0047/research-atlas-cache/blob/47e4d539544088f4c07f047334791923e1dc38b3/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/lane/bound.md#L1-L5)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:24:07+08:00

### 整锥等号分支被排除：正迹平均迫使整锥模期望 K_*>0

`whole-cone-equality-branch-excluded` · 候选 · 条件性

对伸缩不变概率（或 C 失败所给的 $\sigma$ 有限不变测度）及其增广网，设迹二点平均 $A=\int B\,d\pi$ 有限且严格正。以零时虚时点波 $\psi$ 定义整未来锥的模期望 $K_*=\lim_{s\to\infty}\langle\psi,K(C_s)\psi\rangle\in[0,\infty]$，其中 $C_s$ 为截锥 $V_+\cap\{u<s\}$，$K(C_s)=-\log\Delta_{C_s}/(2\pi_{\rm c})$（$\pi_{\rm c}$ 为圆周率）；它等于双迹零轴振幅虚部的极限，$\lim_{\epsilon\downarrow0}-\Im W(M,Me^{-i\pi_{\rm c}/2+i\epsilon})/M^2=16AK_*$，且 $K_*=0$ 时几乎处处 $B_X(r)=B_X(1)r^{-6}$。命题：在候选上游下 $K_*>0$，允许 $K_*=+\infty$。证明要点：若 $K_*=0$，投影到迹多项式真空波闭张成后，压缩应力在标准部分上按几何伸缩作用、局域且有三端惠更斯性质，分离三点只含距离平方的半奇整数幂与多项式，全光线二阶位置矩给两剪切列的质量微分型；两光线和式先迫使附加势 $\rho=0$，再要求正长度常波读数 $\langle Z,\nu(1)Z\rangle=0$，与其严格正值 $\tfrac{\pi^2}{4}\|d\|^2\int|y|\,d\rho_d(y)$ 矛盾。总量无穷时先按沿轨道常值的迹二点分解成不变有限部分。

* 条件：以本单元迹多项式投影 (orbit/subspace.md)、压缩应力 (orbit/projected.md)、角估计与三端半整数幂 (tensor/angle.md、tensor/laurent.md)、质量微分型 (global/laurent.md)、截锥损失 (orbit/deficit.md) 等候选稿，以及 20261211-ising-c4-02-entropy 的两光线和式 (sum.md)、截锥式与点波判据、20261211-ising-c4-08-even-spectrum 的截锥判据、径向表示、实子空间等上游候选为前提；不假设整锥标准性，也不假设 $K_*$ 有限。
* 范围：在不变概率或游走不变测度的平均下陈述，不是逐切线结论；只排除等号支 $K_*=0$，剩余分支 $0<K_*\le+\infty$ 未处理，C 待证。本单元 metric/audit.md 有同端子任务对接口的复算，未重证各自上游，也未在最近邻原格独立建立增广网；研究端仍标为候选。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/global/equal.md#命题](https://github.com/ACACIA0047/research-atlas-cache/blob/f69419546a539620dca50da663fb99351765bc61/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/global/equal.md#命题)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/global/equal.md#总量可以无穷](https://github.com/ACACIA0047/research-atlas-cache/blob/f69419546a539620dca50da663fb99351765bc61/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/global/equal.md#总量可以无穷)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/orbit/deficit.md#整锥模期望给出虚部的极限](https://github.com/ACACIA0047/research-atlas-cache/blob/4d6cf69a452152fde58731a01c73bd2bab097647/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/orbit/deficit.md#整锥模期望给出虚部的极限)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#整锥等号的排除](https://github.com/ACACIA0047/research-atlas-cache/blob/41bcf38ea8aa95639c9071cb492741d00c2ca24e/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#整锥等号的排除)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 全正接线方向差分开紧切线族

`wired-direction-separation` · 候选 · 条件性

在三维临界 Ising 的参考窗方差一切线族中，任给两个不交紧子族，可选一张固定的全正接线立方图样，整体放大后收为同一自由点。用 ±e₁ 到该点的 FK 连接概率之差，乘以 R 和方差归一格胞场的磁密度乘子，沿取出切线的尺度列求极限，所得值在两个紧族上分别具有统一的严格正、负余量。用两个方向的概率差之比，还可在全体切线上一致逼近任一连续实函数，所选分母极限有统一正下界。

* 条件：采用固定接线稿输入、两团合并 (2)、同题另一端的磁荷相加三次修正 (2) 及硬钉容量恢复。
* 范围：允许图样由同尺寸、相互分离的有理坐标立方组成。两方向版本使用相应反射约束并避开三张坐标面。归一差沿实现切线的尺度列定义。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L47](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L47)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/direction.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/direction.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 零积分小源一致分开两组切线

`zero-integral-charge-separation` · 候选 · 条件性

同题另一端给出的候选分离结果，以同一个零积分小源的磁荷符号一致分开任意两个不交的紧磁切线族。原文同时引述热荷分离作为可区分性输入。要由这些读数选出三维临界 Ising 原格的方差归一全律，还须排除原格尺度列产生这种分离。

* 条件：保留原文引用的零积分场一致分离与热荷分离为候选输入。
* 范围：可区分性针对切线族。原格排除分离仍待证。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L50](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L50)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/README.md#其他端可直接接用的结果](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/README.md#其他端可直接接用的结果)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 一条切线无边际标量时的纯幂速度

`zero-marginal-power-rate` · 候选 · 条件性

若所有实际磁切线各有尺度律，且一处没有能量三的翻号偶 O(3) 标量态，则磁场律唯一。存在 A>0、Δ∈(1/2,3/4)，对固定分离双窗的原格二点，纯幂 R⁻²Δ 归一后以正幂速度趋向 A∬u(x)v(y)|x−y|⁻²Δdxdy。每组固定分离磁窗的纯幂归一磁矩也有依窗组而定的正幂速度。

* 条件：全部实际切线各有尺度律，至少一条 M_X=0。采用平移配对幂界、孤立判据及原格幂精度稿的输入。恢复母题所需纯幂单位时另用全尺度非高斯性、OS 与共形提升的工作稿。
* 范围：原格渐近与各组固定分离窗。二点公式使用固定非负非零光滑紧支分离双窗。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 平均迹谱为零的非固定回归要求质心环带代价倒数可和

`zero-spectrum-centroid-annulus-obstruction` · 候选 · 条件性

若三维临界 Ising 的全律唯一性 C 失败且平均迹尺度谱为零，稿中取伸缩不变概率 $\pi$，在其支撑上双迹远端核为零、单位距迹二点沿轨道一致离零。令 $I_j=(2^{-j-1},2^{-j}]$ 为长度带，$P_n$ 为一次抽样距质心在 $(2^{-n-1},2^{-n}]$ 内的条件概率乘子，$v_X$ 为稿中归一迹波，$\zeta_X$ 为偶首项对偶代表。取 $B_n=2^n E_\pi\sum_{j\ge0}(1+j)^2\|P_n^{1/2}\mathbf1_{\Lambda\in I_j}(v_X-\zeta_X)\|^2$，则 $\sum_{n\ge n_0}B_n^{-1}<\infty$。

* 条件：采用对偶二次矩、全偶首项、正长度、回归二分、内部概率及短尺度记录的候选推导。
* 范围：若获得所有充分大 $n$ 上 $B_n=O((1+n)\log(2+n))$，即可排除此分支。现缺去掉远端权的质心上界，正谱分支另需处理。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/annulus.md#L3-L16](https://github.com/ACACIA0047/research-atlas-cache/blob/13f83009780a2df4779eb2430cf98efcfb306ef0/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/annulus.md#L3-L16)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/annulus.md#L38-L58](https://github.com/ACACIA0047/research-atlas-cache/blob/13f83009780a2df4779eb2430cf98efcfb306ef0/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/annulus.md#L38-L58)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/annulus.md#L91-L92](https://github.com/ACACIA0047/research-atlas-cache/blob/13f83009780a2df4779eb2430cf98efcfb306ef0/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/annulus.md#L91-L92)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:24:59+08:00

## 应力

### 各阶光向极点配对及固定阶标量化

`all-order-light-poles` · 候选 · 条件性

一次光向导数的全类空配对同时适用于余弦及正弦，阶数 j 的代价至多 C^j。结合顶点与余项估计可得每一固定阶的低能强标量化。

* 条件：采用各阶极点与复参数区域的候选输入。固定阶强标量化另接顶点及 07 余项纪录，其常数未按阶数控制。
* 范围：光向全类空配对。强标量化限每一固定阶。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 截锥谱投影比较在增广实空间上成立

`augmented-net-cone-comparison` · 候选 · 条件性

把局部实空间取为增广局域代数的自伴元作用于真空所得向量的实闭包后，原截锥论证仍适用。特别是在正零向平移谱 b>0 的部分，截锥生成元为 Q＝b(Y²+h)，其中 Y 为横向 Weyl 坐标算子，h 为非负自伴内部算子，各质量波的谱投影比较仍成立。由截锥定位通往极端配对的系数判据可沿用。各纤维的菱形代数是相应楔对偶构造的内核网。

* 条件：沿用不变平均、实时间应力、标准实空间及截锥的候选输入。使用截锥 (1)–(7)、局域性与对楔，以及楔对偶给出的内核网。
* 范围：固定任意伸缩不变概率的直积分，公式 Q＝b(Y²+h) 适用于 b>0，内核网的识别逐纤维成立。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L19](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L19)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L7-L13](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L7-L13)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元](https://github.com/ACACIA0047/research-atlas-cache/blob/78c30d58bf2755795b562673dfc971831ef8fc50/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:56:36+08:00

### 增广局域网的楔一致性与协变性

`augmented-net-locality-and-covariance` · 候选 · 条件性

将一个菱形的代数定义为严格包住其闭包的磁楔直积分代数之交，再令 𝓜(O) 为 O 内紧含的菱形代数生成的代数。对楔 W，𝓜(W)＝𝒲(W)，其中 𝒲(W) 是原磁楔直积分代数。严格类空的两枚闭菱形可由对楔分开，所建网满足局域性。真空对 𝓜(O) 循环且分离。整个构造在 Poincaré 群、纵横反射、时间反射及伸缩下协变。

* 条件：沿用不变平均、实时间应力、标准实空间及截锥的候选输入。伸缩作用沿用标准实空间稿的伸缩。
* 范围：固定任意伸缩不变概率的直积分。真空循环且分离的陈述适用于非空且含于一楔的开区 O。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L16](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L16)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L7-L13](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L7-L13)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:56:36+08:00

### 双层切口差额测度的远尾为负，不能靠整条时间轴同号证明压强符号

`bilayer-gap-defect-tail-sign-route` · 已排除的路线 · 候选 · 条件性

对题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）同一实际切线 $X$ 的两份独立副本加正竖键 $t\int X_1X_2$，$P=P_X(t)$，$E=tP'_-(t)$，$e,p$ 为相对位移纵、横谱质量，$W=E-e-4p/3$，所需目标符号为 $e+4p/3\ge E-P$。在两份同格同切线之间撤去厚 $h$ 的作用带，单位面积压力损失减 $hP$ 记为 $A_t(h)$，$\zeta_t=-A_t''$ 为正测度且 $\int d\zeta_t=E-P$；两张切口分别反向移动两外侧的时钟或位置，给出差额测度 $\mathcal D_t=2(R_{E,t}+4R_{P,t}/3)ds-\zeta_t$，其总质量恰为 $P-W$。远尾有 $A_t(\infty)-A_t(h)\asymp h^{-2}$、$\zeta_t((h,\infty))\asymp h^{-3}$，而位移谱时间核的尾比任意逆幂小，故 $\mathcal D_t$ 的整段远尾严格为负；若有尺度律则总量为零，短时与长时均有严格贡献。因此不能用整条时间轴上同一符号来证明所需的压强符号。

* 条件：远尾依赖 20261211-tangent-uniqueness 单元 fk/mixing.md (4) 的图样相对混合与本单元 gradient/layer.md 的分隔面比较；切口与位移谱部分用 relative/README.md 所列前提（含 07 单元消漂候选链）、独立层反射空间与有限域谱演算。
* 范围：这是对一种证明策略的排除。薄间隙首项比（再缩小二点极限为 $r^{-d}$、$1<d<3/2$ 时比为 $(3-2d)(3d-1)/(3(d+1)(2d-1))>0$）只在几乎处处剂量且该极限为幂时给出，未预设每条列都有幂极限。作者端核对了求导负号、面积归一与非定常平均边界，未作全链独立核验。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/virial/README.md#压强符号](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/virial/README.md#压强符号)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/virial/README.md#两端的量级](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/virial/README.md#两端的量级)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 应力迹取等 W=E²/S 当且仅当该切线有尺度律

`bilayer-stress-trace-equality-iff-scaling-law` · 候选 · 条件性

对题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）任一实际磁切线 $X$ 与任意固定剂量 $t>0$，记 $P$ 为两份副本以 $t\int X_1X_2$ 耦合的双层压强，$E=tP'_-(t)$，$S$ 为磁矩平方点过程的零频计数方差密度，$e,p$ 为相对位移纵、横谱总质量，$W=E-e-4p/3$。则 $W=E^2/S$ 当且仅当 $X$ 有尺度律，即存在 $\Delta$ 使 $e^{\Delta s}X(e^s\cdot)\overset{d}{=}X$ 对所有实 $s$ 成立；取等时 $S<\infty$，维数 $\Delta=3(1-E/S)/2$。无尺度律时另有 $W>0$。在 $S<\infty$ 时这等价于：固定剂量下报告应力迹读数 $\Theta$ 与增益读数的积分协方差矩阵 $\begin{pmatrix}9W/4&3E/2\\3E/2&S\end{pmatrix}$ 奇异；其中 $\Theta$ 的协方差绝对可积且积分恰为 $9W/4$。

* 条件：沿用 relative/trace.md (1)–(6) 的全部候选前提（见应力迹下界一条）；另用本单元 gradient/input.md (4)–(6) 的重权输入、gradient/unitary.md (6)–(9) 的严格夹角及 gradient/exterior.md 的外相容响应；矩阵形式另用 relative/integral.md (1)–(3)，其中需大立方上 $Q$ 对 $Q_D$ 的面积相对熵上盖与仿射 Jensen。
* 范围：对每条切线、每个固定 $t>0$ 分别成立，不要求 $P$ 二次可微；只刻画单条切线是否有尺度律，不直接比较不同格距。依赖链未经统一独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/strict.md#判别](https://github.com/ACACIA0047/research-atlas-cache/blob/30a83c94bcbb73ce7a2279ddb02bbbcbf2d0de6a/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/strict.md#判别)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/integral.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/30a83c94bcbb73ce7a2279ddb02bbbcbf2d0de6a/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/integral.md#陈述)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 双层报告应力迹下界 W ≥ E²/S(0)

`bilayer-stress-trace-lower-bound` · 候选 · 条件性

对题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）任一实际磁切线 $X$（可乘固定正常数）及任意剂量 $t>0$，令 $P$ 为两份副本以 $t\int X_1X_2$ 耦合的双层压强，$E=tP'_-(t)>0$，$S=S(0)$ 为磁矩平方点过程的零频计数方差密度，$e,p$ 为相对位移纵、横谱测度的总质量，$W=E-e-4p/3$。则 $W\ge E^2/S$（$S=\infty$ 时右端取零）。若 $X$ 有维数 $\Delta$ 的尺度律，则 $W=P$ 且 $S=E^2/P=\partial^2_{\log t}P(t)=3E/(3-2\Delta)$。关键是在结构因子压缩给出的 $E-e$ 中再扣去 $4p/3$，即识别剪切方差并分离其与占据量的混合项。

* 条件：采用本单元 relative/affine.md (4)–(7)、particle.md (1)–(3)、structure.md (1)–(4)、bilayer.md (1)–(3) 的局部等价与 relative/infrared.md (1) 的局部自旋上盖的假设与候选输入；后者用 20261211-scale-rigidity 单元 mirror/boost.md (4)–(6) 的谱变换与角带计数；另用 20261211-conformal-locality 单元 stress/local.md (1) 的局部微分与本单元 gradient/input.md (5)–(6) 的换测度核对。
* 范围：不预设尺度律或 $P$ 二次可微；未在一般情形把零频数涨落等同于剂量方向二阶导数。作者端已初读减去剪切及其与计数的混合项，未统一复核全部域及逼近。该下界没有推出 relative/average.md 所需的反向符号。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/trace.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/30a83c94bcbb73ce7a2279ddb02bbbcbf2d0de6a/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/trace.md#结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 平面伸缩通量可闭性等价于尺度律

`boundary-flux-closability` · 候选 · 条件性

在真实平面条件预测空间内，取有界正高度紧支读数的预测像为域，线性切向速度 z 的已减条件均值边界通量定义伸缩导数 D。给定切线有尺度律，等价于 D 在该域可闭，也等价于全部域内读数的 D 期望为零。若切线无尺度律，域内有 uₙ→0、Duₙ→1，均在平面律的 L² 中收敛。

* 条件：采用原文平面边界通量及迹判据的候选假设。实际切线上 D 可闭待证。
* 范围：单条切线、指定预测域及已减条件均值的边界极限。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/comparison/generator.md#非共形时伸缩导数有一列趋零的输入而输出趋常数](https://github.com/ACACIA0047/research-atlas-cache/blob/8581e0e016ca9750a84dac5fbc7bad1060b7cc9d/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/comparison/generator.md#非共形时伸缩导数有一列趋零的输入而输出趋常数)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 有界剖面与平移抛物线的生成元公式

`bounded-and-parabolic-profile-operators` · 候选 · 条件性

在沿 v 的平移生成元 b>0 的部分，对光滑有界实剖面 g，其半侧模生成元可写为 H_g＝b h_g，且 ‖h_g‖≤‖g‖∞。h_g 与 b 及推进强对易，因而与 b 变量无关。对横向平移的抛物线 p_d(y)＝(y−d)²，相应生成元为 H_{p_d}＝b((Y−d)²+h)，其中 Y 是横向 Weyl 坐标算子，h 是使用增广局部实空间所得的截锥内部算子。

* 条件：沿用不变平均、实时间应力、标准实空间及截锥的候选输入。使用对常数剖面的谱比较与横向平移。
* 范围：固定任意伸缩不变概率的直积分，限于 b>0。g 为光滑有界实函数，原文后续使用的 C_b^∞ 还要求每阶导数有界。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L38-L43](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L38-L43)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L19](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L19)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元](https://github.com/ACACIA0047/research-atlas-cache/blob/78c30d58bf2755795b562673dfc971831ef8fc50/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:56:36+08:00

### 径向联络型消失时的角算子

`conditional-radial-angular-operator` · 候选 · 条件性

若对数谱长度上的质量能量型 ξ²I+2ξC+A 的联络型 C 为零，则以真谱长度 λ 为坐标、径向微分式写作 −∂²_λ+λ⁻² 乘角算子时，对应的角算子为 A−I/4。

* 条件：若另能证明 C＝0。原文保留此条件为未证。
* 范围：对应开半轴内部的径向微分式。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/connection.md#L30-L38](https://github.com/ACACIA0047/research-atlas-cache/blob/5bd4a32bb3122f2387f0eb94d53b959d1ef22361/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/connection.md#L30-L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/connection.md#L13-L28](https://github.com/ACACIA0047/research-atlas-cache/blob/5bd4a32bb3122f2387f0eb94d53b959d1ef22361/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/connection.md#L13-L28)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/helicity/radial.md#条件和结论](https://github.com/ACACIA0047/research-atlas-cache/blob/5bd4a32bb3122f2387f0eb94d53b959d1ef22361/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/helicity/radial.md#条件和结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:56:36+08:00

### 伸缩群下的热波对数导数无零频原子并有谱乘子界

`dilation-log-norm-multiplier` · 候选 · 条件性

令 $g_A,g_B$ 分别为两热波的范数平方对数沿伸缩流的导数，$\nu_A,\nu_B$ 为它们在不变测度 $m$ 的 $L^2$ 空间中对伸缩生成元的谱测度。两测度均无零频原子，且 $\int \omega^2(1+\omega^4)^{-1}\,d(\nu_A+\nu_B)\lesssim\int E_1\,dm$，$E_1$ 为单位尺度两热波夹角正切平方。

* 条件：采用实际切线的两波估计、五项方程与伸缩协变等候选，单位距应力迹二点在非固定集上可积，$m$ 为伸缩不变正测度。
* 范围：适用于总质量无穷的情形。结合单份波形分离下界和热时积分，得 $\int b\,dm\lesssim\epsilon^{-4}\int E_1\,dm+\nu_B(0<|\omega|<\epsilon)$，其中 $0<\epsilon\le1$。单靠无零频原子不能排除不同测度的低频集中。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/dilation-spectral-concentration.md#spectral-multiplier-bound-on-infinite-mass-invariant-measure](https://github.com/ACACIA0047/research-atlas-cache/blob/1623f7b71e6131298bd6b7f74519b5527d3a9f79/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/dilation-spectral-concentration.md#spectral-multiplier-bound-on-infinite-mass-invariant-measure)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:10:02+08:00

### 直积分应力算子的可测性与从属性

`direct-integral-stress-localization` · 候选 · 条件性

实时间应力 T(f) 在能量 D 的光滑域 𝒟∞＝⋂ₘ Dom(1+D)ᵐ 上可测，整体闭包分解为纤维闭包。若 f 的支撑紧含于开菱形 Q，闭包从属于严格包含 Q̄ 的磁楔直积分代数之交 𝒞(Q)，其有界极截断可在增广网上使用。实窗 f 支撑于开区 O 时，T(f)Ω 属于 K(O)，即 O 内菱形代数生成的代数之自伴元作用于真空所给的实闭包。

* 条件：沿用不变平均、实时间应力、标准实空间及截锥的候选输入。可测性与从属性使用实时间应力稿 (1)–(4)、其中的楔从属性和标准实空间稿的可测性论证。
* 范围：固定任意伸缩不变概率的直积分。一般开区中的无界因子在共同光滑域上按小片作和，从属性逐片使用。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L17](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L17)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L7-L13](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L7-L13)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:56:36+08:00

### 双迹尺度谱消失只直接推出双迹读数为零

`double-trace-vanishing-not-single-trace` · 候选 · 条件性

对三维临界 Ising 实际切线的伸缩不变测度 $m$，写 $b$ 为单位距迹二点，$\int b\,dm=1$，$\int b^{\theta/2}\,dm<\infty$，$0<\theta<1$。以横线记该测度下的积分，$G_X(p,q)$ 为双迹远端 Gram 核，$D_X(r)$ 为双迹光轴系数对位置份额的积分。则 $r^5\overline D(r)=3p^2\overline G(p,p)/(2\pi)\ge0$。若 $\overline D(1)=0$，则几乎每条切线上的双迹光轴系数与两参数核均恒为零。

* 条件：采用双迹两点、远端 Gram 核、二距离反演、迹的幂和及回归首项等候选输入。
* 范围：允许测度总质量无穷。结论没有给出单点应力迹波为零，也未排除正谱分支。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/trace.md#L3-L18](https://github.com/ACACIA0047/research-atlas-cache/blob/b54b64f8a14677ba12a6656995adecd6d1c4f139/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/trace.md#L3-L18)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/table.md#L3-L16](https://github.com/ACACIA0047/research-atlas-cache/blob/f6accc317872404b4f78e1d68fd899654312b883/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/table.md#L3-L16)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:24:59+08:00

### 翻号偶内部空间在所有静止角上的低质量首项

`even-internal-stress-leading-direction` · 候选 · 条件性

在三维临界最近邻零场 Ising 自由态的每条实际磁切线，取正质量内部空间的质量 $M$、长度 $\Lambda$ 和光向应力 $T_{vv}$ 的点源方向 $U_X$。对翻号偶、长度谱支在 $[0,r]$ 的 $v$，存在相容线性系数 $c_X(v)$，满足 $|c_X(v)|\le C\sqrt r\|v\|$ 及 $\|\mathbf1_{M\le u}(v-c_X(v)U_X)\|\le C(ur)^{1/2+\eta}\|v\|$，$0<ur\le1$，$\eta>0$ 一致。

* 条件：依赖弱零耗散、真面梯度、临界商、低扭率点源计数、平均方孔与标记传播、整线和局部推进等候选输入。
* 范围：不截静止角，横反射负字符上系数为零。此处读出无迹应力方向，未推出普通标量迹消失或场律唯一。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/tile/even.md#L3-L15](https://github.com/ACACIA0047/research-atlas-cache/blob/0c3350fb80ec882cd981dba61d356e405310f9a4/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/tile/even.md#L3-L15)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/tile/even.md#L17-L24](https://github.com/ACACIA0047/research-atlas-cache/blob/0c3350fb80ec882cd981dba61d356e405310f9a4/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/tile/even.md#L17-L24)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:24:59+08:00

### 伸缩不变概率下真空偶扇区的完整两光线向量等式

`even-sector-two-light-ray-vector-identity` · 候选 · 条件性

在伸缩不变概率及其增广网上，$M>0$ 为输出质量，横向动量 $q,r$，$v=q+r$，$z=iM$，$\nu(q)=I-\int e^{iqx}\mu(dx)$（$x$ 为内部横向位置，$\mu$ 为其谱测度），$Z=J_t1$，$v_r=J_t\frac{r^2}{M^2+r^2}-J_w\frac{Mr}{M^2+r^2}$，$Z_r=Z-v_r$，$S(q,r)=r^2\nu(q)Z_r$，$\mathscr R(v)$ 为把反向标架搬到正向标架的内部酉算子（先作静止平面横反射，再在自旋 $j$ 上乘 $((v-z)/(v+z))^j$）。则 $P=I-\mu(\{0\})$ 满足 $PJ_t=J_t$、$PJ_w=J_w$，接触常数 $u=0$，各自旋余项 $a_j=0$，且对 $qr\ne0$ 在整个内部 Hilbert 空间上 $(S(q,r)-\mathscr R(v)S(r,q))/(q^2r^2)=\mathcal E(q,r)$，按 $[\cdot]_\pm=J_t^*\pm iJ_w^*$ 读为 $[\mathcal E(q,r)]_+=\frac{D}{(v+z)^2}(\frac{q}{q-z}-\frac{r}{r+z})=\frac{Dvz}{(v+z)^2(q-z)(r+z)}$，负行把 $z$ 换为 $-z$，$D$ 为两个无迹偏振在 $dM$ 上的共同谱常数。较早的有理接触项稿只得到 $C(r)=-D\frac{r}{r+z}-u\frac{r}{r-z}$，常数 $u$ 未定，此处定出 $u=0$。

* 条件：以 20261211-ising-c4-08-even-spectrum 的因果分裂与逐侧色散、20261211-ising-c4-02-entropy 的接触式与 $Z,Z_r,\nu$ 约定、本单元任意自旋色散 (global/angle.md)、角向余项 (global/residue.md)、偶扇区无零质量 (massless/README.md) 及软极限 (metric/soft.md) 为输入，所有上游均为候选。
* 范围：只在伸缩不变概率的平均下推导，不是逐切线陈述。尚未断言所有向量上的零位置原子消失，也未由此消去迹的对数项或 $q_\kappa$；若只有应力三点的压缩色散式，全范数有界性的步骤不可沿用。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/global/vector.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/55a268a6d58437a3ac83aef9ed9eb6346d90d69f/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/global/vector.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/global/contact.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/9c114f52ea08eb0c4f3288e2c0d88866dfe12fa0/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/global/contact.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#全自旋向量主稿](https://github.com/ACACIA0047/research-atlas-cache/blob/41bcf38ea8aa95639c9071cb492741d00c2ca24e/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#全自旋向量主稿)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 停留段估计使热波对数导数的低频谱质量至多线性增长

`excursion-dilation-low-frequency` · 候选 · 条件性

写 $f(X)=\log B_1(X)$，其中 $B_1$ 为对偶热波范数平方，$g$ 为 $f$ 沿对数伸缩流的导数。对真实磁切线的任意伸缩不变正测度 $m$，单位距应力迹二点 $b$ 可积时，$g$ 的伸缩谱测度满足 $\nu_g([-\epsilon,\epsilon])\lesssim\epsilon\int b\,dm$。

* 条件：采用 $f$ 的全局有界性、$g$ 由迹幅的指数包络控制，以及停留段分解给出的 $\int\sqrt b\,dm\lesssim\int b\,dm$。
* 范围：由时间平均的 $L^1$ 和 $L^\infty$ 界得到。比对每份测度分别排除零频原子强，未断言谱隙。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/check.md#L91-L101](https://github.com/ACACIA0047/research-atlas-cache/blob/a47b707a1e0ed654d930c4bf98745a0d592beec3/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/check.md#L91-L101)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:11:16+08:00

### 增广局域网的逐纤维分解

`fiberwise-augmented-local-net` · 候选 · 条件性

令 𝒲(W) 为含全部中心乘法 L∞(π) 的磁楔直积分代数，定义 𝒞(Q) 为严格包含闭菱形 Q̄ 的所有楔代数之交，𝓜(O) 为内紧含于 O 的各 𝒞(Q) 生成的代数，K(O) 为 𝓜(O) 的自伴元作用于真空 Ω 所得向量的实闭包。楔的生成表共同可测，交与生成所用的并均可取可数族。𝒞(Q)、𝓜(O) 及 K(O) 因而逐纤维分解。

* 条件：沿用不变平均、实时间应力、标准实空间及截锥的候选输入。使用磁网的可数稠密生成表以及标准实空间稿的面迹逼近和强连续性。
* 范围：在固定任意伸缩不变概率 π 的直积分中。对固定 O 只需可数个满测条件。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L15](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L15)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L7-L13](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L7-L13)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:56:36+08:00

### 固定一阶极点的五个角频率

`five-angular-modes` · 候选 · 条件性

横频等于虚质量时，固定一阶极点作两次光向导数后只剩五个角频率。真面梯度尾趋零，各轴光面二次位置矩经小修正后统一有界。双镜展开另给等虚度低能强标量化。

* 条件：采用固定极点、全角与换轴位置的候选输入。等虚度强标量化另用 06 双镜展开。一般虚度比及系数仍待查。
* 范围：固定一阶极点与等虚度设置。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 面切口的同频谐和波保留两种剪切极化

`harmonic-shear-polarizations` · 候选 · 条件性

面上切口取同频谐和输入时，可以保留两个真实剪切极化。

* 条件：采用同频调和波、去高端、零旋转及一般光滑剖面的候选推导，须满足各稿的消矩与剖面条件。
* 范围：同频谐和面切口和满足条件的平滑剖面。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 热波两时内积给出的五项方程及其连续解

`heat-angle-five-term-logarithm` · 候选 · 条件性

在三维临界 Ising 的实际磁切线上，以 $B_s=\|V_s\|^2$ 表对偶热波的范数平方，两热波内积为一，$E_s=\|W_s\|^2B_s-1$。设 $s(t)=1/(2\sqrt t)$、$L(t)=\log B_{s(t)}$、$r=(t+u)/2$。则 $L(tu/(t+u))-L(t)-L(u)-L(r/2)+2L(r)$ 的绝对值至多为 $C(t/u+u/t)^{1/4}$ 乘 $\sqrt{E_{s(t)}}+\sqrt{E_{s(u)}}+\sqrt{E_{s(r)}}$。把此五项式置零，正轴上的连续解恰为 $a+c\log t+d/t$。

* 条件：热波不等式采用全偶应力首项与对偶源、两种热波的半群表示、内积归一和全尺度范数上下界等候选。
* 范围：方程解的分类只需连续性。在全部正尺度上有界的解必为常数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/heat-angle-slope.md#global-two-time-logarithmic-inequality](https://github.com/ACACIA0047/research-atlas-cache/blob/1623f7b71e6131298bd6b7f74519b5527d3a9f79/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/heat-angle-slope.md#global-two-time-logarithmic-inequality)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/heat-angle-slope.md#closed-form-solution-of-the-functional-equation](https://github.com/ACACIA0047/research-atlas-cache/blob/1623f7b71e6131298bd6b7f74519b5527d3a9f79/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/heat-angle-slope.md#closed-form-solution-of-the-functional-equation)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:10:02+08:00

### 远离固定集时热波夹角很小的时间有统一幂上界

`heat-angle-sublevel-time` · 候选 · 条件性

对任意与伸缩固定集不交的紧集 $D$，存在 $C,\gamma>0$，使每条 $X\in D$ 在 $[-1,1]$ 内满足 $E_1(\sigma_u X)\le q$ 的时间集合长度至多 $Cq^\gamma$，$0<q\le1$。$E_1$ 为两束热波的夹角正切平方。伸缩不变正测度 $m$ 若有可积迹二点 $b$，还满足 $m(D\cap\{E_1\le q\})\le C' q^{\gamma'}\int b\,dm$。

* 条件：采用热波负指数表示、半群与谱界、全尺度归一、实际磁切线的波形分离下界和迹二点对固定集的刻画。
* 范围：由全纯向量差的标量投影和有限阶导数下界得到。指数依赖紧集，不保证趋于固定集时仍有同一幂次。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/spectrum.md#夹角很小的时间有多长](https://github.com/ACACIA0047/research-atlas-cache/blob/a47b707a1e0ed654d930c4bf98745a0d592beec3/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/spectrum.md#夹角很小的时间有多长)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:11:16+08:00

### 两种应力真空质量谱的迹差

`inverse-energy-trace` · 候选 · 条件性

在实际切线上，应力法向真空与旋转梯度切向真空的范数差化为 (π‖Δf‖₂²/48)∫_h¹s⁵b_X(s)ds+O_f(1)，b_X 是迹二点。去掉近面预测后，远面投影给出二次逆能量的极限。

* 条件：采用两份质量谱及远面投影的候选推导。消去迹部分的上盖尚缺。
* 范围：单条切线、所列两种真空读数及带下截断 h 的积分。远面极限使用已去掉近面预测的读数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 原题与 Comparator C 都没有指定格点应力

`lattice-stress-not-specified-by-problem` · 候选

固定 $\mathbb Z^3$ 最近邻、单位耦合、零场、精确临界、自由边界盒热力学极限的原题，以及 Comparator C，都只涉及自旋场的极限，没有指定格点应力；应力迹二点的长距离衰减不是原题或 C 的一部分，须先从实际磁场切线的分离应力回溯原格代表才能提出。

* 范围：这是对题面与 C 的阅读，不是新的估计。本单元刚开始，所称“现有切线稿给出条件性的 $O(t^{-6})$ 和零判据”出自其它单元（如 20261211-conformal-locality 的 stress/trace），以那些单元的记录为准；小量本身及 C 待证。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/ATTEMPT.md#三维临界-ising-的应力迹二点](https://github.com/ACACIA0047/research-atlas-cache/blob/c01af4bd5c35864353c8b8d08a5fbe3a1728bac2/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/ATTEMPT.md#三维临界-ising-的应力迹二点)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:46:00+08:00

### 局部形变响应的远端误差和点态界

`local-stress-response` · 候选 · 条件性

在实际欧氏磁切线上，盒内光滑形变的一阶带噪对数似然响应对远端观测改动有任意幂小的误差，单元新增真实观测按顺序平均。应力局部点态对球外资料的条件上盖为 CR⁻³，短距空间 V_d 满足 dim V_d≤exp(C(1+d)^{2/3})。

* 条件：采用切线与格点基本输入中除尺度协变以外的部分，包括欧氏不变性、分离正则性、严格双边幂界、矩紧性、Wick 上盖、碰撞估计、局部似然及错配屏蔽。远端比较保留半径和厚度可比的完整观测壳，并使用原文允许的共同信号、噪声及掩膜耦合。
* 范围：单条实际切线。局部响应界在任意固定有限 Lᵖ 中，点态界针对球外资料。无需尺度律。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#局部应力](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#局部应力)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 对数谱长度上的质量能量型

`log-length-mass-form` · 候选 · 条件性

以真谱长度 λ 为径向坐标，令 x＝log λ、p＝−i∂ₓ，取 (𝒯v)(λ)＝λ¹ᐟ²v(log λ)。这一 +1/2 次幂使内部质量能量型在 x 上平移不变。设 𝒩 为径向重数空间，则其上有非负自伴算子 A，且在 𝒱_A＝Dom√A 上有连续 Hermitian 型 C，使内部质量算子 𝕄 满足 ‖𝕄𝒯v‖²＝∫P(ξ)(v̂(ξ),v̂(ξ))dξ，其中 P(ξ)＝ξ²I+2ξC+A≥0，A 按 √A 的平方型理解，Fourier 变换取酉规范。A 在实结构下不变，C 变号，且 |C(v,v)|≤‖v‖‖√A v‖。

* 条件：v 在 x 有紧支撑且 𝒯v∈Dom 𝕄。
* 范围：C 按型理解。质量能量型的全局闭型域未必包含于单独的 p 型域或算子域。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/connection.md#L13-L28](https://github.com/ACACIA0047/research-atlas-cache/blob/5bd4a32bb3122f2387f0eb94d53b959d1ef22361/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/connection.md#L13-L28)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:56:36+08:00

### 实时间应力的局域算子值分布

`lorentzian-stress-distribution` · 候选

在实时间能量 D 的光滑域 𝒟∞＝⋂ₘ Dom(1+D)ᵐ 上存在对称张量的算子值温和分布 T。取度规 (+,−,−) 和从左到右递增的欧氏时间，Wick 对应是 S_{μν}＝(−i)ʲ Tᴱ_{μν}，其中 j 是两个下标中的时间指标数。对每个实紧支光滑张量窗 f，T(f) 是保持 𝒟∞ 的稠密定义对称算子，满足 ‖(1+D)ᵐ T(f)ξ‖≤Cₘpₘ(f)‖(1+D)ᵐ⁺³ξ‖，其中 pₘ 是固定 Schwartz 半范数。若 f 支撑于开菱形 Q，T(f) 的闭包从属于局部代数 𝒜(Q)，且 T(f)Ω 属于 𝒜(Q) 的自伴元作用于真空 Ω 所得向量的实闭包。T 与磁场的所有真空 Wightman 乘积均存在，按张量 Poincaré 协变，满足谱条件和 ∂^μT_{μν}＝0。在严格欧氏时间序开集上，Wick 回转给出原欧氏分离核。

* 范围：局域从属性针对窗支撑所在的开菱形。欧氏识别限于严格时间序的分离核。原文对本质自伴性及欧氏应力任意次碰撞的接触项留白。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/operator.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/77d2c5f7ce0b096d8eb9fd823b4f5ee37d191eaa/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/operator.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:56:36+08:00

### 磁权平均的内段缺陷与中点严格正性

`magnetic-weight-midpoint` · 候选 · 条件性

取维数 d 的磁权概率 μ，即对单位轴距二点归一切线的伸缩流 σ 和二点 K_X，有 ∫K_X(r)f(σ_{log r}X)dμ=r⁻²ᵈ∫f dμ，其中 1/2<d<3/4。线段缺陷在内段的磁权平均是异侧磁点 Mellin 损失变换的负二阶导，具体为 ∫rΛ_{X,a}(r,rw)dμ=−r⁻²ᵈP″(w)。若 μ 的支撑含一条不按 d 协变的切线，则 P(1/2)>0 且 −P″(1/2)>0。磁权调和矩还可换成无逆质量的分离应力配对。

* 条件：采用真面移动切口、线段公式、02 磁权概率、标量波及 Mellin 公式的候选输入。分离应力配对另用中点调和矩。反向中点符号及非支撑轨道的处理尚缺。
* 范围：磁权概率下的平均，仅线段内段，允许任意迹接触参数 a。严格正性前提针对该概率的支撑。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/light/magnet.md#异侧磁点与线段中点](https://github.com/ACACIA0047/research-atlas-cache/blob/84f76afb4d18896ba02b0e4d49dea3f2b781af09/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/light/magnet.md#异侧磁点与线段中点)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 镜面余项的严格比例给出 S(0) > E+e+3p

`mirror-remainder-strict-structure-factor-excess` · 候选 · 条件性

对题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）任一实际切线 $X$ 的两份同格同单位副本与剂量 $t>0$，令 $H=t^2Q_t$ 为齐次剂量下竖键截断（即磁矩平方点过程计数协方差的非接触核），$T=F_E-rF'_P$ 为由两份相对位移谱构造的横向径向核，$A=H-T$，$C(r)$ 为已乘剂量的异层二点，$E=tP'_X(t)$，$e,p$ 为相对位移纵、横谱总质量。则 $A(0)-A(r)$ 与短距上盖 $2(E^2-C(r)^2)$ 之比在原点附近一致远离零和一，沿每条再缩放极限两份系数由带一枚无穷远磁点的四磁投影和裸二点的法向斜率积分给出；特别 $S_t(0)>E+e+3p$。另对每个正剂量，薄层扣除 $\int_0^h(R_E+3R_P)-hR_P(h)$ 后的有限部 $D^{\rm fin}_t=2\pi\int_0^\infty rA(r)dr>0$。在这些前提下，相对位移所需的压强目标等价于 $\int_{\mathbb R^3}A+\tfrac53p\le S_t(0)-2E+P_X(t)$。

* 条件：依赖各篇注明的未独立复核输入，尤其全尺度滑动幂、图样混合、壳条件独立、镜面差商识别、两臂比较及正相磁化率链（riccati.md、order/jump.md）；奇磁三点投影另用 20261211-conformal-locality 单元的任意外记录导数与 20261211-tangent-uniqueness 单元的严格热幂。
* 范围：只给 $\int A$ 的严格正性及近端信息；尚缺目标式的上盖或 relative/average.md 意义的反向符号，不能把 $\int A>0$ 当作所需下盖。作者端手算复核了若干因子、单位与符号，未经独立复核；量级与比例均未预设纯幂。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/virial/THIRD.md#两项主结果](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/virial/THIRD.md#两项主结果)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/virial/THIRD.md#核验范围与下一步](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/virial/THIRD.md#核验范围与下一步)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 固定点附近热波范数的一阶极限只允许对数斜率

`near-fixed-heat-norm-slope` · 候选 · 条件性

对实际磁切线 $X_i$，令 $r_i=\sqrt{b(X_i)}>0$，$b$ 为单位距离应力迹二点，$\sigma$ 为对数伸缩。若 $\sum_{n\in\mathbb Z}e^{-\delta|n|}\sqrt{b(\sigma_nX_i)}\le Kr_i$ 且 $\int e^{-2\delta|\tau|}E_{e^\tau}(X_i)\,d\tau=o(r_i^2)$，则 $r_i\to0$。以 $B_s$ 表对偶热波范数平方、$E_s$ 表夹角正切平方，$[\log B_{1/(2\sqrt t)}(X_i)-\log B_{1/2}(X_i)]/r_i$ 的每个局部一致极限均形如 $c\log t$。

* 条件：采用热波五项式、指数包络对尺度导数的控制、单份波形分离下界和热时积分等候选，固定 $K<\infty$，$\delta$ 在上游允许的小正数范围内。
* 范围：这是对放大后极限的限制，未证明存在这样的实际切线列。维数三投影与分离三点系数的区别见 marginal-trace-projection-scope。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/heat-angle-slope.md#L78-L94](https://github.com/ACACIA0047/research-atlas-cache/blob/1623f7b71e6131298bd6b7f74519b5527d3a9f79/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/heat-angle-slope.md#L78-L94)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/heat-angle-slope.md#L100-L111](https://github.com/ACACIA0047/research-atlas-cache/blob/1623f7b71e6131298bd6b7f74519b5527d3a9f79/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/heat-angle-slope.md#L100-L111)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:10:02+08:00

### 横动量下严格负转移的热波反演

`negative-transfer-inversion` · 候选 · 条件性

在同一实际切线上，横动量 −q 的插入 Z_{−q} 的严格负转移由单磁压缩 J*μ(e^{iqy})J 的热波完全确定。零动量可用横 Fourier 差扣掉常数接触，将检验归于一个光向比例。

* 条件：采用非零横动量两行反演、横动量差与剪切振幅的候选输入。横 Fourier 差为零尚未证明。
* 范围：同一实际切线，严格负转移。零动量结论使用已扣常数接触的差。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 严格负光向转移磁窗的能量正则性

`negative-transfer-regularity` · 候选 · 条件性

当 b 的负转移与零保持正距，磁窗将有界 b 上的 E^{1/2} 输入送到 E^s，s<(1−β)/2。

* 条件：采用负光向转移与外磁窗的候选推导及 07 探测器估计。
* 范围：有界 b 的输入和离零的负转移窗。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 一次与平方重权下的法向配对

`normal-pairings-under-plane-tilts` · 候选 · 条件性

对三维临界 Ising 的一条实际磁切线 X，令 Γξ 为给定真平面迹的上半空间协方差。取中心在 (y,h/2)、半宽 h/16、读数除以 √E[X(0)X(he₃)] 的光滑概率窗 A_h^y，以 H_y=A_1^y 为参考。令 D_yF=lim_{h↓0}Γξ(A_h^y,F)/Γξ(A_h^y,H_y)，μ_{q,y} 为将平面迹律按 Γξ(A_h^y,H_y)^q 归一重权后所得的极限穿孔面律。对固定有界、紧支在正高度的读数 F、G，有 ∂₃E[X(y,0)F]=∂₃E[X(y,0)H_y]∫D_yF dμ_{1,y}，以及 e_y(F,G)=e_y(H_y,H_y)∫D_yF D_yG dμ_{2,y}。∂₃ 仅作用于第一个点的竖直坐标，e_y 为扣除面乘法项后的法向能量密度。两个标定系数均为严格正的常数，与 y 无关。

* 条件：以真实平面协方差重权混合、条件协方差乘积的平均秩一公式及其上游为条件输入。重权混合承接 ising-c4-05 在 4c6016c 的中转 (1)、任意底面 Harnack 与振幅、半环 (2)、两段比较 (7)–(10)，以及 t13s 在 53550e6 的任意实场相对表 (3) 和滑动幂。平均秩一另用 ising-c4-05 在 450e0fa 的任意图样相对表 (1)、(3) 和平方稿 (10)。另用 t13s 的整面与挖孔片迹、ising-c4-05 在 5a2c4d9 的平方标定，以及 ising-c4-05 的法向能量密度。
* 范围：固定一条实际磁切线及固定正高度紧支读数。两式分别在一次和平方重权的穿孔面律下积分。能否用共同的原面律替换这两个重权律仍未解决。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L29-L46](https://github.com/ACACIA0047/research-atlas-cache/blob/dfb5bb95d29239a6fe6e1191e0b48a8ff63a579b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L29-L46)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L7-L12](https://github.com/ACACIA0047/research-atlas-cache/blob/dfb5bb95d29239a6fe6e1191e0b48a8ff63a579b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L7-L12)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L14-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/dfb5bb95d29239a6fe6e1191e0b48a8ff63a579b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L14-L27)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:42:44+08:00

### 跨过源点零坐标平面的磁词配对消失

`null-plane-contact-extension` · 候选 · 条件性

设 p 是源点，W(p) 是其向量值分布读数，Ω 是真空向量。对有限长时空磁词 T=φ(f₁)⋯φ(fₙ)，用第二槽线性的内积定义 ℒₚ(T)=⟨W(p),TΩ⟩−⟨T*Ω,W(p)⟩。若各窗均避开 u=uₚ 时该配对消失，则在给定的加权范数估计下，对所有支撑互相严格类空且各自与 p 严格类空的光滑紧支窗，均有 ℒₚ(T)=0，包括支撑接触或跨过 u=uₚ 的窗。

* 条件：写相位 au+bv−ky，2ab=M²+k²，E=1+(a+b)/√2。对每个 p，有固定的 m≥0 和 0≤s≤1/2，使 ‖E^{−s}(1+b)^{−m}W(p)‖≤C。假定各窗支撑均避开 u=uₚ、互相严格类空且各自与 p 严格类空时，ℒₚ(T)=0。原文以归一后的「07 比值 (2)」记录为估计的例子，取 W(p)=ib e^{i(auₚ+bvₚ−kyₚ)}w，外测度 db dk/b，滑动上幂 β<3/4，且 ‖𝟙_{M≤L}w‖≤CL^{β−1/2+η} 于 L≥1。该例取 0<η<1/20、(β+η)/2<s<1/2 及足够大的 m。
* 范围：适用于有限长时空磁词的真空配对。整组窗和 p 可各自作任意小的独立平移，条件是严格分隔仍成立。各点满足同一固定判别时，可对 p 作实光滑紧支总窗积分，测试窗与总窗逐点严格类空即可。加权估计可作为极限网读数的独立输入。对满足共同估计的列在光滑图测试上的极限，须保持同一配对上盖。归一读数例的估计无需 b 的正下界。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/contact.md#输入与结论](https://github.com/ACACIA0047/research-atlas-cache/blob/fa3c248cbce158c4c01c87f10800ee37f7e284dd/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/contact.md#输入与结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:58:12+08:00

### 零面磁点按剖面逐点平移

`null-plane-point-translation` · 候选 · 条件性

零面上的磁点按位移剖面逐点平移。法向一阶热正规化得到强二次 Taylor 式。

* 条件：采用零面点共轭及严格幂增益的候选输入。二阶横权项的识别尚缺。
* 范围：零面磁点与指定的法向一阶热正规化。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 零面薄层的光向应力交换

`null-stress-slab` · 候选 · 条件性

过零面时光向应力分量 T_{vv} 可与相反调制按能量图交换。普通空间动量转移可剔除锐时势的大高度部分。

* 条件：采用光向应力薄层及锐时势的候选输入。另列的压缩算子下盖要求同号异点质量上盖。
* 范围：光向薄层、零面及相反调制的指定能量图。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 磁矩平方点过程的零频结构因子夹在 E²/(E−e) 与 V 之间且超出 E 至少 e+3p

`occupation-structure-factor-spectral-bounds` · 候选 · 条件性

对题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）任一实际磁切线 $X$（任意正单位）与剂量 $t>0$，把两份独立副本以 $t\int X_1X_2$ 耦合，按磁矩核平方 $S_n^2$ 加权得到位置点过程，其计数强度为 $E=tP'_-(t)$（$P$ 为双层压强），$S(q)$ 为计数协方差的 Fourier 乘子，$S(0)=\lim_{q\downarrow0}S(q)$ 为大立方计数的极限方差密度；$e,p$ 为相对位移纵、横谱测度的总质量，$b(u)=e^uP'_-(e^u)$，可微时 $V=b'(\log t)$。则对每个 $q>0$，纵谱 $e(q)\le EB(q)/(E+B(q))$（$B=S-E$），等价地 $4M_L(q)S(q)\ge E^2q^2$；并有 $S(0)\le\liminf_{\epsilon\to0}(b(u+\epsilon)-b(u))/\epsilon$，$b$ 可微时 $E\le E^2/(E-e)\le S(0)\le V$ 且 $E-e>0$。以两张垂直镜面（一面折叠分离偶奇自旋，一面作反射正配对）还得横向径向核比较 $0\le T(r)\le H(r)$、$0\le-T'(r)\le-H'(r)$（$H$ 为计数协方差离开对角的密度，$T=F_E-rF'_P$ 由两份位移谱构造），从而 $S(0)-E=\int H\ge e+3p$，在 $b$ 可微点 $e+3p\le V-E$。

* 条件：采用本单元 particle.md (1)–(7)、relative/spectrum.md (1)–(7)、relative/continuity.md 的双层局部矩与重叠、gradient/layer.md 的热力学极限；difference.md (1)–(2) 另用 20261211-conformal-locality 单元 field/collision.md 的碰撞估计、stress/local.md 的微分和局部化及本单元 gradient/input.md 的双层输入；滑动幂上指数 $\beta<3/4$。各篇原格及连续场前提均作候选输入，仍依赖局部微分和错配屏蔽。
* 范围：不预设单层尺度律或压强可微；不把 $S(0)$ 认作 $V$（右端来自均匀改剂量，左端只用固定域波动）。这两条只给谱总量的上界，没有推出相对位移所需的反向符号。作者端复读了有限间距负号、系数四与近对碰撞，未经独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/structure.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/854e45b690b98ea376f0bd673ee5d648bb04d96c/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/structure.md#陈述)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/mirror.md#不等式](https://github.com/ACACIA0047/research-atlas-cache/blob/854e45b690b98ea376f0bd673ee5d648bb04d96c/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/mirror.md#不等式)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 相反横调制的双侧单磁响应差

`opposite-transverse-modulation` · 候选 · 条件性

在使用相反横调制的两楔读数中，双侧单磁响应的非真空差为严格幂小量，可直接比较两楔读数。

* 条件：采用实核候选输入，要求 K≥R^{(1+β)/2+η} 且纵窗消去固定个数的矩。
* 范围：所选调制尺度和两楔读数，未取无界波极限。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 跨面反射范数给出迹预算

`plane-trace-budget` · 候选 · 条件性

对实际切线 X，迹二点 b_X(t)=⟨tr T(0) tr T(te₁)⟩ 的积分 ∫_h^R t⁵b_X(t)dt 等于跨面测试中单位面积反射范数的 12/π 倍加 O(1)。

* 条件：采用分离应力、切线紧性及跨面测试候选输入。长区间上的严格改善待证。
* 范围：单条切线，单位面积的跨面反射范数与有限距离区间积分。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 有界与抛物线剖面生成元在零动量空间上消失

`profile-generators-at-zero-momentum` · 候选 · 条件性

沿 v 的零向平移生成元 b 的核是零动量空间。在 ker b 上，夹于两个常数之间的有界剖面 g 的生成元 H_g 为零，正曲率抛物线的生成元也为零。推进生成元 B 在此空间为零，截锥生成元 Q 亦为零。

* 条件：沿用不变平均、实时间应力、标准实空间及截锥的候选输入。使用条带比较、旋转连续性、截锥剪切关系和推进下的齐次性。
* 范围：固定任意伸缩不变概率的直积分，限于 ker b。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L36](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L36)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元](https://github.com/ACACIA0047/research-atlas-cache/blob/78c30d58bf2755795b562673dfc971831ef8fc50/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:56:36+08:00

### 剖面代数的半侧模生成元

`profile-modular-generators` · 候选 · 条件性

在零坐标 u,v 与横坐标 y 下取楔 W＝{u<0<v}。剖面区 W_f 是由 u<0 且 v+(y−z)²/(−2u)≥f(z) 对每个 z 成立所定集合的内部。对非负 f，增广局域代数的向内半侧包含给出生成元 H_f≥0，满足 H_fΩ＝0、J_W H_f J_W＝H_f、e^{isB}H_fe^{−isB}＝eˢH_f 和 H_{λf}＝λH_f（λ>0）。这里 B 是楔的推进生成元，J_W 是楔模共轭，Δ_f 是 𝓜(W_f) 的模算子。区域代数满足 𝓜(W_f)＝Ad(e^{iH_f})𝓜(W)，模群满足 Δ_f^{−is/(2π)}＝e^{i(1−eˢ)H_f}e^{isB}。H_f 与沿 v 的平移生成元 b 强对易，常数平移满足 H_{f+c}＝H_f+cb。

* 条件：沿用不变平均、实时间应力、标准实空间及截锥的候选输入。使用有界定位稿的剖面区、两代数的共同循环分离向量及截锥稿的 Borchers 论证。相对交换子代数的循环性可省。
* 范围：固定任意伸缩不变概率的直积分。初始非负剖面为光滑有界剖面、正曲率抛物线或二者之和。除正性外，所列公式延及有下界的有符号剖面。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L25-L34](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L25-L34)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/cut.md#L4-L9](https://github.com/ACACIA0047/research-atlas-cache/blob/276d5967d4e847b0b8b6a066b2fde2a22186b8b0/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/cut.md#L4-L9)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:56:36+08:00

### 剖面逐点序给出的生成元谱序

`profile-spectral-order` · 候选 · 条件性

对有下界且可比较的剖面 f≤g，相应剖面区半侧模生成元满足 H_f≤_sp H_g，即 H_g 每一个低谱空间都包含于 H_f 的同门槛低谱空间。在沿 v 的平移生成元 b 为正的部分，剥去公共因子 b 及共同的常数平移后，可以按同一谱序比较 H_f/b 与 H_g/b。

* 条件：沿用不变平均、实时间应力、标准实空间及截锥的候选输入。使用截锥稿的条带比较及生成元的常数平移公式。
* 范围：固定任意伸缩不变概率的直积分，剖面属于所构造的剖面族。除以 b 的陈述限于 b>0。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L36](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L36)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L25-L34](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L25-L34)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:56:36+08:00

### 径向质量型与剖面算子的交换关系

`radial-form-commutators` · 候选

设 A 和 C 分别为对数谱长度上质量能量型的常数项和一次项系数的一半，ν(g) 为横向变量 y 上剖面 g 对应的算子。对实 f,g∈C_c^∞(ℝ)，ν(g) 保持 𝒱_A＝Dom√A，且在此域上有型恒等式 [C,ν(g)]＝0 和 ½[ν(f),[A,ν(g)]]＝ν(f′g′)−ν(f′)ν(g′)−ν(yf′)ν(yg′)。

* 范围：交换关系在 𝒱_A 上按型成立。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/connection.md#L30-L38](https://github.com/ACACIA0047/research-atlas-cache/blob/5bd4a32bb3122f2387f0eb94d53b959d1ef22361/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/connection.md#L30-L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/connection.md#L13-L28](https://github.com/ACACIA0047/research-atlas-cache/blob/5bd4a32bb3122f2387f0eb94d53b959d1ef22361/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/connection.md#L13-L28)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:56:36+08:00

### 远面逆质量迹缺陷的必要高频增长

`remote-plane-length-defect` · 候选 · 条件性

逐条实际切线可构造逆质量迹在远平面上的缺陷。两磁窗在线段内部有非零缺陷时，远面投影必须出现所述高频增长。

* 条件：采用远面投影的候选构造。必要增长以两磁窗的内段缺陷非零为前提。
* 范围：单条实际切线、远平面逆质量迹和两磁窗的线段内部读数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 反向伸缩双层压强的二阶系数等于 9(P−W)/2

`reverse-dilation-pressure-second-order-identity` · 候选 · 条件性

固定题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）的任一实际磁切线 $X$ 及其正单位、剂量 $t>0$。令 $T_aX(x)=e^{3a/2}X(e^ax)$（保持白噪声律的伸缩），$p^t_{a,D}$ 为标准白噪声加 $\sqrt t\,T_aX$ 在有界立方 $D$ 上相对白噪声的密度，$Z_{a,t;D}=\langle p^t_{a,D},p^t_{-a,D}\rangle$，$C(a,t)=\lim_D|D|^{-1}\log Z_{a,t;D}$，$P(t)=C(0,t)$ 为自重叠（双层）压强。记 $E=tP'_-(t)$，$e,p$ 为相对位移的纵向、横向谱测度 $\chi_E,\chi_P$ 的总质量，$W=E-e-4p/3$。则 $C(a,t)=P(t)+\tfrac92[P(t)-W(t)]a^2+o_t(a^2)$，且两份双层重权 $Q_{a,t;D}\propto p^t_{a,D}p^t_{-a,D}\gamma_D$ 与 $Q_{0,t;D}$ 的对称相对熵密度为 $o_t(a^2)$。若 $P$ 在 $t$ 可微，还有联合极限 $\lim_{u\to t,\,a\to0}(C(a,u)-P(u))/a^2=\tfrac92[P(t)-W(t)]$，不需 $u$ 都是可微点。

* 条件：沿用本单元 relative/affine.md (1)–(10) 的模型、单位与候选输入；相对位移谱取自 relative/spectrum.md (1)–(2)，其上游为本单元 gradient/layer.md、gradient/input.md 所引全尺度磁幂、欧氏性、局部微分、错配屏蔽与切线反射正性。局部前提：$a\to0$ 时局部极限 $Q_{a,t}\to Q_{0,t}$（固定局部光滑柱测试弱收敛），由 relative/continuity.md (1)–(2) 在 $P$ 于 $t$ 可微时给出；联合极限要求该前提对 $(a,u)\to(0,t)$ 联合成立。
* 范围：只对有界域上的单层密度用一次强微分，不要求有限体积二阶导数对域一致收敛。结合 order/smooth.md 的无角点结论，适用于每个正剂量。作者端复读了反射负号、局部换元的两次求导、挖洞与相对熵双向比较，未经独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/curvature.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/80dc63d8881469dc81bfd0aaa9d3e5ec5e70937b/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/curvature.md#陈述)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 短距协变极限的局部等价与条件指数密度

`short-distance-local-action` · 候选 · 条件性

短距有协变极限且点迹首项能量 d<2 时，有真面局部等价。若 d<3/2，还有体场局部等价及由有限个本征场生成的条件指数密度。

* 条件：短距存在协变极限，点迹首项分别满足 d<2 或 d<3/2，首项限制尚未得到。采用短距端局部作用的候选输入。
* 范围：给定轨道的短距端及局部面场或体场。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 有号压力矩等于两束热波和差方向能量差的加权平均

`signed-pressure-sum-difference` · 候选 · 条件性

在同一回归平衡测度上，令 $v,w$ 为对偶与正权热波各自的单位向量，$r=\langle v,w\rangle>0$、$E_1=r^{-2}-1$，$\mathcal R$ 为偶内部振子的 Rayleigh 商。对混合响应的实有号质量测度 $\Phi$，$I=\int(u^2-1)\,d\Phi(u)$ 满足 $I/2=\int E_1 J\,dm$，$J=r[\mathcal R(v-w)-\mathcal R(v+w)]$，零夹角时取被积函数为零。

* 条件：依赖端点平衡、低次幂可积性、混合响应的有号质量表示、两份热波压力恒等式。若再用固定集谱隔离，则邻域内 $J$ 在正夹角处有统一正下界。
* 范围：若另有 $I\le0$，以夹角加权的概率在邻域外、$J$ 不超过该下界一半的集合上有统一正份额。尚无整体符号，未证明该集合与实际低波集合相交。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/spectrum.md#压力矩精确比较哪两个方向](https://github.com/ACACIA0047/research-atlas-cache/blob/a47b707a1e0ed654d930c4bf98745a0d592beec3/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/spectrum.md#压力矩精确比较哪两个方向)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:11:16+08:00

### 小夹角退化序列的加权双迹平均趋于 $9/(8\pi)$

`small-angle-weighted-two-trace-limit` · 候选 · 条件性

对伸缩不变正测度列 $m_i$，若单位距迹二点 $\int b\,dm_i=1$ 且热波夹角正切平方 $\int E_1\,dm_i\to0$，则 $\int C(X)D_{0,X}(1)\,dm_i\to9/(8\pi)$。这里 $C(X)=2\langle T_{12}^E(0)T_{12}^E(e_3)\rangle_X$，$D_{0,X}(1)$ 是双迹光轴二阶系数对份额的积分。

* 条件：采用外部夹角估计及其归一化修正、短尺度包络和带端点修正的双迹响应估计等候选。
* 范围：假设存在退化序列才有此极限。加入统一停留段估计后，该序列由 invariant-excursion-pure-angle 排除。不能由此排除夹角有量的零双迹分支。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/dilation-spectral-concentration.md#exact-universal-two-trace-limit-in-the-small-angle-regime](https://github.com/ACACIA0047/research-atlas-cache/blob/1623f7b71e6131298bd6b7f74519b5527d3a9f79/problem/0013-three-dimensional-ising-limit/attempt/20261213-scale-angle-rigidity/work/dilation-spectral-concentration.md#exact-universal-two-trace-limit-in-the-small-angle-regime)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:10:02+08:00

### 小迹列的归一化份额矩服从贝塔律，双频表的秩可任意大

`small-trace-beta-frequency-rank` · 候选 · 条件性

在同一抽出的实际切线列上，按单位距迹二点 $b$ 归一的双迹系数 $A^\Theta(r,w)$ 的任意多项式份额矩，趋于一个正的径向系数乘 $\mathrm{Beta}(5/2,5/2)$ 的对应矩。该概率密度是 $128[w(1-w)]^{3/2}/(3\pi)$。双迹核 $G(\sqrt s,\sqrt t)/b$ 的极限在每组互异正频率上严格正定。

* 条件：设 $b(X_i)>0$ 趋零且小尺度包络 $\sup_{s\ge0}e^{-\delta s}\sqrt{b(\sigma_{-s}X_i)}\le K\sqrt{b(X_i)}$，$K$ 固定，$\delta$ 在记录稿范围。使用固定点极限插入、双迹表、外调和塔和对角核控制。
* 范围：对每个预定的 $N$，仅在依赖 $N,K$ 的充分小迹区间推出秩至少为 $N$。不能由此断言固定正振幅的无穷秩。贝塔律描述极限份额矩，未假设有限尺度读数本身具有概率密度。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/beta.md#L3-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/f847b4d7d2450c87e574945285294adbfcceec9f/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/beta.md#L3-L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/diagonal.md#L3-L15](https://github.com/ACACIA0047/research-atlas-cache/blob/72b4b423d4dd471e8619c3fca530f65f73b5ee99/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/diagonal.md#L3-L15)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/record.md#L3-L8](https://github.com/ACACIA0047/research-atlas-cache/blob/cd85af17c66beab14deba17620a93ebf5a6fcc6a/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/record.md#L3-L8)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:34:18+08:00

### 固定集附近的双迹平均有显式端点修正

`small-trace-interval-response` · 候选 · 条件性

记 $b_t$ 为沿归一化伸缩的单位距迹二点，$W_t=\sup_{s\ge0}e^{-\delta s}\sqrt{b_{t-s}}$。以 $C_t=2\langle T^E_{12}(0)T^E_{12}(e_3)\rangle$ 表剪切读数，$D_{0,t}=\int_0^1 A^\Theta(1,w)\,dw$ 表双迹份额积分。若整个有限区间 $[u,v]$ 上 $W_t\le\epsilon$，则 $\int_u^v C_tD_{0,t}\,dt$ 等于 $\frac9{8\pi}\int_u^v b_t\,dt-\frac3{16\pi}(b_v-b_u)$ 加上 $o_{\epsilon\downarrow0}(1)(W_u^2+\int_u^v b_t\,dt)$。

* 条件：使用小尺度记录、双频极限和全份额矩，$\delta$ 在记录稿范围。误差对段长及切线一致，不要求整段的 $W_t/\sqrt{b_t}$ 有界。
* 范围：端点相同且入端代价受积分控制时得到正的主系数。离开固定集邻域后的项未受此式控制，不能直接对任意回归测度推出全局正性。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/slope.md#L3-L20](https://github.com/ACACIA0047/research-atlas-cache/blob/03c2c1dd9f4f0e73db8636b246e8d8693ecedc85/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/slope.md#L3-L20)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/slope.md#L34-L50](https://github.com/ACACIA0047/research-atlas-cache/blob/03c2c1dd9f4f0e73db8636b246e8d8693ecedc85/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/slope.md#L34-L50)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/beta.md#L29-L35](https://github.com/ACACIA0047/research-atlas-cache/blob/f847b4d7d2450c87e574945285294adbfcceec9f/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/beta.md#L29-L35)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:34:18+08:00

### 双磁窗低光向输出的严格幂上界

`soft-magnetic-output` · 候选 · 条件性

对翻号偶、中心化的局域光滑输入，两枚横磁窗到 0<b≤ε、a≤D/ε 的输出投影范数为 O((1+D)^mε^ν)，ν>0。该界提供共同法向一阶局域性所需的低动量输入。

* 条件：采用双磁软输出与严格降频候选推导。
* 范围：限定的局域光滑输入和两维能量频带。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 闭场的类空交换与应力三点配对

`spacelike-closed-field-commutation` · 候选 · 条件性

若两个闭场 L、S 分别从属于彼此对易的代数且保持同一光滑域，则在该域上 LS＝SL。对锐时磁乘法这类未必保持光滑域的因子，原文采用伴随配对，通过两份有界截断的伴随向量收敛传递应力三点的类空交换性。

* 条件：沿用不变平均、实时间应力、标准实空间及截锥的候选输入。算子乘积的交换要求两个闭场分别从属于对易代数且保持共同光滑域。
* 范围：用于固定伸缩不变概率的直积分。算子乘积等式限于共同光滑域，锐时磁乘法的陈述按伴随配对理解。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L21](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L21)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/e778fe3b3c7d078533a9efefe4f68af7a422a149/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-08-even-spectrum/ward/algebra.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:56:36+08:00

### 相反调制的全类空交换子严格幂衰减

`spacelike-commutator` · 候选 · 条件性

对一条实际切线，取调制尺度 K=cR。在高阶能量图上，两侧相反调制读数同任意固定类空磁场乘积的交换子有严格幂衰减。接实核小纵频判据后，纵窗可取 δ₀。

* 条件：采用倾楔、负转移、磁场能量图的共同候选输入。两侧差需在 a≤R^{3/2}、b≤L 的压缩中有 C(1+L)^mR⁻γ 上盖，1≤L≤R^{1/4}。零阶纵窗版本使用待核的小纵频上盖。
* 范围：单条实际切线，固定磁场乘积与零面横支撑严格类空。结论为高阶能量图上的衰减，非零弱极限尚未得到。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 径向时间截断的应力修正项

`stress-cutoff-correction` · 候选 · 条件性

取单位实态 v,p∈M_X，v 在三点型第一槽核内，令 V=O_v、P=O_p。对 F(x)=⟨P(∞)V(e₁)V(x)P(0)⟩，只把 e₁ 处的球挖孔换为 |log|x||>ε 的径向时间截断，所得积分有限部分比球挖孔有限部分多 9/(8πC_T)，C_T 是应力二点系数。该项进入对应的径向谱和式。

* 条件：采用自旋二单纯性的候选结论，即能量三的翻号偶极张量只有一份应力。若不用该输入，按全部自旋二初级态相加。另用径向空间、低能谱及分离展开。
* 范围：尺度协变切线上的指定四点配对，三处外点为 0、e₁、∞。先处理零和无穷远处的积分，只改 e₁ 的截断。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/spectrum/slice.md#将四点有限部分换成径向时间截断时的应力项](https://github.com/ACACIA0047/research-atlas-cache/blob/b215bc6574f9004d76d94a39349cc1b4e6266ca7/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/spectrum/slice.md#将四点有限部分换成径向时间截断时的应力项)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 概率平均下的应力标签落在正长度侧

`stress-labels-positive-length` · 候选 · 条件性

概率平均下，真空偶扇区里真实无迹应力的两个标签映射 J_t 和 J_w 的像全部落在正长度谱子空间，即 1_{Λ>0}J_t=J_t 且 1_{Λ>0}J_w=J_w，其中 Λ≥0，Λ² 是谱点标量位置概率的二阶矩。

* 条件：沿用质量稿的乘法与闭性，并假设有界实剖面的二重对易饱和、谱点标量位置概率的质心为零及二阶矩为 Λ²。另以概率平均下真空偶扇区的候选完整两光线向量等式为输入，使用其中 P J_t=J_t、P J_w=J_w，P=I−μ({0})，μ 为位置算子测度。该候选等式依赖任意自旋色散、角向余项、有理接触项及偶扇区无零质量等输入，并使用软极限给出的高自旋消去。
* 范围：概率平均下的真空偶扇区，限于两个标签映射的像。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L46](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L46)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L39-L44](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L39-L44)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:45:07+08:00

### 近距迹质量给出切向响应的伴随域障碍

`tangential-adjoint-obstruction` · 已排除的路线 · 候选 · 条件性

若实际切线的迹二点 b_X(h)=⟨tr T(0) tr T(he₁)⟩ 满足 limsup_{h↓0}h⁶b_X(h)>0，则所有散度不恒为零的平面切向响应，其伴随域只有零。

* 条件：上述短距迹条件，以及边界乘积误差和缩点判据的候选输入。
* 范围：单条切线和平面切向响应，通量须扣除真空。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 固定集附近薄面相位的真空腿没有振幅一阶项

`thin-surface-amplitude-near-fixed-set` · 候选 · 条件性

令 $Q=\Lambda^2$，$J_\ell$ 表逆质量迹嵌入，$c_X$ 为翻号偶首项系数，$M$ 为质量。对每个偶 Schwartz 窗 $\chi$，当单位距迹二点的小尺度包络 $W(X)=\sup_{s\ge0}e^{-\delta s}\sqrt{b(\sigma_{-s}X)}\to0$ 时，$c_X(QJ_\ell[M^2\chi(M)])=o(W(X))$。

* 条件：采用全偶首项、固定点抛物线荷的群识别、共同带强演算、应力射线和短尺度归一化极限插入。$\delta$ 在记录稿范围。
* 范围：允许双迹核非零。只控制真空腿，未得每个固定纤维上的相位系数极限或振子压力矩的全局符号。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/phase.md#L3-L22](https://github.com/ACACIA0047/research-atlas-cache/blob/7c5ee094e57d4eeb8f8b60316b5f3184f17dc546/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/phase.md#L3-L22)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/phase.md#L43-L50](https://github.com/ACACIA0047/research-atlas-cache/blob/7c5ee094e57d4eeb8f8b60316b5f3184f17dc546/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/phase.md#L43-L50)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/FORUM.md#L5-L11](https://github.com/ACACIA0047/research-atlas-cache/blob/7c5ee094e57d4eeb8f8b60316b5f3184f17dc546/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/FORUM.md#L5-L11)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:34:18+08:00

### 双迹核为零时有界迹子网的光壳首项消失

`trace-algebra-light-shell-vanishing` · 候选 · 条件性

在一条实际磁切线上，以 $\mathcal N(O)$ 表有界菱形 $O$ 内的实应力迹窗指数酉生成的代数。若双迹远端核 $G_X\equiv0$，则每个 $A\in\mathcal N(O)$ 的光壳首项 $F_A=0$。对有限迹酉词的线性组合 $A,B$ 和一枚紧支光滑应力窗 $T$，有 $F_{A^*TB}=F_T\langle\Omega,A^*B\Omega\rangle$。

* 条件：采用三平面、局部推进能量图、局域场、全动量、纯迹词、单插槽与全偶恢复的候选前提。
* 范围：第二式另允许有界元经光滑紧支时间平移卷积。不能由第一式认定应力窗本身属于该有界子网。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/algebra.md#L3-L21](https://github.com/ACACIA0047/research-atlas-cache/blob/4084d70fa6681f466f91590bb1f84c88e1d44381/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/algebra.md#L3-L21)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:24:59+08:00

### 同轴相邻三个距离的键差判据

`trace-axial-neighbouring-difference` · 候选 · 条件性

记 $P_i(z)=\sigma_z(\sigma_{z+e_i}+\sigma_{z-e_i})/2$，$D=P_3-(P_1+P_2)/2$，$J=P_1-P_2$，$U(n)=2 E[D(0)D(ne_3)]/3$，$V(n)=E[J(0)J(ne_3)]/2$。以 $\delta$ 为一阶中心差分、$\delta_*^2$ 为相邻三点二阶差分，令 $Z(n)=n^2\delta_*^2U(n)+7n\delta U(n)+6[U(n)-V(n)]$。则 $\limsup_n n^6 Z(n)\le0$ 等价于指定迹读数 $n^6 C_{\mathrm{tr}}(n,0)\to0$。

* 条件：依赖原格径向守恒、固定面函数与三射线的定量差分。再加全体固定点的选择和排除慢漂移等输入，才得到与完整 C 的等价。
* 范围：稿中得到的是 $Z(n)\ge(23/24)l_D^2 C_{\mathrm{tr}}(n,0)-O(n^{-6-\epsilon})$ 与 $|Z(n)|=O(n^{-6})$。尚缺反向上界。若对每个充分大的二幂都有 $Z(2^j)\le0$，在相应定量前提下已足够，此加强符号未证为必要。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/longitudinal.md#L3-L15](https://github.com/ACACIA0047/research-atlas-cache/blob/ee6ed78543852b4cf1c07fc0842f3949f53d3c19/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/longitudinal.md#L3-L15)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/longitudinal.md#L41-L71](https://github.com/ACACIA0047/research-atlas-cache/blob/ee6ed78543852b4cf1c07fc0842f3949f53d3c19/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/longitudinal.md#L41-L71)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/answer.md#L94-L112](https://github.com/ACACIA0047/research-atlas-cache/blob/c01af4bd5c35864353c8b8d08a5fbe3a1728bac2/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/answer.md#L94-L112)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:32:29+08:00

### 最近邻键差的二幂横向和可分别检验唯一性与纯幂定标

`trace-dyadic-bond-plane-summability` · 候选 · 条件性

取对称近邻键差 $D=P_3-(P_1+P_2)/2$，$P_i(z)=\sigma_z(\sigma_{z+e_i}+\sigma_{z-e_i})/2$。令 $S_D(n)=\sum_{y\in\mathbb Z^2} E[D(0)D((y,n))]$，$s_j=2^{2j}\sqrt{S_D(2^j)}$。$\sum_j s_j<\infty$ 足以推出 C，$\sum_j j s_j<\infty$ 还可给出纯幂振幅并接至第 13 题。

* 条件：采用面函数、迹导数、峰列外侧检出、磁偶高角估计及归一化微分。第 13 题还需共形提升、严格滑动幂和同一极限上的非高斯及欧氏场见证。两项充分条件均不要求另加固定点的排漂移。
* 范围：现有 $S_D(n)=O(n^{-4})$。若再获得 $(\log n)^{-p}$ 因子，则 $p>2$ 足够第一步，$p>4$ 足够第二步。尚未得到任一所需的求和界。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/area.md#L3-L30](https://github.com/ACACIA0047/research-atlas-cache/blob/fa8362b4d6257e46018aafe86dea927ed0f760f2/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/area.md#L3-L30)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/speed.md#L5-L17](https://github.com/ACACIA0047/research-atlas-cache/blob/9d16a0d78a57ffb685a3a84e8004ee0cd3518905/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/speed.md#L5-L17)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/longitudinal.md#L7-L14](https://github.com/ACACIA0047/research-atlas-cache/blob/ee6ed78543852b4cf1c07fc0842f3949f53d3c19/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/longitudinal.md#L7-L14)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:32:29+08:00

### 原格全距小量、切线族一致小量与逐条小量的区别

`trace-scaling-quantifier-order` · 候选 · 条件性

取带平移荷的指定应力，记 $b_X(t)$ 为实际磁切线 $X$ 的中心化迹二点，$\Psi$ 为与它匹配的固定原格面函数。$n^6 E[\Psi_0\Psi_{ne_3}]\to0$ 等价于所有实际切线满足 $b_X(1)=0$。也等价于 $\sup_X t^6 b_X(t)\to0$，因为该上确界恒等于 $\max_X b_X(1)$。

* 条件：采用实际切线紧性、固定面函数的逐列匹配、应力选择和逐条迹判据。归一化伸缩 $X\mapsto X_{[s]}$ 映满切线族且 $b_{X_{[s]}}(t)=s^6 b_X(st)$。
* 范围：原格法向读数只有下极限为零时，只能得到至少一条共形切线。每条切线分别在远处有 $t^6 b_X(t)\to0$ 只控制前向聚点，不能直接令原切线在 $t=1$ 的读数为零。仅有 $O(t^{-6})$ 仍允许非零首项。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/answer.md#L22-L43](https://github.com/ACACIA0047/research-atlas-cache/blob/c01af4bd5c35864353c8b8d08a5fbe3a1728bac2/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/answer.md#L22-L43)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/answer.md#L45-L53](https://github.com/ACACIA0047/research-atlas-cache/blob/c01af4bd5c35864353c8b8d08a5fbe3a1728bac2/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/answer.md#L45-L53)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/answer.md#L88-L92](https://github.com/ACACIA0047/research-atlas-cache/blob/c01af4bd5c35864353c8b8d08a5fbe3a1728bac2/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/answer.md#L88-L92)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:32:29+08:00

### 一处迹二点消失等价于单条切线尺度协变

`trace-two-point-criterion` · 候选 · 条件性

给定一条实际磁切线 X 的分离应力，设 Θ=tr T，b_X(t)=⟨Θ(0)Θ(te₁)⟩。b_X 非负、非增、实解析，由 Ct⁻⁶ 上盖。某个 t>0 处 b_X(t)=0，等价于全部分离迹磁插入消失，等价于 X 按同一磁维数尺度协变，也等价于各阶分离磁矩按该维数 Möbius 协变。

* 条件：采用分离应力插入及反射正性、分离解析性、奇磁秩一比较和小环带伸缩荷的候选输入。一般实际切线的单位距离迹二点为零尚待证。
* 范围：任一给定实际切线，迹二点为分离插入。可选单位距离作判据。判据只判定这一条实际切线，不是全尺度或全律的结论。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/stress/trace.md#一个分离距离上的迹二点判据](https://github.com/ACACIA0047/research-atlas-cache/blob/bfd893c33f478c950ea937e5325a8fc712d54ad9/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/stress/trace.md#一个分离距离上的迹二点判据)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 同一磁子列上的极限应力和平移 Ward 公式

`translation-ward-stress` · 候选 · 条件性

对任一实际欧氏磁切线，存在与任意固定阶磁窗配对的对称应力混合 Schwinger 分布。对紧支位移场 v，将应力与其对称梯度积分，得到磁窗的平移 Ward 响应，包含应力与磁腿的接触项，并允许磁窗重叠和重复。在给定磁矩子列上，可由一列物理支撑直径趋零、与磁阶和磁窗无关的单份原自旋张量实现这些混合极限。多处相异张量可分别去噪，有分离实解析核、反射正性和严格正的无迹反射读数。

* 条件：采用基本格点输入、实际欧氏切线及其双边幂界、局部微分与单元响应、双重替换、列和、去噪、任意磁阶接触、原格实现及分离核等候选推导。平移归一化取局部单位参数 Δ₀=0。
* 范围：极限分布和同一磁子列上的实现。张量与磁腿有接触公式，多张量结论限张量支持相互分离。张量相互碰撞的全套接触分布尚未构造。这是带平移荷的极限应力及其平移 Ward 响应，不是逐格精确守恒的格点应力；ward、contact、lattice 各步不预设尺度律。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#局部应力](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#局部应力)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/stress/lattice.md#同一磁场子列上的原自旋插入](https://github.com/ACACIA0047/research-atlas-cache/blob/bfd893c33f478c950ea937e5325a8fc712d54ad9/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/stress/lattice.md#同一磁场子列上的原自旋插入)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 横向能量支撑的保真空条件期望

`transverse-support-algebra` · 候选 · 条件性

光面能量支撑在闭集的投影精确来自保真空条件期望。沿横轴有序的窗给出彼此对易的代数及其真空空间的等距张量嵌入。

* 条件：采用横向支撑代数、真空积及有序窗的候选输入。
* 范围：闭集上的精确支撑和有序横窗。张量嵌入的满射性及近似支撑的定量界尚未得到。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 小夹角退化极限不能排除整个零双迹分支

`zero-double-trace-branch-remains` · 已排除的路线 · 候选 · 条件性

在单位距离迹二点积分归一为一的伸缩不变测度上，若平均双迹二阶系数 $\overline D(1)$ 为零，则按双迹谱判据，双迹读数和远端核 $G_X$ 几乎处处消失。加权双迹积分也随之为零，故不能沿这支取到 $\int E_1\,dm\to0$ 的热波夹角退化序列。此推理仍允许 $G_X\equiv0$ 且 $\int E_1\,dm$ 有正下界。

* 条件：采用双迹谱及其低次幂可积条件、固定集外的夹角估计和短尺度包络下的双迹端点公式。
* 范围：澄清 Carbon 第二稿定理 3 的量词。一般有号积分为零不能直接推出乘以非恒定正权后仍为零，须先证明逐条消失。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/check.md#L103-L113](https://github.com/ACACIA0047/research-atlas-cache/blob/a47b707a1e0ed654d930c4bf98745a0d592beec3/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/work/check.md#L103-L113)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/ATTEMPT.md#L66-L70](https://github.com/ACACIA0047/research-atlas-cache/blob/4f318815312b06ff7691b55e8475c8418a97a573/problem/0013-three-dimensional-ising-limit/attempt/20261213-angle-excursions/ATTEMPT.md#L66-L70)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T02:11:16+08:00

### 零切向动量无迹剪切的双侧界

`zero-momentum-shear` · 候选 · 条件性

对每条实际磁切线和任一单位实对称平面无迹矩阵 S，令 T_S=∑_{a,b≤2}S_{ab}T_{ab}。分离时间 t>0 的平面积分 ∫_{ℝ²}⟨T_S(z,t)T_S(0)⟩d²z 与 t⁻⁴ 统一可比。

* 条件：采用实际切线分离应力的候选构造与分离核界、反射正性和跨面零式。无需尺度律。
* 范围：整平面平均的零切向动量，以及纯切向无迹方向。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 双迹核为零时非固定回归轨道与固定集一致分离

`zero-trace-table-separated-recurrence` · 候选 · 条件性

设 $b(X)$ 是单位距离应力迹二点，$\sigma_t$ 为归一化伸缩。若伸缩不变正测度 $m$ 满足 $\int b\,dm<\infty$ 且远端双迹核 $G_X$ 几乎处处恒零，则存在不依赖 $m$ 的 $\epsilon_*>0$，使几乎每条轨道满足 $b(X)=0$ 或 $\inf_{t\in\mathbb R}b(\sigma_tX)\ge\epsilon_*$。

* 条件：采用实际磁切线紧性、共同强极限、正长度公式、固定点附近的双迹剪切和迹表反演。令 $W(X)=\sup_{s\ge0}e^{-\delta s}\sqrt{b(\sigma_{-s}X)}$，其中 $0<\delta<\min(2\alpha-1,1/2)$，$\alpha$ 为严格体磁下幂。在小而非零且 $W\le K\sqrt b$ 的点，双迹系数的份额积分与 $b$ 可比。
* 范围：若 $\int b\,dm=1$，非固定部分可归一成远离固定集的紧不变集上的概率。尚须排除此紧集。平均双迹取零仍未证，双迹谱为正时另需控制。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/record.md#L3-L26](https://github.com/ACACIA0047/research-atlas-cache/blob/cd85af17c66beab14deba17620a93ebf5a6fcc6a/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/record.md#L3-L26)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/record.md#L66-L75](https://github.com/ACACIA0047/research-atlas-cache/blob/cd85af17c66beab14deba17620a93ebf5a6fcc6a/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ray/record.md#L66-L75)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/trace.md#L7-L18](https://github.com/ACACIA0047/research-atlas-cache/blob/b54b64f8a14677ba12a6656995adecd6d1c4f139/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/beam/trace.md#L7-L18)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:34:18+08:00

## 比较

### 自适应共同报告的整胞补全

`adaptive-cell-report-completion` · 候选 · 条件性

有限铁磁图的两层有序端点上，为各标选可预测速率 d_i(t)≥0，累计至多 T。每块投影掉向量 (√d_i a_i)_i 的方向，a_i 为同一历史下相应后验均值半差，得到两端同路径律的共同报告。补全后各端给定原站的最终高斯仪器逐坐标独立。令 F 为给定非负二部边权的最优容量配对，若胞内完全配对则逐胞先分别求和再取小者。设 H=T^{-1}∫₀¹E F((d_i a_i)_i)dt，则独立高斯报告最优值 K_T≥H，真实自旋最优值至少为 (TH/8)sech⁴(L+T+√(2T log(4A/H)))，其中 L 为读标局部参数上界，A 为边权加权的初始响应上盖。

* 条件：采用有限图分段传回及逐对配平与正交补全的工作输入。每端两层产品律、同层两端键相同且实场有序。分段速率有界，在段初按历史选定；正权边两端必须同块。
* 范围：有限读标和有限确定时间分割，分块及速率可适应历史。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L34](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L34)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/project.md#报告与下盖](https://github.com/ACACIA0047/research-atlas-cache/blob/e86b4b5c86b9a7ef2eb59bdaeba7764fde36ed91/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/project.md#报告与下盖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 相邻读数分裂合并的方差预算

`adjacent-branch-variance-budget` · 候选 · 条件性

固定旧表的 N=⌈δ^{-m}⌉ 路奇递增读数，每路两层磁荷为 a_r,b_r。强度比 q∈[1,2] 的复制后，可将每路常权平均精确拆成和不变的两支，磁荷分别为 (1/2±ζ_r)a_r、(1/2∓ζ_r)b_r，ζ_r=ξψ_r/N。相隔至多两路的正负支合并后，在新原格磁单位中，两层投影方差按参考荷归一的和至多 (E_r+E_{r′})/(2q)+C₀，其中 E_r 是旧路的相应预算。端点可令 ψ_r=0 作反射。

* 条件：固定倍率共同聚点，X≠Y，磁单位比趋于正值。采用规则复制、远端传递、有限探针及原格工作输入。两层磁荷各自在正参考荷的 1/2 至 2 倍内，近邻相对差 O(1/N)，旧预算 E_r≤K/δ，0≤ψ_r≤1 且相邻差≤8/N。固定 K 充分大，ξ 充分小。
* 范围：一步复制，先固定旧表、有限读数与参数，再选充分大的新半径。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L42](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L42)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/split.md#一步需要保持的量](https://github.com/ACACIA0047/research-atlas-cache/blob/5b023a579fd5527497b10e541a160fcb3ef38695/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/split.md#一步需要保持的量)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 有限仿射组合的中心单元余量

`affine-cell-remainder` · 候选 · 条件性

以 F 为检出全部能量三偶标量的 m 枚磁读数，U 为扣除各长度纯增益后的中心单元读数。对系数有界且和为零的固定有限组合 D，有 ‖DU‖≤C(d²+|DF|)，d 为共同局部窗口内的模型比较距离。

* 条件：共同窗口、同一边际重数、中心振幅稿规定的逐长度纯增益扣除及有限组仿射余量候选输入。
* 范围：固定有限组合与共同局部窗口内的中心单元。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 各角阶的最优磁调和响应严格超过线性窗的量级

`all-harmonics-nonlinear-gain` · 候选 · 条件性

三维临界最近邻零场 Ising 自由态的任一实际磁切线 $X$，取 $K_X(1)=1$，$K_X$ 为磁二点。令 $c_j,c_j^{\rm lin}$ 分别是单位球内所有平方可积读数、线性磁窗闭包上第 $j$ 阶无迹磁调和系数的算子范数，按球面面积规范。令 $n=j+1$，$h_X(u)^2=K_X(1/u)/u$。则 $c\sqrt n/h_X(n^{7/8})\le c_j\le C\sqrt n$，且 $c_j/c_j^{\rm lin}\ge c n^{(\alpha-1/2)/8}$，$\alpha>1/2$ 为滑动磁幂下界的指数。

* 条件：依赖单阶选向、相切方片、短弧、单环和线性窗标定的候选输入。
* 范围：无需预设共形协变。下界逐角阶成立，尚未达到共形标定的平方根尺度。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/turn/every.md#L3-L14](https://github.com/ACACIA0047/research-atlas-cache/blob/7deed741dc6205d3e7ce1e971e1d5144372f3d6e/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/turn/every.md#L3-L14)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:26:51+08:00

### 任意抽样强度的真实自旋同翻下盖

`all-intensity-sparse-overlap-lower-bound` · 候选 · 条件性

单位粗盒 N=R³ 站与 k 倍细格对齐。令 J(A) 为完整保序耦合中表 A 上最大同时翻号数期望，g_*=min(g_R,g_{kR})，g_r 为轴向二点平方根。独立概率 p 抽表有 E J(A_p)/(pNg_*)≥c_f(1+pNg_*²)^{-1/2+ζ}。预定 M 点表若标间距至少 c₀R/M^{1/3}，有 J(A)≥c_fMg_*(1+Mg_*²)^{-1/2+ζ}，其中 0<ζ<1/2。

* 条件：采用格胞规范、原格工作输入、确定性观测流及二值转换的工作论证。两层为独立三维最近邻临界零场自由态，各按自身方差单位施加同一非零非负光滑紧支窗的 ±f 倾斜。
* 范围：充分大整数 R、任意整数倍率 k 和 0<p≤1。抽样表先给定再优化并取抽样平均，体窗可与表分离。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L41](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L41)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/sparse.md#任意强度稀疏表上真实自旋的同翻下盖](https://github.com/ACACIA0047/research-atlas-cache/blob/615574e7729eb99e270be5381fb3e63be2e7a238/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/sparse.md#任意强度稀疏表上真实自旋的同翻下盖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 全阶配准保留一对权并确定极限曲线

`all-order-matched-overlap-curve` · 候选 · 条件性

两份切线在固定立方上的归一远端磁响应满足 Q_X(f)=Q_{ρY}(f) 时，固定非空旧表作规则复制，权 (ρ,λ₀) 的归一微分费用在半径极限中精确保留，λ₀=λθ_Y/θ_X。写该初始费用为 c₀，固定充分小增幅 δ 时，j 层后的全部双权费用在逐次极限下落在 c₀ min(a/ρ,b/λ₀) 与该值加 C(a+b)e^{-cjδ²} 之间。一对校准叶且 λ₀=ρ 时，每个有限深度在逐次极限中保留全部费用 min(a,b)。

* 条件：在固定测量立方、固定共同聚点列上，存在 ρ>0 使全磁响应等式对所有充分小的非负光滑紧支源成立。采用高斯梯度、两表对称路径、磁荷恢复和反射分裂工作输入。
* 范围：固定旧表后取每次复制的半径极限，允许真站及固定正强度二值叶。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L29](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L29)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/match.md#一对权的精确保留](https://github.com/ACACIA0047/research-atlas-cache/blob/15387fa6f369f9dddd5e5ac047d435b4d05a8d9b/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/match.md#一对权的精确保留)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 固定角带上的严格差与伸缩固定判据

`angular-band-gap-limit` · 候选 · 条件性

固定三维最近邻、单位键、精确临界、零场、无限体积自由态的一枚实际磁切线 X，使用增广网并取轴距二点函数 K_X(1)=1。令 X_R=σ_{log R}X。以 γ_m 表示盘中心第 m 阶调和导数的模四分之一次幂向量的范数平方，以 B_m 表示相应的二点几何上盖，即将 [z^m]K(2sinθ√(1−z)) 对 0<θ<π 取几何平均，其中 K 是所读切线的轴距二点函数。对预先固定的 0<a<b<∞，当 R→∞ 时，K_X(R)Σ_{aR²≤m≤bR²}(B_m(X_R)−γ_m(X_R)) 趋于 2√π∫_a^b A(u/2)(1−‖F_{u/2}(−i)‖²)du/√u。这里 A(s)=|o_s(−i)|²，o_s 是下半平面外函数，实边模平方为 ‖u_{s(1+t²)}‖²，且在负虚轴上取正值。F_s(t)=e^{istκ}u_{s(1+it)}/o_s(t)，u_z=J[e^{−M²/(4z)}]，J 为单磁质量等距嵌入，M 为磁质量变量，κ=Λ² 为内部长度平方。积分为零当且仅当 X 整场在伸缩下固定。每枚非固定切线在每个这样的角带上都有严格正的极限差。

* 条件：合用 06 盘外交 (1)、Hardy 交 (1)–(6)、复旋转 (1)，本端近向指数图 (1)–(5)、公共倍数强收敛 (1)、强插值 (1)–(7)、角谱测度 (1)–(5)、复角参数 (1)–(5) 和各自候选前提。差式使用同心角分数极限与角谱稿 (3)，并采用调和导数几何上盖和纤维稿 (2)。
* 范围：同一枚实际磁切线内的全实半径极限。对预先固定的正角带 a≤m/R²≤b 求和。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L51-L62](https://github.com/ACACIA0047/research-atlas-cache/blob/d632e602183cd6ba94e6bf1f74c1c2b3ae7ee33a/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L51-L62)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/d632e602183cd6ba94e6bf1f74c1c2b3ae7ee33a/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L7-L17](https://github.com/ACACIA0047/research-atlas-cache/blob/d632e602183cd6ba94e6bf1f74c1c2b3ae7ee33a/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L7-L17)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:00:53+08:00

### 双角参数靠边的迭代核极限

`angular-boundary-iterated-kernel-limit` · 候选 · 条件性

固定三维最近邻、单位键、精确临界、零场、无限体积自由态的一枚实际磁切线 X，使用增广网，轴距二点函数满足 K_X(1)=1。令 b_R(p,q) 为半径 R 的盘的模四分之一次幂磁向量在零面相对盘心坐标 (−R(p+q)/2,−iR(p−q)/2) 处的双变量全纯延拓。固定 Re z>0、Re w>0 和 0<α<2π，令 ϑ=π−α/2。先令 R→∞，再令 ε↓0，则 ‖b_R(1−z/(R²ε),e^{iα}(1−εw))‖² 的迭代极限等于 K_ϑ(2√(Re z Re w))，其中 K_ϑ 是角层 ϑ 的整锥标准磁质量条带核，允许为零。α=0 时同一迭代极限由实际二点函数 K_X 在同一距离处给出。

* 条件：合用 06 盘外交 (1)、Hardy 交 (1)–(6)、复旋转 (1)，本端近向指数图 (1)–(5)、公共倍数强收敛 (1)、强插值 (1)–(7)、角谱测度 (1)–(5)、复角参数 (1)–(5) 和各自候选前提。复角参数稿采用双圆盘延拓、同向截锥因子 (1)–(5)、角谱 (1)–(5)、整锥标准质量极限 (3) 和各自候选前件。对全部固定参数取等的前提由双变量角窗的 Gram 核极限给出。
* 范围：同一枚实际磁切线内，先取全部实半径的极限，再让 ε 从正侧趋零。z、w 与角度逐个固定。原文未预设关于 α 的连续性。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L40-L47](https://github.com/ACACIA0047/research-atlas-cache/blob/d632e602183cd6ba94e6bf1f74c1c2b3ae7ee33a/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L40-L47)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L23-L30](https://github.com/ACACIA0047/research-atlas-cache/blob/d632e602183cd6ba94e6bf1f74c1c2b3ae7ee33a/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L23-L30)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/d632e602183cd6ba94e6bf1f74c1c2b3ae7ee33a/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:00:53+08:00

### 孤立正根周围的圆周次指数下界

`annular-circle-subexponential-lower-bound` · 候选 · 条件性

在逐层加入外壳的原格构造中，记 M(tu_j) 为第 j 层累计窗的特征函数，m_* 为起始归一化因子，m_i 为第 i 层的自由壳归一化因子。令 Φ_j(t)=M(tu_j)/(m_*∏_{i=j₀}^{j−1}m_i)。在围绕所选正根的圆盘 𝓑 的边界上，有 inf_{t∈∂𝓑}|Φ_j(t)|≥c exp[−o(j)]，其中 c>0。指数中的 o(j) 可取为固定常数加 ∑_{i=j₀}^{j−1}e_i，且 e_i→0 对所有格表一致。

* 条件：在偶数 p≥4 的有限二分能量设定下，固定两场之一和该场正则化配分的一枚单纯正根 y。在 |t|≤T 内取以 y 为中心的小闭圆盘 𝓑，使略大的圆盘仍只含这一枚根且不含零。原格条件分解使用最近邻 Markov 性和给定内壁后的内外独立。
* 范围：适用于所选正根周围的固定圆周，以及逐层归一化后的原格配分函数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/annulus.md#L103-L118](https://github.com/ACACIA0047/research-atlas-cache/blob/8c96905c2692d4ce85985ae06188fd838d78edbd/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/annulus.md#L103-L118)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/annulus.md#L120-L127](https://github.com/ACACIA0047/research-atlas-cache/blob/8c96905c2692d4ce85985ae06188fd838d78edbd/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/annulus.md#L120-L127)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/annulus.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/8c96905c2692d4ce85985ae06188fd838d78edbd/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/annulus.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:51:02+08:00

### 非尺度切线迫使选取格环的法向响应增长

`annular-phase-response` · 候选 · 条件性

若存在无尺度律的实际切线，逐次选择 ℓ 个同心格环，可使一项有界磁读数的二次法向位移响应至少为 c√ℓ。

* 条件：存在无尺度律切线，并采用中心反号半差的候选推导。反向上盖尚缺。
* 范围：同一原格上逐次选出的同心环及有界磁读数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 反对称局部化给出真正的高斯校正密度

`antisymmetric-positive-gaussian-correction` · 候选 · 条件性

分层白噪声替换中，以 θ_X、θ_Y 为叶强度、λ 为两层原格磁单位比。对正费用权 a,b，令 r=λθ_Ya/(θ_Xb)，ω²=α_X²α_Y²/(α_Y²+r²α_X²)，e=(ω/α_X,rω/α_Y)。可取两份非负归一密度 p̂_X,p̂_Y，使新表微分费用下极限至少为旧表费用在随机权 (ap̂_X,bp̂_Y) 下的平均。两密度各距一 O(δ) 于任意固定有限高矩范数，密度差至第 m 个偶阶 Wiener 混沌由 (Q_X−Q_{rY})(f) E e^{Z_X(f)+rZ_Y(f)} 在零处的 3 至 2m+1 阶奇导数给出，第 2l 阶系数为 ω^{2l}/(2l+1)!、层方向为 e^{⊗2l}，余项 O_{L^p}(δ^{m+1})。构造无需裁负。

* 条件：采用极限梯度、正磁荷密度、各槽连续性与逐槽投影的候选输入。对角通道强度 α_i≍√δ，权比 a/b 落在固定正紧区间。
* 范围：固定旧表的一步规则复制极限，费用只读逐标和。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L15](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L15)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/cutoff.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/15387fa6f369f9dddd5e5ac047d435b4d05a8d9b/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/cutoff.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 任意实场下的极端交叉比

`arbitrary-field-extremal-odds` · 候选 · 条件性

在有限铁磁 Ising 图上，设 $p_h$ 为任意实场 $h$ 下两组不交自旋的联合表，$+$、$-$ 表示一组中各自旋全部同号。极端对数交叉比 $L_h=\log[p_h(+,+)p_h(-,-)/(p_h(+,-)p_h(-,+))]$ 满足 $0\le L_h\le4\operatorname{arctanh}d_0$，其中 $d_0$ 为在零场把两组各自收缩为一枚自由自旋后所得的二点函数。

* 条件：采用 Ding–Song–Sun 的实场差比较。
* 范围：任意有限铁磁图，两组自旋不交，共同实场可任意指定。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L24-L29](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/box/posterior.md#L24-L29)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 粗叶和细子胞的同单位输运

`balanced-leaf-subcell` · 候选 · 条件性

令粗细格宽分母为 R 与 S=kR，g_r 为轴向二点的平方根。可选细子胞边长 m≤k，使 s=g_m≍max(g_k,g_S/g_R)。用条件均值为 θσ 的粗二值叶，θ=min(1,g_S/(s g_R))/2，并将细子胞翻号数除以 m³s，两层响应均为 c_*=g_S/s 的量级。把最优共同量按每胞 c_* 归一，真实量 J 与粗叶精度一、细站精度 (m³s²)^{-1} 的独立高斯报告量 K 满足 cK^{15}≤J≤K≤C，常数与倍率无关。

* 条件：采用整胞传回、网格历史上盖和单枚粗叶校准的工作输入。两层各按真实方差单位受同向 ±f 倾斜，同端独立。
* 范围：R 为充分大的整数，k 为任意正整数。真实量读取完整单位盒内每个粗胞的一枚叶和指定细子胞。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L10](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L10)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/balance.md#子胞和观测强度](https://github.com/ACACIA0047/research-atlas-cache/blob/47d9d3ea3e78d6f2ca4e64e63198ac52ef786ffb/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/balance.md#子胞和观测强度)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 双层压强可微点上局部偶律不依赖格距、盒宽与外接线

`bilayer-local-law-limit-at-differentiable-dose` · 候选 · 条件性

取题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）的实际磁切线 $A_i\to A$、$B_i\to B$（两层可取不同正实格距列与不同正单位，收敛指场律与全部混合矩），$t_i\to t>0$，$D_i$ 为包含中心半径 $R_i\to\infty$ 立方的有界可测域，以 $\exp(t_i\int_{D_i}A_iB_i)$ 归一重权两份独立场。记 $\pi_{A,B;t}$ 为极限对以 $t$ 耦合后自由耗尽所得的局部极限，$P(A,B;u)$ 为双层压强。若 $u\mapsto P(A,B;u)$ 在 $u=t$ 可微，则上述双层耦合律在每组固定紧支有界磁窗上依律及全部混合矩收敛到 $\pi_{A,B;t}$，对应白噪声报告密度在每个局部盒按 $L^q(\gamma)$（$1<q<\infty$）弱收敛。对任一 $t>0$，双层接线盒与自由切边盒中固定内部立方 $J$ 的竖键均值 $E_{D_L,t}\int_JAB$ 分别趋于 $|J|P'_+(t)$ 与 $|J|P'_-(t)$；在可微点，增长盒外可任意添加零场铁磁接线（含共同鬼点、删键或补非负键），按整体翻号对称化后局部律与全部矩仍收敛到 $\pi_{A,B;t}$，盒宽与网格分母可任意同时趋于无穷。另有：$P'_-(t)=P'_+(t)$ 当且仅当两种边界下全部偶次局部乘积期望之差趋零（逆向只需一层一枚的二次乘积）。

* 条件：采用本单元 gradient/layer.md (1)–(10)、gradient/input.md (1)–(4)、wall.md (1)–(2) 的钉面边界估计（扣去钉正独立背景的竖键均值，不要求贴壁原能量一致可积）；20261211-conformal-locality 单元 choice/magnetic/propagate.md (1)–(5) 的有序两图内区传播；20261211-tangent-uniqueness 单元 thermal/strict.md 奇奇正消息严格配对的一色奇版本、box/posterior.md 任意实场截断协方差比较、fk/mixing.md 任意图样相对混合、rigidity/upper.md (2) 严格滑动幂、core/wired.md 全正臂；这些稿所引原格结果均作候选前提。
* 范围：前件是压强在 $t$ 可微；order/smooth.md (1) 在其前提下给出每个正剂量可微，故可对所有 $t>0$ 使用。不可微点只对固定宽度盒先过网格极限给两侧读数，同步增长时上下极限分别受 $P'_-(t),P'_+(t)$ 夹逼。未对强制相反符号的边界作断言；只讨论加竖键的比较模型，没有假定先验的全格距唯一性。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/continuity.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/854e45b690b98ea376f0bd673ee5d648bb04d96c/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/continuity.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/phase.md#两侧极限](https://github.com/ACACIA0047/research-atlas-cache/blob/80dc63d8881469dc81bfd0aaa9d3e5ec5e70937b/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/phase.md#两侧极限)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 两份实际磁切线的双层压强在每个正剂量处可微

`bilayer-pressure-differentiable-every-positive-dose` · 候选 · 条件性

题定模型为三维最近邻、单位耦合、精确临界、零场、无限体积自由态 Ising。取其两份独立的实际磁切线 $A,B$（沿某列格距按某确定正归一化得到的非零弱极限场，各可乘正常数，允许不同切线、不同格宽、不同正单位）。在有界立方 $D$ 上令 $V_D=\int_D AB$（重叠积分取固定域二次极限），$Y_D=A(\mathbf 1_D)+B(\mathbf 1_D)$，$F(t,h)=\lim_{D\uparrow\mathbb R^3}|D|^{-1}\log Ee^{tV_D+hY_D}$，双层压强 $P(t)=F(t,0)$。则对每个 $t>0$ 有 $P'_-(t)=P'_+(t)$，故 $P'$ 连续；先验在实际切线紧族中按场律与全部混合矩收敛、单位在正紧段收敛时，$P'$ 还与先验及剂量联合连续。证明不要求同格有序或尺度律，也不预设无场磁化 $m(t,0+)$ 为零。

* 条件：采用本单元 gradient/layer.md (1)–(10) 的两层压强输入（含两层二点上盖 (5)–(7)、分块面积代价 (9)–(10)），20261211-tangent-uniqueness 单元 core/bilayer.md (2) 的有限图四标换源与 field/zero.md 的正源 Lee–Yang 成对根乘积，以及这些稿所引的同题候选前提；有限图层面另用 GKS、GHS 与有限图 Lee–Yang 定理。
* 范围：只证明竖键方向的一阶可微，未断言二阶导数处处存在，也未断言 structure.md (3) 末项取等。这是加竖键的辅助双层模型中的偶律选择，与题定原格未耦合切线的选择不同，不给出 Comparator C。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/order/smooth.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/30a83c94bcbb73ce7a2279ddb02bbbcbf2d0de6a/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/order/smooth.md#陈述)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/order/smooth.md#应用范围](https://github.com/ACACIA0047/research-atlas-cache/blob/30a83c94bcbb73ce7a2279ddb02bbbcbf2d0de6a/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/order/smooth.md#应用范围)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 粗细二值仪器的统一磁单位

`binary-instrument-calibration` · 候选 · 条件性

格宽分母 R、S=kR，对每个细胞 j 分别独立读取粗站和细站的二值观测 A_j,B_j，条件均值为 u_Rσ_{i(j)}/U、u_Sτ_j/U，U=max(u_R,u_S)，u 为真实方差归一磁密度。用 U/S³ 为每坐标权，两层仪器的总均值增量 M 等于真实磁化增量之和。令 W 为差读数 A−B 两端律的普通一阶输运费，则真实仪器最优同翻 I°=(M−W)/4，整段对数历史上盖的常数与倍率无关。只读一枚粗叶时，也可用强度 min(1,g_S/(g_Rg_k)) 消除字典序比较中的显式倍率损失。

* 条件：采用原格网格、字典序费用、图割最优性、固定倍率树与滑动幂工作输入。两端以共同正窗作正负倾斜，仪器噪声给定原图后独立。
* 范围：第一种读法覆盖单位盒完整粗胞的全部细胞，保序在仪器边际上。第二种仅要求粗叶有序，固定倍率时历史可从固定半径开始。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L50](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L50)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/calibrate.md#完全同权的二值差](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/calibrate.md#完全同权的二值差)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/calibrate.md#一枚粗站观测叶](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/calibrate.md#一枚粗站观测叶)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 带缓冲的条件磁指数上界

`buffered-magnetic-exponential-bound` · 候选 · 条件性

在原齐次 $J$ 格上，对支在固定有界区域内且一致有界的复磁表 $f_R$，令 $M(A)=X_R(f_R\mathbf1_A)$，其中 $X_R$ 为原磁单位下的格点磁场。若 $A$ 位于边长 $O(s)$ 的盒内且 $1/R\le s\le1$，给定带缓冲外部 $\mathcal O_{Cs}$ 的任意自旋，有 $E_J[|e^{M(A)}-1|\mid\mathcal O_{Cs}]\le C_f s^{3-\beta}$，以及 $E_J[|e^{M(A)}|\mid\mathcal O_{Cs}]\le C_f$。同样的阶适用于任意固定次条件范数，常数可依赖次数。

* 条件：使用磁尺度上界 $u_R g_{sR}s^3\le C s^{3-\beta}$，以及磁窗比较中的正壁 Wick 估计所给任意边界条件下的共同次高斯矩上界。
* 范围：格距至单位尺度，条件面位于整个 $A$ 的充分外侧，留有固定倍缓冲。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L20-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L20-L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/replace.md#尺度相同的磁窗对细微温差稳定](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/replace.md#尺度相同的磁窗对细微温差稳定)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 逐级校准后两份报告的仪器差按 b^(-ζ) 收缩

`calibrated-instrument-difference-contraction` · 候选 · 条件性

在同一份题定无限自由态上比较宽 $R$ 格胞的两个允许报告核 $K,L$（可起于不同目标图表，但共用同一枚取值 $\pm1$ 的奇位 $H$），记 $D_R(K,L)=(E_\mu(\sum_y|K(y\mid\sigma)-L(y\mid\sigma)|)^2)^{1/2}$。两者都用同一粗层目标 $j$，并按粗层自身一位条件概率定标增益来更新，记为 $\mathcal U_{b,j}K,\mathcal U_{b,j}L$。则存在 $C,\zeta>0$，对一切充分大的固定整数 $b$ 有 $D_{bR}(\mathcal U_{b,j}K,\mathcal U_{b,j}L)\le Cb^{-\zeta}D_R(K,L)$，$C$ 不依赖 $b$、$R$ 与所用核（允许依赖固定的有限组图表）；故可先取 $b$ 使系数至多 $1/2$，任意多步可更换图表，只要两端每步用相同粗层图表。粗层单点条件概率对核的差还满足 $C\,D_{bR}$ 的稳定性。收缩的是相对于物理系数的增益，原始增益 $\lambda$ 未必收缩。

* 条件：以 20261211-tangent-uniqueness 的局部读数 (3)、有限字母稿的磁响应界 (3)、局部收缩 (1) 与校准稿 flow/gain.md 为输入，均为候选推导。
* 范围：只消去报告仪器的选择差；结论在同一底层自旋先验上，不允许把它换成另一条切线的律。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/flow/memory.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/24a01d34b7ec3465d28024f3060f402f4b66922c/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/flow/memory.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/flow/memory.md#校准后比较](https://github.com/ACACIA0047/research-atlas-cache/blob/24a01d34b7ec3465d28024f3060f402f4b66922c/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/flow/memory.md#校准后比较)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 按共同热单位校准后的归一化替换

`calibrated-normalized-thermal-replacement` · 候选 · 条件性

在齐次零场自由基准下，用全方差扣除的热磁指数期望构造商，分母取各自零磁表时的值。真键侧施加 $h_R/D_{X,\kappa}$，居中热荷归一化截顶磁平方侧施加 $h_R\ell_\rho/d_Y(\rho)$。两个商的差先取 $R$ 的上极限，再令 $\rho\downarrow0$ 时趋零。两侧各自的均值和方差扣除在商里消失。这里 $h_R$ 是格胞平均，$\ell_\rho$ 是原磁切线的热荷，$d_Y(\rho)$ 是齐次磁场律中截顶磁平方与固定磁探针对的协方差。

* 条件：使用全方差扣除指数的热标签替换、真键侧实分母的统一正下界、整级数一致界，以及磁平方标尺 $d_Y(\rho)/\ell_\rho\to D_{X,\kappa}\in(0,\infty)$。分母下界采用零场自由基准、移动真键的 GKS 符号、$4-2d>0$ 的跨切面上界、纯热配对上盖及小盒重标后背景仍在固定温度窗内。
* 范围：实热表，固定有界支撑和幅度，按先格距后磁窗尺度的顺序取极限。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L80](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L80)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L72-L78](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L72-L78)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#一枚可测的标尺](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#一枚可测的标尺)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 两类居中读数各自的单标与双标投影上界

`centered-label-projection-bounds` · 候选 · 条件性

在三维最近邻铁磁 Ising 的实际齐次温度下，两类读数分别满足同一形式的投影上界。一类是用温变极限磁律的方差归一、截顶、在实际温度下居中、再除以临界远端热荷的格点磁平方，另一类是在实际温度下居中的归一化单热键。令 PR(s)=p[max(1,⌊sR⌋)]/pR，其中 p 是临界热臂量。在有固定比例缓冲时，任一类的单个读数向物理尺度 u 的外部投影，上确界至多为 C PR(u)。相距 v 的两个同类读数在更大的面上的乘积投影，上确界至多为 C PR(v)²。乘积扣除实际温度期望后向尺度 u 的外部投影，上确界至多为 C PR(v)PR(u)。距离与标签半径可比或更小时，v 取距离和标签半径中的较大者。

* 条件：沿用同一锐窗替换的候选输入，包括双侧局部比较、偶混合、单键振荡、外键传递、变温热差和磁窗截断。换用新方差时沿用原列磁与热单位、方差可比、截顶函数的临界热荷上下界、临界小盒的热秩一和同尺度磁窗稳定性。乘积上盖使用给定不交缓冲盒共同外部时的最近邻 Gibbs 条件独立性。平面版另需磁平面迹和格层收敛。
* 范围：分别对两类同类标签使用，半径分别为 ρ 和 1/R。磁窗上界用于固定 ρ、沿原序列充分大 R 的情形。投影按物理坐标取缓冲。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L50](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L50)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/replace.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/replace.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/even.md](https://github.com/ACACIA0047/research-atlas-cache/blob/086ca835d3de3b3f752adcc268bf6be8d262196a/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/even.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 清洁盒中转的协方差乘积下界

`clean-box-covariance-relay` · 候选 · 条件性

在任意有限铁磁 Ising 系统中，设最大范数盒 Q_R(z) 的内部完整，只有原格临界最近邻键且内部无场。记 Γ 为该系统的协方差，q_R 为三维临界全格轴向距离 R 的二点函数。对任意两个只读盒外的递增函数 f,h，有 Γ(f,h)≥c Γ(f,σ_z)Γ(h,σ_z)/q_R。

* 条件：原文采用有序外壁相对投影、任意有号投影、图样比较、有号分歧簇碰内盒及其全尺度输入，并引两端无外场时的中转比较。全格记号采用 qᵣ=G(0,⌊r⌋e₁)、gᵣ=√qᵣ。
* 范围：有限系统中的完整无场盒。盒边界及外部允许任意实场、钉扎和外部铁磁图，两个测试函数均只读盒外。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#L7-L16](https://github.com/ACACIA0047/research-atlas-cache/blob/cb03ec58b3b8fae7425d4bb832ef5c6d08d53e82/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#L7-L16)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/cb03ec58b3b8fae7425d4bb832ef5c6d08d53e82/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 清洁盒内挪动测点的协方差比较

`clean-box-interior-covariance-comparison` · 候选 · 条件性

在任意有限铁磁 Ising 系统中，设以 z 为中心、半宽 R 的最大范数盒内部完整，只有原格临界最近邻键且内部无场。对只读盒外的递增函数 f，若 |w−z|≤c₀R，则 Γ(f,σ_w) ≍ Γ(f,σ_z)，其中 Γ 为该系统的协方差，c₀ 为充分小的固定常数。

* 条件：采用有序外壁相对投影、任意有号投影、图样比较、有号分歧簇碰内盒及其全尺度输入。原文注明有限屏稿已用过此比较，此处核对接入方式，并用小盒边界预测的 Cgₛ 上界，其中 gₛ 为全格轴向二点函数的平方根。
* 范围：有限系统。盒边界及外部允许任意实场、钉扎和外部铁磁图。比较限于盒中心附近所述范围。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#L7-L16](https://github.com/ACACIA0047/research-atlas-cache/blob/cb03ec58b3b8fae7425d4bb832ef5c6d08d53e82/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#L7-L16)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/cb03ec58b3b8fae7425d4bb832ef5c6d08d53e82/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#L18-L25](https://github.com/ACACIA0047/research-atlas-cache/blob/cb03ec58b3b8fae7425d4bb832ef5c6d08d53e82/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#L18-L25)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 清洁盒内图样的相对投影

`clean-box-pattern-relative-projection` · 候选 · 条件性

在有限铁磁 Ising 系统中，设最大范数盒 Q_R(z) 内部完整、无场且只有临界原格最近邻键，f 为只读盒外的递增函数，Γ 为该系统的协方差。取 s=⌊δR⌋，δ>0 充分小且固定。令 ρ 为临界全格在 Q_s(z) 的边际，u 为该盒任一图样，1_u 为图样指示函数，gₛ 为全格轴向距离 s 的二点函数的平方根。则 Γ(f,1_u)=ρ(u)Γ(f,σ_z)[ℓ(u)+O(δ^γ/gₛ)]，且 |ℓ(u)|≤C/gₛ。这里 ℓ(u) 是全格给定 u 时远端磁化与全格二点函数 G(z,y) 之比在 y 远去时的极限。

* 条件：采用有序外壁相对投影。该页同时采用任意有号投影、图样比较、有号分歧簇碰内盒及其全尺度输入。原文用 FKG 与有限有序耦合将以 f−Ef 加权的外壁有号测度分解为有序图样之差。
* 范围：有限系统的清洁中转盒。盒边界及外部允许任意实场、钉扎和外部铁磁图。估计针对所选小比例内盒中的任一图样。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#L18-L25](https://github.com/ACACIA0047/research-atlas-cache/blob/cb03ec58b3b8fae7425d4bb832ef5c6d08d53e82/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#L18-L25)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/cb03ec58b3b8fae7425d4bb832ef5c6d08d53e82/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#清洁中转盒](https://github.com/ACACIA0047/research-atlas-cache/blob/cb03ec58b3b8fae7425d4bb832ef5c6d08d53e82/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#清洁中转盒)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 同一原格标记的条件大数律可在两场间传递

`common-label-count-law-of-large-numbers` · 候选 · 条件性

取最优两场 $Z,W$ 及两张满足条件的面，首根泛函在原表 $f$ 上为一，记其导数为 $\alpha$。以共同中央标记方向 $b$ 给定标记数 $n\to\infty$，令 $d=\alpha(b)$。对同一原格权 $0\le g\le1$，设 $L_U(g)$ 为模型 $U$ 外访项中所有原插槽的权重和，$p=\alpha(gf)$。两场条件概率下，$dL_Z(g)/n-p\to0$ 与 $dL_W(g)/n-p\to0$ 依概率等价。

* 条件：限于真格极值、好面、中央标记及删量迁移条件。采用远区计数、方向检测、下表迁移、方向条件、总次数、径向重叠和穿根系数等候选。
* 范围：权可逐行改变，可以与标记重叠。等价性没有证明任意给定权下都发生集中。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/contact/law.md#L3-L14](https://github.com/ACACIA0047/research-atlas-cache/blob/d3bebe0f97e822877544a07484bb276bc50d5d0e/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/contact/law.md#L3-L14)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:26:51+08:00

### 排名归一化与共同非零短距子列

`common-short-distance-subsequence` · 候选 · 条件性

对实际切线的正倍数 X、Y，令 λ_{n,Z}(f) 为场 Z 在窗 f 上的第 n 个倒根，m(X,Y)=sup_{f,n≥1}λ_{n,X}(f)/λ_{n,Y}(f)，其中 f 遍取非负非零光滑紧支窗。记 g_Z(r) 为二点尺度函数。只要 sup_r g_X(r)/g_Y(r) 有限，即可换单位使 m(X,Y)=1。同一场的两个固定空间倍率适用此归一化，包括互换比较方向。对这两个固定倍率，总能沿同一列 l↓0，以 c_l=g_X(l) 为共同单位，使 X(l·)/c_l 和 Y(l·)/c_l 都收敛到非零极限。

* 条件：排名归一化的充分条件为 sup_r g_X(r)/g_Y(r)<∞。
* 范围：共同非零短距极限的提取针对同一实际切线的两个固定空间倍率，沿共同子列成立。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L7-L24](https://github.com/ACACIA0047/research-atlas-cache/blob/514f31c590d56aaae7850e10ba9a0c76950349ad/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L7-L24)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:51:02+08:00

### 切线共同子测度等于差场输运节约

`common-submeasure-variation-transport` · 候选 · 条件性

两层实际切线 X,Y 的同向倾斜端点中，令 ρ^± 为差场 X−Y 在有界盒 D 的律。若 W_var 是 ρ^- 与 ρ^+ 间任意耦合下样本差的全变差质量的期望下确界，M 是两层在 D 内总增量的期望，则全空间保序耦合中最大共同子测度期望为 (M−W_var)/2。差场普通输运最优值可由一份全空间保序计划实现。样本差若无法表示为 D 上有限有号测度，费用取无穷。

* 条件：采用固定物理胞输运连续性、相同倾斜端点设定及图割工作输入。允许两张实际切线异律。
* 范围：共同子测度在有界开盒 D 内计量，保序约束作用于全空间两层。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L46](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L46)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/variation-cut.md#切线的共同子测度和差场的全变差输运](https://github.com/ACACIA0047/research-atlas-cache/blob/36b8fa4cb896898c3dccc6216df7fe414e13b79f/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/variation-cut.md#切线的共同子测度和差场的全变差输运)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 同心角分数的全半径极限

`concentric-angular-score-limit` · 候选 · 条件性

固定三维最近邻、单位键、精确临界、零场、无限体积自由态的一枚实际磁切线 X，使用增广网，轴距二点函数归一为 K_X(1)=1。令 X_R=σ_{log R}X，其中 σ 是伸缩作用。γ_m 是单位盘中心第 m 阶调和导数的模四分之一次幂向量的范数平方，m=0 取普通中心。对任意 φ∈C_c([0,∞))，当 R→∞ 时，Σ_{m≥0}φ(m/R²)K_X(R)γ_m(X_R) 趋于 2√π∫₀^∞φ(u)‖e^{uκ/2}u_u‖² du/√u。这里 u_s=J[e^{−M²/(4s)}]，M 为磁质量变量，J 为单磁质量等距嵌入，κ=Λ² 为内部长度平方。φ 也可取固定有界区间的指标或任意固定正率的指数衰减权。

* 条件：合用 06 盘外交 (1)、Hardy 交 (1)–(6)、复旋转 (1)，本端近向指数图 (1)–(5)、公共倍数强收敛 (1)、强插值 (1)–(7)、角谱测度 (1)–(5)、复角参数 (1)–(5) 和各自候选前提。强收敛使用完整的 Poincaré 几何与局域图输入。近向公共倍数用了实空间交、复 Lorentz 旋转及特定的局域图核，均依所列上游的候选结论。
* 范围：同一枚实际磁切线内遍历全部实半径的极限。按 m/R² 对角分数加权求和，包含零阶。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L7-L17](https://github.com/ACACIA0047/research-atlas-cache/blob/d632e602183cd6ba94e6bf1f74c1c2b3ae7ee33a/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L7-L17)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/d632e602183cd6ba94e6bf1f74c1c2b3ae7ee33a/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:00:53+08:00

### 截顶磁平方在外部条件均值中替换单键

`conditional-single-bond-replacement` · 候选 · 条件性

在三维最近邻铁磁 Ising 的实际齐次温度 J=βc+κλR/(3R³) 下，令 e 从格点 i(e) 出发，z=i(e)/R。以该温度的极限磁律 Y 的小磁窗方差为分母，将格点小磁窗平方在 L 处截顶，得 UR,ρ(z)。用实际温度的期望居中，再除以相同截顶函数在原临界切线 X 下的远端热荷 ℓρ，得 ŴR,ρ(z)。固定物理缓冲半径 s，以 𝒪s(z) 表示外部自旋的 σ 代数。先取原格序列上 R→∞ 的上极限，再令 ρ↓0，则 E_J[ŴR,ρ(z)−λR(Ae−E_JAe) | 𝒪s(z)] 的 L∞ 范数趋于零，其中 Ae 是键 e 的自旋积。

* 条件：沿用原格与磁场候选输入中的局部条件估计及全正臂前提、磁热滑动幂、磁热单位、热秩一与远端热荷、分离插入与热核比较。Y 沿用升温存在性或降温选相及其候选输入。使用临界与温变磁窗方差可比、双侧局部比较、偶混合、单键振荡、外键传递、变温热差及同一锐窗替换所列候选输入，并使用同尺度磁窗的细微温差稳定性和一致次高斯界。L 固定充分大。平面版另需磁平面迹和格层收敛。
* 范围：固定 κ 和物理缓冲半径 s，沿同一实际磁切线的原格序列，先取格距极限的上极限，再缩小磁窗。结论比较向固定外部投影后的条件均值。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L39-L46](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L39-L46)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/replace.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/replace.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/replace.md#尺度相同的磁窗对细微温差稳定](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/replace.md#尺度相同的磁窗对细微温差稳定)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 任意形状正源的磁荷与三次能量容量可比

`continuum-charge-capacity` · 候选 · 条件性

对任一实际磁切线 X 及非负光滑紧支源 f，定义磁荷 Q_X(f)=ℒ_X(e^{X(f)})/E[e^{X(f)}]，其中磁响应按 ℒ_X(X(f))=∫f 定标。令 K_X(r)=E[X(0)X(re₁)]，K_X(0)=+∞，以三点欧氏直径 D 定义能量 ℰ_X(ν)=∭K_X(D(x,y,z)) ν(dx)ν(dy)ν(dz)。设 𝒞_X(f) 为满足 0≤ν≤f dx 且 ℰ_X(ν)≤|ν| 的子测度总质量 |ν| 的上确界。则 c𝒞_X(f)≤Q_X(f)≤C𝒞_X(f)，模型常数与切线、源的形状、支撑和幅度无关。

* 条件：使用原格能量定理、磁响应传递、单面迹、全尺度两点输入，全部结论按候选推导使用。原格能量定理使用正源合并定理的条件输入。分离核收敛可用点核传递。
* 范围：适用于三维体源和固定平面上的二维源。两种情形都使用原三维径向二点核，场的单位可乘任意固定正常数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L15-L31](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L15-L31)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L3-L13](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L3-L13)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L37-L41](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L37-L41)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/energy.md#L3-L11](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/energy.md#L3-L11)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:05:47+08:00

### 两场的计数谱在零、有限正值和无穷三部分各有相同总质量

`count-spectrum-three-masses` · 候选 · 条件性

在共同中央标记数 $N_b=n\to\infty$ 的原格最优两场设置下，固定两场共用的标记和格权。沿同一子列取计数标量谱在 $[0,\infty]$ 上的弱极限 $\xi_Z,\xi_W$。在 $\{0\}$、$(0,\infty)$ 和 $\{\infty\}$ 三个集合上，两份谱的质量分别相等。

* 条件：依赖最大可集中部分、两场条件大数律、总次数谱与共同原格输入等候选。
* 范围：无需二阶矩一致可积。三个质量相同仍未确定正半轴上的谱分布或其全部变换。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/contact/escape.md#L3-L17](https://github.com/ACACIA0047/research-atlas-cache/blob/1f1164cf467b2a1624213f0c4cfc037bbedd40ce/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/contact/escape.md#L3-L17)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:26:51+08:00

### 临界斜向接触的总量与相对偏差估计

`critical-contact-count-precision` · 候选 · 条件性

在三维最近邻、单位耦合、零场的临界无限体积自由态中，沿 x₂=1/2 键镜折叠。令 p₊(n)、p₋(n) 是从 0 和 n(e₁+e₃) 出发的 e₁ 底边接触同一对折叠异色 FK 簇且两边取向相同、相反的概率，p(n)=P(1,n) 为从尺度 1 到 n 的双臂尺度，1/2<α<γ<3/4 为滑动磁幂常数。则 p₊+p₋≍n⁻²p(n)²≳n^{−8+4α}，|p₊−p₋|≤n^{−6+o(1)}，且 |p₊−p₋|/(p₊+p₋)≤n^{−(4α−2)+o(1)}。两项比例趋一，并有统一的正幂余量。

* 条件：保留原文所列热与剪切候选前提，包括热键 (1),(9)、差分去窗、滑动磁幂 (1)、双端热量 (1)–(2)、热上盖 (1)–(3)、热单位 (1)–(2)、热插入 (1)，以及斜向方格稿 (3)–(4) 所用的固定倍率传播、轴向守恒与回归的候选前提。
* 范围：固定临界模型的无限体积自由态，斜向分离 n(e₁+e₃)，估计沿充分大的整数 n 成立。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L61-L71](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L61-L71)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:42:17+08:00

### 临界权比附近的衰减率上盖

`critical-ratio-rate-upper-bound` · 候选 · 条件性

两份切线拉回同一单位立方，记其远端归一磁响应为 Q_X、Q_Y，Q_{ρY}(f)=Q_Y(ρf)/ρ。令 T_X=-D³Q_X(0)，U=D^{2m+1}(Q_X-Q_{ρY})(0)，D_0=d_X+ρ²d_Y，d_X,d_Y 为常窗方差。置 κ=4‖T_X‖²₂/(18D_0²)，ζ=‖U‖²₂/[(2m+1)(2m+1)!D_0^{2m}]。先以强度比 δ 复制一次再以 1+δ 复制 j 次，所选表的微分同翻量负对数除以 jδ^{m+1} 的上极限至多 Λ_*=√(κζ)/(2π)。常权末次复制后的归一真实体窗量具有同一上盖。

* 条件：在固定倍率的共同聚点列上，两层归一磁响应匹配至 2m−1 阶并在 2m+1 阶首差，m≥2，ρ>0。采用联合下盖、首差、逐槽投影、一维主值和三近一远的候选输入。
* 范围：δ↓0、jδ^{m+1}→∞、jδ^{m+2}≤c₁，c₁ 固定充分小。每个有限终深可重新选择实际半径。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L13](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L13)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/coefficient.md#两枚张量](https://github.com/ACACIA0047/research-atlas-cache/blob/5b023a579fd5527497b10e541a160fcb3ef38695/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/coefficient.md#两枚张量)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 窄比值窗口的有限时间二元分裂

`critical-ratio-window-splitting` · 候选 · 条件性

旧表奇递增父读数的两磁荷为 a,b，令 M=ρa+b，x=(b−ρa)/M，η=δ^{m−1}。若 |x|≤Lη，在 (T+1+o(1))δ^{-2} 次强度比 1+δ 的复制中，可把全部常权平均精确拆成两个奇递增子读数。按两子质量份额抽取，理想递推满足 E x′=x、E|x′|≥η(Λ_*−ε)T、|x′|≤C_{L,ε}(1+T)η。两份额有正下盖，子读数仍满足两层投影平方预算。

* 条件：采用窄区间漂移、粗分裂、理想读数和系数工作输入，m≥2、ρ 为低阶配准比例、Λ_* 由三次与首差张量给出。父读数归一投影平方和≤K/δ，K 固定并满足粗分裂归纳。固定 0<ε<Λ_* 与充分大的 T，再令 δ 小。
* 范围：固定窗口与扩散时间。真实表在有限终深可把绝对值期望下盖逼近到任意小误差，并精确保留质量平均。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L49](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L49)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/window.md#一次二元分裂的目标](https://github.com/ACACIA0047/research-atlas-cache/blob/b4a63d966daf4c7e352bcdccebfdc6fc863187b4/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/window.md#一次二元分裂的目标)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 临界数字表的真实同翻保持固定比例

`critical-table-constant-overlap` · 候选 · 条件性

三维最近邻单位耦合临界零场无限自由态中，在 R=B^n 的真格面数字表 E_n 上，对齐粗细站 i 与 ki。各层按自身真实方差单位受同一体窗的同向正负倾斜。完整原站保序耦合的最优同时翻号数 J(E_n)≍_{k,f}|E_n|g_R，且 |E_n|≍g_R^{-2}，其中 g_R 是轴向二点平方根。

* 条件：采用原格工作输入、稀疏表确定性流、数字表、外场变化与后验行和的候选前提。体窗 f 固定非负、非零、光滑、紧支。
* 范围：固定正整数倍率 k，仅在选出的几何尺度 R=B^n 和数字表上计数。允许同步平移。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L14](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L14)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/critical.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/2545a696c1ab5fc386a0104c98a2d991c1c55f76/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/critical.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 临界数字表的磁化方差障碍

`critical-table-variance-obstruction` · 已排除的路线 · 候选 · 条件性

在零场临界数字表 E_n 上，以 g_R 为磁密度单位，等权站平均的归一方差为 n+1 量级。任取总和为一的非负站权，归一方差仍至少为 c(n+1)。这一增长阻止在该表上直接使用格面历史上盖所需的相对平滑。

* 条件：采用数字表各级的二点与计数工作输入，R=B^n、|E_n|g_R²≍1。
* 范围：只涉及该类真格面数字表及其非负权。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L14](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L14)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/critical.md#信息量的缺口](https://github.com/ACACIA0047/research-atlas-cache/blob/2545a696c1ab5fc386a0104c98a2d991c1c55f76/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/critical.md#信息量的缺口)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 窄权比区间的一步磁荷展开

`critical-window-magnetic-drift` · 候选 · 条件性

令 η=δ^{m−1}，对参数 z 的读数族，用两层磁荷 a,b 写总荷 w=ρa+b、放大差 r=(b−ρa)/η。一次强度比 1+δ 的驻点读数更新给出 w̄−w=δ²(B+c w′)+O(δ³)，r̄−r−z(w̄−w)=δ²w′(‖h‖²−⟨h,ℛ_z⟩)/2+O(δ³)。B 是未加线性势时的二阶系数，c 是线性势系数，h 是中心化势梯度，ℛ_z 由三次张量的二阶混沌和首差张量的 2m 阶混沌组成。余项在固定参数区间的 C² 范数一致。

* 条件：归一磁响应匹配至 2m−1 阶而在 2m+1 阶首差，m≥2。r′=zw′，−w′ 有固定正下界，w,r 具有所需固定阶光滑界。采用理想参数读数、驻点更新、导数方差校准和张量系数的工作输入，固定有限等体积胞分区并满足驻点稿给定的高斯曲线方差与弱导数界。
* 范围：固定紧参数区间的一步理想高斯更新。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L19](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L19)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/drift.md#两种小量](https://github.com/ACACIA0047/research-atlas-cache/blob/b4a63d966daf4c7e352bcdccebfdc6fc863187b4/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/drift.md#两种小量)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 切线间最坏磁荷比由二点比控制

`cross-tangent-charge-ratio` · 候选 · 条件性

对实际磁切线 X、Y，令 g_Z(r)=√E[Z(0)Z(re₁)]，Q_Z(f)=ℒ_Z(e^{Z(f)})/E[e^{Z(f)}]，其中 ℒ_Z(Z(f))=∫f。则 sup_{f≥0, f≠0} Q_X(f)/Q_Y(f) ≍ max(1, sup_{r>0} g_Y(r)/g_X(r))。两边可同时为无穷。

* 条件：使用原格能量定理、磁响应传递、单面迹、全尺度两点输入及由此得到的候选连续磁荷容量比较。原格能量定理使用正源合并定理的条件输入。分离核收敛可用点核传递。
* 范围：上确界取遍非零非负光滑紧支源。适用于三维体源或同一固定平面上的二维源，g_Z 均取原三维径向二点核的平方根。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L15-L31](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L15-L31)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L3-L13](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L3-L13)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L47-L51](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L47-L51)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:05:47+08:00

### 可实现方向上的三次速度与四点系数

`cubic-direction-identification` · 候选 · 条件性

在固定磁坐标中，归一二阶余项只依赖已实现方向的对称平方，故一步三次极限 B_X 是三次齐次多项式在可实现方向上的限制。若所有实际切线各具尺度律、完整全律唯一性失败，且 X 的边际空间为二维、四点有限部分非零，以 τ 为该四点型第一槽核的单位向量、n 为法向单位向量，则 B_X(xτ+yn)=by³τ。另在三点型 C_{Qᵢ}=C_X=0 且重定标一步后局部增量变化为 o(dᵢ²) 的列上，候选系数为 ⟨w,B_X(v)⟩=(2π log 2/3)D_X(w,v,v,v)，其中 D_X 是固定外点 ∞、0、e₁ 的球挖孔四点有限部分。

* 条件：采用固定域和单格二阶识别、三次方向、三次速度上盖与法向定号。外圈系数另用逐格三次变化、近对配平及三次外圈。随机局部掩膜的二阶传递、两近点低谱相消、球截断下的余项换序及更换数据格的边界待复核。
* 范围：多项式识别限于可实现方向。系数公式限于所列退化三点型和小局部增量的比较子列。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三点型退化后的检验](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三点型退化后的检验)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 有限非负源磁荷的三次容量

`cubic-positive-source-capacity` · 候选 · 条件性

对三维临界自由 Ising 原格上的有限非负源 h，令 v_i=tanh h_i，q_r=E[σ₀σ_{⌊r⌋e₁}]。其远端磁荷与下述容量同阶：在 0≤w≤v 且 ∑_{i,j,l}w_iw_jw_l q_{1∨diam∞{i,j,l}}≤∑_iw_i 的条件下，最大化 ∑_iw_i。求和允许重复点，全正硬钉取 v 为钉集指标。

* 条件：沿用分离合并的模型和候选输入。
* 范围：任意有限非负源，比较常数对点数、几何和场强一致，允许正无穷强度。将全部递增局部读数缩限为这类源缺少依据。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L47](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L47)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/defect/capacity.md](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/defect/capacity.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 斜向方格比值与完整 Comparator C 的等价性

`diagonal-plaquette-comparator` · 候选 · 条件性

在三维最近邻、单位耦合、零场、精确临界的无限体积自由态中，取单位方格读数 F(x)=σ_x σ_{x+e₁+e₂}−σ_{x+e₁} σ_{x+e₂}，置 V(n)=E[F(0)F(n(e₁+e₃))]、V⊥(m)=E[F(0)F(me₃)]，m_n 为 √2 n 的取整距离。V⊥(m) 对充分大的 m 为正，且 liminf V(n)/V⊥(m_n)≥0 等价于完整 Comparator C，经全体磁切线固定及固定点选择得到唯一的共形切线。V(n) 最终非负是充分条件，其符号尚未证明。C 成立时比值趋于零，允许从负侧趋零。

* 条件：保留固定倍率传播和轴向守恒与回归的全部候选前提。固定倍率传播保留双镜 (1)–(2)、正向 (1)–(4)、剪切 (1)–(6)、换路、两端整张核 (1)、原格臂、格上分离点极限、应力点表示、切线紧性各自的候选前提。单位方格的传递另用薄层逼近、强核稿 (5) 和单位方格谱底原稿的第三轴移送。轴向稿使用最近邻主项 (4)、定标 (3)、分离守恒与核界、应力换算与连续性、迹判据，并保留回归平衡 (7) 和固定点选择的手稿前提。
* 范围：比较同一方格在原格斜向位移 n(e₁+e₃) 和第三轴位移 m_n e₃ 的配对。下极限沿全体正整数 n 取，完整结论涉及全体实际磁切线。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/face.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/face.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/face.md#四十五度](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/face.md#四十五度)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:42:17+08:00

### 逐站膨胀前后的实际合并损失

`dilated-merger-loss` · 候选 · 条件性

在三维临界自由 Ising 原格上，设 D(h) 是若干分离非负源的各团远端磁荷之和减去合并磁荷。把所有作用站及中心同时按整数 k≥1 膨胀，保留作用强度，得 h^{[k]}。若原格磁尺度的滑动指数满足 1/2<a≤b<3/4，则 c k^{-2b}D(h)≤D(h^{[k]})≤C k^{3b−2a}D(h)。

* 条件：沿用任意多团合并的分离条件、截断势表示、原格三次容量 (7) 与滑动磁幂。
* 范围：同一原格上的逐站膨胀，源可为非负实场或全正硬钉，允许原损失任意小。比较量是实际合并损失。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L45](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L45)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/potential.md#逐站膨胀](https://github.com/ACACIA0047/research-atlas-cache/blob/21619913760b4605bc8c68721c88357983ca271d/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/potential.md#逐站膨胀)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 整条缝外高通投影的渐近实性

`exterior-slit-projection` · 候选 · 条件性

在固定虚度比 s>1 时，实高通余项在整条缝外的联合投影为渐近实向量。另有固定角强紧性时，可以排除高角弥散。

* 条件：采用 11 长带接合、07 竖条投影等候选前提。高角弥散的排除另用 06 两根零旋转及固定角强紧性。磁系数选择待证。
* 范围：固定虚度比的实高通余项及整条缝外联合投影。高角结论要求所用归一列的强紧性。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 单条切线附近过快反向趋近的排除

`fast-backward-approach` · 已排除的路线 · 候选 · 条件性

在一条实际切线附近，若能量零与三之间的偶立方标量谱仅含热态，则可排除原文所考虑的过快反向趋近轨道。

* 条件：零与三之间的偶立方标量谱仅含热态。采用反向轨道的候选推导，进一步的根约束另需所列非退化条件。
* 范围：单条切线附近的反向轨道及指定的快趋近情形。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 有限磁矩的二倍与三倍差控制各阶速度

`finite-moment-speed` · 候选 · 条件性

在三维最近邻临界零场无限体积自由态中，取固定非负非零、支撑分离的光滑紧支窗 u₀,v₀。令 A_R(f)=R⁻³∑ᵢf(i/R)σᵢ，D(R)=E[A_R(u₀)A_R(v₀)]，F_f(t)=D(eᵗ)⁻ⁿᐟ²E∏ᵢA_{eᵗ}(fᵢ)。存在有限组窗表 P 及 q,ρ>0、t₀。以 tⱼ=j log 2，记 dⱼ=max_{h∈P,k∈{2,3}}|F_h(tⱼ+log k)−F_h(tⱼ)|，则 t≥t₀ 时 |F′_f(t)|≤C_f[e⁻ᑫᵗ+sup_{j:tⱼ≥t₀}e^{−ρ|t−tⱼ|}dⱼ]。dⱼ→0 足以使各实际切线分别尺度协变。∑ⱼdⱼ<∞ 足以得到完整 Comparator C，即在固定正探针方差单位下沿全部正实格距得到同一非零整场弱极限及全部混合矩，任一其他确定正单位下的非零弱切线仅差正常数。

* 条件：采用原格幂精度导数上盖、迹窗、奇磁投影统一余量、远端偶混合、峰列构造与双向径向谱、两磁系数与逐环微分、整体变形单射性。恢复固定题面单位的全律另用原格探针论证与有号图样奇投影。共同候选输入包括全尺度平方泡、严格滑动幂界、接线臂、内点比较与错配屏蔽。速度估计不预设实际切线有尺度律。dⱼ→0 和绝对可和分别是附加充分条件，原文尚无可和估计。
* 范围：同一原格。有限表只在二幂尺度取样，比较倍率 2、3。上盖适用于每组固定、两两分离的光滑紧支磁窗和任意固定偶阶，奇阶恒零。有限表及其阶数尚未显式给出。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/variation/speed.md#有限个原格磁矩的两种倍率差控制全部阶的速度](https://github.com/ACACIA0047/research-atlas-cache/blob/7c23033755bf080dc40073b9b228779c73afa9c6/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/variation/speed.md#有限个原格磁矩的两种倍率差控制全部阶的速度)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#固定原格的比较](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#固定原格的比较)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#原格伸缩与维数三的标量](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#原格伸缩与维数三的标量)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 有限热强度整缝的严格分离

`finite-seam-separation` · 候选 · 条件性

整面接缝跨键取 β_c−a/(R²p_R) 时，保持有界且彼此正距的参数产生严格分离，其中 p_R 为单位尺度到 R 的全格热传递。

* 条件：采用有限强度整缝候选比较，参数有界并保持正距。
* 范围：有限热强度整面接缝的参数比较。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 有限重标度时间的双权同翻曲线

`finite-time-weighted-overlap-curve` · 候选 · 条件性

从一对真站按 δ 复制一次，再按 1+δ 复制 j 次。若 δ↓0、jδ²→∞、jδ^{m+1}→t∈[0,∞)，可选表使双权远端微分同翻 J(a,b)→min(λa,ρb)e^{-Λ_*t}/max(λ,ρ)。λ 是两层原格磁单位之比的极限，ρ 是低阶配准比例，Λ_* 是由三次和首差张量确定的衰减系数。即使 t=0，λ 与 ρ 的失配仍保留在前因子中。

* 条件：固定整数倍率 k≥2 的共同聚点列，在固定立方上磁响应匹配至 2m−1 阶而在 2m+1 阶首差，m≥2。沿用精确费率的候选输入。
* 范围：每个终深重选实际原格半径，在非负权的任一有界集上一致。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L22](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L22)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/finite.md#有限重标度时间的整条同翻费用曲线](https://github.com/ACACIA0047/research-atlas-cache/blob/b4a63d966daf4c7e352bcdccebfdc6fc863187b4/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/finite.md#有限重标度时间的整条同翻费用曲线)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 指定首差下的同翻精确费率

`first-mismatch-exact-rate` · 候选 · 条件性

取两枚实际聚点场的归一远端磁响应，设 T=-D³Q_X(0)，U=D^{2m+1}(Q_X−Q_{ρY})(0)，D₀=d_X+ρ²d_Y，其中 d_X,d_Y 为同一测量立方拉回的常窗方差。强度比 δ 起步、再以 1+δ 复制 j 步，所选原格表的微分同翻量及末次常权复制的真实体窗同翻量除以标数与粗层磁单位后的值，其负对数除以 jδ^{m+1} 均趋于 (2π)^{-1}√{[4‖T‖₂²/(18D₀²)] [‖U‖₂²/((2m+1)(2m+1)!D₀^{2m})]}。

* 条件：固定倍率 k≥2 的共同聚点列，ρ>0，m≥2，磁响应匹配至 2m−1 阶，在下一奇阶首差。两真标起步，真实体窗非负、非零、光滑、紧支且与测量立方保持正距。采用衰减系数、窄区间漂移、有限时间控制、粗分裂、驻点更新、理想读数及磁荷投影等候选输入。
* 范围：δ↓0，jδ^{m+1}→∞、jδ^{m+2}≤c₁，c₁ 固定充分小。先定终深及光滑控制参数，再选实际半径。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L35](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L35)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/rate.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/b4a63d966daf4c7e352bcdccebfdc6fc863187b4/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/rate.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 首差奇阶决定复制表同翻的指数阶

`first-odd-mismatch-exponent` · 候选 · 条件性

两层归一远端磁响应在正比例 ρ 校准后匹配至 2m−1 阶、首次在 2m+1 阶不同。以 δ 起步、随后 j 次以 1+δ 复制，所选表的远端微分最优同翻以及最后一次常权复制后的真实体窗归一最优同翻，均至多 Ce^{-c jδ^{m+1}}。当 jδ^{m+2}≤c₁ 时，两种量各至少 ce^{-C jδ^{m+1}}。五次首差时控制量为 jδ³。

* 条件：固定共同聚点列、测量立方、两枚真标种子和 ρ>0，m≥2。采用联合下盖、相邻合并及有限反射游走的候选输入。
* 范围：每个终深选取实际半径。上盖适用于任意有限终深，所列下盖有额外终深限制。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L21](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L21)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/escape.md#同表两向指数](https://github.com/ACACIA0047/research-atlas-cache/blob/5b023a579fd5527497b10e541a160fcb3ef38695/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/escape.md#同表两向指数)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 固定增幅的任意终深与首项损失

`fixed-increment-arbitrary-depth` · 候选 · 条件性

从一对真站或固定强度二值叶起，以强度比 δ 复制一次再以 1+δ 复制 j 次，令 S=jδ²、t=jδ^{m+1}、η=δ^{m-1}。所有有限 j 均有选表使单位双权微分同翻量至少为 ce^{-Ct}。若归一磁响应在 2m+1 阶首差，t→∞ 时负对数除以 t 趋于系数 Λ_*，真站末次常权复制后的归一真实体窗同翻也如此。若叶强度校准后磁单位比等于低阶匹配比例 ρ，只需 S→∞，权 (1+ηz,1−ηz) 的负对数除以 t 便趋于 Λ_*。当 t→0 时分子可换为相对于一的损失。

* 条件：固定倍率共同聚点列，m≥2，ρ>0，磁响应匹配至 2m−1 阶。采用高斯正校正、精确费率、形状曲率、早时损失和分层替换的候选输入。首差用于费率结论，真实体窗须非负、非零、光滑、紧支并与测量立方有正距。Λ_* 为三次张量与首差张量给出的 √(κζ)/(2π)。
* 范围：δ 充分小，每个有限终深重选实际原格表。过渡结论对 z 的固定有界集一致。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L17](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L17)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/depth.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/15387fa6f369f9dddd5e5ac047d435b4d05a8d9b/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/depth.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 逐阶消失不足以封闭角带差

`fixed-mode-vanishing-obstruction` · 已排除的路线 · 候选 · 条件性

在三维最近邻、单位键、精确临界、零场、无限体积自由态的实际磁切线上，令 K_X 为归一轴距二点函数、X_R 为 X 的半径 R 伸缩、γ_m 为中心角分数、B_m 为相应几何上盖。每个固定 m 的 K_X(R)γ_m(X_R) 趋零，不能推出任意预先固定的正角带 a≤m/R²≤b 上的归一上盖差 K_X(R)Σ_{aR²≤m≤bR²}(B_m(X_R)−γ_m(X_R)) 趋零。要使所有实际磁切线整场伸缩固定，原文给出的充分检验是对每枚切线在一个固定角带上证明该差的下极限为零，原文尚无所需上盖。

* 条件：所述充分检验依赖同一行段的固定角带差公式及其零差判据。合用 06 盘外交 (1)、Hardy 交 (1)–(6)、复旋转 (1)，本端近向指数图 (1)–(5)、公共倍数强收敛 (1)、强插值 (1)–(7)、角谱测度 (1)–(5)、复角参数 (1)–(5) 和各自候选前提。
* 范围：逐阶消失指 m 独立于 R。所缺上盖针对单枚实际磁切线内随 R² 移动的整条固定角带。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L51-L62](https://github.com/ACACIA0047/research-atlas-cache/blob/d632e602183cd6ba94e6bf1f74c1c2b3ae7ee33a/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L51-L62)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/d632e602183cd6ba94e6bf1f74c1c2b3ae7ee33a/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:00:53+08:00

### 任意固定阶等虚度极点的全内部磁首项及跨尺度比较

`fixed-order-equal-imaginary-pole-leading-term` · 候选 · 条件性

对任一枚实际磁切线 $X$（$K_X(1)=1$，$g_X=\sqrt{K_X}$，不预设尺度律），$J=J_X$ 为单磁嵌入，$\Phi_X=J1$，$m$ 为输入磁质量，$M$ 为输出内部质量，$h_X(L)=L^{-1/2}g_X(1/L)$，$V_{j,X}(q)=J[(1+m^2/q^2)^{-j-1}]$，$w_X(q)=\mu_X(f(qx))V_{j,X}(q)$，$f=\cos$ 或 $\sin$，$j\ge0$ 为任一固定整数。存在只依赖 $j$ 及共同前提的 $\epsilon_j>0$、$C_j<\infty$，使沿 $\Phi_X$ 的实投影系数 $a_X(q)$ 满足 $|a_X(q)|\le C_j$，$f=\sin$ 时 $a_X(q)=0$；对 $1\le L\le q$，在全内部输出上按范数有 $\|\mathbf 1_{M\le LL_0}(w_X(q)-a_X(q)\Phi_X)\|\le C_jh_X(L)(L/q)^{\epsilon_j}$，以及与放大切线 $X^{[L]}=X(\cdot/L)/g_X(1/L)$ 的比较 $|a_X(q)-a_{X^{[L]}}(q/L)|\le C_j(L/q)^{\epsilon_j}$；对任意 $s>\beta-1/2$ 还有 $\|(1+M)^{-s}(w_X(q)-a_X(q)\Phi_X)\|\le C_{j,s,\epsilon}q^{-\epsilon}$。

* 条件：以 20261211-ising-c4-02-entropy 的单磁输入规范、20261211-conformal-locality 的适配质量与一次波类空检验、20261211-ising-c4-08-even-spectrum 的真菱形磁偶极与记录 (1)–(4)、20261211-ising-kac-fold 的真局域硬截断、20261211-c4-06-exterior-response 的零阶直接法，以及本单元跨切线紧性 (massless/transfer.md) 等候选输入为前提。
* 范围：每个固定阶 $j$ 分别成立，常数 $C_j$ 随阶数的增长未控制，单有各固定阶的幂误差不足以把无穷幂级数移过 $q\to\infty$；系数与真实磁二点的关系、真实磁维数及压力符号均待证，未推出 C。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/pole/record.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/266baaed64243a249d4428ab6372f9f26231a973/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/pole/record.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/pole/record.md#收束](https://github.com/ACACIA0047/research-atlas-cache/blob/266baaed64243a249d4428ab6372f9f26231a973/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/pole/record.md#收束)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#等虚度及近局域性](https://github.com/ACACIA0047/research-atlas-cache/blob/41bcf38ea8aa95639c9071cb492741d00c2ca24e/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#等虚度及近局域性)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 固定物理剖分的真实输运值连续

`fixed-partition-transport-continuity` · 候选 · 条件性

两张格胞场分别弱收敛到方差一的实际切线 X,Y。每端两层独立，分别以各自光滑非负紧支窗作同向正负倾斜。固定有界盒的有限矩形剖分 P，最大化 E∑_{B∈P}min(ΔX(B),ΔY(B))。原格完整逐站保序的最优值收敛到切线全空间保序的最优值，切线的两层正增量按局部有限测度理解。

* 条件：采用网格单位、图割费用的保序最优性、固定盒高斯噪声密度的原格工作输入。
* 范围：物理剖分保持有限且固定。两张格宽可以不同步、无固定倍率，原格胞按实际交体积积分。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L26](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L26)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/limit.md#端点与费用](https://github.com/ACACIA0047/research-atlas-cache/blob/36b8fa4cb896898c3dccc6216df7fe414e13b79f/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/limit.md#端点与费用)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 任意固定倒根幂和有相对上盖时排除最优比趋一

`fixed-power-sum-gap` · 已排除的路线 · 候选 · 条件性

令 λ_{k,Z}(f) 为场 Z 对窗 f 的第 k 个倒根，S_{q,Z}(f)=∑_{k≥1}λ_{k,Z}(f)^q。对每个固定实数 q≥2 和 B<∞，存在 δ_{q,B}>0，使对所有充分晚的场对 (X_n,Y_n)、所有非零非负光滑窗 f 和所有排名 k，若 S_{q,X_n}(f)≤Bλ_{k,X_n}(f)^q，则 λ_{k,X_n}(f)/λ_{k,Y_n}(f)≤1−δ_{q,B}。尤其在固定有界排名的最优比列上，以首根为单位，每一个固定幂和都必须发散。排名本身发散时，固定幂和的相对上盖条件必然失败。

* 条件：实际切线对 (X_n,Y_n) 满足全尺度双向二点可比，共同乘正系数使 g_{X_n}(1)=1。存在固定宏观场对 (X,Y) 满足 m(X,Y)=1、D=m(Y,X)>1，其中 m 为对非负非零光滑紧支窗和全部排名取倒根比上确界。任取 r_n>0，任何共同重标度极限 (X_n(r_n·)/g_{X_n}(r_n),Y_n(r_n·)/g_{X_n}(r_n))→(X*,Y*) 均为 (X,Y) 的共同短距极限，必要时沿任意子列理解。
* 范围：间隙对每个固定 q、B 一致，适用于充分晚的场对及满足相对上盖的所有窗和排名。有界排名下固定幂和发散的极限、排名发散的极限均仍待排除。长距极限是否属于共同短距极限仍是应用条件。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/annulus.md#对任意固定幂和的排除](https://github.com/ACACIA0047/research-atlas-cache/blob/8c96905c2692d4ce85985ae06188fd838d78edbd/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/annulus.md#对任意固定幂和的排除)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/profile.md#全排名最优比列](https://github.com/ACACIA0047/research-atlas-cache/blob/8c96905c2692d4ce85985ae06188fd838d78edbd/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/profile.md#全排名最优比列)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/canonical.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/8c96905c2692d4ce85985ae06188fd838d78edbd/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/canonical.md#陈述)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/annulus.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/8c96905c2692d4ce85985ae06188fd838d78edbd/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/annulus.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:51:02+08:00

### 不截输出的定宽带平方和

`fixed-strip-summability` · 候选 · 条件性

消真空且有快速局域逼近的算子，沿任意定宽带平方可和，输出不作截断。进一步采用倾棱和固定输出估计，可删去一般固定虚度比 d>1 的定宽远缝。

* 条件：采用 07 方片谱隙、严格壁臂和有界传递候选输入。删缝另用 07 倾棱与唯一性工作稿的固定输出候选估计。
* 范围：每个固定带宽，删缝适用于固定 d>1 的定宽远缝。本单元讨论页已更正：沿定宽带完整输出平方和的一般版本只覆盖一维增长的中心列，早先的整平面说法已撤回。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/FORUM.md#2026-12-12-0207-pst--定宽远缝](https://github.com/ACACIA0047/research-atlas-cache/blob/7c5ee094e57d4eeb8f8b60316b5f3184f17dc546/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/FORUM.md#2026-12-12-0207-pst--定宽远缝)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 固定波的一阶小余项无法直接用于横向大推进

`fixed-wave-remainder-obstruction` · 已排除的路线 · 候选 · 条件性

对三维最近邻单位键、精确临界、零场、无限体积自由态的一枚实际磁切线，使用增广网。当磁波同时向横向作大推进时，两份单侧截锥荷在此极限都处在有限非零阶。固定输入磁波的一阶展开所给的小余项不能直接用于该随推进变化的磁波。

* 条件：采用 02 单侧截锥 (1)–(3)、每条切线的二阶矩、有界剖面及其上游。所比较的一阶输入为 02 固定波一阶 (1)。
* 范围：同一枚实际磁切线内，同时作横向大推进的磁波及其两份截锥荷。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/strip.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/6d14055561a1f8afc3380e6959e1f2247fda9bc8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/strip.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:00:53+08:00

### 两温度 FK 单调耦合下块方差差控制全部受控探针

`fk-monotone-coupling-variance-control` · 候选 · 条件性

对任意 $0\le\beta_0\le\beta_1\le\beta_c$，把两份自由边界 FK 配置单调耦合，使 $\beta_0$ 的每个簇含于 $\beta_1$ 的某个簇；小簇取独立对称符号，每个窗质量为正的大簇按子簇窗质量 $w_i/W$ 抽一个子簇并继承其符号。两端都是正确的 Edwards–Sokal 自旋律，且对每个满足 $|f_x|\le w_x$ 的探针有 $E|\sum_xf_x(\sigma^{(1)}_x-\sigma^{(0)}_x)|^2\le V_{\beta_1}(R)-V_{\beta_0}(R)$（$V$ 为非负主窗 $w(\cdot/R)$ 的块方差）。在幂边际取 $R=\lfloor t^{-s}\rfloor$、以 $\sqrt{V_c(R)}$ 归一时，$s<2/3$ 每个受控探针的均方误差至多 $t^{1-3s/2+o(1)}$，$s>2/3$ 高温主窗的归一方差至多 $t^{3s/2-1+o(1)}\to0$；按方差比例选的温度曲线位于这两种行为之间。

* 条件：耦合不等式无额外前提。幂次部分用平方边际分支 $p_*=3/2$ 的高温指数（见 square-marginal-high-temperature-exponents）。
* 范围：耦合先在有限盒构造，再对有限窗自旋取联合分布子列。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/ATTEMPT.md#方差能够控制多少扰动](https://github.com/ACACIA0047/research-atlas-cache/blob/9791db76c632ae58019b17da943d5e9fc67d48d8/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/ATTEMPT.md#方差能够控制多少扰动)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:25:10+08:00

### 白噪声伴随散度给出真实表费用下盖

`gaussian-gradient-overlap-bound` · 候选 · 条件性

固定旧表并作一次规则复制。对两份极限场 Z_X,Z_Y 与独立白噪声的对角通道，记 α_i 为通道强度、m_i 为将第 i 层信号期望换成归一远端磁荷后的有号密度。若平方可积非负密度 p_X,p_Y 逐位置对白噪声积分为一，且高斯伴随散度满足 div* (aα_Xp_X/θ_X,−bα_Yp_Y/(λθ_Y))=am_X/θ_X−bm_Y/(λθ_Y)，则新表双权微分费用的下极限至少为 ∫J_old(ap_X,bp_Y) dz dΓ。θ_i 是叶强度，λ 是原格磁单位比，Γ 是两份白噪声的基准律。

* 条件：采用分层替换、规则表试验、原格磁荷及点核估计的工作输入。两个通道强度均为正且充分小，旧表两层分数方差为正。
* 范围：固定旧表及叶强度后让下一步半径趋于无穷。散度约束可按多项式测试，只要求两项合起来成立。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L23](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L23)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/gradient.md#约定与结论](https://github.com/ACACIA0047/research-atlas-cache/blob/e05bf6966aaffa1692a12b21e25e34cdeebe5351/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/gradient.md#约定与结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 半盒二阶子式等于带源流协方差的负倍数

`half-box-current-covariance` · 候选

在三维零场临界最近邻 Ising 的自由半盒中，取底面标记 a=0、b=e₁、c=n(e₁+e₃)、d=c+e₁。对底面中与四个标记不交的偶站集 R，置 S=R∪{a,d}，以 Z(U) 记自由半盒自旋积期望，以 𝒵(S) 记奇集为 S 的随机流权和，以 N_e 记边重数。子式 𝒟(R)=Z(R∪{a,c})Z(R∪{b,d})−Z(R∪{a,d})Z(R∪{b,c}) 满足 𝒟(R)=−Z(S)² ∂_{J_ab}∂_{J_cd} log 𝒵(S)=−Z(S)² Cov_S(N_ab,N_cd)/β_c²，其中 J_e 已含逆温。斜向方格配对的半盒展开因而取的是带源流条件协方差的加权平均，带负号及相应权重。

* 范围：有限半盒，边 ab、cd 互异，协方差按固定源集 S 的随机流取。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L49-L55](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L49-L55)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L37-L47](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L37-L47)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:42:17+08:00

### 斜向方格配对的半盒二阶子式公式

`half-box-minor-expansion` · 候选

在三维零场临界最近邻 Ising 的有限对称自由盒中，沿 x₂=1/2 折叠。令 Π 为半盒底面，Z(S) 为半盒自由态自旋乘积 ∏_{x∈S}σ_x 的期望，t=tanh β_c，a=0、b=e₁、c=n(e₁+e₃)、d=c+e₁。对 F(x)=σ_x σ_{x+e₁+e₂}−σ_{x+e₁} σ_{x+e₂}，有 E[F(a)F(c)]=2(1−t²)²·[Σ_{R⊆Π∖{a,b,c,d}, |R| 偶} t^{|R|}𝒟(R)]/[Σ_{R⊆Π} t^{|R|}Z(R)²]，其中 𝒟(R)=Z(R∪{a,c})Z(R∪{b,d})−Z(R∪{a,d})Z(R∪{b,c})。

* 范围：两份和都在同一有限对称自由盒中取，先取比，再令盒宽趋于无穷。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L37-L47](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L37-L47)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:42:17+08:00

### 方向和单个谱的收敛不足以控制 Hardy 交

`hardy-intersection-convergence-obstruction` · 已排除的路线 · 候选

两份截锥模条带乘子的方向趋同及各自谱的收敛，不足以推出两个 Hardy 乘法值域交的正交投影强收敛到共向极限的投影。原文援引圆群及 Lorentz 算子反例，并在实际磁切线上的强收敛中使用完整的 Poincaré 几何与局域图输入。

* 范围：排除仅凭变动方向及单个谱收敛推出投影强收敛的抽象算子路线。所引反例的范围为抽象算子模型。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/d632e602183cd6ba94e6bf1f74c1c2b3ae7ee33a/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:00:53+08:00

### 图割位移费用存在保序最优耦合

`holley-ordered-cut-transport` · 候选 · 条件性

有限实链的有限直积上，若严格正的概率质量 μ^-,μ^+ 满足 Holley 交叉格条件，且位移半范数 C 满足 C(v)=C(v⁺)+C(v⁻)，则最小化 E C(Y−X) 的耦合中至少有一份满足 X≤Y。此条件包括任意非负加权的 |c_i v_i−c_j v_j| 与单坐标绝对值之和，c_i>0，允许零权和非平凡零空间。

* 条件：μ^-(x)μ^+(y)≤μ^-(x∧y)μ^+(x∨y) 对所有 x,y 成立，并满足所述半范数分解。
* 范围：有限维有限链输运。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L54](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L54)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/cut.md#定理](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/cut.md#定理)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 矩形上下边中点的比较

`holomorphic-boundary-gluing` · 候选 · 条件性

设 S>8 且 e^S=c₀N^{2κ}。在矩形 |Re z|≤S、0≤Im z≤π 中，如果 F_P、F_Z 分别给出外侧和中央的下边近似，并在整条上边共同近似 f_π，则下边实值目标 f₀ 与上边实值目标 f_π 的中点值满足 |f₀(0)−f_π(0)|≤C(Ne^{−S}+q^{−ν/3})，其中 q^{−ν} 是 F_P 的下边近似误差。

* 条件：F_P、F_Z 在矩形内部全纯，连续到边，模至多 q^B，B 固定。实值函数 f₀、f_π 的绝对值有固定上盖。整条上边两函数与 f_π 的差的模至多 q^{−J}，J 可事先取得比 B 充分大。下边 |Re z|≤6 时 F_Z 严格实，与 f₀ 的差的模至多 q^{−J}。F_Z 在整条上边也严格实。下边 2≤|Re z|≤S 时 F_P 与 f₀ 的差的模至多 q^{−ν}，其中 0<ν<1 固定。
* 范围：估计比较所给矩形的上下边中点。原文未假定一般算子在快度方向可微。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/glue.md#L40-L49](https://github.com/ACACIA0047/research-atlas-cache/blob/246ee3532a8cd30090c7913e29f016cb38a83f1e/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/glue.md#L40-L49)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/glue.md#L34](https://github.com/ACACIA0047/research-atlas-cache/blob/246ee3532a8cd30090c7913e29f016cb38a83f1e/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/glue.md#L34)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/glue.md#L36](https://github.com/ACACIA0047/research-atlas-cache/blob/246ee3532a8cd30090c7913e29f016cb38a83f1e/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/glue.md#L36)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/glue.md#L37](https://github.com/ACACIA0047/research-atlas-cache/blob/246ee3532a8cd30090c7913e29f016cb38a83f1e/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/glue.md#L37)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/glue.md#L38](https://github.com/ACACIA0047/research-atlas-cache/blob/246ee3532a8cd30090c7913e29f016cb38a83f1e/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/glue.md#L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/glue.md#L58-L59](https://github.com/ACACIA0047/research-atlas-cache/blob/246ee3532a8cd30090c7913e29f016cb38a83f1e/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/glue.md#L58-L59)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:58:12+08:00

### 首根内纯虚场截断二点的对数增强由四点核控制

`imaginary-field-two-point-enhancement-four-point` · 候选 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）原格上，$G$ 为零场二点，$v$ 为非负有限支撑场，$F(v)$ 为首根倒数，$C^v_{xy}=-\partial_x\partial_y\log M(v)$ 为纯虚外场 $iv$ 的截断二点，$R_{xy}(v)=-\kappa_4(\sigma_x,\sigma_y,\sigma(v),\sigma(v))/(2G(x,y))$。则 $F(v)<1$ 时 $\log(C^v_{xy}/G(x,y))\ge R_{xy}(v)$（对任意有限铁磁图中连通的两站成立），$F(v)\le\epsilon_0$ 时 $\log(C^v_{xy}/G(x,y))\le CR_{xy}(v)$。该式沿实际切线保持，并在整个首根前有局部可积的密度上盖（$\epsilon_0<F<1$ 时用双流删图 $C^v_{xy}\le G(x,y)/M(v)^2$）。若两条实际切线只满足单侧 $k=\sup_rK_X(r)/K_Y(r)<\infty$，则存在模型常数 $\delta_0$ 使 $C^{tv}_X(x,y)\le kC^v_Y(x,y)$（$F_Y(v)<1$，$0<t\le\delta_0/\sqrt k$），这是逐核序，且 $k$ 不可减小。

* 条件：上盖与切线版使用本单元 radius.md (7) 的逐阶估计、20261211-tangent-uniqueness 单元 paper/pointwise.tex 的固定四点、higher/bootstrap.md 的全尺度平方泡、rigidity/upper.md 的滑动幂与 field/point-zero.md 的分离点传递，以及 20261211-scale-rigidity 单元 capacity/dual.md 的三次能量。
* 范围：下界是有限图结论，上盖需几何与非高斯输入；仍未把剂量比提高到每个场单位下的临界值。旧版缺 $\epsilon_0<F(v)<1$ 段的密度控制，现稿已补双流绝对连续上盖。作者端重读，依赖所引工作稿。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/growth.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/f7149bd0f0d1464c40892d211564322b6b46d6c1/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/growth.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/growth.md#虚强度的精确比较](https://github.com/ACACIA0047/research-atlas-cache/blob/f7149bd0f0d1464c40892d211564322b6b46d6c1/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/growth.md#虚强度的精确比较)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 插入长稀疏段无法返还独立单层流的损失

`independent-flow-activation-loss` · 已排除的路线 · 候选 · 条件性

在固定基数且有间隙的多级格面表上，设第 j 级有 M_j 个点、半径 r_j，w_j=M_j q_{r_j}，q_r 为轴向零场二点，并取 w_0=1。计数 N 为满足 w_j≥δ∑_{h=0}^j w_h 的级数。单层确定性高斯观测流在均匀标 I 的末端归一倾斜速度 V_I 满足 E√V_I≤Ce^{-cN}，其中速度按该尺度二点平方根归一。若另一层独立地产生速度 U 且各标的期望有统一上盖，E min(V_I,U_I) 也至多为指数阶。两层同律时同样成立。

* 条件：固定 0<δ<1、固定基数和间隙，每级数字数介于 2 与基数平方之间。使用通常梯度与磁荷分支的候选输入、三近一远等原格工作输入和充分小的体窗倾斜。
* 范围：仅限制先独立生成两层速度再取小者的下盖方法。整表可乘固定整数倍率。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L9](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L9)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/activation.md#可以任意选择的层级](https://github.com/ACACIA0047/research-atlas-cache/blob/bbec75aa64ff170b109c36e333ce2b5929d3496f/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/activation.md#可以任意选择的层级)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 整体积分能检出两磁系数为零的边际标量

`integrated-marginal-injectivity` · 候选 · 条件性

给定实际尺度协变磁切线 X，令 M_X 为自旋翻号偶、O(3) 标量、径向能量三的实空间。若 v∈M_X 的两磁系数为零，且对任意有限组支撑两两分离的光滑紧支磁窗，∫_{ℝ³}⟨O_v(z)∏ᵢX(fᵢ)⟩d³z=0，则 v=0。两磁系数非零的方向在约去相同单腿接触后可由二点倍率读出。

* 条件：尺度律，径向量子化、维数三标量谱及两磁系数输入。零两磁系数分支采用互异点的两磁插入消失、磁点碰撞可积性及带噪报告远尾和局部化。非零分支采用两磁系数稿的二点倍率读数。
* 范围：只在给定的一条实际切线上。整体积分为全空间常权积分，磁窗两两分离。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/variation/injective.md#整体变形能检出所有维数三的偶标量](https://github.com/ACACIA0047/research-atlas-cache/blob/7c23033755bf080dc40073b9b228779c73afa9c6/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/variation/injective.md#整体变形能检出所有维数三的偶标量)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 保留线性项系数一的局部磁化变分界与小剂量比下的精确最坏比

`local-magnetization-variational-exact-dose-ratio` · 候选 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）原格上，$G$ 为零场二点，三站 $i,j,k$ 与观测站 $x$ 可重复，$T_{G,x}(i,j,k)=\min\{G(x,i)G(j,k),G(x,j)G(i,k),G(x,k)G(i,j)\}$，$T_{G,x}(\nu)=\sum T_{G,x}(i,j,k)\nu_i\nu_j\nu_k$，$L_{G,x}(\nu)=\sum_iG(x,i)\nu_i$。对任意非负有限支撑实场 $h$，磁化 $m_h(x)$ 满足 $\sup_{0\le\nu\le h}\{L_{G,x}(\nu)-CT_{G,x}(\nu)\}\le m_h(x)\le\sup_{0\le\nu\le h}\{L_{G,x}(\nu)-cT_{G,x}(\nu)\}$，线性项用真实二点且系数恰为一（$C=1/3$ 可用）；实际切线版以径向二点 $K_X$ 代替 $G$。对两条实际切线的正倍数 $X,Y$，若 $k=\sup_rK_X(r)/K_Y(r)$ 与 $l=\sup_rK_Y(r)/K_X(r)$ 有限，则对 $0<t\le\sqrt{c/(Ckl^2)}$ 有精确最坏比 $\sup_{h,f}E^X_hX(f)/E^Y_{th}Y(f)=k/t$（$h,f$ 为非负非零光滑紧支体窗，$E^X_h$ 为以 $\exp X(h)$ 作实指数倾斜）；小的是剂量比，不限制 $h$ 的大小。同一切线与其固定倍率伸缩自动满足两个有限性。

* 条件：用本单元 annulus.md 的磁化环带、radius.md 的首根上盖、20261211-scale-rigidity 单元 capacity/dual.md (1) 的原格版本与 20261211-tangent-uniqueness 单元 paper/pointwise.tex 四点稿的工作输入；所引上游长链保留候选状态。
* 范围：常数损失只在三次惩罚项；精确比只在小剂量比区间成立，不足以比较同单位下的两条切线。新增步骤作者端独立重读，未外审。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/envelope.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/f7149bd0f0d1464c40892d211564322b6b46d6c1/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/envelope.md#陈述)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 旧钉局部变化传回新站

`local-pinned-response-transfer` · 候选 · 条件性

给有限旧表 S₀ 任意两份有序钉值，以 D_j 为第 j 站的钉值半差，G 为零场二点，g_d 为轴向二点平方根。对未读站 i，正窗场 h 与负窗场 −h 下的条件均值半差 A_i 满足 A_i≥(1−C_f g_L/g_r)∑_{j∈S₀∩Q_r(i)}G(i−j)D_j−e_i，Q_r(i) 为半宽 r 的盒。e_i 是只用 Q_L(i) 内旧钉的正线性预测余项。两边固定为相同倾斜时仍成立，直接倾斜响应可另加。

* 条件：采用原格接线臂上盖、二点上下盖与滑动幂、任意实场比较及带鬼点的预测余项工作输入。
* 范围：1≤r≤L/8，L 不超过格宽倒数。适用于任意已读表保序计划，误差只计局部钉。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L27](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/local.md#一层的确定性比较](https://github.com/ACACIA0047/research-atlas-cache/blob/615574e7729eb99e270be5381fb3e63be2e7a238/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/local.md#一层的确定性比较)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 局域副本交换从真空估计提升到整个低能带

`local-replica-swap-energy-tail` · 候选 · 条件性

在三维临界最近邻零场 Ising 的实际磁切线上，设 $H_2$ 为两副本能量和，$B_R$ 为零时面半宽 $R$ 的方片。对 $0<h\le R$、$Eh\ge1$，可在 $B_{R+6h}$ 的双份面代数内取自伴酉 $S$，精确交换 $B_R$ 内两副本，且对所有 $B\ge0$ 有 $\|\mathbf1_{H_2>E}S\mathbf1_{H_2\le B}\|\le C[\sqrt{R/h}(Eh)^{-\gamma}+\sqrt{Bh}(Eh)^{-\delta/(2p+2\delta)}]$。

* 条件：采用双面、交换、平面可加性、乘积分解、中间因子、条件比较、前缀、留缝与热浴等候选。按交换稿选 $1<p<\min(p_0,1/2+\alpha)$，$0<\delta<\min(\alpha-1/2,p-1)$，$\gamma=\delta(p-1/2)/(p+\delta)$。
* 范围：同一交换酉对各输入统一，允许随外部能量阈值改变。只涉及单条实际切线上的两个副本。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/turn/flip.md#L3-L22](https://github.com/ACACIA0047/research-atlas-cache/blob/7e87b823a268e48106a671f32262fd845ed0d244/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/turn/flip.md#L3-L22)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/turn/relay.md#L3-L29](https://github.com/ACACIA0047/research-atlas-cache/blob/7e87b823a268e48106a671f32262fd845ed0d244/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/turn/relay.md#L3-L29)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:26:51+08:00

### 一条尺度协变切线附近的停留时间

`local-residence` · 候选 · 条件性

给定尺度协变实际切线 Q，若其能量三偶标量三点型对每个非零 y 满足 C_Q(·,y,y)≠0，取 p=2。若 C_Q=0 且球有限部分四点型对每个非零 y 满足 D_Q(·,y,y,y)≠0，取 p=3。以固定盒加噪报告密度差和双窗倍率误差定义距离 b(t)。若 b(t)≥cδ，则在以 t 为中心、两边各长 Bδ^{1−p} 的整个对数区间内无法保持 b≤δ。停留区间内距端点 D 处，固定磁矩差由 C(1+D)^{−1/(p−1)} 控制。充分小邻域内的完整双向伸缩轨道只有 Q。原格若反复离开，产生两条单侧趋近轨道。

* 条件：只给参考切线 Q 尺度律。采用固定模型 Taylor 与三次余项，p=3 时另用局部二阶识别与三次外圈。内部轮廓与返回分别用对应候选推导。两磁方向消去另需立方容量共同最大点。原格最终始终停留在该邻域尚未得到。
* 范围：给定单条参考切线的充分小邻域及选定停留区间。B 依赖 c、Q。原格另有起始时间下限，端点距离至多取对数时间的一半。反复外出返回与更快的单侧趋近仍开放。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#只固定一条有尺度律的切线](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#只固定一条有尺度律的切线)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 带磁指数的热齐次系数可和

`magnetically-weighted-pairing-summability` · 候选 · 条件性

令 $S^T=R^{-3}\sum_i h_R(i)T_i$，其中 $T$ 统一取齐次 $J$ 下的居中归一化真键或居中热荷归一化截顶磁平方，真键按三方向均分。令 $A_R^T(f)=E_J\exp\{X_R(f_R)+S^T-\tfrac12\operatorname{Var}_J S^T\}$，方差按双线性取全方差。对固定热支撑、幅度和磁表，其热齐次系数满足原三维热配对估计的可和上盖，固定阶被积量有 $L^{1+\delta}$ 一致界。

* 条件：使用原三维热配对与有宽标签分组的输入，包括 $2\beta<d<2$、同类热标签的局部单标及双标上盖和固定倍尺度比较。带磁权的分组使用带缓冲的条件磁指数估计及 $3-\beta-d>0$。
* 范围：固定热支撑、幅度和有界磁表。位置求和前在固定位置保留热对收缩的和，固定阶一致可积界允许 $\delta$ 依阶数选取。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L61-L66](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L61-L66)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/pair.md#L3-L18](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/pair.md#L3-L18)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/tile.md#仅扣固定距离内的对](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/tile.md#仅扣固定距离内的对)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L70](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L70)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 带磁指数的单标和双标投影上盖

`magnetically-weighted-thermal-projections` · 候选 · 条件性

在齐次 $J$ 格上，$T_i$ 取同类居中热标签，即归一化真键 $Y_{R,e}^J$ 或由截顶磁平方减去格上均值并除以原场热荷所得的 $\widehat W_{R,\rho}$，支撑尺度 $a$ 分别为 $1/R$ 和 $\rho$。令 $K_{ij}=E_J T_iT_j$，$P=P_R$ 为热尺度代价，$v=\max(a,|z_i-z_j|)$。对半径 $l\le1$ 的投影盒 $B$ 和其中的磁指数 $e^{M(A)}$，有 $|E_J[T_i e^{M(A)}\mid B^c]|\le C_fP(l)$，以及 $|E_J[(T_iT_j-K_{ij})e^{M(A)}\mid B^c]|\le C_fP(v)P(l)$。这里 $M(A)$ 为原磁单位下有界复磁表限制在 $A$ 上的读数。

* 条件：使用同类标签的无磁单、双标上盖，包括确定性上盖和协方差上盖，$P_R(s)\le Cs^{-d}$ 及固定倍尺度比较，带缓冲的条件磁指数估计，以及严格余量 $3-\beta-d>0$。
* 范围：逐盒给定外部。标签位于盒中心的小固定比例内，标签支撑半径小于 $l$ 的充分小固定倍，$A$ 为 $B$ 的同心半盒的任意子集。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L29-L38](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L29-L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L48-L57](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L48-L57)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/tile.md#L3-L8](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/tile.md#L3-L8)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 低阶磁荷配准下的联合下盖

`matched-magnetic-charge-joint-lower-bound` · 候选 · 条件性

在固定倍率的共同聚点列上，从两枚真标以 δ 复制一次、再以 1+δ 复制 j 次，最后以强度比一复制。可同时选择真实表，使末次表的真实体窗最优同翻数除以标数及粗层磁单位，与末次复制前的远端微分最优同翻同阶，且至少为 ce^{-Cjδ^{m+1}}。

* 条件：固定 k≥2，X_R⇒X、X_{kR}⇒Y 且 b_{kR}/b_R→λ>0，b_R 为格胞磁密度归一因子的倒数。固定立方内 D^{2h+1}Q_X(0)=ρ^{2h}D^{2h+1}Q_Y(0)，1≤h<m，m≥2、ρ>0。采用标记投影、一次规则复制、二阶矩阵迭代与相应原格工作输入。真实窗与测量立方有正距，并为非零非负光滑紧支。
* 范围：δ↓0，jδ^{m+2}≤c₁，每个有限终深可重选全部半径。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L36](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L36)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/ratio.md#磁荷匹配与表](https://github.com/ACACIA0047/research-atlas-cache/blob/5b023a579fd5527497b10e541a160fcb3ef38695/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/ratio.md#磁荷匹配与表)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 最大磁荷放大率的渐近指数

`maximal-charge-dilation-exponent` · 候选 · 条件性

对实际磁切线 X，令 g_X(r)=√E[X(0)X(re₁)]，Q_X(f)=ℒ_X(e^{X(f)})/E[e^{X(f)}]，其中 ℒ_X(X(f))=∫f。记 A_X(λ)=sup_f Q_X(f_λ)/Q_X(f)，其中 f_λ(x)=λ⁻ᵈ f(x/λ)，上确界取遍非零非负光滑紧支源。对 λ,μ≥1 有 A_X(λμ)≤A_X(λ)A_X(μ)。因此 lim_{t→∞} t⁻¹ log A_X(eᵗ)=inf_{t>0} t⁻¹ log A_X(eᵗ)=lim_{t→∞} t⁻¹ sup_{r>0} log[g_X(r)/g_X(eᵗr)]。

* 条件：使用候选正源放大比比较给出的有界区间上盖。该比较使用原格能量定理、磁响应传递、单面迹和全尺度两点输入。原格能量定理使用正源合并定理的条件输入。分离核收敛可用点核传递。
* 范围：逐枚实际切线、逐种源维度取指数。体源取 d=3，固定平面源取 d=2，g_X 始终来自三维径向核。原文将其与最小饱和放大指数是否相同留作未证。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L55-L62](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L55-L62)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L3-L13](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L3-L13)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L15-L31](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L15-L31)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:05:47+08:00

### 最小饱和磁荷放大率的渐近指数

`minimal-saturated-dilation-exponent` · 候选 · 条件性

对实际磁切线 X，令 g_X(r)=√E[X(0)X(re₁)]，Q_X(f)=ℒ_X(e^{X(f)})/E[e^{X(f)}]，其中 ℒ_X(X(f))=∫f。固定 λ≥1，以 f_λ(x)=λ⁻ᵈ f(x/λ) 放大源，对 Q_X(af_λ) 和 Q_X(af) 分别取 a→∞ 的正源饱和极限。所得放大比在所有非零非负光滑紧支窗形上的下确界与 inf_{r>0} g_X(r)/g_X(λr) 可比。该下确界超乘，因而存在对应的最小渐近指数。

* 条件：使用候选连续磁荷容量比较、正平台窗磁荷尺度估计和全尺度两点输入。连续比较使用原格能量定理、磁响应传递和单面迹。原格能量定理使用正源合并定理的条件输入。分离核收敛可用点核传递。
* 范围：逐枚实际切线，放大比的两端都取无限剂量极限。体源取 d=3，固定平面源取 d=2。两个渐近指数是否相同尚未证，原文说明即使相同也无法由该结果推出全律选择唯一。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L55-L62](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L55-L62)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L3-L13](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L3-L13)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L47-L51](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L47-L51)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:05:47+08:00

### 任意多团非负源的双侧损失估计

`multicluster-merger-loss` · 候选 · 条件性

在三维临界自由 Ising 原格上，对有限多个非负源 h_i，令 a_i=L(h_i) 为各团远端磁荷、x_i 为中心、d_{ijk} 为三中心的最大范数直径。总荷减合并荷 ∑a_i−L(∑h_i) 与 min_{0≤w≤a}[∑(a_i−w_i)+∑_{i,j,k 不全相等}w_iw_jw_k G(⌊d_{ijk}⌋e₁)] 同阶，其中 G 是原格二点。三次和保留恰有两个指标相同的项。

* 条件：使用两团相对合并、同题其他端的相邻环带 (4)–(7) 及同盒合并下盖 (1)。
* 范围：团数、直径与强度可各异，允许全正硬钉。每对中心的距离须至少为两团支撑半径较大者的充分大固定倍数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L45](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L45)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/cluster.md](https://github.com/ACACIA0047/research-atlas-cache/blob/21619913760b4605bc8c68721c88357983ca271d/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/cluster.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 全排名近等列在固定根区间内的根数必趋无穷

`near-equal-rank-sequence-root-count-diverges` · 候选 · 条件性

固定题定模型两条宏观实际切线的正倍数 $(X,Y)$，设正窗全部排名的最坏倒根比 $m(X,Y)=1$、$D_0=m(Y,X)>1$，所比较的 $(U,V)$ 为 $(X,Y)$ 的共同短距极限对（同一正单位，全尺度二点在给定双向比较常数内）。则存在只依赖模型、$D_0$ 与二点可比常数的 $C_*>1$，使对每个 $N$ 有 $\eta_N>0$：对每枚非负非零光滑紧支窗 $f$ 与每个排名 $j$，若 $M_U(sf)$ 在 $0<s\le C_*/\lambda_{j,U}(f)$ 内的根数（计重数）至多 $N$，则 $\lambda_{j,U}(f)/\lambda_{j,V}(f)\le1-\eta_N$，其中 $\lambda_j$ 为第 $j$ 大的正根倒数。因此对任一趋于一的比值列，同一预定根区间内的根数沿整列趋于无穷。

* 条件：沿用 20261211-c4-01-dilation-order 单元 rank/transfer.md (1)–(4) 的全排名短距序，以及本单元 coefficient/count.md（有界根数）、coefficient/threshold.md（单门槛长腿试验）、coefficient/wall.md（弱环带）的候选输入。
* 范围：要求 $(U,V)$ 本身是共同短距极限对，强于有界根数稿的列假设。仍允许反复微观替换给出的非零倒根聚点，没有排除根数无界的逼近，未推出 C。候选推导，未独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/coefficient/single.md#定理](https://github.com/ACACIA0047/research-atlas-cache/blob/5c3f0bba55d7ab2ba07c32971954c1cd817fc3d3/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/coefficient/single.md#定理)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 由负磁荷商得到的宏观有号比较

`negative-quotient-macroscopic-order` · 候选 · 条件性

令 M_Z(w)=E exp(iZ(w))，H_Z(w)=ℒ_Z(sin Z(w))，磁荷规范为 ℒ_Z(Z(f))=∫f。设 J_Z=H_Z/M_Z，k_Z 为将 M_Z+iH_Z 从零连续提升的辐角除以 π、加 1/2 后向下取整所得的有号计数。若存在非负非零光滑紧支小窗 h，在共同短距极限 X₀、Y₀ 下均非根且 k_{X₀}(h)=k_{Y₀}(h)，并有 J_{Y₀}(h)<0，则取 ξ=J_{X₀}(h)/J_{Y₀}(h)，有 k_X(u−ξv)≤k_Y(u−v)，其中 u、v 为非负光滑紧支宏观窗。ξ 也可取所有这种比值的下确界。

* 条件：X、Y 为实际切线的正倍数。对非负非零光滑紧支窗和全部排名取倒根比上确界，有 m(X,Y)=1。沿同一列 l↓0，以 c_l=g_X(l) 为共同单位，X(l·)/c_l→X₀、Y(l·)/c_l→Y₀，两极限非零。至少有一个符合局部计数条件的小窗使 J_{Y₀}(h)<0。
* 范围：比值取自选定的共同短距极限。任取所得比值或取其下确界时，宏观比较均只在两个最终实窗同时非根处读取。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L26-L46](https://github.com/ACACIA0047/research-atlas-cache/blob/514f31c590d56aaae7850e10ba9a0c76950349ad/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L26-L46)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L7-L24](https://github.com/ACACIA0047/research-atlas-cache/blob/514f31c590d56aaae7850e10ba9a0c76950349ad/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L7-L24)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:51:02+08:00

### 按强度平方归一的压降完全单调

`normalized-pressure` · 候选 · 条件性

将压降除以强度平方所得的函数具有完全单调性。

* 条件：采用正场与形状分支的压强稿候选推导。
* 范围：原文所述压降及其强度参数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 参考切线坐标中的一步三次余项

`one-step-cubic-remainder` · 候选 · 条件性

以检出全部边际标量的固定磁读数 F 定坐标 v=T_Q⁻¹((P−Q)F)，其中 T_Q 是参考切线边际态到 F 的线性读出。原格 P 二倍伸缩并重作双窗定标得 P′。对参考切线 Q 的边际态 w，无穷远密度配对满足 A_Q(P′)[w]−A_Q(P)[w]=2π log 2·C_Q(w,v,v)+O(d³)，v 未除以两律距离 d。三阶量有以旧报告为条件、用小格对数差及其一次近似写成的局部公式。

* 条件：参考切线边际重数不变。采用固定模型的一次 Taylor、虚拟一次变分、固定模型二次型、读出变化及三次余项的候选输入。
* 范围：共同局部窗口中的二倍一步变化，使用参考切线自身的三点型和中心化报告。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#原格的二阶变化](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#原格的二阶变化)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 双窗重定标后二倍伸缩的一步二次式

`one-step-quadratic` · 候选 · 条件性

设同一分离双窗归一的 Pᵢ,Qᵢ→X，Pᵢ 为原格或尺度协变切线，Qᵢ 有尺度律。令 dᵢ 为加强局部距离，v∈M_X 为归一割线态，wᵢ∈M_{Qᵢ} 趋于 w。以 A_Q(P)[w] 表 Q 下每单位体积的对数密度差与能量三标量 O_w(∞) 的配对，Pᵢ′ 为 Pᵢ 二倍伸缩后重新双窗定标的同一模型。则 [A_{Qᵢ}(Pᵢ′)[wᵢ]−A_{Qᵢ}(Pᵢ)[wᵢ]]/dᵢ²→2π log 2·C_X(w,v,v)，C_X 是 ∞、0、e₁ 三处的标量三点型。

* 条件：Qᵢ 及共同极限 X 有尺度律。采用无穷远坐标、加强局部范数的共同窗口和场单位接近、选定割线与球面配对、逐格揭示、增益变动、条件对数恒等式及球面投影。原格分支 dᵢ≥tᵢ⁻³，tᵢ 为对数格宽分母，格胞相位在取条件对数差后平均。无穷远态对带尾读数的换序及二次比较的条件旧数据和取极限次序待重点复核。
* 范围：共同窗口内的选定子列及二倍重定标的一步变化。坐标按空间密度与带尾局部读数定义。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/beta/step.md#双窗定标原格的一步二次变化](https://github.com/ACACIA0047/research-atlas-cache/blob/ad73ea9e166f567d0970a673e385ad53c6f56e5d/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/beta/step.md#双窗定标原格的一步二次变化)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 外部真面梯度弱识别和单列块重抽

`outer-sheet-and-block` · 候选 · 条件性

外片时钟给出外部真面梯度消失的局部弱识别。单块探测给出单列横线的块重抽误差。

* 条件：采用外片时钟和单块探测的候选推导。
* 范围：外部识别为弱识别，强紧性尚缺。重抽误差限于一列横线。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 抛物角域与对侧半平面的条件期望界

`parabolic-horn-conditional-expectation` · 候选 · 条件性

在零时面坐标 (x,y) 中，给定 d,T>0，置 P={x>d，y²<Tx}、L={x<−d}、H=1+√(T/d)。以 π 记真面磁迹律，以 X_{P∪L} 记两片上的磁记录。对 P 上实值有界面记录函数 f，令 𝒢(f,f) 为将 f 的支撑向左平移 d/2 后，该读数与其关于 x=0 的镜像读数的乘积期望。若实向量 Z∈L²(π) 对 f 与 L 上实值有界面记录函数 g 的乘积满足 |⟨Z,fg⟩|≤ε√𝒢(f,f)‖g‖₂，则 ‖𝔼[Z∣X_{P∪L}]‖₂≤ε exp(CH)，C 与 X,d,T 无关。

* 条件：乘积配对估计须对所述两片上的实值有界面记录函数 f,g 成立。原文引用 t16w 稿 (6) 作为应用输入，取该稿中 Z_R 的虚部，第二份四分之一圈映射为收缩，ε=C_F R^{−γ}d^{−2m}，并保留该稿对 F、d 及谱参数的条件。
* 范围：允许互换方向或任意减小两片。只在第一侧要求镜像范数，适用范围包括无界的 P 和 L。应用中以相距 δ 的波替换极点波时，δ 只加到最终的条件期望界。给定任意 γ′>0，若 T≤cd(log R)²，可先固定充分小的 c>0，使 exp(CH)=O(R^{γ′})。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/horn.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/c18bbf78dc010c20b3908752b036d3756df3b2e6/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-11-scale-rigidity/horn.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:58:12+08:00

### 一对平行平板上的积分亏损检出二点与四点之差

`parallel-plate-detects-two-four-point-difference` · 候选 · 条件性

对题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）的两条方差一实际切线 $X,Y$，取频集 $E_h(\epsilon)=\{|p_1|,|p_2|<1,\ ||p_3|-h|<\epsilon\}$（带心 $h\in I=[5/4,7/4]$），$l(X,Y;E)$ 为在所有同时平移不变耦合上，两层按各自磁二点谱白化后的归一互谱 $r$ 的积分亏损 $\int_E(1-\Re r)\,dm$ 的下确界（格距极限在前，频带宽度极限在后）。若 $X,Y$ 的二点或四点不同，则存在非空开区间 $J\subset I$ 与 $c,\epsilon_0>0$，使 $l(X,Y;E_h(\epsilon))\ge c\epsilon^3$（$h\in J$，$0<\epsilon<\epsilon_0$）；任一实际切线对白场 $W$ 也如此，并有一致平均下盖 $\inf_X\int_Il(X,W;E_h(\epsilon))dh\ge c_*\epsilon^3$。反之对任意预先固定的带心 $h_0$，若原格满足 $\liminf_{\epsilon\downarrow0}\epsilon^{-3}\limsup_{\min(P,Q)\to\infty}l(P,Q;E_{h_0}(\epsilon))=0$（$P,Q$ 为两正实格距的倒数），则所有实际切线的二点与四点相同，方差归一原格的二、四阶混合矩沿全部正实格距收敛。

* 条件：采用 band/plate.md (2)–(3) 的判别输入：band/four.md (1)–(3) 所用 intertwine/momentum.md (2)、(6) 的动量解析、fisher/carrier.md (4)–(5) 的三窗融合与磁谱比较，以及 band/mesh.md (1) 的原格传递；上游含 20261211-tangent-uniqueness 单元的全尺度泡、正边界臂、一般与翻号偶混合、开壳条件独立、错配屏蔽等候选推导。
* 范围：不用联合熵、后验估计或薄壳耦合上界；只识别二、四阶，不当作完整 C（完整判据需多张共振平板与 07 单元消漂链）。现有上盖为 $O(\epsilon^{2+\delta})$，不足 $o(\epsilon^3)$；平均下盖表明仅对白场分别求平方误差之和无法证明 $o(\epsilon^3)$，下一步须用两份真实非高斯先验的共同信息。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/band/one.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/854e45b690b98ea376f0bd673ee5d648bb04d96c/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/band/one.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/band/README.md#先读判别端](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/band/README.md#先读判别端)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 周期柱零模分离与低动量单粒子带

`periodic-cylinder-low-band` · 候选 · 条件性

三维临界 Ising 周期柱的截面为 C_a×C_b，4≤a≤b。第一正传递能量 m 在零动量处是单根，其他非常数零动量能量至少为 m+c/a。在短轴动量零、长轴允许动量 |p|≤ε/a 的低带，每个动量恰有一枚翻号奇的单根能态，能量至多 m+δ₀/(3a)。同一动量的其余非常数能量大于 m+δ₀/a，带外能量大于 m+δ/a。有限柱低带能量与同动量膜色散之差至多 (C/a)e^{-cb/a}。

* 条件：零模分离使用柱谱平方腿比较及其全部输入。单粒子带另采用任意长宽比零动量分离。
* 范围：周期边界及所列动量和相对第一磁隙的能量范围。常数对长宽比一致。两边同时放大的极限仍待选择。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L31-L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/harnack/zero.md](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/harnack/zero.md)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/harnack/particle.md](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/harnack/particle.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 共面磁矩与交错截断矩的逐边单调性

`planar-moment-monotonicity` · 候选 · 条件性

共面磁点在平面内运动且两两距离均非减时，每个偶阶磁矩及 (−1)^{m−1}κ_{2m} 非增。共面各阶逐边展开的非负项可加强为严格正，含共线分离构形。

* 条件：采用逐边公式、单流删除与虚场，以及严格性所需的有序删图零值传播和避管候选输入。
* 范围：共面分离构形，严格展开也覆盖共线分离构形。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 真格面共同量的体场律历史上盖

`planar-overlap-history-bound` · 候选 · 条件性

固定倍率 k 的归一真格面同翻 I_Π(R,k)≤C exp[−c∫₁^R1_{d(μ_t,μ_{kt})≥δ}dt/t]，μ_t 为方差归一体场律，d 为体场律度量。若倍率 2、3 各有正的该量上极限，则每条实际切线分别具有伸缩律。

* 条件：另用原格历史、平面迹收敛、单面恢复整场及面磁荷短点配对等候选输入。伸缩结论还要求倍率 2、3 的正上极限，原文未证。
* 范围：固定整数倍率和 δ>0，端点是完整三维体场，费用在一枚坐标真格面上计。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L31](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L31)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/plane.md#两边的界](https://github.com/ACACIA0047/research-atlas-cache/blob/2545a696c1ab5fc386a0104c98a2d991c1c55f76/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/plane.md#两边的界)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 真格面同翻比独立耦合多一个正幂

`planar-overlap-power-gain` · 候选 · 条件性

在三维原格的坐标面 R×R 上匹配 i 与 ki。令 I_Π 为完整原站保序耦合的最优面上同翻数除以 R²g_R，g_R 是轴向二点平方根。存在 0<ζ<1/2 使 I_Π≥c_{k,f}(R²g_R²)^{-1/2+ζ}≥c′_{k,f}R^{-(1−a)(1−2ζ)}。独立耦合的归一值为 g_R 量级，因而增益至少为 cR^{2a−1+2(1−a)ζ}。

* 条件：同向非零非负光滑体窗倾斜。采用稀疏表工作输入和基础估计中的原格二点、接线臂上盖及 1/2<a≤b<3/4 的滑动幂。
* 范围：固定整数倍率、正整数 R，只在一枚坐标面计数，端点为完整三维产品律。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L31](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L31)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/plane.md#两边的界](https://github.com/ACACIA0047/research-atlas-cache/blob/2545a696c1ab5fc386a0104c98a2d991c1c55f76/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/plane.md#两边的界)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 单面矩母函数和零强度接缝检验

`plane-mgf-seam-response` · 候选 · 条件性

单面矩母函数的比较无需先取迹下界。线性接缝迹把接缝权检验换成单面的共同移位与二幂倍率二点读数。接缝法向增量给出零强度处的一阶响应。

* 条件：采用单面矩母函数、线性接缝迹及接缝法向增量各自的候选输入。
* 范围：同一格宽或同一实际切线内部的比较。法向增量限零强度一阶。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 正平台窗的饱和磁荷尺度

`plateau-charge-saturation` · 候选 · 条件性

设 ρ 是支于单位球、带有一块正平台的固定非负光滑窗，ρ_r 是其尺度 r 的窗口。对实际磁切线 X，令 g_X(r)=√E[X(0)X(re₁)]，Q_X(f)=ℒ_X(e^{X(f)})/E[e^{X(f)}]，其中 ℒ_X(X(f))=∫f。则对 r>0 有 sup_{t>0} Q_X(tρ_r) ≍ 1/g_X(r)。

* 条件：使用候选连续磁荷容量比较及近重合积分和严格幂界。连续比较使用原格能量定理、磁响应传递、单面迹、全尺度两点输入。原格能量定理使用正源合并定理的条件输入。分离核收敛可用点核传递。
* 范围：固定窗形后改变尺度并对正幅度取上确界，适用于三维体窗和固定平面窗，二点核取原三维径向核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L47-L51](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L47-L51)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L3-L13](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L3-L13)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L15-L31](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L15-L31)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:05:47+08:00

### 正场多标分量计数与逐键单调性

`positive-field-current-count` · 候选 · 条件性

对非负源 h，令 P_Z(h)=log E e^{Z(h)}，L_Z(h)=E_hZ(h)−Var_h Z(h)，B_Z(h)=2P_Z(h)−E_hZ(h)。在有限零场铁磁图把 h 接作鬼键后，取两份增广无源电流并去掉鬼点和鬼边，令 N_{2j} 为带 2j 个鬼边端标的物理并图分量数，则 L_Z(h)=E∑_{j≥2}jN_{2j}。L、B 均随非负源各坐标增加，B 也随每条铁磁键增加。

* 条件：有限图非负鬼边强度。采用正场双流计数、GHS、GKS 与删根式工作输入。
* 范围：多标计数在有限图使用，读数可经自由耗尽延伸。逐键单调比较在同一图上进行。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L58](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L58)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-current.md#有限图上的计数和单调性](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-current.md#有限图上的计数和单调性)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 齐次自由基准的真键实分母有正下界

`positive-homogeneous-thermal-denominator` · 候选 · 条件性

对固定有界支撑和幅度的实热表，令 $S^{Y^J}$ 为齐次 $J$ 下居中归一化真键的加权格和，真键按三方向均分。完全扣除方差后的分母 $E_J\exp\{S^{Y^J}-\tfrac12\operatorname{Var}_J S^{Y^J}\}$ 有统一正下界。

* 条件：基准为零场自由态，移动真键的 GKS 符号不变，跨切面上界只用 $4-2d>0$，小盒重标的上盖只需全方差扣除指数的纯热配对版。重标后小盒背景仍在固定温度窗内。
* 范围：原格列上充分大的 $R$，实表的支撑及幅度固定。允许实表变号和完整方差无界。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L80](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L80)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/positive.md#L1-L10](https://github.com/ACACIA0047/research-atlas-cache/blob/36958900adeace991e50093971d2db2d9061ed46/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/positive.md#L1-L10)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 对角白噪声通道的正磁荷密度

`positive-layer-magnetic-density` · 候选 · 条件性

设 p₀ 是两层独立白噪声加各自场信号的普通密度，m_i 是将第 i 层先验换为归一磁荷所得的有号密度。存在一阶高斯 Sobolev 密度 p_i，满足 div_i*(α_i p_i)=m_i、E_Γp_i(z,W)=1 和 0≤p_i≤Cp₀。空间槽 w 的高斯导数绝对值至多 C√δ[|M_j(w,W)|+(1+|z−w|^{-b_*})p₀(W)]，其中 M_j 是在普通密度中多插第 j 层一枚场的有号密度。另有用各通道强度下的普通密度和带磁荷密度经高斯平滑给出的共同下盖。

* 条件：沿用高斯梯度构造的工作输入，通道为对角，0<α_i≤C√δ，δ 充分小，全尺度磁幂上端 b_*<3/4。
* 范围：密度与导数估计在相应测度下几乎处处成立。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L32](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L32)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/posterior.md#所需密度](https://github.com/ACACIA0047/research-atlas-cache/blob/15387fa6f369f9dddd5e5ac047d435b4d05a8d9b/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/posterior.md#所需密度)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 正源最坏放大率与二点核的比较

`positive-source-dilation-ratio` · 候选 · 条件性

对实际磁切线 X，令 g_X(r)=√E[X(0)X(re₁)]，Q_X(f)=ℒ_X(e^{X(f)})/E[e^{X(f)}]，其中 ℒ_X(X(f))=∫f。对 λ≥1，将源按 f_λ(x)=λ⁻ᵈ f(x/λ) 作保质量放大，则 sup_{f≥0, f≠0} Q_X(f_λ)/Q_X(f) ≍ sup_{r>0} g_X(r)/g_X(λr)。最坏放大率至少为 cλ^α，α>1/2，至多为 Cλ^β，β<3/4。

* 条件：使用原格能量定理、磁响应传递、单面迹、全尺度两点输入及由此得到的候选连续磁荷容量和切线间磁荷比比较。原格能量定理使用正源合并定理的条件输入。分离核收敛可用点核传递。
* 范围：逐枚实际切线成立，适用于所有实倍率 λ≥1。上确界取遍非零非负光滑紧支源，三维体源取 d=3，固定平面源取 d=2，二点核始终为原三维径向核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L15-L31](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L15-L31)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L3-L13](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L3-L13)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L47-L51](https://github.com/ACACIA0047/research-atlas-cache/blob/de8946a238d90b61bea228b103a110f245b7254f/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-rigidity/capacity/continuum.md#L47-L51)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:05:47+08:00

### 校准后在二次时间内的首项损失

`quadratic-time-first-loss` · 候选 · 条件性

从校准二值叶对起，按 δ 复制一次、按 1+δ 复制 j 次。令 η=δ^{m−1}，用 J 表示各层按叶强度归一的双权远端微分同翻量。δ↓0、jδ²→t<∞ 时，可选真实表使 [1−J(1+ηz,1−ηz)]/η→E_z|Z_t|，其中 Z_0=z，dZ_s=√(κZ_s²+ζ/4)dW_s，κ、ζ 分别由三次磁荷张量及首差张量的平方范数给出。

* 条件：固定共同聚点列，磁响应匹配至 2m−1 阶、在 2m+1 阶首差，m≥2。固定 0<θ_X,θ_Y≤1 且 λθ_Y/θ_X=ρ，λ 为原格磁单位比，ρ 为配准比例。采用分层旧表替换、系数、窄区间漂移和窗口读数的候选输入。
* 范围：每个有限终深选实际半径，对 z 的任一固定紧集一致，结论在微分远端单位下。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L20](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L20)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/early.md#公式](https://github.com/ACACIA0047/research-atlas-cache/blob/e05bf6966aaffa1692a12b21e25e34cdeebe5351/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/early.md#公式)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 二次复制时间的双权扩散曲线

`quadratic-time-overlap-semigroup` · 候选 · 条件性

令 T_X,T_Y 为两层负三次磁荷张量，d_X,d_Y 为常窗方差，λ 为磁单位比。定义 v(s)=‖(T_X−e^{2s}T_Y)/(d_X+e^{2s}d_Y)‖²₂/18，dS=√v(S)dW，并置 U(t,s)=E_s exp[−∫₀ᵗv(S_r)dr/8−|S_t−log λ|/2]。由一对真站按 δ 起步、随后 j 次以 1+δ 复制，δ↓0、jδ²→t<∞ 时，双权费用趋于 √(ab)U(t,log(λa/b))，零权处取零。末次常权复制后的真实归一费用由这条曲线按两层局部体窗响应积分。有零点 s_* 时，U(t,log λ) 在 t→∞ 趋于 e^{−|s_*−log λ|}。

* 条件：固定 k≥2 的共同聚点列和测量立方，采用有限时间曲线、反射游走及上游原格工作输入。末次真实费用另用体窗传回工作输入。
* 范围：任一有限二次时间与非负权有界集，终深给定后选实际半径。长期式是所得扩散曲线的时间极限。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L39](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L39)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/semigroup.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/e05bf6966aaffa1692a12b21e25e34cdeebe5351/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/semigroup.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 邻近尺度协变切线的球壳割线极点界

`radial-secant-pole` · 候选 · 条件性

对 Xᵢ,Yᵢ→Z 两列尺度协变的实际磁切线，令 G_X(z)=∑_{n≥1}z^{n−1}E_X[A₀Bₙ]，球壳按各自磁维数伸缩，径向步长 L=4，A、B 是分别取翻号偶及正交群平均的壳内分离磁窗乘积。以局部两律距离 dᵢ 归一的 (G_{Xᵢ}−G_{Yᵢ})/dᵢ 在 Z 的径向谱极点以外局部一致有界。若 Z 的径向能量三偶标量重数局部最小，子列极限在 e^{3L} 至多有一阶极点。

* 条件：采用两律局部范数或加强范数、固定盒报告观测精度、有限域归一密度差紧性、球壳传递和三壳条件协方差残差。单极点结论另需重数局部最小。
* 范围：共同极限附近选定的两列实际切线及子列极限，壳内分离固定测试。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#邻近切线的谱比较](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#邻近切线的谱比较)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 径向谱带上的每个位置与跳跃尺度对都占用排名

`rank-count-by-position-and-scale` · 候选 · 条件性

沿中央标记数 $N_b=n\to\infty$ 的条件列，记 $d_b$ 为标记法向量，$\lambda_j(f)$ 为原表正倒根，$t=d_b/n$，$r_1=\infty,\ r_j=t\lambda_j(f)/(1-\lambda_j(f))$。在中央闭盒内取位置与跳跃尺度联合谱 $\zeta$，要求边界无极限法向质量。对 $0<L<H<\infty$，若 $k$ 为支撑中第二坐标落在 $(L,H)$ 的不同位置和尺度对数，则 $\liminf_n\#\{j\ge2:L<r_j<H\}\ge(k-1)_+$。

* 条件：使用径向谱带、独立增量和重新补根的候选结论。
* 范围：同一位置的不同尺度分别计数。只给必要的根数下界，原表仍可有未被位置谱看到的根。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/projection/seats.md#L3-L25](https://github.com/ACACIA0047/research-atlas-cache/blob/779a6f6444052672c6c2ebaf206e0b9a34512e02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/projection/seats.md#L3-L25)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-14T00:26:51+08:00

### 同向与反向接触的红蓝边正权展开

`red-blue-contact-expansion` · 候选

在三维零场临界最近邻 Ising 的有限对称自由盒中，沿 x₂=1/2 折叠，令 τ_x=σ_x、D_x=σ_xσ_{θx}。内边的空、红、蓝三项来自 1+𝟙_{D_x=D_y}[cosh(2β_c)−1+sinh(2β_c)τ_xτ_y]。穿镜边权为 e^{−β_c}[1+(e^{2β_c}−1)𝟙_{D_x=+1}]，第二项接到正号鬼点。图权取所选项的系数乘积，乘以 2 的无鬼点连通分量数次幂，分量按红、蓝及鬼边的并集计。置 a=0、b=e₁、c=n(e₁+e₃)、d=c+e₁。令 W_{ac|bd}、W_{ad|bc} 为蓝边奇集是 {a,b,c,d}，且各对标记处在两个不同分量中的相应权和，W_∅ 为蓝边奇集为空且分划不限的权和。两条底边接触同一对折叠异色 FK 簇的同向、反向概率分别满足 4p₊=2W_{ac|bd}/W_∅、4p₋=2W_{ad|bc}/W_∅。

* 范围：有限对称自由盒内的精确正权展开，两种图表示有相同的局部符号矩。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L23-L33](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L23-L33)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:42:17+08:00

### 变基数表的反射游走同翻上盖

`reflected-walk-variable-growth-cost` · 候选 · 条件性

在固定倍率异律聚点对上，从单站开始逐层按规则中心以 q_i=1+δ_i 复制。若有限磁荷辨认阶为 m，则每个终深 j 可选实际表，使真实体窗同翻数除以标数和粗层磁单位至多 C exp(−c∑_{i≤j}δ_i^{2m})。两点已不同时可取 m=1。对 δ_i=(log(i+e²))^{-1} 或 δ_i=i^{-γ}/2、0<γ≤1/2 的 m=1 情形，加入单层速度下盖后，同表有指数阶 ∑δ_i² 的两向界。

* 条件：采用相邻合并及其候选输入，两切线不同且磁单位比有正极限，体窗与测量立方有正距。0<δ_i≤1、δ_i↓0，且 δ_{i+⌈4δ_i^{-2m}⌉}≥c₁δ_i 对充分大 i 成立。两向界另用单层速度的 Fisher 下盖输入。
* 范围：固定整数倍率和选定聚点列，每个有限终深可重选实际尺度。费用在所构造的表上计数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L48](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L48)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/walk.md#结论与层级](https://github.com/ACACIA0047/research-atlas-cache/blob/5b023a579fd5527497b10e541a160fcb3ef38695/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/walk.md#结论与层级)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 接触比例的正幂精度不足以完成比较

`relative-contact-bias-obstruction` · 已排除的路线 · 候选 · 条件性

在三维最近邻、单位耦合、零场的临界无限体积自由态中，比较 x₂=1/2 键镜折叠下两条 e₁ 底边接触同一对异色 FK 簇的同向与反向概率。以两种概率之和为分母的绝对相对偏差即使按 n^{−(4α−2)+o(1)} 衰减，α>1/2，这份精度仍不足以得到完整 Comparator C 所需的斜向比较。改用第三轴位移 ne₃ 也有同样的正幂余量，而该方向的同向与反向概率之差为 n^{−6+o(1)}，在应力单位下有正下界，完整 Comparator C 成立时仍如此。

* 条件：保留原文所列热与剪切候选前提，包括热键 (1),(9)、差分去窗、滑动磁幂 (1)、双端热量 (1)–(2)、热上盖 (1)–(3)、热单位 (1)–(2)、热插入 (1)，以及斜向方格稿 (3)–(4) 所用的固定倍率传播、轴向守恒与回归的候选前提。
* 范围：障碍针对以接触总量为分母的这份相对误差估计。应力单位的正下界是第三轴配对的结论。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L61-L71](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L61-L71)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/face.md#四十五度](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/face.md#四十五度)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:42:17+08:00

### 正源反复微观替换使所有固定排名倒根平方同步平移

`repeated-micro-replacement-reciprocal-root-shift` · 候选 · 条件性

设 $X,Y$ 为题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）两条实际切线的正倍数，沿同一列 $r\downarrow0$ 以 $c_r=\sqrt{K_X(r)}$ 归一后 $X(r\cdot)/c_r\Rightarrow U$、$Y(r\cdot)/c_r\Rightarrow V$（均非零）。对固定非负光滑紧支概率窗 $p$，远端磁荷展开为 $Q_W(sp)=s-A_Ws^3+B_Ws^5+O(s^7)$（$W=U,V$，$A_W>0$ 为共同短距极限的三次损失）。对另一枚非零非负光滑紧支窗 $g$ 与 $L>0$，存在共同的非负光滑紧支窗列 $g_n$（质量等于 $|g|$，支撑在 $\operatorname{supp}g$ 的趋零邻域，弱收敛到 $g\,dx$），对 $(Z,W)=(X,U),(Y,V)$ 同时有 $Q_Z(sg_n)\to Q_Z(sg/\sqrt{1+2A_WLs^2})$（$s\ge0$）与全部排名的正根倒数 $\lambda_{j,Z}(g_n)^2\to\lambda_{j,Z}(g)^2+2A_WL$；即有效实剂量为 $s/\sqrt{1+2LA_Ws^2}$，所有固定次倒根幂和可发散，无需回返。这类窗族说明单靠某一固定阶能量有界的分解不够。

* 条件：用 20261211-scale-rigidity 单元 zero/ultraviolet.md (5) 的短距阵列与 capacity/envelope.md (4) 的实轴复合、20261211-ising-kac-fold 单元 extremal/capacity.md (4)–(7) 的小胞替换、20261211-c4-01-dilation-order 单元 rank/transfer.md (6)–(8) 的有号传递，以及本单元 polar/variation.md (2)、limit.md (2) 所列同题候选前提。
* 范围：不要求二点先是纯幂；没有证明这些窗实现了全排名的最坏比。另给失控的明确构造、五次项的对数改正与硬端二次速度障碍。新增步骤作者端独立重读。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/cascade.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/792f2b43a607e66027f98f5f9d2bf6f9dc1ce93a/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/cascade.md#结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 连续配平时钟的停时共同量下盖

`response-balanced-two-layer-clock` · 候选 · 条件性

有限两层铁磁图共享公平鬼符号 S。对不交活动对 x_i,y_i，按后验响应 a_i=E_t[Sx_i]、b_i=E_t[Sy_i] 取 r_i=√(b_i/a_i)，报告漂移 r_ix_i−r_i^{-1}y_i。报告与 S 独立，活动期内后验竖键以单位速率增加。以累计 ∫r_i²dt、∫r_i^{-2}dt 任一达到预算 M 或到终时 T 停止。用终点响应分别加权的 P_i,Q_i 下，a_i(0)E_{P_i}∫r_i²dt=b_i(0)E_{Q_i}τ_i，且有对调式。加权停时平均的正下盖可转为同时翻号的正下盖，并保持两端最初的两层产品律。

* 条件：每对匹配不交，所测站有严格正的鬼键，停时共同量估计用到匹配站入射键强度上界。固定倍率原格应用采用网格、正磁窗和单站响应工作输入，还须证明固定预算停时的空间平均沿一列有正上极限。
* 范围：有限图精确保留端点边际。固定倍率应用沿所选粗格列，尚需对侧观测预算控制。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L56](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L56)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-clock.md#停止以前累积的竖键](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-clock.md#停止以前累积的竖键)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 同一格距上两份有界减键权的三项等价

`same-mesh-seam-comparison` · 候选 · 条件性

在同一格距比较两张临界零场自由格图，接缝外相同，接缝键为 β_c−λ_Rw^a_{R,i}/R²，0≤w^a_{R,i}≤B，λ_R 为共同热单位且与 1/p_R 可比。以下三项等价：两权差局部弱趋零，开上半空间所有固定分离二点窗的归一读数差趋零，远离接缝的双侧紧集内全部原格图样的概率比一致趋一。

* 条件：采用整面极限、局部首项、共同热单位、单样本识别的候选输入。
* 范围：两模型在同一格距使用同一磁单位及热单位。允许有界权任意振荡，两权无需有序。二点窗可限非负且支撑分离。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/magnetic/weak.md#同一格距上两份任意有界减键权的完整比较](https://github.com/ACACIA0047/research-atlas-cache/blob/2b688e5583dc2e29fa21feb3eb9b705659152adb/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/choice/magnetic/weak.md#同一格距上两份任意有界减键权的完整比较)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 整面减键的磁迹消失窗口

`seam-trace-threshold` · 候选 · 条件性

将三维临界零场原格一张整面的跨面键从 β_c 改为 β_c+u_R，−β_c≤u_R≤0。保持原磁单位，一枚正平面窗的方差趋零，当且仅当 |u_R|R²p_R→∞，p_R 为从单位尺度到 R 的全格热传递。

* 条件：采用磁迹窗口及全格热传递的候选推导。弱接缝与有序图的远图样、有号磁窗比较分别采用对应输入。
* 范围：整面同幅减键，原磁单位下的一枚正窗。两侧全部预测独立及固定降幅下体律分离尚开放。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#其它跨尺度比较](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#其它跨尺度比较)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 边际割线的四点有限部分约束

`secant-four-point` · 候选 · 条件性

令 M_X 为尺度协变实际磁切线 X 的能量三偶标量空间，K_X 为其三点型第一槽的核。当 dim M_X、dim K_X 均局部常数时，趋向 X 的任一非零割线方向 v 属于 K_X，并对 p,q∈K_X、u∈M_X 有 FP∫⟨O_v(z)O_p(x₁)O_q(x₂)O_u(x₃)⟩_X d³z=0。

* 条件：相比较的实际切线均具尺度律，采用多球预解式、同时留数和四点有限部分的候选推导。两项重数均须局部常数。
* 范围：邻近尺度协变实际切线的割线方向。有限部分在三个互异固定外点各自作球挖孔。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三点型退化后的检验](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三点型退化后的检验)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 分段报告传回允许逐胞先聚合

`segmented-report-to-spin-transfer` · 候选 · 条件性

有限铁磁图的两层有序端点中，以非负边权二部图定义翻号容量的最优配对 F。同一物理胞内完全配对、边权相同时，F 可先分别求两层容量和再取小者。令 J 为原站保序最优值，K_T 为精度 T 的独立高斯报告保序最优值，K_T^Φ 为改用 Φ′(s)=sech⁴(L+|s|)/8 的有界报告最优值，A 为边权加权初始响应。则 c_{L,T}J≤K_T^Φ≤J≤K_T≤A，且 K_T>0 时 J≥(TK_T/8)sech⁴(L+T+√(2T log(4A/K_T)))。

* 条件：每端两层产品律，同一层两端键相同、实场逐站有序。每站至多读一次。每个读标的全部入射耦合和加两端原场绝对值较大者至多 L。使用两站保序耦合公式。
* 范围：有限图和有限读标边际。固定 L,T 时，普通报告与原站归一最优值的正下界、趋零及对数衰减首阶一致。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L38](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/segment.md#普通报告与有界读数](https://github.com/ACACIA0047/research-atlas-cache/blob/e86b4b5c86b9a7ef2eb59bdaeba7764fde36ed91/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/segment.md#普通报告与有界读数)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 分层旧表使高斯输入矩阵从起点正定

`separate-layer-gaussian-replacement` · 候选 · 条件性

一次规则复制的高斯替换可用两层各自完整的旧叶表作为试验输入，最终允许函数仍只读每标两层叶之和。按原站远端磁荷的两个分数 F_X,F_Y 构造的 Gram 矩阵为 diag(EF_X²,EF_Y²)。单对叶时即为 diag(θ_X²,θ_Y²)，其中 θ_i 是相应叶的条件均值强度。两份归一磁荷给单对叶的初始双权费用 min(a,b)。

* 条件：采用一次复制与逐槽投影的候选前提，各层独立，叶给定两格后独立且固定 0<θ_X,θ_Y≤1。
* 范围：用于高斯替换的中间观测和最终和表费用，允许 θ_i=1 的真站。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L40](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L40)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/separate.md#证明中增加的资料](https://github.com/ACACIA0047/research-atlas-cache/blob/e05bf6966aaffa1692a12b21e25e34cdeebe5351/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/separate.md#证明中增加的资料)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 共同短距极限的磁荷商次序与负值界

`short-distance-quotient-order` · 候选 · 条件性

记 J_Z(h)=ℒ_Z(sin Z(h))/E exp(iZ(h))，磁荷规范为 ℒ_Z(Z(f))=∫f。有号计数 k_Z(h) 由 E exp(iZ(h))+iℒ_Z(sin Z(h)) 从零连续提升的辐角除以 π、加 1/2 后向下取整。对共同短距极限 X₀、Y₀，取在两场下均非根且 k_{X₀}(h)=k_{Y₀}(h) 的非负非零光滑紧支小窗 h。写 a=J_{X₀}(h)、b=J_{Y₀}(h)，则 a≤b。若 b<0，反向全部排名的最优倒根比 D=m(Y,X) 有限，且 a≤Db。即使负的 b 接近零，该界仍无加性损失。

* 条件：X、Y 为实际切线的正倍数，m(X,Y)=1，其中 m 是对非负非零光滑紧支窗和全部排名取倒根比上确界。沿同一列 l↓0，以 c_l=g_X(l) 为共同单位，X(l·)/c_l→X₀、Y(l·)/c_l→Y₀，两极限非零。
* 范围：适用于选定共同短距子列中的同时非根、局部有号计数相等的小窗。乘法界和 D 有限的结论要求 b<0。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L26-L46](https://github.com/ACACIA0047/research-atlas-cache/blob/514f31c590d56aaae7850e10ba9a0c76950349ad/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L26-L46)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L7-L24](https://github.com/ACACIA0047/research-atlas-cache/blob/514f31c590d56aaae7850e10ba9a0c76950349ad/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L7-L24)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:51:02+08:00

### 扣除相同局部根数后的有号比较

`signed-count-transfer` · 候选 · 条件性

令 M_Z(w)=E exp(iZ(w))，H_Z(w)=ℒ_Z(sin Z(w))，磁荷规范为 ℒ_Z(Z(f))=∫f。对非根实窗定义 J_Z(w)=H_Z(w)/M_Z(w) 及 k_Z(w)=⌊arg(M_Z(w)+iH_Z(w))/π+1/2⌋，辐角从零连续提升。取有限多个非负非零光滑紧支小窗 h_j，若它们在共同短距极限 X₀、Y₀ 下均非根，且逐个满足 k_{X₀}(h_j)=k_{Y₀}(h_j)，则任取非负光滑紧支宏观窗 v_j，有 k_X(∑_j J_{X₀}(h_j)v_j)≤k_Y(∑_j J_{Y₀}(h_j)v_j)。两边还可各加入同一非负光滑紧支窗。

* 条件：X、Y 为实际切线的正倍数。对非负非零光滑紧支窗和全部排名取倒根比上确界，有 m(X,Y)=1。沿同一列 l↓0，以 c_l=g_X(l) 为共同单位，X(l·)/c_l→X₀、Y(l·)/c_l→Y₀，两极限非零。
* 范围：依赖选定的共同短距子列。每个小窗必须同时非根且局部有号计数相等，所得两个宏观实窗也必须同时非根。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L26-L46](https://github.com/ACACIA0047/research-atlas-cache/blob/514f31c590d56aaae7850e10ba9a0c76950349ad/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L26-L46)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L7-L24](https://github.com/ACACIA0047/research-atlas-cache/blob/514f31c590d56aaae7850e10ba9a0c76950349ad/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L7-L24)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:51:02+08:00

### 等距有号实源的二次单位误差

`signed-equidistant-replica-error` · 候选 · 条件性

对统一正紧单位下的三维临界 Ising 实际切线 Z，将 N 个振幅一致有界、支撑在固定大小盒内的实源 f_i 等距放在长度 L 的轴向线段上，间距大于支撑直径的固定倍数。合并磁荷与各磁荷之和的差的绝对值至多 C N³K_Z(Le₁)，其中 K_Z 是零场二点。因而以 ρ=N max_Z√K_Z(Le₁) 计，等距复制的每份误差至多 O(ρ²)。

* 条件：沿用轴向复制的场单位和布置，采用同题其他端的双流删根 (2) 与零场四点上盖 (1)，均为候选输入。
* 范围：等距、有限振幅、固定大小支撑。一般有号源给误差上界。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L45](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L45)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/replica.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/9fb3873dce65b554880b132d646fe250d3c53502/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/replica.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 整体单轴实压强凸性不能直接给出逐根排序

`single-axis-pressure-convexity-not-root-order` · 已排除的路线 · 候选 · 条件性

本单元 band/axis.md (1) 证明：对题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）任一实际切线 $X$ 与三维实 Schwartz 窗 $f$，沿任选一轴作时间的伸缩 $B_X(s,f)=\sqrt s\,\Lambda_X(f(x,\sqrt s\,t))$（$\Lambda_X(f)=\log Ee^{X(f)}$）在 $(s,f)$ 上联合凸且关于 $s$ 非增，允许任意符号的时变面源。但由这种整体实压强凸性直接推出单个 Lee–Yang 根的排序是被排除的路线：在二态两脉冲例中，相关 $r=e^{-T}$ 时第二根 $\pi-\arctan(r^{-1/2})$ 的对数层距响应为 $T\sqrt r$ 阶，而固定剂量实压强的响应只有 $Tr$ 阶，两个根的一阶响应可以相互抵消。故用整体实压强控制单个根须另证估计。

* 条件：band/axis.md (1) 采用 20261211-tangent-uniqueness 单元 fk/sharp.md 的锐时间面分隔与半群候选输入（只用强连续可逆保正 Markov 半群）。二态反例来自 20261211-c4-01-dilation-order 单元 rank/band.md 的实际场两胞计算，本单元在交流页接受并核对其量级。
* 范围：排除的是“由整体实压强凸性直接推出逐根序”的推理，不排除另行证明的单根估计。(1) 也不把正实外场的比较改成符号确定的磁化率比较，三轴分开的联合凸性未给三轴同时变动时的凸性。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/FORUM.md#2026-12-12-0010-pst-讨论收束](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/FORUM.md#2026-12-12-0010-pst-讨论收束)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/band/axis.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/9bae0020e32b15927bd59880d020122a9affbecf/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/band/axis.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/band/axis.md#回到磁面](https://github.com/ACACIA0047/research-atlas-cache/blob/9bae0020e32b15927bd59880d020122a9affbecf/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/band/axis.md#回到磁面)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 单端条件均值独立使共同质量消失

`single-end-independence-obstruction` · 已排除的路线 · 候选 · 条件性

在一条方差归一实际磁切线的两端 Y^± 上，设 K=Y^+−Y^- 为正测度。对任意共同抽样的非负测度 H，若它给定 Y^+ 或 Y^- 任一端的条件均值测度等于无条件均值，则单位盒二幂剖分上的 E∑_B min(H(B),K(B))≤Cρ^δ，ρ 为胞边长。只把一层上端和另一层下端配对的区间热浴具有所需独立性，因此这样的单方向时钟无法保留共同子测度，即使同网格同磁源。

* 条件：两端在扩大的固定盒上的参考切线密度二范数、以及 H 在单位盒的期望质量均有统一上盖。采用固定倍率平滑、凸探针及相对混合的工作输入；热浴应用取区间独立平衡初值或时齐耦合的平衡态。
* 范围：每条实际切线、固定单位盒及二幂剖分，两种端点条件分别足够。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L57](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L57)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-contact.md#盒内质量的接收条件](https://github.com/ACACIA0047/research-atlas-cache/blob/6cb89dfb6cdba7ff9fb1272be88afdc3b0ad9b5d/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/dynamics-contact.md#盒内质量的接收条件)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 单一先验内的报告替换、零动量缺口与近饱和不能当作跨格距唯一性

`single-prior-results-not-cross-lattice-uniqueness` · 已排除的路线 · 候选

以下本单元结果都只在单一先验切线内部成立或只给定性正量，不能当作 Comparator C 所需的跨格距唯一性：单一先验下的格边报告替换（posterior.md）、零动量后验 Fisher 信息的严格缺口（zero.md：$\delta\le tb_X(t)\le1-\delta$ 只说明比例严格在零与一之间，未知是否趋于唯一常数）、正跨层磁相关（intertwine/realize.md）、收缩频带或球壳上的近饱和耦合（intertwine/THIRD.md、intertwine/FOURTH.md，近饱和频集体积下盖仍随容差趋零）。较早稿中的一般线性修正下界已由体积稿（seam/volume.md）加强。

* 范围：这是交接页的失效与限制提醒，不否定这些结果本身。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/HANDOFF.md#失效与限制](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/HANDOFF.md#失效与限制)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 单热标附近加入磁指数的代价

`single-tag-nearby-magnetic-cost` · 候选 · 条件性

在齐次 $J$ 格上，给定半径 $l$ 的投影盒 $B$ 外部，在居中的归一化真键或归一化截顶磁平方单标的指数加权条件均值中，加入标中心半径 $w$ 内的全部磁指数，改变量至多 $C_f\sum_{s\lesssim w}P_R(s)s^{3-\beta}\le C'_f w^{3-\beta-d}$，其中 $s$ 为二幂壳尺度。允许已有支在更外层的磁指数。

* 条件：使用无磁单标投影上盖 $CP_R(s)$、最内层确定性上盖 $CP_R(a)$、带缓冲的条件磁指数估计、$P_R(s)\le Cs^{-d}$ 与 $3-\beta-d>0$。
* 范围：单热标，$a$ 为标签支撑尺度，$w\gtrsim a$ 且 $w\le l/2$。小壳在外条件盒中留有缓冲。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L40-L46](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L40-L46)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L29-L38](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L29-L38)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 格站与格胞方差归一换算

`site-cell-normalization` · 候选 · 条件性

在三维最近邻临界零场无限格自由态中，固定正高斯窗 ψ，令 M_R(f)=∑_z f(z/R)σ_z。格站场 M_R(f)/√Var M_R(ψ) 与格胞场 ∫f(x)u_Rσ_{⌊Rx⌋}dx 用同一窗各自归一到方差一。u_R 与 G(⌊R⌋e₁)^{-1/2} 一致可比，每个 Schwartz 窗上的两种读数的均方根差为 O_f(R^{-1})。

* 条件：采用原格比较中的全尺度二点比较与方差估计。
* 范围：任意趋于无穷的正实 R。格站和格胞的比较针对固定 Schwartz 窗。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L16](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L16)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/mesh.md#允许任意大的整数倍率](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/mesh.md#允许任意大的整数倍率)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 小剂量比下任意两条切线的相位比较与加鬼首根精确最坏比

`small-dose-ratio-phase-ghost-root-comparison` · 候选 · 条件性

对题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）任意两条实际磁切线的正倍数 $X,Y$，设 $k=\sup_rK_X(r)/K_Y(r)$ 与 $l=\sup_rK_Y(r)/K_X(r)$ 有限，$h,v$ 为非负光滑紧支体窗，$F^h$ 为加一枚键取 $h$ 的自由鬼点后在原空间读 $v$ 的首根倒数，$\phi(h,v)=\arg Ee^{X(h)+iX(v)}$ 从虚部零连续提升。存在模型常数 $\delta>0$，当 $t>0$、$kl^2t^2\le\delta$ 时：$F^{th}_Y(v)<1\Rightarrow F^h_X(tv/k)<1$ 且 $\phi_X(h,tv/k)\le\phi_Y(th,v)$；特别 $\sup_{h,v\ne0}F^h_X(v)/F^{th}_Y(v)=k/t$。小量条件不限制 $h$ 的大小与形状，也不限制 $v$ 与 $Y$ 侧首根的距离；同一切线与其固定倍率伸缩自动满足两个有限性；无需共同伸缩回返。

* 条件：在本单元 envelope.md（变分稿）、limit.md（首根比较）、growth.md（四点与虚增强）所列实际切线条件下，使用 mixture.md 的逐键混合式、axis.md 的两轴调和提升与 deform/modulus.md 的实场模序；cross.md 给全混合 Taylor 估计。
* 范围：仍只在小剂量比区间，不足以比较同单位下的两条切线。20261211-c4-01-dilation-order 单元 angle/contact.md 的同一相位比较另含外乘系数 $\lambda$，两式不可直接等同。四稿新增步骤作者端独立重读，未外审。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/dosage.md#定理](https://github.com/ACACIA0047/research-atlas-cache/blob/53cdd9c194c5bb26b1ac50f7caee8125161cd979/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/dosage.md#定理)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 已读稀疏表向新一批自旋传递响应

`sparse-batch-response-transfer` · 候选 · 条件性

在单位盒的 N=R³ 个粗标用同一组独立均匀标签生成嵌套的概率 p、q 抽样表。令 J_p=E J(A_p)/(pNg_R)，其中 J 为最优同翻数，g_R 为轴向二点平方根。对任一已读表的保序计划 π，有 qJ_q≥pJ_p(π)+(q-p)[cW_p(r;π)-C(qχ_r)²]。W_p 是在未读站分别把半径 r 内各层旧翻号用本层零场二点加权、再取两层较小值并按 Ng_R 归一的和。若只保留同站旧翻号，正项可取 cpχ_rJ_p，其中 χ_r 为半径 r 的易感率量级。

* 条件：采用任意强度稀疏表与旧钉局部传回的工作输入。固定整数倍率及非负非零光滑紧支体窗，两层各按自身规范作同向 ±f 倾斜。
* 范围：0<p<q≤1，1≤r≤R/K，K 固定充分大。旧计划可依赖已读表，先于后续标签抽样选定。结论对抽样和耦合取平均。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L11](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L11)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/batch.md#传递整个邻域的响应](https://github.com/ACACIA0047/research-atlas-cache/blob/615574e7729eb99e270be5381fb3e63be2e7a238/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/batch.md#传递整个邻域的响应)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 有限二分能量正源的严格倒根序

`strict-regularized-root-order` · 候选 · 条件性

对任一对共同非零短距极限 X₀、Y₀，取非零正 Radon 测度 ν，固定偶数 p≥4，且两场的二分能量 E_{p,Z}(ν)=∑_j∑_{Q∈𝒟_j}(g_Z(2^j)ν(Q))^p 均有限，其中 𝒟_j 是边长 2^j 的二分立方体层，g_Z 是二点核的正平方根。对光滑截断窗 u，将场 Z 的特征函数 M_Z(tu) 乘以 exp(∑_{1≤i≤p/2}t^{2i}[s^{2i}](−log M_Z(su)))，先截断 ν 再磨光，取局部一致极限得到 ν 的正则化配分。以其第 k 个正根的倒数为 λ_{k,Z}(ν)，则每个 k≥1 都有 λ_{k,X₀}(ν)<λ_{k,Y₀}(ν)。

* 条件：宏观场对 X、Y 是实际切线的正倍数，满足短距代换的设定，m(X,Y)=1、D=m(Y,X)>1。m 是对非负非零光滑紧支窗和全部排名取倒根比上确界。X₀、Y₀ 沿同一列 l↓0 以 c_l=g_X(l) 为共同单位取得。ν 为非零正 Radon 测度，某个固定偶数 p≥4 使 E_{p,X₀}(ν)、E_{p,Y₀}(ν) 均有限。
* 范围：适用于任一对按上述共同单位取得的非零短距极限。源允许无穷方差及无穷总质量。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/annulus.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/8c96905c2692d4ce85985ae06188fd838d78edbd/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/annulus.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L7-L24](https://github.com/ACACIA0047/research-atlas-cache/blob/514f31c590d56aaae7850e10ba9a0c76950349ad/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/rank/transfer.md#L7-L24)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/canonical.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/8c96905c2692d4ce85985ae06188fd838d78edbd/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/canonical.md#陈述)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/power.md#记号与结论](https://github.com/ACACIA0047/research-atlas-cache/blob/8c96905c2692d4ce85985ae06188fd838d78edbd/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/power.md#记号与结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/trial.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/8c96905c2692d4ce85985ae06188fd838d78edbd/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/terminal/trial.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:51:02+08:00

### 非负窗首根倒数与三点能量、磁荷三次项双向可比及跨切线最坏比

`tangent-first-root-three-point-energy-two-sided` · 候选 · 条件性

对题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）任一实际磁切线 $X$（可乘正常数），体窗（$d=3$）或固定平面窗（$d=2$）上的非零非负光滑紧支窗 $f$，令 $K_X(r)=E[X(0)X(re_1)]$，$g_X=\sqrt{K_X}$，$F_X(f)$ 为 $Ee^{itX(f)}$ 首个正零点的倒数，$B_X(f)^2=\sup_{0\ne h\le f}\iiint K_X(\operatorname{diam}\{x,y,z\})h(x)h(y)h(z)/\int h$，$P_X(f)=-[t^3]Q_X(tf)$（$Q_X$ 为远端磁荷，一次导数为 $\int f$）。则 $F_X(f)\asymp B_X(f)\asymp\sup_{0\ne h\le f}\sqrt{P_X(h)/\int h}$；$d=3$ 时还与硬钉磁荷容量形式 $\sup_D\int_Df/C_X(D)$ 可比。对任两条实际切线 $X,Y$ 与全部窗，$\sup_fF_X(f)/F_Y(f)\asymp\sup_{r>0}g_X(r)/g_Y(r)$（两边可同为无穷），常数不依赖切线、窗、场单位与伸缩倍率。特别同一切线与其空间放大 $\lambda$ 比较时，最坏首根比与 $\sup_rg_X(\lambda r)/g_X(r)$ 可比，体窗在 $\lambda\ge1$ 有 $C\lambda^{-a}$ 上盖。

* 条件：使用 20261211-tangent-uniqueness 单元 rigidity/upper.md 的全尺度滑动幂（$1/2<a\le b<3/4$）与 REFERENCE.md 基础估计清单、transport/charge.md 的远端磁荷与三标远端；20261211-scale-rigidity 单元 capacity/dual.md (1)、(4) 的对偶稿；以及本单元有限图稿 radius.md (2)。
* 范围：双向比较有常数损失：尚不能把常数改为一，或把最坏首根比换成逐个局部的精确比值；对有号窗用绝对值给出的无零域常有严重损失。未证 C。作者端子任务独立只读核对了有限图逐阶归纳与切线条件衔接，未重证上游全尺度幂、三标远端、面迹与磁荷传递。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/limit.md#符号与结论](https://github.com/ACACIA0047/research-atlas-cache/blob/5cbf6f7545429d7420f6ce2da468d4e0ddbf3122/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/limit.md#符号与结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/limit.md#适用范围与缺口](https://github.com/ACACIA0047/research-atlas-cache/blob/5cbf6f7545429d7420f6ce2da468d4e0ddbf3122/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/limit.md#适用范围与缺口)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 末次复制的真实体窗费用积分

`terminal-volume-tilt-cost` · 候选 · 条件性

固定旧表 E 并作末次规则复制得 E′。两层实际切线的 ±f 倾斜平均差在测量立方拉回坐标中有有界非负连续密度 D_X,D_Y。令 λ 为两层原格磁单位比，h 为末次高斯通道矩阵的平方范数，则真实同翻 2J_f(E′)/(M′b_R) 与 ∫J_E(D_X(z),λD_Y(z))dz 的绝对差之上极限至多 C√h，其中 M′ 是新表标数，b_R 是粗层磁单位，J_E 是旧表按原自旋单位的双权远端微分费用。

* 条件：采用一次规则复制及其上游工作输入。固定倍率共同极限，λ>0，体窗非零非负光滑紧支并与实际测量立方有正距，通道强度 h≤h₀ 充分小。
* 范围：固定有限旧表及本步参数后取新半径极限，常数可依赖聚点、倍率、体窗和立方。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L43](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L43)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/terminal.md#从任意固定旧表开始](https://github.com/ACACIA0047/research-atlas-cache/blob/b4a63d966daf4c7e352bcdccebfdc6fc863187b4/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/terminal.md#从任意固定旧表开始)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 磁荷梯度次项读取热荷

`thermal-charge-from-gradient` · 候选 · 条件性

对一条三维临界自由 Ising 磁切线 Z，令 Q_Z 为远端磁荷、ℒ_Z 为远端线性磁泛函、K_Z(r) 为轴向二点。固定非负光滑紧支概率窗 φ，令 φ_r=φ(·−re₁)，T_Z(r)=ℒ_Z((Z(φ)²−EZ(φ)²)Z(φ_r))。T_Z(r) 对充分大 r 为正。以 φ 的平方作热单位，实 Schwartz 源 f 的热荷为 H_Z(f)=lim_{r→∞}[DQ_Z(f)[φ_r]−1+Q_Z(f)²K_Z(r)]/T_Z(r)。

* 条件：使用孤立远腿、热秩一及同题另一端的多盒公式 (2)。
* 范围：逐条实际切线及其任意固定正倍数，未选定尺度律时也适用。固定支撑盒和固定零场方差上界内有一致严格幂误差，一般 Schwartz 源允许误差常数依赖源。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L44](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L44)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/thermal/read.md](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/thermal/read.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 全方差扣除指数中的热标签替换

`thermal-tag-replacement-in-exponential` · 候选 · 条件性

在同一齐次零场自由 $J$ 下，令 $S^T=R^{-3}\sum_i h_R(i)T_i$，真键按三方向均分，令 $A_R^T(f)=E_J\exp\{X_R(f_R)+S^T-\operatorname{Var}_J(S^T)/2\}$。对居中归一化真键 $Y^J$ 和居中热荷归一化截顶磁平方 $\widehat W_{R,\rho}$，有 $\lim_{\rho\downarrow0}\limsup_R |A_R^{\widehat W}(f)-A_R^{Y^J}(f)|=0$。

* 条件：使用磁平方标尺稿的局部替换，即对固定缓冲半径 $s>0$，两类居中标签在同一外部条件下的均值差先取格距上极限再令 $\rho\downarrow0$ 时在上确界范数中消失。使用带磁指数的配对可和上盖与固定阶一致可积，以及 $3-\beta-d>0$ 给出的近标磁指数撤除代价。
* 范围：取同一原格列，先取 $R$ 的上极限，再令 $\rho\downarrow0$。对磁、热表有限个复系数的紧集一致。最终移去固定正距分离条件。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L72-L78](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L72-L78)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#换用新方差](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#换用新方差)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L61-L66](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/return.md#L61-L66)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 平铺临界表兼有正同翻比例与有界方差

`tiled-critical-table-overlap-and-variance` · 候选 · 条件性

把边长 r=B^n 的临界数字表放入 m² 个互隔的真格面盒，整体格宽分母 R=10mr。总标数为 M，令 T=Mg_R²。零场归一磁化 (Mg_R)^{-1}∑σ_i 的方差为 1+(n+1)/T 量级，两层最优同翻数除以 Mg_R 至少为 c_{k,f}(1+T/(n+1))^{-1/2}。取使 T 首次达到 L(n+1) 的 m，固定 L≥1，即同时有有界方差与至少 c_{k,f}/√L 的同翻比例。

* 条件：采用数字表、后验行和及临界表常数下盖的工作输入，固定倍率与同向正负体窗。
* 范围：所选平铺真格面表，细层同步乘固定倍率。方差估计与同翻下盖对 m,n 一致。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L44](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L44)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/tile.md#方差与下盖](https://github.com/ACACIA0047/research-atlas-cache/blob/bbec75aa64ff170b109c36e333ce2b5929d3496f/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/tile.md#方差与下盖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 总变差等价不足以传递无界费用

`total-variation-transport-obstacle` · 已排除的路线 · 候选 · 条件性

规则位置的稀疏两层实验已有候选的整表等价及直方图费用结果，将实验接到高斯差报告。仅以整表的总变差等价作输入，不能自动把无界联合输运费传过去。

* 条件：稀疏实验的比较沿用同题另一端整表等价 (3) 和直方图费用的规则位置、稀疏强度、支撑及远端条件。
* 范围：障碍针对无界费用及只有总变差等价的比较。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L48](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L48)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 原格平移分数的配对幂精度

`translation-score-power` · 候选 · 条件性

在观测尺度 s 的有限格盒 D 内，以 S_D 为全局格点平移的带噪局部分数，P 为低模投影，Y 为实际带噪观测。对低模测试 f(PY) 和独立于盒内白噪的原自旋读数 G，配对满足 |E[S_D(Y)f(PY)G]|≤Cs⁻κ‖f(PY)‖₈‖E[|G|∣σ_D]‖₈。足够远的 G 可用 C E|G| 控制末项。

* 条件：采用有限格稿、候选有号次高斯估计与区域相对密度界。格盒在 s 单位中的半宽至多 s^ε，掩膜有界且统一分片复杂度。
* 范围：有限格盒内指定低模配对。未积分分数的无权范数仍使用早期稿的对数精度。无需尺度律。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#原格伸缩与维数三的标量](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#原格伸缩与维数三的标量)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 固定与合并实现两站最佳共同翻号

`two-site-optimal-common-report` · 候选 · 条件性

同一有限铁磁图的两个有序端点上，设待测两站为 x,y，a、b 是各自均值半差，c 是 xy 的均值半差。两站保序耦合中，从双负同时翻为双正的最大概率是 min(a,b,(a+b−|c|)/2)。可用共同报告实现：相同状态固定，正流的两个状态按报告合并。此步的最优共同翻号期望为后续任意保序补全所保留。

* 条件：同一图、两端有序实场，两个不同站尚未固定，允许已有固定站和合并站。
* 范围：有限图、给定已知历史的一对站。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L53](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L53)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/contract.md#实现为共同报告](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/contract.md#实现为共同报告)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 双变量角窗的 Gram 核极限

`two-variable-angular-window-gram-limit` · 候选 · 条件性

固定三维最近邻、单位键、精确临界、零场、无限体积自由态的一枚实际磁切线 X，使用增广网并取 K_X(1)=1。令 b_R(p,q) 为半径 R 的盘的模四分之一次幂磁向量，在零面相对盘心坐标 (−R(p+q)/2,−iR(p−q)/2) 处的双变量全纯延拓。对任何有限组固定参数 Re t>0、|q|<1，当 R→∞ 时，向量 b_R(1−t/R²,q) 的 Gram 核收敛到向量 e^{Q_y/2}Ψ(u_y=i(1−q),v_y=it,x=0) 的 Gram 核。这里 Q_y 为正 y 光方向的截锥荷，Ψ 为复时空点处的磁波，u_y=t_phys−y，v_y=t_phys+y。单参数先靠边时的范数平方下界因此达到等号，并给出极限。

* 条件：合用 06 盘外交 (1)、Hardy 交 (1)–(6)、复旋转 (1)，本端近向指数图 (1)–(5)、公共倍数强收敛 (1)、强插值 (1)–(7)、角谱测度 (1)–(5)、复角参数 (1)–(5) 和各自候选前提。复角参数稿采用双圆盘延拓、同向截锥因子 (1)–(5)、角谱 (1)–(5)、整锥标准质量极限 (3) 和各自候选前件。
* 范围：同一枚实际磁切线内的全实半径极限。参数固定于 Re t>0、|q|<1，收敛指任意有限复线性组合的范数收敛。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L23-L30](https://github.com/ACACIA0047/research-atlas-cache/blob/d632e602183cd6ba94e6bf1f74c1c2b3ae7ee33a/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L23-L30)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/d632e602183cd6ba94e6bf1f74c1c2b3ae7ee33a/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/limit.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:00:53+08:00

### 变增幅复制的同翻阈值

`variable-increment-overlap-threshold` · 候选 · 条件性

用 δ_i=d(1+id²)^{-ν}、1/(m+2)≤ν≤1/2，先以强度比 d 复制一次，随后以 1+δ_i 复制。令 B_j=∑_{i≤j}δ_i^{m+1}。所选表的远端微分同翻和末次常权复制的归一真实体窗同翻同阶，且各至少 ce^{-CB_j}。若 2m+1 阶为首差，同一批表上两者之和至多 Ce^{-cB_j}。首差情形按 ν 大于、等于或小于 1/(m+1)，分别得到正下界、双向负幂界和以 j^{1−(m+1)ν} 为指数阶的衰减。

* 条件：固定 k≥2 的共同聚点列、测量立方、两枚真标种子和有正距的非负光滑紧支体窗。磁响应匹配至 2m−1 阶，m≥2；上盖另需下一奇阶不同。采用联合下盖与首差上盖候选输入，初始 d 固定充分小。
* 范围：增幅规则固定，每个有限终深可重选实际半径，常数对终深一致。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L33](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L33)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/profile.md#同一批原格表的估计](https://github.com/ACACIA0047/research-atlas-cache/blob/5b023a579fd5527497b10e541a160fcb3ef38695/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/profile.md#同一批原格表的估计)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 自由壁逐层磁响应恢复全格平面矩

`wall-layer-recovery` · 候选 · 条件性

令 g_R=(Eσ₀σ_{⌊R⌋e₁})¹ᐟ²，Y_{R,h}(f)=(R²g_R)⁻¹∑ₓf(x/R)σ_{(x,h)}。存在共同常数 c_∂>0，使 E_full exp(Y_{R,0}(f))−1=c_∂∑_{h,i}Cov_H(εᵢ,exp(Y_{R,h}(f)))+O_f(R⁻η)，其中 H 是自由半空间，εᵢ 是平移后的表面键读数。整层标定也适用于远离自由面的通常支撑，其形状余项含平方项。

* 条件：采用自由壁偶通道三次量级、半环带正消息收缩、单键与整层位移标定和逐层恢复的候选输入。
* 范围：固定最近邻临界原格，使用全格平面磁窗或有自由面缓冲的支撑。总响应的跨格宽选择仍待证。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#自由壁与全场选择](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#自由壁与全场选择)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 固定比例间距下的两团三次合并损失

`weak-source-two-cluster-loss` · 候选 · 条件性

在三维临界自由 Ising 原格上，两个非负源 h,k 的远端磁荷分别为 p,q，合并后的磁荷为 L(h+k)。两个支撑盒的半宽至多 C₀r、相距至少 c₀r、合并支撑包含在半宽 C₁r 的大盒内。令 gᵣ 为原格轴向二点平方根。若 (p+q)gᵣ 足够小，则 0≤p+q−L(h+k)≤Cpq(p+q)gᵣ²。

* 条件：采用非负源合并、同异号场比较 (4) 与完整环带输入，使用 GHS。
* 范围：允许源支撑盒的半径与间距只相差固定倍数，允许两源强度悬殊。常数可依赖几何比例。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L43](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L43)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/array.md#相距固定比例时的三次损失](https://github.com/ACACIA0047/research-atlas-cache/blob/be9e7ac1fdebb9290ca5c08ef8490582507d1cfb/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/array.md#相距固定比例时的三次损失)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 整胞高斯报告传回只损一个对数

`whole-cell-logarithmic-transfer` · 候选 · 条件性

对粗格分母 R、细格分母 S=kR，令 a=g_R、b=g_S/g_k，g_r 为轴向二点平方根。J 为粗站与整胞细站在共同单位下的真实保序最优共同量，K 为粗标精度一、细站精度 1/(k³g_k²) 的逐站独立高斯报告对应费用。均按胞平均时，cK/[1+log(1+(a+b)/K)]≤J≤K。K=0 时下盖取零。粗叶与同单位细子胞的归一费用有同式，其中 a+b 换成一。

* 条件：沿用整胞比较、一致集中、有序边界相对投影和二点空间梯度的工作输入，两层在各自方差单位下同向作 ±f 倾斜。
* 范围：充分大的 R 和任意整数 k≥1，常数与 k 无关。此加强估计沿用额外输入。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L28](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L28)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/log.md#整胞高斯报告传回真实自旋只损一个对数](https://github.com/ACACIA0047/research-atlas-cache/blob/36b8fa4cb896898c3dccc6216df7fe414e13b79f/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/log.md#整胞高斯报告传回真实自旋只损一个对数)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 独立整胞高斯报告的十五次幂传回

`whole-cell-power-transfer` · 候选 · 条件性

粗格分母 R、细格分母 S=kR。每胞用粗站半差和细胞 k³ 个半差之和除以 k³g_k，取两者的最小值并作胞平均，原站保序最优值记 J。粗站和细站分别以精度一与 (k³g_k²)^{-1} 独立加高斯噪声，匹配上述均值单位所得报告最优值记 K。写 a=g_R、b=g_S/g_k，则 c[K/(a+b)]^{15}≤J/(a+b)≤K/(a+b)≤C，g_r 为轴向二点平方根。

* 条件：采用网格比较与有序报告路径局部协方差缺口的工作输入。固定非零非负光滑紧支体窗，端点在各自真实方差单位下同向倾斜，且同端两层独立。
* 范围：适用于任意整数倍率、充分大 R 和单位盒中任意非空完整粗胞批次。细站逐站独立加噪。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L12](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L12)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/cell.md#单位与结论](https://github.com/ACACIA0047/research-atlas-cache/blob/47d9d3ea3e78d6f2ca4e64e63198ac52ef786ffb/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/cell.md#单位与结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

## 二点函数

### 临界盒磁化率的线性下界与二次上界

`ising-critical-box-bounds` · 形式核验

对三维最近邻临界 Ising 的每个无限体积自由态，以 $\chi(r)$ 表示二点函数在半径 $r$ 的格点立方体上的和。存在常数 $C>0$，使所有正整数 $r$ 都满足 $r/6\le\chi(r)\le Cr^2$。

* 范围：这是原格盒和的界，未确定临界指数。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonzeroQFT/BalancedLowerActual.lean#L20-L21](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/99fb1708b53175b96c501c4f3e947154da1c4eb8/research/nonzero-qft/output/NonzeroQFT/BalancedLowerActual.lean#L20-L21)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonzeroQFT/AtlasUpperCube.lean#L15-L16](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/509168be35a7edebdae357265e5631bf1c1c257a/research/nonzero-qft/output/NonzeroQFT/AtlasUpperCube.lean#L15-L16)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/STATE.md#L15-L22](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/b1e4cacaa8ae182d67aa25ebf55dbb902ebffd5c/research/nonzero-qft/work/STATE.md#L15-L22)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/README.md#L18-L24](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/b1e4cacaa8ae182d67aa25ebf55dbb902ebffd5c/research/nonzero-qft/output/README.md#L18-L24)

### 高斯形探针给出全格距可用的方差单位

`ising-gaussian-probe-normalization` · 形式核验

对三维最近邻临界 Ising 自由态，取 $f_\star(x)=\exp(-\sum_{i=0}^2x_i^2)$ 和 $M_a(f)=a^3\sum_{z\in\mathbb Z^3}\sigma_z f(az)$。对每个实格距 $a>0$，有 $E[M_a(f_\star)^2]\ge a^6$。因此可用该二阶矩的正平方根归一化全部读数。

* 范围：归一化在每个正格距都有定义。沿全部格距的收敛仍是独立问题。
* 原文：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Gaussian.lean#L49-L50](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/4a5b475b843dc13b0eea31c222c7991fea12a7ac/research/atlas-tangent-lean/output/AtlasTangent/Gaussian.lean#L49-L50)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Normalization.lean#L61-L62](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/4a5b475b843dc13b0eea31c222c7991fea12a7ac/research/atlas-tangent-lean/output/AtlasTangent/Normalization.lean#L61-L62)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Normalization.lean#L78-L80](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/4a5b475b843dc13b0eea31c222c7991fea12a7ac/research/atlas-tangent-lean/output/AtlasTangent/Normalization.lean#L78-L80)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/lean.txt](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d5f1edfaf7f0609d1d30dbea24e3fb0f46e988dc/research/atlas-tangent-lean/work/verification/lean.txt)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/STATE.md#L13-L17](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/3390d90f54218fd177fbb51602e935a638a1da81/research/atlas-tangent-lean/work/STATE.md#L13-L17)

### 平方盒磁化率超过体积幂的子列

`ising-susceptibility-power-subsequence` · 形式核验

对三维最近邻临界 Ising 的每个自由态，记 $\chi(n)$ 为格点立方体半径 $n$ 内二点函数之和。存在 $0<\delta<1$，使 $\chi(n)^2/n^{3+\delta}$ 在正整数半径上无界。

* 范围：不要求每个充分大的半径都达到同一个幂下界。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Growth.lean#L19-L20](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/427794106d4c4b518ba1b59727d1dc7317a52e0f/research/nonzero-qft/output/NonGaussianQFT/Growth.lean#L19-L20)；[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonGaussianQFT/Lattice.lean#L13-L17](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/080ee0e3fb34ed775e09d03e3ab15e1ccccec712/research/nonzero-qft/output/NonGaussianQFT/Lattice.lean#L13-L17)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d683008e423d964a39887f5196f3e331b97a923c/research/nonzero-qft/work/NONGAUSSIAN.md#L33-L39)；[ising-3d-scaling-limit-lean/research/positive-fourth-lean/work/verification/closure.json#L27-L34](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/f75148c134cd30bfc1e20263b6e7ec03c1fcde87/research/positive-fourth-lean/work/verification/closure.json#L27-L34)

### 全尺度平方泡与下增长

`all-scale-square-bubble` · 候选 · 条件性

在三维最近邻临界零场无限格自由态中，令 G(x)=E[σ₀σₓ]，B_s=∑_{x∈Q_s}G(x)²，J_s=s³G(⌊s⌋e₁)²，其中 Q_s 为最大范数半宽 s 的格盒。存在统一 η>0，使 B_R≲J_R 且 B_r/B_R+J_r/J_R≲(r/R)^η。

* 条件：沿用非高斯子列稿 §2–6 的设定与输入，接入接线单臂、非负补偿场、多壳预算、内点 Harnack 及整盒加强的带尾命中 (7)。带尾命中的指数须与选取轮次无关。
* 范围：任意 1≤r≤R。全尺度版本使用整盒命中。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/higher/bootstrap.md](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/higher/bootstrap.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 偶频带上盖给出纯幂二点聚点

`bernstein-power-endpoints` · 候选 · 条件性

单位距离二点归一的伸缩轨道，其短距端和长距端的每个二点聚点均为纯幂二点。

* 条件：单条磁质量及如下未证的 Bernstein 上盖：对每条实际切线 X 及 Fourier 支撑在 [−R,R] 的偶 Schwartz 函数 f，有 ∫|f′|²dρ_X≤R²∫|f|²dρ_X。
* 范围：二点轨道两端的聚点。结论限于二点函数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 盒易感率的轴向比较

`box-susceptibility-comparison` · 候选

在三维最近邻单位耦合临界零场无限格自由态中，令 G(x)=E[σ₀σₓ]，Qᵣ 为最大范数半宽 r 的格盒，qᵣ=G(⌊r⌋e₁)。则盒易感率 ∑_{x∈Qᵣ}G(x) 与 r³qᵣ 同阶。

* 范围：针对原格盒和这里写出的盒和定义。原文另用 χᵣ 表示 r³qᵣ。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L14](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L14)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 半空间条件二点的平方平均

`conditional-covariance-second-moment` · 候选 · 条件性

在三维临界最近邻 Ising 原格自由态中，给定零层自旋 ξ 后，记 Γξ(x,y) 为上半空间两点自旋的条件协方差，π 为 ξ 的律。对 x=(i,n)、y=(j,m)，设 d=max(|x−y|∞,1)，qᵣ 为全格轴向距离 r 的二点函数。若 n,m≤d，则 Eπ Γξ(x,y)² ≍ qₙqₘn³m³/d⁶。特别地，Eπ Γξ((i,1),(j,1))² ≍ (1+|i−j|)⁻⁶。

* 条件：采用逐图样贴壁估计、整面热浴及其候选输入，包括严格表面臂给出的零场自由半空间贴壁二点统一可和性。采用严格滑动幂 c(s/t)ᵇ≤gₜ/gₛ≤C(s/t)ᵃ，s≤t，1/2<a≤b<3/4，gᵣ=√qᵣ，以及自由壁指数 p>1。还用半盒切去边条、平面历史或正梯度表示、逐图样梯度界、有号中转、给定外壁的相对密度比较和全记录相对密度比较。
* 范围：高度 n,m 均不超过 d。对同一底面图样下的截断二点先平方，再对真实底面边际平均。两个端点都在距底面至少固定正比例 d 的内区时，原文另给逐图样的两内点比较。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L5-L20](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L5-L20)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L97](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L97)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 接触总量的缩放极限由径向热核导数给出

`contact-sum-radial-derivative-limit` · 候选 · 条件性

在三维最近邻、单位耦合、零场的临界无限体积自由态中，沿归一化磁场收敛到实际磁切线 X 的尺度列，取径向磁窗的热归一化 λ_n≍P(1,n)⁻¹。以 h_X(|x|) 记 λ_n² Cov(σ_0σ_{e₁},σ_[nx]σ_[nx]+e₁) 的分离点极限，其中第二个键的两端为 [nx] 和 [nx]+e₁。以 p₊、p₋ 记沿 x₂=1/2 折叠后，两条 e₁ 底边在同一对异色 FK 簇上的同向、反向接触概率。对斜向位移 n(e₁+e₃)，4n²λ_n²(p₊+p₋)→−h_X′(√2)/√2≍1。第三轴位移 ne₃ 的相应极限取径向距离 1。

* 条件：承接计数段的热与剪切候选前提，并使用径向热核的分离格差收敛、双端热量的准乘、热上盖 (3) 和滑动磁幂。热归一化保留热插入 (1) 的候选条件。
* 范围：极限沿给定实际磁切线的尺度列取得。斜向取径向距离 √2，第三轴取 1，斜向极限的正上下界对切线一致。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L80-L90](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L80-L90)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L73-L78](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L73-L78)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:42:17+08:00

### 平衡测度的异侧距离比与高自旋质量尾

`distance-ratio-mass-tail` · 候选 · 条件性

若完整全律唯一性失败，在 02 的平衡测度下，两次异侧抽样的加权对数距离比有非零解析密度。高自旋尾的质量极限由位置原子权确定，允许总质量无穷。

* 条件：采用 02 平衡测度、光线两侧距离比与质量分辨的候选输入。距离比非零另需全律唯一性失败。
* 范围：距离比结论为平衡测度下的加权异侧抽样结论。质量尾结论允许无穷总质量。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 首态射线若按物理时间传递，则单枚切线有精确幂核

`first-state-ray-transport-power-kernels` · 候选 · 条件性

取任一枚实际切线 $X$（$K_X(1)=1$，$g_X=\sqrt{K_X}$）。在真面二次空间中 $P_t=e^{-tA}$，$D^*D=A$，$u_s^x$ 为高度 $s$、水平位置 $x$ 的磁点预测，$v_r^x$ 为时钟 $B_{r,x}=rA+r^{-1}D^*|y-x|^2D$ 的单位首态的水平平移，$\lambda_r$ 为 $B_{r,0}$ 在 $1^\perp$ 上的谱底。若附加的射线关系 $P_sv_r^0\in\mathbb Rv_{r+s}^0$（$r,s>0$）成立，则存在 $\alpha\le d\le\beta$（$1/2<\alpha\le\beta<3/4$ 为严格滑动幂的端点）及 $0<c\le1$，使 $\lambda_r=2d$，$w_r^x=(2r)^{-d}v_r^x$ 满足 $P_sw_r^x=w_{r+s}^x$、$\langle w_r^0,w_s^x\rangle=((r+s)^2+|x|^2)^{-d}$、$\langle w_r^0,u_s^x\rangle=c((r+s)^2+|x|^2)^{-d}$，并且 $g_X(r)\asymp r^{-d}$。即对这枚切线只假设法向射线关系，就在横向全部距离上得到两个精确幂核，$v_r$ 就是正高度单位磁点。

* 条件：射线关系 $P_sv_r^0\in\mathbb Rv_{r+s}^0$ 是待证的附加条件。另以本单元第一谱点与两半径关系 (review-heat/ground.md、review-heat/profile.md) 及 20261211-tangent-uniqueness 的严格滑动幂为候选输入。
* 范围：结论只针对单枚实际切线 $X$，且以其射线关系为前提；$g_X(r)\asymp r^{-d}$ 只是可比，不是等式，也不是对其他切线、全部尺度或全律的陈述。原稿称配合 20261211-scale-rigidity 的磁点判据 (3)–(4)、20261211-ising-kac-fold 的逐槽速度及消漂链足以得到 C，这一步同样是有条件的。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/pole/transport.md#条件及结论](https://github.com/ACACIA0047/research-atlas-cache/blob/266baaed64243a249d4428ab6372f9f26231a973/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/pole/transport.md#条件及结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 固定探针小窗内磁对与指定中心热键的正下界

`fixed-bond-spin-pair-lower-bound` · 候选 · 条件性

在三维最近邻铁磁 Ising 的实际齐次温度 J=βc+κλR/(3R³) 的零场自由态，取 r=R/8，固定从原点出发的中心键 e，记 Ae 为该键的自旋积。取依 κ 选定的充分小 δ>0，使 ±(1+δ)re₁ 附近半径 δr/10 的两个格点小窗缩放后落在各自固定探针的严格正区内。对分别落在这两个小窗中的 x、y，有 Cov_J(σxσy,Ae)≥cκ p_r q_r，其中 cκ>0，p_r 是临界热臂量，q_r 是临界距离 r 的自旋二点函数。探针的其余区域由 GKS 给出同号贡献。

* 条件：原探针是非负光滑概率窗，分别在 ±e₁/8 附近半径 1/100 的球内支撑，并在各自中心一邻域严格正。沿用原格临界磁、热尺度候选输入，以及真实温度窗的全正臂上盖和双侧局部二点上下界。使用不同温度的平面分离中的行列式比较与已变温盒热差下界。热差沿用有序外键及临界热差稿的候选输入。
* 范围：固定 κ、指定中心单键 e 和选出的两个小窗。下界是格点上与真键的配对，中心键无需积分。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L56-L61](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L56-L61)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/disjoint.md#不同温度在同一磁平面上也可分](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/disjoint.md#不同温度在同一磁平面上也可分)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/cell.md#行列式的来源](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/cell.md#行列式的来源)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/response.md](https://github.com/ACACIA0047/research-atlas-cache/blob/eb34aa5bb053a273e0c06f61cf13763040cd3c83/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/response.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 尺度固定点的首阶光向系数

`fixed-point-light-coefficient` · 候选 · 条件性

对已经具有整场尺度律、磁维数为 d 的实际切线，首阶光向系数 c₁ 满足 1−c₁=2δ/(3+2δ)，其中 δ=d−1/2。

* 条件：采用固定点系数及红外检验的候选输入。推广到有固定点作短距聚点的一般轨道需要 06 的严格异点判据和待证测度上盖。非固定聚点集需待证的磁权短长度质量上盖。
* 范围：公式适用于具有整场尺度律的实际切线。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 平面翻号梯度与条件协方差

`flip-gradient-covariance` · 候选 · 条件性

在三维临界 Ising 原格自由态中，T 是相邻整层之间的条件期望传递，v 是层上原点自旋，Dᵢ 是将零层第 i 站分别取正、负所得函数值之差的一半。对给定零层图样 ξ，记 Γξ 为上半空间条件协方差，则 DᵢTⁿv ≍ Γξ((i,1),(0,n))。右侧保留根 (i,1) 由实际 ξᵢ 产生的场。

* 条件：采用实际平面历史的条件核或梯度表示。根场在 −βc 与 βc 之间改变时，给定根符号后的条件均值与该场无关，根的条件方差有统一的常数界。
* 范围：逐底面图样的比较，适用于 n≥1 和任意平面站 i，比较常数统一。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L31-L43](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L31-L43)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 折叠接触总量和偏差的精确格上公式

`folded-contact-sum-and-difference` · 候选

在三维最近邻、单位耦合、零场的临界 Ising 模型中，沿 x₂=1/2 键镜折叠，取 x₂=0 一侧为代表。同色活跃变量是镜像自旋的半和或半差。令 d_n=n(e₁+e₃)，p₊(n)、p₋(n) 分别是从 0 和 d_n 出发的两条 e₁ 底边接触同一对半和、半差 FK 簇，且由半差簇指向半和簇所定的取向相同、相反的概率。以 B(x)=σ_x σ_{x+e₁}、H_B(x)=Cov(B(0),B(x))、F(x)=σ_x σ_{x+e₁+e₂}−σ_{x+e₁} σ_{x+e₂} 记，则 4(p₊+p₋)=2H_B(d_n)−H_B(d_n+e₂)−H_B(d_n−e₂)，4(p₊−p₋)=E[F(0)F(d_n)]。

* 范围：原格精确恒等式。接触概率可在有限对称自由盒定义，再分别取无限体积自由态极限。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L7-L19](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L7-L19)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/face.md#两个接触事件](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/face.md#两个接触事件)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:42:17+08:00

### 临界稀疏表后验行和的可积缺口

`integrable-posterior-row-deficit` · 候选 · 条件性

对 M 个站的完整第 n 级数字表作独立布朗报告 Y_i(t)=tσ_i+W_i(t)。记 C_t 为后验协方差矩阵，则 0≤1−(t/M)E∑_{i,j}C_{t,ij}≤C_f[(1+(n+1)t)^{-1}+log^{-2}(1/t)]。在 1/(n+1) 到固定小 t₀ 之间以 dt/t 积分一致有界。

* 条件：采用数字表与外场变化的工作输入。允许先验以三维非负体窗 X_P(f) 作 e^{b′X_P(f)} 倾斜，|b′|≤1。
* 范围：0<t≤t₀。P 至少为完整表边长且与之固定倍可比，也适用于固定倍率细层。估计为全表和报告平均。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L37](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L37)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/row.md#临界稀疏表上后验行和的可积缺口](https://github.com/ACACIA0047/research-atlas-cache/blob/2545a696c1ab5fc386a0104c98a2d991c1c55f76/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/row.md#临界稀疏表上后验行和的可积缺口)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 半空间两内点的条件协方差

`interior-pair-covariance` · 候选 · 条件性

在三维临界 Ising 原格自由态中给定零层自旋 ξ。对相距 d 且各自距底面至少 c d 的两个上半空间点 x,y，其自旋条件协方差满足 Γξ(x,y) ≍_c q_d，其中 q_d 为全格轴向距离 d 的二点函数。

* 条件：采用指定外壁后的相对密度比较、全格二点与磁化上界、严格滑动幂 c₁(s/t)ᵇ≤gₜ/gₛ≤C(s/t)ᵃ，s≤t，1/2<a≤b<3/4，gᵣ=√qᵣ，以及清洁盒的内点协方差比较及其候选输入。上界也用实场比较。
* 范围：逐底面图样，c>0 固定，两个端点都须达到所述内区余量。距离取最大范数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L74](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L74)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#清洁中转盒](https://github.com/ACACIA0047/research-atlas-cache/blob/cb03ec58b3b8fae7425d4bb832ef5c6d08d53e82/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#清洁中转盒)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 双域实臂的一条外腿可单独送远

`isolated-thermal-far-leg` · 候选 · 条件性

在三维临界自由 Ising 原格的双域实臂设置中，两根 a=0,c 相距 r，近外腿位置 x 满足 t=|x|∞≥Cr，远外腿 z 满足 |z|∞≥Ct。双域分离连接量与 G(z)P(1,t) 同阶，G(z)=E[σ₀σ_z]。因此中心化自旋积乘近外腿自旋的远端磁系数 ℓ((σ_aσ_c−E[σ_aσ_c])σ_x) 与 P(1,t) 同阶，其中 ℓ 以轴外远端响应除以二点函数定义。

* 条件：沿用双域分离稿的一致域、分歧域实臂设置及其输入，并用磁首项的远端线性系数。
* 范围：分离比例满足所列下界，比较常数对 |z|∞/t 一致。允许单独送远 z，适用时无需先选尺度律。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L44](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L44)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/thermal/far-leg.md](https://github.com/ACACIA0047/research-atlas-cache/blob/d342bc05ce6983ffb8670ba1dbc7c77b5422834a/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/thermal/far-leg.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 真长度平方的全质量谱读出

`length-mass-spectrum` · 候选 · 条件性

在磁权直积分中，可从同一长度乘子读出 κJR₁ 及乘磁质量 M 后的全平方范数密度和磁投影。若磁投影有越过 −δ 的低质量负图，相关抛物线乘子在 i(1+δ) 还有一个零点。

* 条件：采用真长度的全质量谱候选构造及 03 的抛物线乘子。低质量负图的排除和第二零点的排除待证。
* 范围：磁权直积分的质量谱结论。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 负转移窗的低输出平方和

`low-output-endpoint` · 候选 · 条件性

任一负光向转移窗的低输出细带，以真实磁二点归一后平方可和，可读 r≍h⁻¹、w≍h² 的线段端点密度。

* 条件：采用低光向输出和线段端点的候选输入。
* 范围：低输出细带及端点标度。线段中点符号仍待证。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 保留真实磁单位的法向调制误差

`modulation-gap` · 候选 · 条件性

保留切线的真实磁二点平方根 g_X(1/R) 后，法向调制误差为 O(R^ηg_X(1/R)/K)，K 为调制尺度。换回未调制二阶波时，分环结果给出 2/3 门槛。

* 条件：采用法向间隙候选估计。未调制二阶波的门槛另用 07 分环结果。
* 范围：指定法向调制误差及其未调制二阶波版本。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 有序双层的逆谱序与压强对高斯参照的严格剩余

`ordered-bilayer-inverse-spectrum-order` · 候选 · 条件性

取题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）同一实际磁切线 $X$ 的同格同单位副本（$K_X(1)=1$），$k(q)$ 为 $K_X$ 的谱密度（约定 $1/k(0)=0$），在正向双层态 $\pi_{t,+}$ 下 $L_t,R_t$ 为 $(X_1+X_2)/\sqrt2$ 与 $(X_1-X_2)/\sqrt2$ 扣除平台后的截断二点谱密度（不含剂量单位）。则 $0\le1/L_t-1/k+t\le1/R_t-1/k-t$，且两个修正都随 $t$ 非减；从而 $0<R_t\le\min\{k/(1+tk),\,L_t/(1+2tL_t)\}$。令 $P$ 为双层压强、$B_t=P''(t)$、$T_t=2m'_t$，$dq_*=(2\pi)^{-3}d^3q$，则 $P'(t)=\int(k-R_t)dq_*$，$\int R_t^2dq_*\le B_t\le\int L_t^2dq_*+2m_tT_t$。只读原二点的 $P_0(t)=\int[tk-\log(1+tk)]dq_*$ 满足 $P'(t)-P_0'(t)=\int(k/(1+tk)-R_t)dq_*>0$、$P(t)>P_0(t)$、$\frac{d}{dt}\{t^2[P'(t)-P_0'(t)]\}>0$，且该余量与 $P'$ 同阶。

* 条件：沿用本单元 riccati.md (1)–(7)、order/jump.md (1)、linear.md (1)–(7) 所列候选输入；余量同阶另用 20261211-tangent-uniqueness 单元 rigidity/inverse.md 的谱和磁核比较及滑动幂。
* 范围：不对一般有号外场断言逆谱序；所给余量没有直接控制相对位移所需的符号。未经独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/inverse.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/3a7158339f86b20b70f960feb16b12ba2af6be63/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/inverse.md#陈述)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/inverse.md#压强的严格剩余](https://github.com/ACACIA0047/research-atlas-cache/blob/3a7158339f86b20b70f960feb16b12ba2af6be63/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/inverse.md#压强的严格剩余)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 任意单调报告路径的协方差缺口

`ordered-path-covariance-deficit` · 候选 · 条件性

在三维格宽分母 S=kR 上，对正负体窗端点分别给有限站集逐站加独立高斯报告，精度 t=ε/(k³q_k)，其中 q_k 是零场轴向二点。任取有序报告耦合及由负端到正端的坐标非减分段线性路径 z。令 C_{lj}(z) 是正端再叠加路径场后的截断二点，G 为零场二点。对与 l 相距在 c_*k 和 C_*k 之间的报告站集 J_l，有 E∑_{j∈J_l}∫(G_{lj}−C_{lj}(z))dz_j≤Cε^{1+1/14}√q_S。

* 条件：采用稀疏比较的原格工作输入和任意实场两点比较，滑动幂为 1/2<a₀≤b₀<3/4。体窗固定非零非负光滑紧支，每站至多观测一次。
* 范围：0<ε≤ε₀、R≥ε^{-1}。路径可依赖两端记录及额外信息。k 有固定上盖时允许近距及对角。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L16](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L16)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/deficit.md#任意有序高斯报告路径上的局部协方差缺口](https://github.com/ACACIA0047/research-atlas-cache/blob/47d9d3ea3e78d6f2ca4e64e63198ac52ef786ffb/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/deficit.md#任意有序高斯报告路径上的局部协方差缺口)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 外点对半盒壁图样的灵敏度

`outer-spin-sensitivity-comparison` · 候选 · 条件性

在三维临界 Ising 原格自由态中给定零层自旋 ξ，记 Γξ 为上半空间 H={x₃≥1} 的条件协方差。令 zₛ=(0,s)，Σₙ=H∩∂Qₙ(0)，Qₙ(0) 为最大范数盒。记 V(n,t)=osc_w E[σ_{zₜ}|Σₙ=w,ξ]，即外点 zₜ 的条件磁化随半盒壁图样改变的最大差。则 V(n,t) 只依赖水平距离至少 n 的底面图样，并满足 V(n,t) ≍ Γξ(zₙ,zₜ)/gₙ，其中 gₙ 为全格轴向距离 n 的二点函数的平方根。

* 条件：采用逐图样贴壁估计中的薄条吸收、严格自由壁指数 p>1、有号中转及其候选输入、内区 Harnack 比较和两内点协方差下界。该下界使用给定外壁的相对密度比较和严格滑动幂 1/2<a≤b<3/4。
* 范围：逐底面图样，1≤n≤t/32。水平距离从原点量起。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L64-L72](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L64-L72)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L74](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L74)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L76-L81](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L76-L81)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 外点灵敏度的平方平均

`outer-spin-sensitivity-second-moment` · 候选 · 条件性

在三维临界 Ising 原格自由态中，π 为零层自旋 ξ 的律。令 V(n,t) 为给定 ξ 后，上半空间点 (0,t) 的条件磁化随原点最大范数盒壁在上半空间内的图样改变的最大差。则 Eπ V(n,t)² ≍ qₜ(n/t)³，其中 qₜ 为全格轴向距离 t 的二点函数。

* 条件：采用全记录相对密度比较，将分离的内外底面记录上的两个因子的平方期望以固定倍数相乘。采用贴壁根到远点的逐图样乘积比较及其有号中转、逐图样贴壁、半盒切去边条、相对密度比较和 Harnack 输入。还用贴壁根平方平均的三次衰减及其整面热浴与自由壁候选输入，包括贴壁二点统一可和性、自由壁指数 p>1 和严格滑动幂 1/2<a≤b<3/4。
* 范围：1≤n≤t/32，先取给定真实底面时的振幅，再平方并平均。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L85-L95](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L85-L95)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L47-L60](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L47-L60)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L64-L72](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L64-L72)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 逐距离档行和为常数阶的真格面表

`planar-digit-table-row-sums` · 候选 · 条件性

令 q_r 为原格轴向二点，取充分大固定整数 B、r_n=B^n。从 M₀=1 起，令 N_n=⌊1/(M_{n−1}q_{r_n})⌋、M_n=M_{n−1}N_n，以每档 N_n 枚有间隙的二维数字平移前一级表。所得真格面表满足 1/2≤M_nq_{r_n}≤1，每一距离档的二点行和为常数阶。任何子表在半宽 d 的盒内至多有 C/q_d 个点。完整第 n 级块的行和为 n+1 量级，围绕平均行和的站平均平方偏差至多 C(n+1)。

* 条件：使用原格二点上下盖、c(r/R)^b≤√(q_R/q_r)≤C(r/R)^a、1/2<a≤b<3/4，以及单步相对梯度的工作输入。
* 范围：确定性的几何尺度真格面表，可整体乘固定正整数倍率，常数允许依赖倍率和基数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L18](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L18)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/digit.md#计数与行和](https://github.com/ACACIA0047/research-atlas-cache/blob/2545a696c1ab5fc386a0104c98a2d991c1c55f76/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/digit.md#计数与行和)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 平面两站对数交叉比的平方平均

`plane-log-cross-ratio-second-moment` · 候选 · 条件性

在三维临界 Ising 原格自由态中，令 ξ 为零层图样、π 为其律，ξⁱ、ξʲ、ξⁱʲ 分别为翻动 i、j、两站所得图样。用给定其余站的两站条件表来定义 Dᵢⱼ=log[π(ξ)π(ξⁱʲ)/(π(ξⁱ)π(ξʲ))]。若 |i−j|≥2，则 Eπ Dᵢⱼ² ≍ |i−j|⁻⁶。上下半空间的场混差贡献同具符号 ξᵢξⱼ，并且在两处场各于 [−βc,βc] 变化时，协方差与原实际场下相应贴壁点的条件协方差统一可比。

* 条件：采用真实平面边际对数的两站翻号公式，以及贴壁第一层条件协方差平方平均的六次衰减。后者依赖逐图样贴壁、整面热浴及其贴壁二点统一可和性候选输入、自由壁指数 p>1、严格滑动幂 1/2<a≤b<3/4、有号中转与全记录相对密度比较。
* 范围：真实零层边际，站距 |i−j|≥2，结论是平方平均。原文将跨尺度振幅和高阶联合律留为未决。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L101-L106](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L101-L106)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L5-L20](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L5-L20)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 体积短距平方可积论证的平面障碍

`plane-square-integrability-obstruction` · 已排除的路线 · 候选 · 条件性

体磁荷恢复中，短距二点上界 C|z−w|^{−2b} 的平方在三维体积上的可积性使用 4b<3。把该平方可积论证直接用于二维平面会需要 4b<2，原文所用的 b<3/4 上界无法提供这个条件。面内处理保持额外插入点与源支撑有正距离。

* 条件：使用原文给出的短距二点上界 C|z−w|^{−2b}，b<3/4，以及体磁荷恢复稿中的短距平方可积论证。
* 范围：障碍限于直接把三维体积上的平方可积估计移到二维平面的做法。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L45](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L45)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L7-L19](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L7-L19)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:53:43+08:00

### 全正臂与自由臂的同阶估计

`plus-and-free-arm-comparison` · 候选

在三维最近邻临界零场模型中，设 a_R⁺ 为半宽 R 格盒的内顶点边界全钉正时的中心磁化，a_R 为无限自由 FK–Ising 中原点连到该边界的概率。两者均与无限格自由态的轴向二点平方根 g_R=E[σ₀σ_{⌊R⌋e₁}]^{1/2} 同阶。

* 范围：全尺度原格结论。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/paper/statement.tex](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/paper/statement.tex)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 线性预测余项的正路径上盖

`positive-linear-prediction-remainder` · 候选 · 条件性

有限零场铁磁 Ising 图中，令 K_{ij}=Eσ_iσ_j。对未读站 i 和已读表 A，余项 H_i=∑_{j∈A}K_{ij}σ_j−E[σ_i∣σ_A] 随各钉值递增。任一站 w 满足 0≤E[σ_wH_i]≤∑_{j,l∈A,j≠l}K_{ij}K_{jl}K_{lw}，按有序对计。单钉时余项为零。

* 条件：使用任意有场背景下的有场差比较与 FKG。
* 范围：有限图，w 可属于已读表，表内行和无小量限制。无限自由态的有限表可按自由耗尽取得。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L30](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L30)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/path.md#已读自旋的线性预测余项有一条正的两步路径上盖](https://github.com/ACACIA0047/research-atlas-cache/blob/615574e7729eb99e270be5381fb3e63be2e7a238/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/path.md#已读自旋的线性预测余项有一条正的两步路径上盖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 正竖键双层的长程有序与增长自由盒的磁化平台

`positive-vertical-coupling-long-range-order` · 候选 · 条件性

固定题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态），$X$ 为任意实际三维磁切线，以单位距离磁二点 $K_X(1)=1$ 归一。两份独立副本在有界域以 $\exp(t\int_DX_1X_2)$ 改权后自由耗尽得 $\pi_t$，同层二点 $G_t(|x-y|)=E_{\pi_t}X_1(x)X_1(y)$，$m_t^2=\lim_{r\to\infty}G_t(r)$。则对每个 $t>0$ 有 $m_t^2>0$，下界对 $t\in[a,b]\Subset(0,\infty)$ 与全部归一实际切线一致；对任意 $\delta>0$ 与 $R\ge1$，$\int_a^b[G_t(R)-m_t^2]dt\le C_{a,b,\delta}R^{-2+\delta}$。在同一网格、同一单位的原格双层（正竖键 $\lambda=t/(n^3g_n^2)$）中，任取 $L=L_n\to\infty$，在增长盒内保留完整原格与竖键、外部可删键或添任意零场铁磁接线（允许共同鬼点）并整体翻号对称化，则对内部任意位置、边长在 $[\delta nL,2nL]$ 且距边界至少 $\delta nL$ 的立方 $I$ 的层平均磁化 $M_\ell(I)$，有 $EM_\ell(I)^2\to m_t^2$、$EM_\ell(I)^4\to m_t^4$，且不同容许立方和层之间 $E(M_\ell(I)-M_k(J))^2\to0$，即任意有限组此类读数趋于同一公平符号乘 $m_t$；盒尺度与网格分母可同时任意增长，$m_t$ 在全部正剂量连续。

* 条件：采用本单元 bilayer.md 的局部双层、order/local.md (1)–(6) 的弱竖键内向两臂、order/hole.md (1) 的挖洞重标及其中注明的同题候选输入（严格滑动幂、薄簇、两色分离、远小盒命中等）；增长盒部分另用 order/smooth.md (1)、phase.md (1)–(2)、route.md (3) 的固定尺度两臂与 order/deficit.md 的正相平台。
* 范围：只讨论加正竖键的同切线、同格、同单位比较模型；有序指翻号对称态中有正的远距二点平台，单点奇矩仍为零。无需尺度协变或压强可微。作者端复读了外根保留、同层插入需两枚竖键、行列式与对数积分，该链尚待独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/order/positive.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/30a83c94bcbb73ce7a2279ddb02bbbcbf2d0de6a/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/order/positive.md#陈述)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/order/finite.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/6ee8d9a0c39f0ace44f26111eaec8b278d535523/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/order/finite.md#结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 非零线段缺陷要求穿孔邻域保有临界量级

`punctured-cloud` · 已排除的路线 · 候选 · 条件性

若实际切线有非零线段缺陷，删去精确的两处位置以后，其邻域仍须保有临界量级。若某阶极点系数与一保持正距，还得到双样本距离下界。

* 条件：采用点数消去、穿孔管、团内探测及双样本估计的候选输入。系数离一为额外未证条件，反向上盖待证。
* 范围：给定切线的两处精确位置及其穿孔邻域。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 纯噪声场下的胞内二点一致集中

`pure-noise-cell-covariance-concentration` · 候选 · 条件性

边长 k 的格胞和固定倍缓冲内，对任意观测子集施加独立实高斯场 z_x，方差 ε/(k³q_k)，q_k 为轴向零场二点。令 C_{jl}(z) 为截断二点，G_{jl} 为零场二点。对胞内距离至少 c_*k 的所有点对同时有 P(max |C_{jl}(z)−G_{jl}|/q_k>α)≤Ce^{-c/ε}。线性响应 P_j=q_k^{-1/2}∑_xG_{jx}z_x 满足 P(max_j|P_j|>u)≤Ce^{-cu²/ε}，u≥√ε。

* 条件：采用局部缺口的三维原格输入、有序边界相对投影和三点梯度的乘积论证。场为纯高斯噪声。α>0、缓冲倍数与 c_*>0 固定。
* 范围：有限维估计，0<ε≤ε₀，常数对 k 和观测子集一致。k 在固定有界范围时可包含近对和对角。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L45](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L45)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/uniform.md#所需的一致性](https://github.com/ACACIA0047/research-atlas-cache/blob/36b8fa4cb896898c3dccc6216df7fe414e13b79f/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/uniform.md#所需的一致性)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 沿实际磁切线的径向热键核与格差收敛

`radial-thermal-kernel-difference-limit` · 候选 · 条件性

在三维最近邻、单位耦合、零场的临界无限体积自由态中，置 B(x)=σ_x σ_{x+e₁}、H_B(x)=Cov(B(0),B(x))。给定归一化磁场收敛到实际磁切线 X 的尺度列，选径向参考磁窗，取热插入归一化 λ_n≍P(1,n)⁻¹，其中 P(1,n) 是从尺度 1 到 n 的双臂尺度。对 x≠0，λ_n² H_B([nx]) 收敛到径向核 h_X(|x|)，且 h_X(1)≍1。在分离紧集上，任意固定阶 k 的格差有 C_k n⁻ᵏ 的界，相应缩放格差局部一致收敛。

* 条件：承接计数段的热与剪切候选前提。此段具体使用热插入 (1)、双端热量 (1) 与固定倍比较、热上盖 (2)、差分去窗中的三个格方向及截断 Fourier 论证，并使用实际磁切线的旋转不变性。
* 范围：沿给定实际磁切线的尺度列，取固定阶格差，局部一致性限于与零分离的紧集。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L73-L78](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L73-L78)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L61-L71](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/bias.md#L61-L71)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:42:17+08:00

### 同一稀疏报告下远场扰动的二点均方估计

`remote-field-covariance-stability` · 候选 · 条件性

在第 n 级真格面表的两个完整不同子块 U,V 上，用同一份布朗报告比较两组有序先验实场后的协方差。令 r 为第 n 级半径，D≥10r 为到两场变化站的最短距离，l 为到两场全部非零初始场的最短距离。写 a=√q_D，若仅一站变化则 a=q_D。跨块协方差差的平方和期望除以 |U||V|a²q_r 至多 C min(1,(r/l)^{2ν})+Ct^ρ exp(C√(nt))，其中 q_r 为轴向零场二点。

* 条件：采用数字表、接线臂与有号首项、任意实背景赔率比较、远端磁荷上盖及相对实际边界差的有号投影，均为工作输入。两组有限支撑有序实场可含单侧相容硬钉。观测表包含 U,V 并满足统一计数上盖，其余观测站与 U∪V 距离至少 10r_{n−1}。
* 范围：0<t≤t₀，报告可由任一真实先验产生，在同一报告值下比较。估计是块平均均方，允许共同外钉。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L47](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/INDEX.md#L47)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/variation.md#两份先验与同一份报告值](https://github.com/ACACIA0047/research-atlas-cache/blob/2545a696c1ab5fc386a0104c98a2d991c1c55f76/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/transport/bridge/variation.md#两份先验与同一份报告值)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 单侧共同极值固定二点与两种响应核

`single-extremum-common-kernels` · 候选 · 条件性

在高斯窗远端磁荷统一定标的三维临界自由 Ising 切线族中，若存在一个场同时最大化所有非负紧支源的磁荷，或同时最小化，则全族共享纯幂二点 A|x−y|^{-2Δ}、磁荷在零源处的三阶导数 D³Q_Z(0)，以及热系数作用在两个磁窗乘积上的双线性响应。热系数用同一个非负径向紧支概率窗的平方定标后，热响应核为同一个 C|x−y|^ξ，0<ξ<1。

* 条件：沿用高斯磁荷定标的设定、偏序与候选输入，此单侧推导不调用反演。另以孤立远腿、热秩一及归一热响应为待复核输入。
* 范围：三阶磁荷导数是带一条归一无穷远腿的四点连通量。结论覆盖定标后的全部实际切线。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L44](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L44)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/one-side.md](https://github.com/ACACIA0047/research-atlas-cache/blob/54994a123d69ae446064809dbadcda21fb483918/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/field/one-side.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 单条切线的线段缺陷反演

`single-tangent-segment` · 候选 · 条件性

对实际磁场切线 X，开线段内的逆质量迹缺陷有实解析密度，磁质量测度可以有奇异部分。若开段缺陷在非空开集上消失，则单磁波上的截锥长度平方压缩型等于真实磁质量导数能量型，即 ‖ΛJf‖²=∫|f′(M)|²dρ_X(M)，其中 Λ 为截锥内部长度算子，J 为单磁波嵌入，ρ_X 为真实磁质量。

* 条件：真面移动截锥、磁质量支撑及线段缺陷分布的候选输入。型等式另需开段缺陷在非空开集上为零。
* 范围：任一条实际切线，开段内部，无需幂律或磁权平均。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/light/single.md#单条切线的线段公式与磁质量导数](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/light/single.md#单条切线的线段公式与磁质量导数)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 磁尺度的滑动双侧幂界

`sliding-magnetic-powers` · 候选 · 条件性

在三维最近邻临界零场无限格自由态中，令 g_s=E[σ₀σ_{⌊s⌋e₁}]^{1/2}。有 1/2<a≤b<3/4 及统一正常数 c,C，使 c(r/R)^b≤g_R/g_r≤C(r/R)^a。

* 条件：使用子列稿的谱与尺度比较、有限图四点不等式、场紧性、排除 Coulomb 长窗的两类谱及四点刚性输入，以及全尺度平方泡下增长。
* 范围：任意起终半径 1≤r≤R。结论是滑动界，正则变化和磁指数存在性仍未确定。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/rigidity/upper.md](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/rigidity/upper.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 平方边际分支上高温侧的磁化率、泡图与相关长度指数

`square-marginal-high-temperature-exponents` · 候选 · 条件性

记 $t=\beta_c-\beta$，$\chi(t)=\sum_xG_\beta(x)$，$B(t)=\sum_xG_\beta(x)^2$，$q_c(r)=G_c(re_1)$，$p_*=\liminf_{r\to\infty}[-\log q_c(r)]/\log r$。若 $p_*\ge3/2$，则 $p_*=3/2$，$G_c(x)=|x|^{-3/2+o(1)}$，块方差 $V_c(R)=R^{9/2+o(1)}$，且 $\chi(t)=t^{-1+o(1)}$，$B(t)=t^{o(1)}$（允许发散），Duminil-Copin–Panis 的 sharp length $L=t^{-2/3+o(1)}$，每个固定 $k>0$ 的矩相关长度 $\xi_k=t^{-2/3+o(1)}$；按方差比例选的温度满足 $t_R=R^{-3/2+o(1)}$、$L(\beta_R)=R^{1+o(1)}$。另在同一分支 $m(\beta_c,h)=h^{1/3+o(1)}$，$m^+(\beta_c+t,0)=t^{1/2+o(1)}$。因此只要高温侧 $\log\chi/\log(1/t)$ 或 $\log\xi_2/\log(1/t)$ 有偏离 $1$ 或 $2/3$ 的聚点，就推出临界非高斯子列。另有位置一致的热响应界 $0\le G_c(x)-G_{\beta_c-t}(x)\le6\int_0^tB(s)\,ds$。

* 条件：指数结论以分支前提 $p_*\ge3/2$ 为条件。“偏离即非高斯”一步引用仓内 $p_*<3/2$ 分支的非高斯结论（four-source-bubble 的 four-point.md，依赖 ising-model-cache 有限图首碰换源不等式 (14)）。
* 范围：只在对数比（幂指数）意义下定位，$o(1)$ 均指指数修正；不确定 $L(\beta_R)/R$ 的极限。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/ATTEMPT.md#高温尺度的定位](https://github.com/ACACIA0047/research-atlas-cache/blob/9791db76c632ae58019b17da943d5e9fc67d48d8/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/ATTEMPT.md#高温尺度的定位)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:25:10+08:00

### 双域热臂的滑动上界与两种下界

`thermal-arm-sliding-bounds` · 候选 · 条件性

在三维最近邻临界零场无限格自由态中，令 q_s=E[σ₀σ_{⌊s⌋e₁}]，P(r,R) 为从 0 和 re₁ 在两份独立自旋的一致域、分歧域分别走实臂到半径 R 的双臂概率除以 qᵣ，短比例按原文取 P=1。有 γ,η>0，使 P(r,R)≲(q_R/q_r)(r/R)^γ，同时 P(r,R)≳(q_R/q_r)(r/R)^{1−γ}。盒边比较另给 P(r,R)≳χ_r/χ_R≳(r/R)^{2−η}，χ_s 为半宽 s 格盒内二点之和。

* 条件：二阶外幂界沿用热秩一的全尺度前提。盒边界采用热乘积、偶混合与无根双臂、小盒命中、局部 Harnack 及严格滑动磁幂。原文所述应力替代证法另以镜奇首项、热双臂准乘、分离应力和平移公式为待复核输入。
* 范围：全宽比较 1≤r≤R。严格小于二指热尺度的滑动幂上界，热指数存在性未预设。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/REFERENCE.md#L20-L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/thermal/wedge.md](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/thermal/wedge.md)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/scale/boundary.md](https://github.com/ACACIA0047/research-atlas-cache/blob/176765b935e662a20e33dddc35752164c423705c/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/scale/boundary.md)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/defect/thermal-bound.md](https://github.com/ACACIA0047/research-atlas-cache/blob/8ae28ad0585d09ce6b663215d1d19955343c0cb8/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/defect/thermal-bound.md)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:04:26+08:00

### 单枚切线上两磁点对完整向量交换的一维压缩

`two-magnetic-point-vector-calibration` · 候选 · 条件性

固定一枚实际切线 $X$。$y<z$ 为共同时间与纵坐标为零的两个磁点的横坐标，$L=z-y$，$\theta(w)=w(1-w)$，$K=K_X$ 为其二点，$P(L,w)=P_X(L,w)$ 为 20261211-conformal-locality 端点剖面稿定义的剖面函数，$C(L)=-LK'(L)/2$；$Z=J_t1$，$N_k=\nu(k)Z$，$v_k=J_t\frac{k^2}{M^2+k^2}-J_w\frac{kM}{M^2+k^2}$，$\zeta_{y,z}$ 为共同纵动量截面。则按分布有 $\langle\zeta_{y,z}(k),N_k\rangle=\frac{(kL)^2}{2}\int_0^1e^{ik(y+wL)}P(L,w)\,dw$，$\langle\zeta_{y,z}(k),v_k\rangle=\frac{(kL)^2}{2}\int_0^1e^{ik(y+wL)}(P(L,w)-C(L)\theta(w))\,dw$，二者之差为 $C(L)(\int_0^1e^{ik(y+wL)}dw-\frac{e^{iky}+e^{ikz}}{2})$。即这枚切线上完整向量交换的这条一维压缩只读二点的普通平移导数，形状由完整向量式给定，系数由穿过整平面的平移 Ward 定出；$N_k$ 读数对全部 $k$ 为零等价于线段缺陷为零。

* 条件：以 20261211-conformal-locality 的两横窗、端点剖面、换轴不变性、内段配对与线段公式，本单元单切线质量波 (orbit/fiber.md)，以及 20261211-ising-c4-02-entropy 的单切线向量式 (1)–(3) 为候选输入。
* 范围：单枚切线上的压缩标量等式，没有把 $\zeta$ 认作两原子的普通共同谱向量；形状本身不能决定 $P$，尚未得到令 $P$ 恒零的等式或严格界，仍缺单项的符号。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/global/line.md#结果](https://github.com/ACACIA0047/research-atlas-cache/blob/4d6cf69a452152fde58731a01c73bd2bab097647/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/global/line.md#结果)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/global/line.md#限制](https://github.com/ACACIA0047/research-atlas-cache/blob/4d6cf69a452152fde58731a01c73bd2bab097647/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/global/line.md#限制)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#两点压缩与有标记的热浴](https://github.com/ACACIA0047/research-atlas-cache/blob/41bcf38ea8aa95639c9071cb492741d00c2ca24e/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#两点压缩与有标记的热浴)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 非零内段缺陷迫使二点邻域质量下界

`two-point-neighborhood-mass` · 候选 · 条件性

实际切线若有线段内段缺陷，则正长度上的接触波，在各个二点剖面区间的 ε 邻域内，谱质量至少为 cε^{4β−2}，其中 4β−2<1。

* 条件：采用二点分布邻域的候选估计，前提为该切线有非零内段缺陷。
* 范围：逐条切线、正长度上的二点剖面区间及其 ε 邻域。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 温变与临界小磁窗的方差可比

`variance-comparability` · 候选 · 条件性

对于同一实际三维 Ising 临界磁切线 X 及沿原列取得的齐次温变零场自由磁律 Y，取中心与尺度相同的非负光滑概率磁窗，窗半径为 ρ。X、Y 各自的磁窗二阶矩均与沿原格序列的 (uR gρR)² 的上极限和下极限可比，其中 uR 是共同的磁单位，gs 是临界距离 s 的自旋二点函数的平方根。两个方差的可比性足以把截顶磁平方的热荷上下界保留到采用 Y 方差作分母的读数。

* 条件：沿用同一原格磁切线与磁单位、齐次温变自由磁律的升温存在性或降温选相及其候选输入。用双侧局部比较中的二点上盖及固定小比例子窗的下盖，并用临界滑动幂的 2β<2。平面版另用磁平面迹和格层收敛及有界面读数的热荷界，体窗版用磁对热荷的候选输入。截顶阈值 L 固定充分大。原文只要求两个方差可比。
* 范围：沿取到 X 的同一条实际原格序列比较小窗尺度。体窗和平面窗各用自己的归一化和比较常数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L37](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L37)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/local.md#图表内二点](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/local.md#图表内二点)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/cutoff.md#有界的面读数](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/cutoff.md#有界的面读数)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 同一竖线上两点的条件协方差平方平均

`vertical-pair-covariance-second-moment` · 候选 · 条件性

在三维临界 Ising 原格自由态中，π 为零层自旋 ξ 的律，Γξ 为给定 ξ 后上半空间的条件协方差。令 zₙ=(0,n)、zₜ=(0,t)，qᵣ 为全格轴向距离 r 的二点函数。则 Eπ Γξ(zₙ,zₜ)² ≍ qₙqₜ(n/t)³。

* 条件：采用外点灵敏度与 Γξ(zₙ,zₜ)/√qₙ 的逐图样比较，以及外点灵敏度的平方平均。原文用全记录相对密度比较、贴壁根到远点的逐图样乘积、贴壁根平方平均、有号中转、逐图样贴壁和半盒切去边条估计、整面热浴及其贴壁二点统一可和性候选输入、自由壁指数 p>1 和严格滑动幂 1/2<a≤b<3/4。
* 范围：同一竖线，1≤n≤t/32。先在实际底面图样下取条件协方差，再平方平均。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L85-L95](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L85-L95)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L64-L72](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L64-L72)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 侧顶面振幅的平方平均

`wall-amplitude-second-moment` · 候选 · 条件性

在三维临界最近邻 Ising 原格自由态中，令 ξ 为零层自旋，π 为其律，H={x₃≥1}。对 x=(i,n)，令 aₓ(R) 为给定 ξ 后，将以 x 为中心的最大范数盒壁在 H 内的部分分别钉全正、全负时，x 点条件磁化的差，保留根的实际外场。记 qᵣ 为全格轴向距离 r 的二点函数，gᵣ=√qᵣ。则 Eπ aₓ(R)² ≍ qₙ(n/R)³。此处及以下的 ≍ 表示统一的双侧常数比较。

* 条件：采用逐图样贴壁估计、整面热浴及其候选输入。整面热浴用零场自由半空间贴壁二点的统一可和性 supᵢ∑ⱼK(i,j)<∞，原文保留严格表面臂作为候选输入。采用严格滑动幂 c(s/t)ᵇ≤gₜ/gₛ≤C(s/t)ᵃ，s≤t，1/2<a≤b<3/4，以及自由壁指数 p>1。逐图样贴壁估计采用有号中转的输入和半盒切去边条估计。还用平面历史或正梯度表示、逐图样梯度界、有号中转、给定外壁的相对密度比较和全记录相对密度比较。
* 范围：三维临界原格，1≤n≤R。对实际零层边际先取振幅平方再平均。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L5-L20](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L5-L20)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L85-L95](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L85-L95)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L97](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L97)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 贴壁根振幅的三次衰减

`wall-root-amplitude-second-moment` · 候选 · 条件性

在三维临界 Ising 原格自由态中，令 π 为零层自旋的律。对根 (i,1)，给定零层并保留根的实际外场，记 aᵢ*(r) 为以根为中心的最大范数盒壁在上半空间内分别钉全正和全负所得根磁化之差。则 Eπ aᵢ*(r)² ≍ r⁻³。

* 条件：采用整面热浴及其无条件站数的场披露证明，保留零场自由半空间贴壁二点统一可和性及严格表面臂候选输入。采用平面单点有限能、严格滑动幂 c(s/t)ᵇ≤gₜ/gₛ≤C(s/t)ᵃ，s≤t，1/2<a≤b<3/4，和翻号梯度的条件协方差表示。还用带自由壁指数 p>1 的原格逐图样梯度界、逐图样贴壁估计及其候选输入与有限步 Harnack 比较。
* 范围：贴壁第一层任意根，全部整数半径 r≥1，对实际零层边际作平方平均。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L47-L60](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L47-L60)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L24-L29](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L24-L29)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L31-L43](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L31-L43)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 贴壁点到高处点的逐图样界

`wall-to-height-covariance-bounds` · 候选 · 条件性

在三维临界 Ising 原格自由态中给定零层自旋 ξ。设 u=(i,1)、z=(0,n)、N=n+|i|，Γξ 为上半空间条件协方差，gₙ 为全格轴向距离 n 的二点函数的平方根。令 aᵢ*(r) 为保留根 u 实际外场时，以 u 为中心的最大范数盒壁在上半空间内取全正和全负所得根磁化之差。取充分小的固定 c₀，则 Γξ(u,z)≤C aᵢ*(⌊c₀N⌋)gₙ(n/N)ᵖ。对 |i|≤Ln，另有 Γξ(u,z) ≍ₗ aᵢ*(⌊c₀n⌋)gₙ。

* 条件：采用梯度稿的原格点态界、清洁磁化上界、严格自由壁臂 p>1、逐图样贴壁估计及其有号中转与半盒切去边条输入，并用有限步 Harnack 比较和有限能。
* 范围：逐底面图样。第一式适用任意 i 和 n≥1。第二式限于固定 L 的 |i|≤Ln，常数可依赖 L。整数半径取至少一。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L31-L43](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L31-L43)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/wall.md#点与外壁](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/wall.md#点与外壁)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 贴壁根到远点的两段乘积

`wall-to-outer-spin-factorization` · 候选 · 条件性

在三维临界 Ising 原格自由态中给定零层自旋 ξ。令 u=(0,1)，zₜ=(0,t)，Γξ 为上半空间条件协方差。令 a₀*(r) 为保留 u 的实际外场时，以 u 为中心的最大范数盒壁在上半空间内钉全正和全负所得根磁化之差。令 V(n,t) 为 zₜ 的条件磁化随原点最大范数半盒壁 H∩∂Qₙ(0) 的图样改变的最大差。对充分小的固定 c₂，有 Γξ(u,zₜ) ≍ a₀*(⌊c₂n⌋)V(n,t)。两个因子分别只读根附近小盒的底面记录及距原点水平距离至少 n 的底面记录。

* 条件：采用清洁盒有号中转的协方差乘积下界及其候选输入、贴壁点到高处点的逐图样比较、外点灵敏度比较与有限步 Harnack。所引逐图样和灵敏度比较使用半盒切去边条、自由壁指数 p>1、相对密度比较和严格滑动幂 1/2<a≤b<3/4。
* 范围：逐底面图样，n 充分大且 n≤t/32。c₂ 固定后比较常数统一。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L85-L95](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L85-L95)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#清洁中转盒](https://github.com/ACACIA0047/research-atlas-cache/blob/cb03ec58b3b8fae7425d4bb832ef5c6d08d53e82/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/relay.md#清洁中转盒)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 由负转移波动方程反演磁质量

`wave-mass-inversion` · 候选 · 条件性

给定一条实际切线，若负转移的质量波满足所列方程和初值，则全部磁质量配对由单磁长度平方压缩 J*Λ²J 确定。延拓覆盖整个正象限，无需预设磁幂。

* 条件：采用单磁质量与真长度、单条线段公式。对距离 x>0、切口比例 0<w<1，波 F 满足 2wF_{wx}−(xF)_{xx}−xF_{tt}=0，F(w,x,0)=−wD(x,w)，F_t(w,x,0)=0，D 是按距离乘权的开段缺陷。F 在 t=0 附近为一阶连续可微的分布族。由负频插入与标量 Lorentz 变换得到该物理波及初值的衔接待核。
* 范围：单条实际切线与所列负转移波的分布反演。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/light/wave.md#从余弦零点到整个磁质量轴的反演](https://github.com/ACACIA0047/research-atlas-cache/blob/492905b2958218749e2d348f5bfa40551b1480e9/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/light/wave.md#从余弦零点到整个磁质量轴的反演)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 弱齐次正场的热首项和原格增量

`weak-field-thermal` · 候选 · 条件性

令 H>0 为弱齐次场，m(H) 为磁化，s=(Hm(H))⁻¹ᐟ³，e(H)=E_Hε−E₀ε，p_s 为单位到 s 的全格热传递，L 为 L(ε)=1 的热泛函。则 e(H)≍He′(H)≍p_s。对 1≤|x|≪s，正场二点 Q_H(x) 与零场二点 G(x) 的差及其场导数首项分别为 e(H)A(x) 和 e′(H)A(x)，有正幂相对误差，其中 A(x)=L(σ₀σ_x)。A 条件负定，xᵢ≥0、R=|x| 充分大时，ΔᵢA(x)≍(1+xᵢ)q_R/(R²p_R)，q_R 为轴向零场二点。

* 条件：采用热首项、场导数、谱测度或中性场、严格斜率及格点增量的候选输入。移动频带和高阶量的跨格宽比较待证。
* 范围：弱正场及热尺度以内的二点首项。增量限指定正坐标方向和充分大的格点距离。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖](https://github.com/ACACIA0047/research-atlas-cache/blob/bb97a01bd9d749e3e5bbd514b29b0c99d83be55e/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/result.md#可复用的结论与依赖)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 整面热浴的一步损失

`whole-plane-heat-bath-loss` · 候选 · 条件性

在三维临界 Ising 原格自由态中，令 π 为零层自旋 ξ 的律，T f(ξ)=E[f(η)|ξ] 为由实际下一层 η 定义的一步传递，v(ξ)=ξ₀。记 Dᵢ 为第 i 站取正与取负时函数值之差的一半，ℰ(f)=∑ᵢEπ Var(f|ξ≠ᵢ)，qₙ=⟨v,Tⁿv⟩。则 ∑ᵢEπ|DᵢTⁿv|² ≍ ℰ(Tⁿv) ≍ qₙ/n。

* 条件：采用整面热浴的双向形式比较，其前提为零场自由半空间贴壁二点的统一可和性 supᵢ∑ⱼK(i,j)<∞，原文保留严格表面臂作为候选输入。采用平面单点有限能、实际平面传递的自伴正压缩性质，以及严格滑动幂 c(s/t)ᵇ≤√(qₜ/qₛ)≤C(s/t)ᵃ，s≤t，1/2<a≤b<3/4。
* 范围：所有整数 n≥1。求和遍及整张平面，期望取真实平面边际。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L24-L29](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/second.md#L24-L29)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/layer.md#一步物理传递与整面单站热浴的双向比较](https://github.com/ACACIA0047/research-atlas-cache/blob/4c6016cdb4bde201563a7dff87ee6322f57ba903/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-05/layer.md#一步物理传递与整面单站热浴的双向比较)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:39:45+08:00

### 正光向动量上的零长度核平凡

`zero-length-kernel` · 候选 · 条件性

每条实际切线的正光向动量 b>0 部分，真实长度算子 Λ 的核为零。

* 条件：采用窄窗压缩、切口两侧相等及所引近零质量紧性的候选输入。
* 范围：逐条实际切线，仅 b>0。正长度处的二点邻域问题仍开放。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

## 共形与旋转

### 有界剖面共轭的质量范数界

`bounded-profile-mass-bounds` · 候选 · 条件性

设 M 为内部非负质量，μ 为交换正算子值概率测度，g 为函数及各阶导数均有界的实光滑剖面。令 U_g=e^{iμ(g)}、Z_g=i[M²,μ(g)]、Γ_g=μ((g′)²)−μ(g′)²。对 v∈Dom M，有 |Z_g(v,v)|≤2‖Mv‖‖√Γ_g v‖，且 |‖MU_gv‖−‖Mv‖|≤‖√Γ_g v‖。

* 条件：沿用同一增广网和实际切线上的上游候选输入「分离横窗的推论 (1)」或「08 的支配刚性」，以及「二阶矩 (1)」即 μ(x²)=h，μ(x)=0。使用有界剖面的内部质量二次型及其对所有实参数的正性。
* 范围：逐条实际切线的 Dom M，Z_g 按型理解。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L18-L23](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L18-L23)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L7-L16](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L7-L16)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:36:09+08:00

### 有界剖面的内部质量二次型

`bounded-profile-mass-form` · 候选 · 条件性

设 M 为内部非负质量，μ 为交换正算子值概率测度，令 F=μ(f)、G=μ(g)，其中 f、g 为函数及各阶导数均有界的实光滑剖面。在 Dom M 上有 e^{-itG}M²e^{itG}=M²+tZ_g+t²Γ_g，其中 Z_g=i[M²,G]，Γ_g=Γ_{gg}，且 Γ_{fg}=½[F,[M²,G]]=μ(f′g′)−μ(f′)μ(g′)。

* 条件：在同一增广网和实际切线上，使用上游候选输入「分离横窗的推论 (1)」和「二阶矩 (1)」。前者给出 ½[G_f,[ℒ,G_g]]=G_{f′g′} 及 R_g=0，其中 ℒ=−∂_Y²+M²，G_f=μ(f(Y+·))，也可换为「08 的支配刚性」。后者给出 μ(x²)=h，且设 μ(x)=0。局部化使用「调和波的内部型」的局部化及图连续性与「二重对易子 (1)」的二次型共轭。
* 范围：逐条实际切线的内部质量图域。交换子均按型理解，局部化可取到每个横向坐标 Y，且无须调和波、伸缩平均或应力质量密度下界。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L7-L16](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L7-L16)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/local.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/local.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/orbit.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/bd98dc04951692ca299d0969ec06181c0b7a5416/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/orbit.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/harmonic.md#内部型](https://github.com/ACACIA0047/research-atlas-cache/blob/bd98dc04951692ca299d0969ec06181c0b7a5416/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/harmonic.md#内部型)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/metric.md#输入与结论](https://github.com/ACACIA0047/research-atlas-cache/blob/32d4d6a4f32d624c7251ab5abaa27bc55c124917/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/metric.md#输入与结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:36:09+08:00

### 截锥长度平方的精确共轭型

`cone-length-conjugation-form` · 候选 · 条件性

在实际磁切线的光向分解中，令 b 为光向动量，Y 为横向质心，k=−i∂_Y，M 为内部非负质量，h 为截锥内部长度平方，Q=b(Y²+h)，且 a=(k²+M²)/(2b) 于 b>0。令 d=(i/4)[M²,h] 为内部连续型，D=½(Yk+kY)+d。酉 e^{icQ} 保持公共型域 Dom√a∩Dom√Q，且在其上 e^{-icQ}ae^{icQ}=a+2cD+2c²Q，满足 |D(v,v)|≤√2‖√a v‖‖√Qv‖。

* 条件：在同一增广网和实际切线上，使用上游候选输入「分离横窗的推论 (1)」或「08 的支配刚性」，以及「二阶矩 (1)」即 μ(x²)=h，μ(x)=0。
* 范围：逐条实际切线。等式按型理解，覆盖全部正 b；在 ker b 上将 D 取零后，等式成立于整个公共型域。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L79-L88](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L79-L88)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:36:09+08:00

### 斜向方格单侧比较给出共形切线

`diagonal-plaquette-conformal-tangent` · 候选 · 条件性

在三维最近邻、单位耦合、零场、精确临界的无限体积自由态中，令 F(x)=σ_x σ_{x+e₁+e₂}−σ_{x+e₁} σ_{x+e₂}，m_n 为 √2 n 的取整距离。若斜向配对 E[F(0)F(n(e₁+e₃))] 除以最终为正的横向配对 E[F(0)F(m_n e₃)] 的下极限非负，则至少有一条共形磁切线。

* 条件：假定所述原格比值下极限非负。除回归平衡和固定点选择外，其余依赖与完整比较相同，保留固定倍率传播及轴向稿的候选前提。固定倍率传播使用双镜 (1)–(2)、正向 (1)–(4)、剪切 (1)–(6)、换路、两端整张核 (1)、原格臂、格上分离点极限、应力点表示、切线紧性，方格传递另用薄层逼近、强核稿 (5) 和单位方格谱底原稿的第三轴移送。轴向稿使用最近邻主项 (4)、定标 (3)、分离守恒与核界、应力换算与连续性及迹判据，各保留原候选前提。
* 范围：存在性结论，至少一条实际磁切线共形。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/face.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/face.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/face.md#四十五度](https://github.com/ACACIA0047/research-atlas-cache/blob/130c672430e0fa1e954875f59aace698f5bf9c75/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-trace-ward/face.md#四十五度)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:42:17+08:00

### 抛物线与有界剖面的混合共轭

`mixed-profile-mass-form` · 候选 · 条件性

设 M 为内部非负质量，μ 为交换正算子值概率测度，h=μ(x²)，V=Dom M∩Dom√h。对函数及各阶导数均有界的实光滑剖面 g，令 U(t)=e^{ith}、U_{sg}=e^{isμ(g)}、d=(i/4)[M²,h]、Z_g=i[M²,μ(g)]、Γ_g=μ((g′)²)−μ(g′)²。在 V 上，(U(t)U_{sg})*M²(U(t)U_{sg})=M²+4td+sZ_g+4t²h+4tsμ(xg′)+s²Γ_g。另有 U(−t)dU(t)=d+2th，U_{sg}*dU_{sg}=d+sμ(xg′)，U(−t)Z_gU(t)=Z_g+4tμ(xg′)。μ(g) 保持 V，且 i[d,μ(g)]=μ(xg′) 为连续型，μ(xg′) 受 ‖g′‖∞√h 控制。

* 条件：在同一增广网和实际切线上，使用上游候选输入「分离横窗的推论 (1)」或「08 的支配刚性」，以及「二阶矩 (1)」即 μ(x²)=h，μ(x)=0。
* 范围：逐条实际切线的公共图域，对任意实数 s、t 成立。交换子 i[d,μ(g)] 按 V 上可微的有界剖面群理解。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L67-L77](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L67-L77)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L27-L40](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L27-L40)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:36:09+08:00

### 有限对数轨道窗的模平移测度

`orbit-window-profile-measure` · 候选 · 条件性

固定任意实际磁切线 X，令 X_t=σ_tX，其中 σ_t 为对数伸缩流。在任意长度为一的对数区间 I 上，取按 t 标记的直积分 ∫_I^⊕ H_{X_t}dt，或以非负有界权 ω(t)dt 作直积分。采用光向分解时，有界光滑剖面 g 的模平移满足 H_g=b∫g(Y+x)μ(dx)，K(W_g)=e^{iH_g}K(W)。这里 b 是光向动量，Y 为横向质心，K(W) 和 K(W_g) 分别是原楔及剖面变形楔的标准实子空间。内部测度 μ 为交换正算子值概率测度，与截锥内部长度平方 h 强对易，一阶矩为零，二阶矩 κ≤h。不同剖面的生成元彼此交换。

* 条件：采用「单纤维稿」的光向分解，保留「08 有界剖面推导」的上游候选性质。原文允许单纤维谱测度 ρ_{j,X} 的有界密度尚未建立，并且此处无须三点的输出动量光滑性或 κ=h。
* 范围：任意一条实际磁切线的长度一对数轨道窗。所有对象按 t 分解，重复出现的切线仍保留各自的 t 标签。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/ward.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/bd98dc04951692ca299d0969ec06181c0b7a5416/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/ward.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/ward.md#指定纤维的结论](https://github.com/ACACIA0047/research-atlas-cache/blob/bd98dc04951692ca299d0969ec06181c0b7a5416/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/ward.md#指定纤维的结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/fiber.md#命题](https://github.com/ACACIA0047/research-atlas-cache/blob/32d4d6a4f32d624c7251ab5abaa27bc55c124917/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/fiber.md#命题)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:36:09+08:00

### 抛物线质量共轭线性型的界

`parabolic-linear-form-bound` · 候选 · 条件性

设 M 为内部非负质量，μ 为交换正算子值概率测度，h=μ(x²)。取 p_j(x)=x²/(1+x²/j²)。在 Dom M∩Dom√h 上，有界剖面的连续型 i[M²,μ(p_j)]/4 逐对收敛至连续对称型 d，且 |d(v,v)|≤‖Mv‖‖√h v‖。在 Dom M²∩Dom h 的共同测试域上，极限给出 (i/4)[M²,h] 的通常伴随配对。

* 条件：在同一增广网和实际切线上，使用上游候选输入「分离横窗的推论 (1)」或「08 的支配刚性」，以及「二阶矩 (1)」即 μ(x²)=h，μ(x)=0。
* 范围：逐条实际切线的公共图域上的型收敛和对角界。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L42-L51](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L42-L51)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L27-L40](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L27-L40)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:36:09+08:00

### 无界抛物线剖面的内部质量二次型

`parabolic-mass-form` · 候选 · 条件性

设 M 为内部非负质量，μ 为交换正算子值概率测度，h=μ(x²)，p(x)=x²。令 V=Dom M∩Dom√h、U(t)=e^{ith}。存在连续对称型 d，使 U(t)V=V，且在 V 上 U(−t)M²U(t)=M²+4td+4t²h。抛物线剖面的混合二次项为 Γ_{pg}=2μ(xg′)，其中 g 为函数及各阶导数均有界的实光滑剖面，对角二次项为 Γ_p=4h。d 的归一为 (i/4)[M²,h]。

* 条件：在同一增广网和实际切线上，使用上游候选输入「分离横窗的推论 (1)」或「08 的支配刚性」，以及「二阶矩 (1)」即 μ(x²)=h，μ(x)=0。
* 范围：逐条实际切线的公共图域 V。交换子归一在 V∩Dom M²∩Dom h 上是通常的伴随配对，一般情形以图极限定义。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L27-L40](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L27-L40)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:36:09+08:00

### 抛物线剖面酉群的强图收敛与连续性

`parabolic-strong-graph-convergence` · 候选 · 条件性

设 M 为内部非负质量，μ 为交换正算子值概率测度，h=μ(x²)，V=Dom M∩Dom√h。取 p_j(x)=x²/(1+x²/j²)。对每个 v∈V 和实数 t，e^{itμ(p_j)}v 在质量图范数中强收敛到 e^{ith}v。抛物线剖面酉群 t↦e^{ith} 在 V 上强连续。

* 条件：在同一增广网和实际切线上，使用上游候选输入「分离横窗的推论 (1)」或「08 的支配刚性」，以及「二阶矩 (1)」即 μ(x²)=h，μ(x)=0。
* 范围：逐条实际切线，对公共图域中的每个向量及固定实参数成立。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L53-L63](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L53-L63)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L42-L51](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L42-L51)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:36:09+08:00

### 单枚尺度协变切线处分块映射的非收缩谱只来自偶标量初级态

`radial-block-spectrum-even-scalar-primaries` · 候选 · 条件性

固定一枚具有尺度律的实际切线 $X$，取其立方对称精确报告的字母状态 $Q=q(X)$，以及 $b$ 倍解析分块映射在 $Q$ 处的线性化 $A$，在翻号偶、立方对称的条件比空间 $\mathcal B_\alpha^{\rm sym}$ 中计算。记 $E_d$ 为球面生成元中径向能量 $d$ 的翻号偶、$O(3)$ 标量初级态空间。则 $\operatorname{spec}(A)\cap\{|\lambda|\ge1\}=\{b^{3-d}:0<d\le3,\ E_d\ne0\}$，这些特征值全部半单，实特征空间与 $E_d$ 同维且自然同构；特别是不动点方程的线性核恰为 $E_3$，报告变量不额外带入中性方向。这是关于该枚切线 $X$ 的陈述。

* 条件：以该切线 $X$ 自身的尺度律为前提。以 20261211-conformal-locality 的共形提升（ward/sum，使用该切线的尺度律）、球面空间 (2)–(3)、低能谱与无穷远读数为候选输入，另用本单元精确报告、微分与投影稿；关键一步把外投影低能系数为零的局部读数残差转成仪器微分。
* 范围：只控制这一枚切线处的线性化，不假定、也不推出其他实际切线的尺度律，不给非线性流的定号。原稿称此链仍需独立审读。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/spectrum/value.md#紧解析映射在尺度协变切线处的非收缩谱](https://github.com/ACACIA0047/research-atlas-cache/blob/a718bd1f2b427fbf4f4a8881a0b3956a1c6a7545/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/spectrum/value.md#紧解析映射在尺度协变切线处的非收缩谱)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/spectrum/value.md#谱结论](https://github.com/ACACIA0047/research-atlas-cache/blob/a718bd1f2b427fbf4f4a8881a0b3956a1c6a7545/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/spectrum/value.md#谱结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#径向谱识别](https://github.com/ACACIA0047/research-atlas-cache/blob/41bcf38ea8aa95639c9071cb492741d00c2ca24e/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/ATTEMPT.md#径向谱识别)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 截锥共轭型与径向保楔的算子核条件

`radial-operator-core-obstruction` · 已排除的路线 · 候选 · 条件性

设 Q=b(Y²+h) 为截锥长度平方，a=(−∂_Y²+M²)/(2b) 于 b>0，D=½(Yk+kY)+d，其中 k=−i∂_Y，d 是内部质量平方在 e^{ith} 共轭下的线性系数的四分之一。公共型域上的 e^{-icQ}ae^{icQ}=a+2cD+2c²Q 只能直接给出型等式。径向保楔的算子论证另需自伴 D 及共同本质自伴核上的算子等式，包括 e^{icQ} 将核向量送入 Dom a。内部长度平方酉群 e^{ith} 的抛物线和混合剖面型等式仍留下 d 的自伴实现待构造。

* 条件：型等式沿用同一增广网和实际切线上的上游候选输入「分离横窗的推论 (1)」或「08 的支配刚性」，以及「二阶矩 (1)」即 μ(x²)=h，μ(x)=0。
* 范围：逐条实际切线。从公共型域恒等式直接转入径向保楔算子核论证的障碍。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L92](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L92)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L79-L88](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/review/internal.md#L79-L88)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/loss/radial.md#核条件下的结论](https://github.com/ACACIA0047/research-atlas-cache/blob/32d4d6a4f32d624c7251ab5abaa27bc55c124917/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/loss/radial.md#核条件下的结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:36:09+08:00

### 反射正欧氏场中自旋 ℓ 局部读数的远距衰减上盖

`reflection-positive-spin-readout-decay-bound` · 候选 · 条件性

设 $\mathcal Q$ 为 $\mathbb R^3$ 上实广义场（允许有限多分量）的概率律，平稳、欧氏不变且反射正，不需尺度律、稠密磁插入或壳分隔。令 $F(z)$ 为中心在 $z$、半径 $R>0$ 球内同一读数沿平移得到的一族实向量，按 $O(3)$ 自旋 $\ell\ge1$ 的某个实正交不可约表示变换（允许两种中心反演符号），$M=\|F(0)\|_{L^2(\mathcal Q)}$，$C(x)=E_{\mathcal Q}F(0)F(x)^\top$。则 $E_{\mathcal Q}F=0$ 且 $\|C(x)\|\le C_\ell M^2(1+|x|/R)^{-2\ell-1}$。若 $F$ 只二次可积、但在半径 $R\ge1$ 的球中有任意次 $O_N(R^{-N})$ 的二次范数局部逼近（可快速局部化），仍有 $\|C(x)\|\le C_F(1+|x|)^{-2\ell-1}$；两枚自旋分别为 $\ell,k\ge1$ 的可快速局部化读数的混合二点为 $O((1+|x|)^{-\ell-k-1})$。证明由反射空间平移谱的正矩阵测度表示与欧氏转动诱导的谱变换（Lorentz 型推动）给出低能谱质量上界。

* 条件：使用 20261211-scale-rigidity 单元 mirror/boost.md (4)–(6) 的谱变换与角带计数，以及本单元 cone.md 的反射空间平移谱（均为候选推导）。用于双层输入时另需 bilayer.md 给出的双层报告律的欧氏不变性与反射正性。
* 范围：没有给自旋零读数的无条件远距可积性；自旋一的指数三在三维只够对数损失，自旋二的指数五足以识别缓变剪切的方差密度（用于应力迹下界）。未经独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/infrared.md#命题](https://github.com/ACACIA0047/research-atlas-cache/blob/30a83c94bcbb73ce7a2279ddb02bbbcbf2d0de6a/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/infrared.md#命题)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/infrared.md#快速局部化](https://github.com/ACACIA0047/research-atlas-cache/blob/30a83c94bcbb73ce7a2279ddb02bbbcbf2d0de6a/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/relative/infrared.md#快速局部化)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 由尺度协变提升到共形协变

`scale-to-conformal` · 候选 · 条件性

三维最近邻临界零场自由态的一条非零实际磁切线 X，若为欧氏不变并有磁维数 Δ 的尺度律，则满足特殊共形 Ward 恒等式。对特殊共形变换 g_b、其局部长度因子 Ω_b 和变换后场 X^b=Ω_b^Δ X∘g_b，任一实光滑紧支磁窗的特征泛函在 b=0 沿各坐标方向的一阶导数为零。由此得到该切线的共形协变。

* 条件：该切线平移、旋转、反射不变且对每个 a>0 有 a^Δ X(a·) 与 X 同律。采用欧氏不变和分离正则、基本尺度比较、矩紧性和 Wick 上盖、全尺度平方泡与严格滑动上幂、全正臂、有号场端面比较、错配屏蔽、镜面折叠、碰撞估计、条件似然、分层变形、单元替换及求和的候选输入。
* 范围：只在一条已具尺度律的实际切线上，变换后的测试位于远离极点的开集。不需预先构造应力或选定原格收敛速度。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ATTEMPT.md#三维临界-ising-的全律唯一性与共形协变)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ward/sum.md#尺度协变的磁场切线满足特殊共形-ward-恒等式](https://github.com/ACACIA0047/research-atlas-cache/blob/c9e92109f634514b4db27c347f0f1dc40b7b2a10/problem/0013-three-dimensional-ising-limit/attempt/20261211-conformal-locality/ward/sum.md#尺度协变的磁场切线满足特殊共形-ward-恒等式)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T18:53:20+08:00

### 单条实际切线的模平移与伸缩协变

`single-tangent-profile-measure` · 候选 · 条件性

对任意单独指定的实际磁切线 X，在其光向分解中，有界光滑剖面 g 的模平移为 H_g=b∫g(Y+x)μ_X(dx)，K(W_g)=e^{iH_g}K(W)。其中 b 是光向动量，Y 是横向质心，K(W) 和 K(W_g) 是原楔及剖面变形楔的标准实子空间。μ_X 是交换正算子值概率测度，与截锥内部长度平方 h 强对易，且一阶矩为零、二阶矩 κ_X≤h。若 U_a 是由 σ_{log a}X 到 X 的内部换元酉，则 U_a μ_{σ_{log a}X}(E)U_a^{-1}=μ_X(aE)，U_a κ_{σ_{log a}X}U_a^{-1}=a^{-2}κ_X。

* 条件：采用「单纤维稿」的光向分解，保留「08 有界剖面推导」的上游候选性质。原文允许单纤维谱测度 ρ_{j,X} 的有界密度尚未建立，并且此处无须三点的输出动量光滑性或 κ=h。
* 范围：逐条指定的实际磁切线。伸缩协变式适用于由伸缩相连的两个内部空间，未给出固定切线的内部伸缩不变性。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/ward.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/bd98dc04951692ca299d0969ec06181c0b7a5416/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/ward.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/ward.md#指定纤维的结论](https://github.com/ACACIA0047/research-atlas-cache/blob/bd98dc04951692ca299d0969ec06181c0b7a5416/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/ward.md#指定纤维的结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:36:09+08:00

### 单纤维半侧生成元的上确界范数界

`single-tangent-profile-norm-bound` · 候选 · 条件性

在单条实际磁切线的光向分解中，令 h_g=H_g/b 为剖面 g 的归一化半侧生成元，其中 H_g 为模平移生成元，b 为正光向动量。两个剖面的生成元满足 ‖h_g−h_{g′}‖≤‖g−g′‖∞。

* 条件：保留「08 有界剖面推导」的上游候选性质，使用半侧生成元的谱序和常数平移。
* 范围：单纤维的剖面范数界，原文在将线性传到指定切线时对紧支光滑实剖面使用此界。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/ward.md#指定纤维的结论](https://github.com/ACACIA0047/research-atlas-cache/blob/bd98dc04951692ca299d0969ec06181c0b7a5416/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/ward.md#指定纤维的结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:36:09+08:00

### 指定纤维的剖面线性与模平移

`specified-tangent-profile-measure` · 候选 · 条件性

任意指定的实际磁切线 X 上，剖面生成元的线性适用于全部紧支光滑剖面，并扩充到常数加紧支剖面和有界光滑剖面。有界光滑 g 的模平移为 H_g=b∫g(Y+x)μ_X(dx)，K(W_g)=e^{iH_g}K(W)，其中 b 是光向动量，Y 是横向质心，K(W) 和 K(W_g) 是原楔及剖面变形楔的标准实子空间。μ_X 是与截锥内部长度平方 h 强对易的交换正算子值概率测度，具有零一阶矩及二阶矩 κ_X≤h。若 U_a 为从 σ_{log a}X 到 X 的内部换元酉，则 U_a μ_{σ_{log a}X}(E)U_a^{-1}=μ_X(aE)，U_a κ_{σ_{log a}X}U_a^{-1}=a^{-2}κ_X。

* 条件：保留「08 有界剖面推导」的上游候选性质，扩充使用「08 交换测度稿」的正紧截断和谱序上下夹，以及「代数稿 (4)」。原文允许单纤维谱测度 ρ_{j,X} 的有界密度尚未建立，并且此处无须三点的输出动量光滑性或 κ=h。
* 范围：结论传到每一条单独指定的实际磁切线。轨道窗中的共同满测集用于搬回指定切线。伸缩公式是纤维间的换元关系。
* 与 `single-tangent-profile-measure` 为同一结果
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/ward.md#指定纤维的结论](https://github.com/ACACIA0047/research-atlas-cache/blob/bd98dc04951692ca299d0969ec06181c0b7a5416/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/ward.md#指定纤维的结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/ward.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/bd98dc04951692ca299d0969ec06181c0b7a5416/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/ward.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:36:09+08:00

## 形式化

### Atlas 第 13 题方差归一化的非高斯子列

`ising-atlas-13-variance-nongaussian` · 形式核验

三维最近邻临界零场 Ising 有一列趋零正格距，方差归一化的磁化场沿这条子列得到满足题面要求的标量 OS 极限，并有一个实 Schwartz 测试的边缘分布不是高斯分布。

* 范围：通过 Comparator 的是 VarianceNonGaussian 子声明，不包括共形协变或完整唯一性。
* 原文：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/VarianceNonGaussian.lean#L14-L17](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/acad7c419cf707ee0ed1cd7846e3fac5f60a3167/research/atlas-tangent-lean/output/AtlasTangent/VarianceNonGaussian.lean#L14-L17)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/comparator-13.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/9c37fcf31d8b13ec846f1183cb262b43420a9355/research/atlas-tangent-lean/work/verification/comparator-13.json)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/lean.txt#L49-L51](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d5f1edfaf7f0609d1d30dbea24e3fb0f46e988dc/research/atlas-tangent-lean/work/verification/lean.txt#L49-L51)

### Atlas 第 89 题的方差归一化 OS 子列

`ising-atlas-89-variance-qft` · 形式核验

三维最近邻临界零场 Ising 存在一个自由态和一列严格递减到零的正格距。磁化场按固定探针方差归一化后，场律及全部混合矩收敛到同一非零居中标量 OS 场。极限满足欧氏不变性、增长界、多项式反射正性、任意方向的多项式聚类以及严格正的反射二点配对。

* 范围：第 89 题 Main 的原声明通过 Comparator 默认内核检查。该声明要求子列存在性，不包含全格距唯一性。
* 原文：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Main.lean#L15-L28](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/acad7c419cf707ee0ed1cd7846e3fac5f60a3167/research/atlas-tangent-lean/output/AtlasTangent/Main.lean#L15-L28)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/comparator-89.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/bb0f3b346b57d77e0f91631c1a2dd5c1836c8573/research/atlas-tangent-lean/work/verification/comparator-89.json)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/lean.txt#L41-L43](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d5f1edfaf7f0609d1d30dbea24e3fb0f46e988dc/research/atlas-tangent-lean/work/verification/lean.txt#L41-L43)

### 命题 A 的非零标量 OS 场子列

`ising-os-nonzero-subsequence` · 形式核验

三维最近邻临界 Ising 有一个无限体积自由态、一列趋零的正格距和确定的正场单位，使磁化场在 Schwartz 强对偶上依律收敛，任意有限组实 Schwartz 测试的混合矩沿同一列收敛。极限为非零居中标量场，满足题面的欧氏不变性、OS 公理与增长界。

* 范围：命题 A 只要求存在子列。严格正的反射二点配对给出非零性。
* 原文：[ising-3d-scaling-limit-lean/research/nonzero-qft/output/NonzeroQFT/Challenge.lean#L54-L55](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/6bf8358c0a61d3b0ea87c1e953c123eb9c0d4f65/research/nonzero-qft/output/NonzeroQFT/Challenge.lean#L54-L55)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/nonzero-qft/work/STATE.md#L9-L13](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/b1e4cacaa8ae182d67aa25ebf55dbb902ebffd5c/research/nonzero-qft/work/STATE.md#L9-L13)

### 从全部测试混合矩收敛取得多项式反射正性

`ising-polynomial-reflection-positive` · 形式核验 · 条件性

对三维最近邻临界 Ising 的探针归一化场，若沿正格距列全部混合矩收敛到同一场律的矩，则该场律满足 Atlas 题面定义的多项式反射正性。各项次数可以不同。

* 条件：要求每个格距严格为正且 ProbeMomentsConverge 对同一探针与场律成立。
* 范围：涉及正时间测试的有限多项式和相应反射形式的可积性及非负性。
* 原文：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/output/AtlasTangent/Reflection.lean#L19-L22](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/4a5b475b843dc13b0eea31c222c7991fea12a7ac/research/atlas-tangent-lean/output/AtlasTangent/Reflection.lean#L19-L22)
* 提炼：semantic_extraction，gpt-6.3-astra，2026-12-12T17:17:00+08:00
* 核验：[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/lean.txt#L169-L187](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/d5f1edfaf7f0609d1d30dbea24e3fb0f46e988dc/research/atlas-tangent-lean/work/verification/lean.txt#L169-L187)；[ising-3d-scaling-limit-lean/research/atlas-tangent-lean/work/verification/comparator-89.json](https://github.com/ACACIA0047/ising-3d-scaling-limit-lean/blob/bb0f3b346b57d77e0f91631c1a2dd5c1836c8573/research/atlas-tangent-lean/work/verification/comparator-89.json)

## 其它

### 正相三维磁化率关于正剂量局部可积且剂量测度无奇异部分

`ordered-bilayer-susceptibility-locally-integrable` · 局部复核 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）同一实际磁切线、同一单位、同一格网的两物理层正剂量 $t$ 辅助模型中，令 $\pi_{t,+}$ 为共同正磁源 $h\downarrow0$ 选出的正向态（单层均值 $m_t>0$），$Y_J=X_1(\mathbf1_J)+X_2(\mathbf1_J)$，$V_J=\int_JX_1X_2$，$D_R=(-R,R)^3$，$I=D_{1/2}$，$\chi_t,T_t,B_t$ 分别为 $\operatorname{Cov}_{t,+}(Y_I,Y_{D_R})$、$\operatorname{Cov}_{t,+}(Y_I,V_{D_R})$、$\operatorname{Cov}_{t,+}(V_I,V_{D_R})$ 在 $R\to\infty$ 的极限（允许无穷）。对任意 $[a,b]\Subset(0,\infty)$ 有环带比较 $\Gamma(Y_I,Y_{D_{2R}\setminus D_R})\le C\Gamma(Y_I,V_{D_{AR}\setminus D_{R/A}})+Ce^{-cR^{1/4}}$，进而 $\chi_t\le C(1+T_t)$、$\chi_t\le C(1+B_t)$、$B_t+T_t\le C(1+\chi_t)$，三者在剂量的正紧段局部可积，并有测度等式 $2\,dm_t=T_tdt$、$db(t)=B_tdt$（$b=P'$，$P$ 为双层压强）、$d[tb(t)]=S_t(0)dt/t$；特别 $\partial_{\log t}(tP')=S_t(0)$ 几乎处处成立，没有额外奇异测度。

* 条件：沿用本单元 order/animal.md (1) 的连通块集、route.md (1)–(2) 的固定尺度两臂、order/deficit.md (1) 的无场响应所列候选输入（含原格的全尺度磁幂、单份 FK 巨簇与翻号等估计）。
* 范围：未假定 $\chi_t$ 在每个剂量有限（每个剂量的有界性由 riccati.md 与 order/jump.md 另给）。仅限同切线同格同单位的辅助双层。独立复核只覆盖式 (8) 中鬼点作外根的用法（核对 $N\ge10L$、块至 $4L$、壳从 $2N$ 开始），其余步骤与上游未经独立复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/order/sum.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/9bae0020e32b15927bd59880d020122a9affbecf/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/order/sum.md#结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00
* 核验：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/FORUM.md#2026-12-12-0005-pst--讨论收束](https://github.com/ACACIA0047/research-atlas-cache/blob/502462a74b1c2c5f37c154bcb4776e8585e459dc/problem/0013-three-dimensional-ising-limit/attempt/20261211-tangent-uniqueness/FORUM.md#2026-12-12-0005-pst--讨论收束)

### 右楔平移后再作实 boost 仍满足半圈等式

`boosted-translate-half-turn` · 候选 · 条件性

在零时面迹律的 L² 表示中，令 Ω=1，B(s)=exp(isK) 为 x 方向的实 boost，J 为 x 反射与复共轭之积，U(p) 为时空平移。对任意实数 s、右楔位移 p∈{(t,x,y):x>|t|} 和实有界的右零时半面片迹读数 b，向量 v=B(s)U(p)bΩ 属于 exp(−πK) 的定义域并满足 exp(−πK)v=Jv。

* 条件：沿用能量界及实时间网的设定，采用锐面分隔和单面重建的全部前件，包括所取的标量 OS 重构前件。
* 范围：固定的一条最近邻实际磁切线，右零时半面实有界片迹读数的真空向量经过开右楔内的位移及 x 方向实 boost 后所得的向量。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L45](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L45)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L18](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L18)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L38-L43](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L38-L43)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/energy.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/energy.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:02:47+08:00

### 以温变方差截顶的磁平方的热荷

`clipped-window-thermal-charge` · 候选 · 条件性

设 X 为三维临界最近邻铁磁 Ising 的实际磁切线，Y 为沿同一原格序列、使用同一磁单位得到的齐次温变零场自由态磁律。令 ψ 为单位球内的非负光滑概率窗，ψρ(z)(x)=ρ⁻³ψ((x−z)/ρ)，以 Y 的方差构成磁场上的函数 Uρ(z)(M)=min{M(ψρ(z))²/EY[Y(ψρ(z))²], L}。把同一函数在临界律 X 下解释，保留分母的 Y 方差。按原临界远端热荷单位，其热荷 ℓρ=ΛX(Uρ(0)) 满足 ℓρ ≍ KX(ρe₁)⁻¹ᐟ²，其中 KX 是临界切线上两个分离的归一化热键插入的二点核。

* 条件：原格磁场沿一条实际序列在 S′ 中弱收敛且全部混合矩收敛。沿用候选输入中的临界局部条件估计及其全正臂前提、磁与热滑动幂、磁与热单位、热秩一和远端热荷、分离插入及两端乘积给出的热核比较。Y 取 J=βc+κλR/(3R³) 的真实齐次模型的极限，沿用升温存在性或降温选相及其候选输入，双侧局部比较给出二点估计，截顶热荷使用有界面读数或磁对热荷的候选输入。平面版另需磁平面迹和格层收敛。L 固定充分大。
* 范围：沿取到 X 的同一条实际原格序列。体窗用 ρ⁻³，平面窗用 ρ⁻²，平面取法向平移的平行面。两种约定的常数可不同，充分大的 L 的阈值可依输入而定。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L23-L33](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L23-L33)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L12-L21](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L12-L21)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/input.md#证明所需的量词](https://github.com/ACACIA0047/research-atlas-cache/blob/36958900adeace991e50093971d2db2d9061ed46/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/input.md#证明所需的量词)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/cutoff.md#有界的面读数](https://github.com/ACACIA0047/research-atlas-cache/blob/6939aa939c99c088a147a83e56b4601dcf2ac5b0/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/cutoff.md#有界的面读数)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 每枚实际磁切线的翻号偶空间没有非真空零质量壳

`even-sector-no-massless-shell` · 候选 · 条件性

以 $D_X,\mathbf P_X$ 表实际磁切线 $X$ 的物理 Wightman 平移的能量与二维空间动量，$\mathcal H_X^+$ 表翻号偶空间。则对每一枚实际磁切线，$\mathbf 1_{\{D_X>0,\ D_X^2=|\mathbf P_X|^2\}}\mathcal H_X^+=0$。由聚簇性零动量只有真空，故对切线概率的任意直积分，偶扇区上 $M=0$ 的部分恰为标签函数乘各纤维真空。不区分翻号的版本给完整非真空空间上的同一结论；另有固定局域实单位球、固定能量上限下对整族切线一致的近零壳小量，但未主张正质量与零隔开。

* 条件：以 20261211-ising-kac-fold 的实时间磁网、楔模与圆盘识别、半壳计算与中间因子（含其所用 20261211-tangent-uniqueness 的锐面分隔、平面条件赔率与开壳分隔），20261211-ising-c4-08-even-spectrum 的伸缩搬运、实空间低能投影、齐次波消去、极端配对与实空间对偶，以及单纤维版所需的 20261211-tangent-uniqueness 整核、任意共同实场赔率、片迹与重采样投影为候选输入；连续自旋用 Longo–Morinelli–Rehren 定理 9.3 排除。未用 20261211-ising-c4-08-even-spectrum 关于应力截锥系数为零的待证前件。
* 范围：逐枚切线成立，不要求场律满足尺度律；本身不证明 C。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/massless/README.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/massless/README.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/massless/README.md#任意单纤维版本](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/massless/README.md#任意单纤维版本)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 末次报告条件均值校正下的相对熵恒等式

`final-report-conditional-mean-relative-entropy-identity` · 候选

设 $P,Q$ 为有限维实 Hilbert 空间 $H$ 上有界支撑的两个先验，信号 $S\sim P$，报告 $Z_t=tS+B_t$（$B$ 为独立标准布朗运动），$L_i(t,z)=\log E_i\exp\{\langle z,S\rangle-t\|S\|^2/2\}$，按先验 $i$ 解释报告的后验均值 $m_i=\nabla_zL_i$、协方差 $C_i=\nabla_z^2L_i$。取末精度 $T>0$、$b=T-t$，对 $t<T$ 令 $h=h(t,z)$ 为使两份末次报告条件均值相等的唯一确定性校正：$z+bm_P(t,z)=z+h+bm_Q(t,z+h)$。记 $\delta C=C_P(t,z)-C_Q(t,z+h)$，$A=I+bC_Q(t,z+h)$。若两先验无条件均值相同，则 $D(P_T\Vert Q_T)=\tfrac12\int_0^T(T-t)\,E_{P_t}\|A^{-1/2}\delta C\|_{\rm HS}^2\,dt$；均值不同时右边加 $V(0,0)$（$V$ 为对应的 Legendre 型校正势）。两先验不必有相同协方差或支撑，第二份不必绝对连续于第一份。

* 范围：有限维直接证明（反向热方程、包络求导与 Itô 公式），作者已按包络求导复核，并在双自旋先验上作浮点数值检查（不是证明）。没有跨尺度上盖；连续场版本（limit.md）另依赖错配熵稿的候选前提。即使后验校正的期望抵消，被积项仍可严格为正，要选定全部切线须进一步控制这份平方费用。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/identity.md#恒等式](https://github.com/ACACIA0047/research-atlas-cache/blob/0ed992e11b8fece4a134b7842722d2bd5e71956d/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/identity.md#恒等式)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/identity.md#恒等式的尺度](https://github.com/ACACIA0047/research-atlas-cache/blob/0ed992e11b8fece4a134b7842722d2bd5e71956d/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/identity.md#恒等式的尺度)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 有限铁磁图加键时截断协方差的单侧矩阵序

`finite-ferromagnet-ghost-projection-matrix-order` · 候选

对任意有限铁磁 Ising 图，指数为 $\sum J_{ab}\sigma_a\sigma_b+\sum h_i\sigma_i$，$J_{ab}\ge0$，$h_i\ge0$，令 $\Gamma$ 为有场截断二点矩阵，$Y=\sum f_i\sigma_i$（$f$ 为任意实向量）。则 $\partial_{J_{ab}}\operatorname{Var}(Y)\le2\operatorname{Cov}(Y,\sigma_a)\operatorname{Cov}(Y,\sigma_b)$。等价地，若 $J(s)$ 对称无对角、非对角元导数非负且外场不随 $s$ 变，则在二次型序下 $\Gamma'\preceq\Gamma J'\Gamma$，即 $(\Gamma^{-1}+J)'\succeq0$，$J'$ 不需半正定。证明把非负磁源写成连到一枚自由鬼点的铁磁边，在增广图零场点使用 Ding–Song–Sun 任意实外场协方差比较（推论 1.3）。

* 范围：对任意有限铁磁图与非负外场成立；未把该式极化成两个不同磁读数的逐项序，不对一般有号外场断言。正外场的逆协方差序不能直接用于逐胞异号源。作者交流页记有另一研究端对此式的局部复核，复核方记录只涉及 order/sum.md (8)，故按候选列出。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/riccati.md#有限图的单侧矩阵序](https://github.com/ACACIA0047/research-atlas-cache/blob/9bae0020e32b15927bd59880d020122a9affbecf/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/riccati.md#有限图的单侧矩阵序)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 有限铁磁图首个 Lee–Yang 零点倒数受三点直径能量上盖

`finite-graph-first-lee-yang-zero-three-point-energy-bound` · 候选

设有限铁磁 Ising 图的站集 $\Lambda\subset\mathbb Z^3$，零场、耦合非负（允许长边或不连通）。记 $d(x,y)=1\vee\|x-y\|_\infty$，$n(x,y)=\lfloor\log_2d(x,y)\rfloor$，$n(x,y,z)$ 为三对中的最大值。若有正数列 $q_j$ 与常数 $B\ge1$、$0<a\le b<\infty$，使零场二点 $\langle\sigma_x\sigma_y\rangle_0\le Bq_{n(x,y)}$ 且 $B^{-1}2^{-2bk}\le q_{j+k}/q_j\le B2^{-2ak}$，对非负权 $f$ 定义三点直径能量 $D(f)^2=\sup_{0\ne h\le f}\sum_{x,y,z}h_xh_yh_zq_{n(x,y,z)}/|h|$（$|h|=\sum h_x$），令 $F(f)$ 为 $t\mapsto E_0\exp(it\sum_xf_x\sigma_x)$ 的首个正零点的倒数（无根取零），则 $F(f)\le CD(f)$。更强地，对复向量 $|u_x|\le f_x$，只要 $D(f)\le\epsilon_0$ 就有 $E_0e^{iu\cdot\sigma}\ne0$。常数 $C,\epsilon_0$ 只依赖上述常数；删除任意站或键后若假设保持，常数不变。

* 范围：只用有限铁磁图、零场二点上盖与几何求和；关键是按距两端较近者的距离从远到近加场，使同一尺度的指数权不平方。传到原格与实际切线需零场二点的滑动幂输入（见首根与磁荷容量的双向比较一条）。作者端子任务另作一次只读核对，未见实质缺口，尚未外审。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/radius.md#陈述](https://github.com/ACACIA0047/research-atlas-cache/blob/5cbf6f7545429d7420f6ce2da468d4e0ddbf3122/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/radius.md#陈述)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 固定参考窗面测度与平方权重面质量可比

`fixed-reference-plane-mass-comparison` · 候选 · 条件性

在三维临界 Ising 的同一实际磁切线上，对固定正磁参考窗 H，面测度 M^H 与平方权重的极限面测度 N₂ 在任意固定紧集上逐面双向可比。N₂ 的有限尺度权重 W_{2,h}(z) 是给定真平面迹的上半空间协方差 Γξ(A_h^z,A_1^z) 的平方除以其均值，其中 A_h^z 是中心在 (z,h/2)、半宽 h/16、按轴向二点函数平方根归一的光滑概率窗。对以 y 为中心、半宽 r 的小正方形 D_r，用 M^H(D_r) 作分子，保留分母 r²W_{2,r}(y)，所得质量继承统一实阶矩上界、给定半宽 Kr 的同心方片外全部面记录后的条件矩上界，以及倒数的伸展指数尾上界。固定开片质量具有所有负矩。对正高度紧支的固定磁参考，原文以有界清洁壳代表 M^H。

* 条件：使用两端稿的单位换算和清洁 Harnack。两端稿将真面单端分部积分 (1)、点标记、测度强收敛 (1)–(2)、分离双通量 (1)–(2)、法向位移密度 (1)–(4)，以及 ising-c4-05 的外部底面权 (1)、通量与小窗、两点响应核均作为候选输入。
* 范围：固定一条实际磁切线及一个固定正磁参考窗。双向可比在任意固定紧集上逐面成立。矩界用于充分小的正方形，条件矩界取 K 为充分大的固定数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mass.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/b274fa621a39fa3f34cc57d94dabf2bd5f550075/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mass.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/plane/chain.md#单位](https://github.com/ACACIA0047/research-atlas-cache/blob/77da2ecc0cb45321dd383d6271859d6a53184540/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/plane/chain.md#单位)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:42:44+08:00

### 正实场相位与加一枚自由鬼点后首根的定量夹逼

`ghost-first-root-real-phase-sandwich` · 候选 · 条件性

在任意零场有限铁磁 Ising 图上取非负窗 $v,b$，$F=F(v)$ 为 $Z(itv)$ 首个正根的倒数，$m=\langle\sigma(v)\rangle_b$ 为正实场 $b$ 下的磁化，$\phi(t)=\arg Z(b+itv)$（$|t|F<1$ 内连续提升），$F_b$ 为加一枚以实键 $b_j$ 接向各站的自由鬼点后仍在原站读 $v$ 的首根倒数（等价于 $\Re Z(b+itv)/Z(b)$ 的首根）。则对 $0\le tF<1$：$m/(1+tF)^2\le\phi'(t)\le m(1+(tF)^2)/(1-(tF)^2)^2$，$mt/(1+tF)\le\phi(t)\le mt/(1-(tF)^2)$；$\max(F,2m/\pi)\le F_b\le m/\pi+\sqrt{(m/\pi)^2+F^2}$；对所有整数 $n\ge0$，$|\kappa_{2n+1,b}(\sigma(v))|\le(2n+1)!\,mF^{2n}$。特别 $m/F$ 很大时 $F_b=2m/\pi+O(F^2/m)$，不需控制 $b$ 的总量或支撑。

* 条件：采用本单元 tube.md (1) 的无零域与 angle.md (6) 的坐标角（其有限图输入为删图系数与 Lee–Yang 定理）；切线版用 20261211-critical-magnetic-path 单元 paper/field.tex 的矩与指数估计。
* 范围：允许 $b$ 支在 $v$ 之外；在实际磁切线上 $F_b$ 由以 $\cosh X(b)$ 加权归一的特征函数定义。它把磁化比较嵌入零场首根比较，尚未比较两个格距。作者端子任务重读，未外审。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/ghost.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/f7149bd0f0d1464c40892d211564322b6b46d6c1/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/ghost.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/ghost.md#极限和使用边界](https://github.com/ACACIA0047/research-atlas-cache/blob/f7149bd0f0d1464c40892d211564322b6b46d6c1/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/ghost.md#极限和使用边界)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 正次数齐次相位在非零处绝对连续

`homogeneous-law-off-zero` · 候选 · 条件性

设 F:\mathbb R^m\to\mathbb R 是光滑的正次数齐次函数，p=p_ω 为位置算子测度在谱点 ω 的标量概率，ρ 为谱控制测度。F 在联合测度 dρ(ω) dp_ω^m(\mathbf x) 下的分布，限制在实轴去掉零点后，对 Lebesgue 测度绝对连续。

* 条件：沿用质量稿的乘法与闭性。假设有界实剖面的二重对易饱和，且 p 的质心为零、二阶矩为 Λ²。ρ 可取有限控制测度。
* 范围：适用于固定的 F，结论是联合测度下分布在非零实轴上的绝对连续性。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L17](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L17)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L7](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L7)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:45:07+08:00

### 面内远窗重现体窗磁荷

`in-plane-far-charge` · 候选 · 条件性

设 X 为一条实际磁切线的线性平面迹，K(r) 为迹的二点密度，φ 为非负光滑紧支的面概率窗，φ_{l e₁}(z)=φ(z−l e₁)。对局部面读数 H，以 lim_{l→∞} E[X(φ_{l e₁})H]/K(l) 得到的 ℒ_X(H) 与用体窗定义、归一为 ℒ_X(X(g))=∫g 的远端磁荷相同。该表示可由有界局部读数延至多项式增长读数，也适用于另一份独立迹 Y 及在分别对另一份迹取期望后得到的和、差泛函。

* 条件：保留平面迹收敛、原格有号投影的统一相对误差、远端泛函的逼近与固定支撑 L¹ 界、分离磁核与欧氏性的候选核验状态。分母使用二点密度对固定平移的相对误差消失。
* 范围：一条实际磁切线上的同一平面。远距极限在固定距离的平面迹收敛之后取。伸缩导数使用零处固定的带导数窗读数。无尺度律假设。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L21-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L21-L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L7-L19](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L7-L19)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:53:43+08:00

### 单枚切线上内盘与远端代数的量子互信息严格快于一次衰减

`inner-disk-remote-mutual-information-decay` · 候选 · 条件性

取任一枚实际磁场切线的零时平面，$D_R$ 为半径 $R$ 的开圆盘，$\mathcal M$ 为片迹乘法与局部重采样生成的代数，$a>1/2$ 为滑动上幂，$p>1$ 为真面条件赔率指数。则对每个 $1<\lambda<\min(2a,p)$，$I(\mathcal M(D_R):\mathcal M(D_S)')\le C_\lambda(R/S)^\lambda$（$S\ge2R$），由单调性也可改取外部场代数。关键是把两个量子边际的正泛函按离各自一侧的距离展开，每对分离增量同时有相对真实边际乘积的算子序上盖与带贴壁幂的态范数上盖。

* 条件：以 20261211-ising-kac-fold 的乘积分解 (3)、(10)–(11)、远距上界 (3)、(7)、中间因子 (2) 与真面条件赔率 (3)，20261211-conformal-locality 的严格贴壁臂 (1)，以及 20261211-tangent-uniqueness 的有号首项与全尺度幂为候选输入。
* 范围：逐枚切线成立，不预设尺度律，不限于翻号偶代数，没有条件区；与光锥条件信息的差别仍待克服。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/orbit/information.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/orbit/information.md#结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 全格格边差分报告在切线上等效为白噪声报告

`lattice-edge-report-white-noise-posterior` · 候选 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）原格上，令 $A_R$ 为高斯窗的真实标准差，$\ell_R=A_R^2/R^3$，精度 $s_R$ 满足 $s_R^3\ell_R\to\lambda^3\in(0,\infty)$，$I_3\in(0,\infty)$ 为格边三阶磁荷常数，$t=I_3\lambda^3$。全格报告 $U_R$ 给每条正向格边的自旋差加独立方差 $1/s_R$ 的高斯误差，逐站报告 $V_R$ 给每站自旋加独立方差 $1/(I_3s_R^3)$ 的高斯误差。沿任一 $X_R\Rightarrow X$ 的列，令 $V=X+t^{-1/2}W$（$W$ 为独立标准白噪声），$F_R$ 为固定实 Schwartz 窗有限组读数的有界连续函数或多项式、$F$ 为 $X$ 的对应读数，则 $E\operatorname{Var}(F_R\mid U_R)\to E\operatorname{Var}(F\mid V)$ 且 $E\operatorname{Var}(F_R\mid V_R)\to E\operatorname{Var}(F\mid V)$；任意有限组目标的格边条件均值连同真场联合依律趋于 $(X,(E[F\mid V])_F)$，$U_R$ 的局部三次多项式给出一份渐近充分统计量。

* 条件：假设 screen/swap.md (1) 的格边与逐站替换成立（含给出或不给出真外自旋两版），以及 20261211-tangent-uniqueness 单元 entropy/mismatch.md (4)–(6) 的固定域密度与 box/mismatch.md (1)–(3) 的带噪开壳；格边链另依赖该单元的严格滑动幂、格梯度、真图样相对混合、白报告估计与 20261211-conformal-locality 单元的自由半空间接线臂（见 screen/lower.md 的先验输入）。
* 范围：只比较固定宏观读数，限同一列 $X_R\Rightarrow X$；不假定切线有尺度律，没有比较不同先验切线，不能当作跨格距唯一性。上游未作全链独立审阅。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/posterior.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/e7c1d08baa0f5008feea81927e959bbf49285dfd/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/posterior.md#结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 保留两种参数协变的窄锥互信息差上确界为无穷

`narrow-cone-mutual-information-flux-diverges` · 已排除的路线 · 候选 · 条件性

在一枚固定实际切线的实时间磁网 $\mathcal W$（在楔上与菱形内核网 $\mathcal A$ 相同）中，写 $u=t-x$，$v=t+x$，$W_a=\{u>a,v<0\}$，$Z_b=\{u<0,v>b\}$，$B_\lambda(u,v,y)=(\lambda u,\lambda^{-1}v,y)$。设非空开区域 $L_a,R_b$ 随参数递减，$L_a\subset W_{ca}$、$R_b\subset Z_{db}$、$L_a=aL_1$、$R_b=bR_1$、$B_\lambda L_a=L_{\lambda a}$、$B_\lambda R_b=R_{b/\lambda}$，即使各自削窄成很小的开锥。则对 $0<a<A$、$b>0$，$\sup_N[I(\mathcal W(L_a):N)-I(\mathcal W(L_A):N)]=+\infty$，$N$ 取 $\mathcal W(R_b)$ 中含单位的有限维矩阵因子；对平行全楔 $L_a=W_a$、$R_b=Z_b$，探针可限为单个有界因果菱形的代数。原因是磁场的类时管延拓会补出完整平行楔。因此二维互信息通量（Kudler-Flam 的 (3.1)）在此不能直接照搬。

* 条件：以 20261211-ising-kac-fold 的实时间磁网、楔对偶与菱形网、中间因子为候选输入（只需谱条件与分裂性等，不假设场已伸缩协变）。
* 范围：在单枚切线上，只排除所列未减除的上确界；不排除有限组合、变形截面、受限的单枚几何探针、有限距离上先作局部减除或其它尺度函数。窄锥版本对物理上严格内含的单枚菱形取上确界的情形没有证明。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/cone/tube.md#命题](https://github.com/ACACIA0047/research-atlas-cache/blob/9c114f52ea08eb0c4f3288e2c0d88866dfe12fa0/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/cone/tube.md#命题)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/cone/README.md#结果](https://github.com/ACACIA0047/research-atlas-cache/blob/f89a2caaab862f29b2369d2b2628cd2feee59108/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/cone/README.md#结果)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 嵌套 Tomita 实空间的模条带收缩

`nested-modular-strip-contraction` · 候选

令 G(A) 为 Tomita 标准实空间，Δ_A 为其模算子，K_A=−logΔ_A/(2π)。若 G(D)⊂G(C)⊂G(W)，则实轴上定义的 U_{W,D}(z)=e^{−izK_W}e^{izK_D} 有 −π<Im z<0 的全纯收缩延拓。条带上有 U_{W,D}(z)=U_{W,C}(z)U_{C,D}(z)，中点满足 U_{W,D}(−iπ/2)Δ_D^{1/4}v=Δ_W^{1/4}v，对每个 v∈G(D) 成立。

* 范围：同一 Hilbert 空间中按 G(D)⊂G(C)⊂G(W) 嵌套的 Tomita 标准实空间。中点恒等式适用于 v∈G(D)。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/strip.md#L7-L19](https://github.com/ACACIA0047/research-atlas-cache/blob/6d14055561a1f8afc3380e6959e1f2247fda9bc8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/strip.md#L7-L19)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:00:53+08:00

### 模条带中点恒等式适用于小窗极限向量

`nested-strip-small-window-identity` · 候选

令 G(D)⊂G(C)⊂G(W) 为嵌套的 Tomita 标准实空间，Δ_A 为相应模算子，K_A=−logΔ_A/(2π)。对取小窗极限所得的模四分之一次幂向量，条带中点恒等式仍成立。把实轴乘积 e^{−izK_W}e^{izK_D} 的全纯收缩延拓在 z=−iπ/2 处作用于 D 的四分之一次幂向量，得到同一输入对应的 W 的四分之一次幂向量。

* 范围：嵌套标准实空间的条带中点，适用于已经由小窗极限得到的四分之一次幂向量。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/strip.md#L21](https://github.com/ACACIA0047/research-atlas-cache/blob/6d14055561a1f8afc3380e6959e1f2247fda9bc8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/strip.md#L21)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/strip.md#L7-L19](https://github.com/ACACIA0047/research-atlas-cache/blob/6d14055561a1f8afc3380e6959e1f2247fda9bc8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-12-scale-flow/strip.md#L7-L19)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:00:53+08:00

### 非固定磁切线集上的不变测度与积分消去

`nonfixed-scaling-return-measure` · 候选 · 条件性

设 K 是实际归一磁切线集，σ_t 是对数伸缩流，F 是固定点集，S=K∖F，b(X) 是单位距迹二点。若 S 非空，可在 S 上选到伸缩不变的 Radon 测度 m，使 0<∫_S√b(X)dm(X)<∞。对任意有限个 f_i∈C(K) 和实数 s_i，只要 G=∑_i(f_i−f_i∘σ_{s_i})∈L¹(m)，就有 ∫_S G dm=0。若 F 为空，任取不变概率即足够。

* 条件：S 非空。
* 范围：对结论所选的测度成立，允许 m(S)=∞。可积性只要求有限和整体满足，各 f_i 在固定点上可取任意值。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/return.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/d1fd14a0fcf0b7f3a841747e4b2f27e02cb82a02/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-02-entropy/balance/return.md#结论)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:36:09+08:00

### 总系数非零的相位共振判据

`nonzero-sum-phase-resonance` · 候选 · 条件性

固定实系数 c_1,…,c_m，记 a=∑_i c_i≠0。对谱点位置概率 p 的 m 重样本 \mathbf x，线性相位 ∑_i c_i x_i 为零，当且仅当 p 只支在样本取到的位置上，且每个样本位置 y 的总系数 ∑_{i:x_i=y}c_i=a p({y})。样本取到 p 的零质量位置时，允许该处总系数为零。

* 条件：沿用质量稿的乘法与闭性。假设有界实剖面的二重对易饱和，且 p 的质心为零、二阶矩为 Λ²。
* 范围：对预先固定的系数，在 dρ(ω) dp_ω^m(\mathbf x) 几乎处处成立，ρ 为谱控制测度。例外集可随相位改变。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L53](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L53)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L50](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L50)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:45:07+08:00

### 归一化面质量的统一实阶矩

`normalized-plane-mass-moments` · 候选

在三维临界 Ising 的实际磁切线真平面上，令 W_{q,h}(z) 为给定平面迹的窗协方差的 q 次幂除以其均值。两窗分别为中心在 (z,h/2)、半宽 h/16、按轴向二点函数平方根归一的光滑概率窗，以及同一构造在尺度一的参考窗。令 N_q 为相应的极限面质量。对 q=1,2 及以 y 为中心、半宽 r 的水平正方形 D_r，把有限尺度质量 ∫_{D_r}W_{q,h}(z)d²z 和极限质量 N_q(D_r) 都除以 r²W_{q,r}(y)。所得归一化质量的任意固定实阶 b 矩均至多 C_b。给定半宽 Kr 的同心方片外的全部面记录后，条件矩仍至多 C_b。归一化质量倒数有伸展指数尾上界。任一固定开片的质量具有所有负矩。

* 范围：固定一条实际磁切线，q=1,2，r 充分小且 0≤h≤cr，h=0 对应极限面质量。K 为充分大的固定数。固定开片的负矩结论使用固定 r 时 W_{q,r} 夹在两个正常数之间。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mass.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/b274fa621a39fa3f34cc57d94dabf2bd5f550075/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mass.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L7-L12](https://github.com/ACACIA0047/research-atlas-cache/blob/dfb5bb95d29239a6fe6e1191e0b48a8ff63a579b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L7-L12)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:42:44+08:00

### 零集上的导数测度恒等式

`null-set-derivative-identity` · 候选 · 条件性

设 F:\mathbb R^m\to\mathbb R 光滑，N 为实轴上的 Lebesgue 零测 Borel 集，p=p_ω 为位置算子测度的谱点标量概率。若 F(\mathbf x)∈N，则 ∑_i ∂_iF(\mathbf x)δ_{x_i}=(∑_i ∂_iF(\mathbf x))p，其中 δ_{x_i} 是位置 x_i 的点质量。

* 条件：沿用质量稿的乘法与闭性。假设有界实剖面的二重对易饱和，且 p 的质心为零、二阶矩为 Λ²。
* 范围：对每个预先固定的 F 和 N，在谱控制测度 ρ 几乎每个谱点上，对 p^m 几乎每个样本成立。例外集可随选定的零集和相位改变。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L9-L15](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L9-L15)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L7](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L7)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:45:07+08:00

### 每个正剂量的正相磁化率有界且全部响应联合连续

`ordered-bilayer-responses-continuous-every-dose` · 候选 · 条件性

在题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）归一实际磁切线 $X$（$K_X(1)=1$）的同格同单位双层辅助模型中，令 $F(t,h)$ 为共同正磁源 $h$ 下的压强，$P(t)=F(t,0)$，$2m_t$ 为正向选择下两层磁化之和，$\chi_t,T_t,B_t$ 为零磁源正向态的总磁化–总磁化、竖键–总磁化、竖键–竖键全空间截断积分，$S_t(0)$ 为磁矩平方点过程的零频计数方差密度。则对所有 $t>0$ 有 $2m'_t=T_t$、$P''(t)=B_t$、$\partial^2_{\log t}P(t)=S_t(0)$；$\chi_t,T_t,B_t$ 随 $(X,t)$ 联合连续，在归一实际切线与正剂量紧段上一致有界且积分尾一致趋零；$F$ 的三种二阶导在 $h\downarrow0$ 时连续延伸到这三项；$P$ 局部 $C^{1,1}$，$m_t$ 局部 Lipschitz。

* 条件：采用本单元 riccati.md (1)–(7) 的鬼点投影、order/sum.md (1)–(3) 的环带比较、order/response.md (1) 的正磁源响应、order/smooth.md (3) 的磁源全纯性，以及其中所列候选前提（含 order/animal.md、route.md、order/deficit.md 的原格输入）。
* 范围：限同格同单位的两份同一实际切线；若在负磁源处仍用对称压强，$h=0$ 处磁化有两种选择。未由可积性断言每个剂量有指数混合，也未把压强方向的导数等同于反向伸缩的二阶系数。作者端复读了外壳选相、任意起点环带、斜线及两次归一正规族；上游未统一复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/order/jump.md#结果](https://github.com/ACACIA0047/research-atlas-cache/blob/9bae0020e32b15927bd59880d020122a9affbecf/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/order/jump.md#结果)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/riccati.md#其余响应和右导数](https://github.com/ACACIA0047/research-atlas-cache/blob/9bae0020e32b15927bd59880d020122a9affbecf/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/riccati.md#其余响应和右导数)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 零时圆盘代数给出庞加莱协变的因果菱形网

`poincare-diamond-net` · 候选 · 条件性

固定最近邻实际磁切线的零时圆盘重采样代数 M(D) 给出庞加莱协变的因果菱形网，满足乘积表示及有限互信息结论。对半径 0<R<S 的同心圆盘 D_R、D_S，其代数之间存在 I 型因子。对 R<S≤2R，真空互信息满足 I(M(D_R):M(D_S)′)≤CR/(S−R)，其中撇号表示交换子。

* 条件：沿用能量界及实时间网和中间因子稿的设定。能量稿采用锐面分隔和单面重建的全部前件，包括所取的标量 OS 重构前件。中间因子稿沿用乘积分解，允许在 M(O) 中对任意边界面积为零的有界开片 U⋐V⋐O 使用重采样投影，参考律仍为给定 V∖U 后的迹律。
* 范围：固定的一条最近邻实际磁切线。所列 I 型因子包含及定量互信息界以零时同心圆盘表示，定量界限于 R<S≤2R。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L11](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L11)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/energy.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/energy.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/factor.md#L3-L13](https://github.com/ACACIA0047/research-atlas-cache/blob/dffe981961e2e63cfa905b7d298059f6c905faed/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/factor.md#L3-L13)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:02:47+08:00

### 位置傅里叶乘子的弱算子极限

`position-fourier-weak-limit` · 候选 · 条件性

设 μ 为位置算子测度，Λ≥0，Λ² 为其谱点标量概率的二阶矩。位置傅里叶乘子 μ(e^{ivx}) 的弱算子极限是零长度谱投影 1_{Λ=0}，即对任意固定的两个向量，其矩阵元趋于该投影的相应矩阵元。

* 条件：沿用质量稿的乘法与闭性。假设有界实剖面的二重对易饱和，且谱点标量位置概率的质心为零、二阶矩为 Λ²。
* 范围：逐对固定向量的矩阵元收敛，属弱算子极限。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L46](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L46)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L39-L44](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L39-L44)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:45:07+08:00

### 位置零测集的算子测度

`position-null-set-projection` · 候选 · 条件性

设 μ 为位置算子测度，其谱点标量概率 p_ω 的二阶矩为 Λ(ω)²，Λ≥0。对固定的 Lebesgue 零测 Borel 集 N，有算子等式 μ(N)=1_{0∈N}1_{Λ=0}，并且 I−μ({0})=1_{Λ>0}。这里 1_{Λ=0} 和 1_{Λ>0} 是对应的谱投影。

* 条件：沿用质量稿的乘法与闭性。假设有界实剖面的二重对易饱和，且 p_ω 的质心为零、二阶矩为 Λ²。
* 范围：零集 N 逐个固定，谱表示的例外集可随 N 改变，各谱点仍可有位置随谱点变化的非零原子。原文将零长度空间对质量或自旋的约化留作未证。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L39-L44](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L39-L44)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L37](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L37)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L46](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L46)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:45:07+08:00

### 固定探针的磁律读数及其正极限

`positive-fixed-probe-readout` · 候选 · 条件性

对三维最近邻铁磁 Ising 的齐次温变零场自由态磁律 Y，取非负光滑概率窗 f、g，分别支在 ±e₁/8 附近半径 1/100 的球内，并在各自中心的一邻域严格正。取单位球内的非负光滑概率窗 ψ。将中心 0、尺度 ρ 的 ψ 磁读数平方除以其在 Y 下的二阶矩，再在 L 处截顶，记所得函数为 Uρ。读数 dY(ρ)=CovY(Uρ,Y(f)Y(g)) 可由 Y 本身取得。以原临界磁切线 X 对同一函数的远端热荷 ℓρ=ΛX(Uρ) 归一化，dY(ρ)/ℓρ 在 ρ↓0 时趋于严格正且有限的 D(X,κ)。它等于沿原格序列对实际温度 J=βc+κλR/(3R³) 的配对 E_J[λR(Ae−E_JAe)XR(f)XR(g)] 取极限，其中 Ae 是从原点出发的指定最近邻键的自旋积，XR 是以原列磁单位取样的格点磁窗。D(X,κ) 可依赖 f、g，与 ψ、L 和键的方向无关。因此 dY(ρ) 在充分小的 ρ 上严格为正。

* 条件：原格磁场沿实际序列在 S′ 中弱收敛且全部混合矩收敛。沿用原格与磁场候选输入中的局部条件估计及全正臂前提、滑动幂、磁与热单位、热秩一及远端热荷、分离插入及热核比较。Y 的存在使用体温度形变的前提及全正臂上界所给的升温侧结果，或降温选相、正斜率、自由薄膜有序及其候选输入。另用双侧局部比较、偶混合、同一锐窗替换及其候选输入，外部读数的一致绝对一阶矩，以及局部二点上下界、行列式比较与已变温盒热差下界。热差沿用有序外键与临界热差稿的候选输入。L 固定充分大，也可最后沿正整数趋于无穷。平面版另需磁平面迹和格层收敛。
* 范围：固定 κ，沿取到 X 的同一条实际原格序列，格点热插入是起点在原点的单键。降温从单支出发时，先与翻号律等权混合。体窗与坐标平面窗分别使用，常数可不同，L 的阈值可依输入而定。平面版的 e₁ 取面内方向。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L23-L33](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L23-L33)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L3-L8](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L3-L8)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L12-L21](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L12-L21)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L52](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L52)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L56-L61](https://github.com/ACACIA0047/research-atlas-cache/blob/1b0b9a03fab14bc3aab3cbd7f7185cb42108c5b8/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/readout.md#L56-L61)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-14T00:26:54+08:00

### 首根前正虚窗在任意实背景下的无零域与首根倒数凸性

`positive-imaginary-window-zero-free-any-real-background` · 候选 · 条件性

对任意有限零场铁磁 Ising 图（耦合有限非负），令 $Z(z)=E_0e^{z\cdot\sigma}$，$M(v)=Z(iv)$，$\mathcal D=\{v\ge0:M(sv)>0,\ 0\le s\le1\}$（正虚窗在首根前）。对任意 $v\in\mathcal D$ 与任意实向量 $h$，有 $|Z(h+iv)|\ge Z(h)M(v)>0$，以及 $0\le\operatorname{Im}\partial_{z_j}\log Z(h+iv)\le\operatorname{Im}\partial_{z_j}\log Z(iv)$；相位 $\phi(h)=\arg Z(h+iv)$ 自 $\phi(0)=0$ 连续提升后为奇函数，并对 $b\ge0$、$\phi(b)<\pi/2$ 有中点上界 $\tfrac12[\phi(b+h)+\phi(b-h)]\le\phi(b)$。由坐标角稿的四个等价条件推出：首根倒数 $F$ 在非负锥上凸（$\mathcal D$ 凸），虚场截断二点 $C(v)=-\nabla^2\log M(v)$ 逐坐标按矩阵序非减，即 $C(v)\succeq C(0)$、$\partial_jC(v)\succeq0$，探测方向可有任意符号。

* 条件：采用 20261211-conformal-locality 单元 choice/magnetic/delete.md (2)–(3) 的有限图删图系数（双流删图的非负 Taylor 系数）及经典多变量 Lee–Yang 定理。
* 范围：有限图结论；没有断言矩阵单调性对每个 Taylor 系数成立，一般重复标记的逐阶矩阵符号未证。(1) 与矩阵单调性可经自由耗尽与矩传递（20261211-critical-magnetic-path 单元 paper/field.tex）用于题定模型实际切线上的非负磁窗 $v$ 与实窗 $h$；不同格距之间的选择仍缺，C 待证。作者端两次内部复核未见实质缺口，未外审；20261211-c4-01-dilation-order 单元 angle/tube.md 以最小坏零点方法另行证明了同类无零结论（亦为候选）。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/tube.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/4352c16730a8fc79e9a019cd7e64f9c25f78ce24/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/tube.md#结论)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/angle.md#四个等价条件](https://github.com/ACACIA0047/research-atlas-cache/blob/f7149bd0f0d1464c40892d211564322b6b46d6c1/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/angle.md#四个等价条件)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 首根前两枚正窗的差窗无零域与余弦协方差非负

`positive-window-difference-zero-free-cosine-cone` · 候选 · 条件性

在任意有限零场铁磁 Ising 图上（键 $J_e\ge0$），$Z_J(z)=E_J\exp(z\cdot\sigma)$，$M_J(x)=Z_J(ix)$。取两枚非负实向量 $x,y$，各自在首根之前。则对任意实背景 $h$：$|Z_J(h+i(x-y))|\ge Z_J(h)M_J(x)M_J(y)>0$，且 $|Z_J(h+i(x+y))|\le|Z_J(h+i(x-y))|$（不要求 $x+y$ 在首根前，允许两窗重叠）。由此对首根前或首根端点的 $x,y$ 有 $\operatorname{Cov}(\cos(\sigma\cdot x),\cos(\sigma\cdot y))\ge0$ 与 $E[\sin(\sigma\cdot x)\sin(\sigma\cdot y)]\ge0$；首根前还有归一余弦 $A=\cos(\sigma\cdot x)/M(x)$ 与归一正弦 $S=\sin(\sigma\cdot x)/M(x)$ 的非负方向导数配对 $E[\partial_iA(x)\partial_jA(y)]\ge0$、$E[\partial_iS(x)\partial_jS(y)]\ge0$。这些可传到题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）的任意归一实际磁切线，给出正窗首根余弦锥 $\mathcal C\subset\mathcal C^*$。

* 条件：采用本单元正虚窗稿 tube.md (1) 与 20261211-conformal-locality 单元 choice/magnetic/delete.md 的删图单调性；向切线传递用矩传递与局部一致特征函数收敛。
* 范围：解决 20261211-scale-rigidity 单元 mirror/acute.md (2) 的一般图符号问题，但未推出全阶形式级数逐项非负，未给扣去热方向后的二倍收缩或互信息判据所需的衰减幂，未得 C。严格版（cosine/strict.md）另有额外格极限条件，待复核。有限图法作者端重读，尚待独立审读。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/cosine/difference.md#定理](https://github.com/ACACIA0047/research-atlas-cache/blob/6ef8c89cf7b5e313f854e57a5a91a23f8f360e2b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/cosine/difference.md#定理)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/cosine/cone.md#有限图](https://github.com/ACACIA0047/research-atlas-cache/blob/6ef8c89cf7b5e313f854e57a5a91a23f8f360e2b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/cosine/cone.md#有限图)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/cosine/cone.md#慢变量与实际切线](https://github.com/ACACIA0047/research-atlas-cache/blob/6ef8c89cf7b5e313f854e57a5a91a23f8f360e2b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/cosine/cone.md#慢变量与实际切线)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 穿孔真平面的幂重权概率

`punctured-plane-power-tilts` · 候选 · 条件性

固定三维临界 Ising 的一条实际磁切线 X，将轴距一的二点函数归一为一，记 g(h)²=E[X(0)X(he₃)]。令 ξ 为真平面 {x₃=0} 的迹，π 为其律，Γξ 为给定 ξ 的上半空间协方差。光滑概率窗 A_h^y 以 (y,h/2) 为中心、半宽 h/16，读数除以 g(h)。取 H_y=A_1^y、b_h(y)=Γξ(A_h^y,H_y) 及 W_{q,h}(y)=b_h(y)^q/E_π[b_h(y)^q]。对每个实 q，存在唯一相容的穿孔面概率 μ_{q,y}。在以 y 为中心、半宽 s 的闭方片外部资料 𝓕_s^y 上，其相对于 π 的密度 L_{q,s}(y) 与 W_{q,s}(y) 双向可比，且 E_π[W_{q,h}(y)∣𝓕_s^y]=L_{q,s}(y)[1+O_q((h/s)^ε)]。q=0 时得到 π 的限制。

* 条件：以真实平面协方差重权混合、条件协方差乘积的平均秩一公式及其上游为条件输入。重权混合承接 ising-c4-05 在 4c6016c 的中转 (1)、任意底面 Harnack 与振幅、半环 (2)、两段比较 (7)–(10)，以及 t13s 在 53550e6 的任意实场相对表 (3) 和滑动幂。平均秩一另用 ising-c4-05 在 450e0fa 的任意图样相对表 (1)、(3) 和平方稿 (10)。另用 t13s 的整面与挖孔片迹，以及 ising-c4-05 在 5a2c4d9 的平方标定。
* 范围：固定一条实际磁切线及一个面点 y，0<h≪s≤h₀，h₀>0 为充分小的固定常数。密度比较在完整面资料上按 π 几乎处处理解，常数可对有界 q 一致。穿孔面可用二幂挖孔所余方片的可数记录实现，结论限于穿孔面资料。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L14-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/dfb5bb95d29239a6fe6e1191e0b48a8ff63a579b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L14-L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L7-L12](https://github.com/ACACIA0047/research-atlas-cache/blob/dfb5bb95d29239a6fe6e1191e0b48a8ff63a579b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L7-L12)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:42:44+08:00

### 穿孔面响应的有界极限

`punctured-plane-response` · 候选 · 条件性

对三维临界 Ising 的一条实际磁切线 X，令 π 为真平面迹律，Γξ 为给定平面迹的上半空间协方差。取中心在 (y,h/2)、半宽 h/16、读数除以 g(h)=√E[X(0)X(he₃)] 的光滑概率窗 A_h^y，令 H_y=A_1^y。对任意固定有界且紧支在正高度的读数 F，比值 Γξ(A_h^y,F)/Γξ(A_h^y,H_y) 在 L∞(π) 中以 O_F(h^ε) 收敛到有界穿孔面读数 D_yF。若 𝓕_s^y 为以 y 为中心、半宽 s 的闭方片外部资料，则 ‖D_yF−E_π[D_yF∣𝓕_s^y]‖∞≤C_F s^ε。由外部近似指定的同一版本在按 Γξ(A_h^y,H_y)^q 归一重权所得的每个极限穿孔面律下均有定义。D_yH_y=1。

* 条件：以真实平面协方差重权混合、条件协方差乘积的平均秩一公式及其上游为条件输入。重权混合承接 ising-c4-05 在 4c6016c 的中转 (1)、任意底面 Harnack 与振幅、半环 (2)、两段比较 (7)–(10)，以及 t13s 在 53550e6 的任意实场相对表 (3) 和滑动幂。平均秩一另用 ising-c4-05 在 450e0fa 的任意图样相对表 (1)、(3) 和平方稿 (10)。另用 t13s 的整面与挖孔片迹，以及 ising-c4-05 在 5a2c4d9 的平方标定。
* 范围：固定一条实际磁切线、面点 y 和有界正高度紧支读数。误差估计分别在 π 下的 L∞ 和充分小的挖孔外部资料上成立。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L29-L46](https://github.com/ACACIA0047/research-atlas-cache/blob/dfb5bb95d29239a6fe6e1191e0b48a8ff63a579b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L29-L46)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L7-L12](https://github.com/ACACIA0047/research-atlas-cache/blob/dfb5bb95d29239a6fe6e1191e0b48a8ff63a579b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L7-L12)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:42:44+08:00

### 平方重权面律的奇异性与亲和度

`quadratic-plane-tilt-singularity` · 候选 · 条件性

固定三维临界 Ising 的一条实际磁切线 X，令 π 为其真平面迹律，g(s)²=E[X(0)X(se₃)]，轴距一的二点函数归一为一。取读数除以 g(h)、中心在 (y,h/2)、半宽 h/16 的光滑概率窗 A_h^y，以 H_y=A_1^y 为参考。将 π 按给定平面迹的上半空间协方差 Γξ(A_h^y,H_y) 的平方归一重权，再令 h↓0，所得相容穿孔面律 μ_{2,y} 与 π 在穿孔面上的限制互奇异。若 L_{2,s}(y) 为 μ_{2,y} 在以 y 为中心、半宽 s 的闭方片外的相对密度，有限分辨率的 Hellinger 亲和度 E_π[√L_{2,s}(y)] 与 1/(√s·g(s)) 双向可比，且至多 C s^{α−1/2}，其中 α>1/2。

* 条件：以真实平面协方差重权混合、条件协方差乘积的平均秩一公式及其上游为条件输入。重权混合承接 ising-c4-05 在 4c6016c 的中转 (1)、任意底面 Harnack 与振幅、半环 (2)、两段比较 (7)–(10)，以及 t13s 在 53550e6 的任意实场相对表 (3) 和滑动幂。平均秩一另用 ising-c4-05 在 450e0fa 的任意图样相对表 (1)、(3) 和平方稿 (10)。另用 t13s 的整面与挖孔片迹，以及 ising-c4-05 在 5a2c4d9 的平方标定。
* 范围：固定一条实际磁切线及一个面点 y。奇异性在穿孔面资料上成立，亲和度估计适用于 0<s≤h₀ 的挖孔外部资料，h₀ 为充分小的固定常数。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L14-L27](https://github.com/ACACIA0047/research-atlas-cache/blob/dfb5bb95d29239a6fe6e1191e0b48a8ff63a579b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L14-L27)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L7-L12](https://github.com/ACACIA0047/research-atlas-cache/blob/dfb5bb95d29239a6fe6e1191e0b48a8ff63a579b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-03-even-channel/mark.md#L7-L12)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:42:44+08:00

### 任意虚部下实场的模序与磁化实部下界

`real-field-modulus-order-any-imaginary-part` · 候选

对有限零场铁磁 Ising 图（键有限），$Z(z)=E_0e^{z\cdot\sigma}$，$m(h)=\nabla\log Z(h)$，$a(z)=\nabla\log Z(z)$，$B(h;v)=|Z(h+iv)|/Z(h)$，其中 $h,b,v$ 为实向量，虚部 $v$ 可任意有号且不要求在首根以前。则 $h\ge|b|$（逐坐标）蕴含 $B(h;v)\ge B(b;v)$；当 $h\ge0$ 且配分非零时 $\Re a_j(h+iv)\ge m_j(h)$。特别对固定任意实 $u$，$h\mapsto|E_he^{iu\cdot\sigma}|$ 在非负锥上逐坐标非减。

* 范围：有限图结论，输入为多变量 Lee–Yang、FKG 正关联与严格单站影响，未用三维临界性；有增键法与极值法两份证明，均待独立审读。不比较任意有号实背景与零场的模；任意有号虚场下作半正定序的加强失效（见该稿末节），沿有号实方向的径向单调也有两站反例。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/deform/modulus.md#任意虚部下实场的模比较](https://github.com/ACACIA0047/research-atlas-cache/blob/f7149bd0f0d1464c40892d211564322b6b46d6c1/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/deform/modulus.md#任意虚部下实场的模比较)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/coefficient/minimum.md#正实场下任意虚部的磁化实部下界](https://github.com/ACACIA0047/research-atlas-cache/blob/f7149bd0f0d1464c40892d211564322b6b46d6c1/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/coefficient/minimum.md#正实场下任意虚部的磁化实部下界)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 任意实外场下三阶累积量受协方差损失控制

`real-field-third-cumulant-covariance-loss` · 候选

在任意有限铁磁 Ising 图上加任意有限实外场 $h$（符号任意），令 $\Gamma_{jk}(h)=\operatorname{Cov}_h(\sigma_j,\sigma_k)$，$G_{jk}=\Gamma_{jk}(0)$，$\kappa_{ijk}(h)=\partial_{h_i}\Gamma_{jk}(h)$。则 $|\kappa_{ijk}(h)|^2\le4\Gamma_{ij}(h)\Gamma_{ik}(h)(G_{jk}-\Gamma_{jk}(h))$，$i,j,k$ 的三种排列同时成立，站可重合（单站三标重合时取等）；特别 $|\kappa_{ijk}(h)|\le2\sqrt{G_{ij}G_{ik}G_{jk}}$。核心加强：固定其余站的场、令 $t=P_h(\sigma_i=+1)$，则 $\Gamma_{jk}$ 是 $t$ 的凹二次多项式，它延拓到全实轴后仍以 $G_{jk}$ 为上界。对三枚非负窗 $f,g,k$ 有窗版 $|\kappa_h(f,g,k)|^2\le4\Gamma_h(f,g)\Gamma_h(f,k)(\Gamma_0(g,k)-\Gamma_h(g,k))$，有号窗可在右端改用绝对值。

* 范围：有限图证明只用 FKG、零场 GKS、Ding–Song–Sun 推论 1.3 与条件化，不用尺度律、临界性或几何输入。传到题定模型（三维最近邻、单位耦合、精确临界、零场、无限体积自由态）的实际切线（非负光滑紧支窗、实光滑紧支窗的指数倾斜）另需 20261211-critical-magnetic-path 单元 paper/field.tex 的矩收敛及 Wick 界。作者端另行独立复核；2–10 站随机数值检查未检出反例，不承担证明；未经外部复核。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/third.md#定理](https://github.com/ACACIA0047/research-atlas-cache/blob/54525da63599bd4c0e0404241ac10746900b3126/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/third.md#定理)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/third.md#直接推论](https://github.com/ACACIA0047/research-atlas-cache/blob/54525da63599bd4c0e0404241ac10746900b3126/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/third.md#直接推论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 双份平面迹的两种远端磁荷变分

`replica-charge-variations` · 候选 · 条件性

取同一实际磁切线在同一平面的两份独立线性迹 X、Y，远端泛函按 ℒ_X X(g)=∫g、ℒ_Y Y(g)=∫g 归一。令 ℒ_±H=ℒ_X(E_Y H)±ℒ_Y(E_X H)，其中 E_X、E_Y 分别对一份迹取期望。令 S=X+Y、D=X−Y、D_s(z)=X(e^s z)−Y(e^{−s} z)。对差场柱函数 G，B(G)=∂_s|₀ ℒ_+G(D_s) 是固定单位下的反向伸缩导数。令 R(G)=ℒ_-G(D)−ℒ_+[S(∇G(D))]，其中 ∇G 是一阶变分密度，则 −R 是分别把 X、Y 乘以 e^s、e^{−s} 并将各自远端泛函除以对应乘数后，远端和泛函作用于差场读数的导数。B、R 都只读 G 的奇部，都杀掉线性项。远端泛函对固定紧域内的读数有 L¹ 上界。

* 条件：保留平面迹、有号投影给出的远端泛函及其固定支撑 L¹ 界、分离磁核与欧氏性的候选核验状态。伸缩微分的交换使用 Wick 上界及面内二点可积上界 C|z−w|^{−2b}，b<3/4。
* 范围：只取同一条实际磁切线的两份独立单面迹，允许共同乘以一个固定正常数。G 为由实光滑紧支面窗组成的光滑柱函数，函数及各阶导数至多多项式增长。读数先按普通概率律取得，再作用远端泛函。无尺度律假设。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L7-L19](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L7-L19)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/71074cefccdf5fa78772ce1f204e4618236145b6/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-10-replica-coupling/plane/charge.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:53:43+08:00

### 右半面读数的 boost 半圈等式

`right-half-plane-boost-half-turn` · 候选 · 条件性

令 π 为零时面迹律，Ω=1 为 L²(π) 的真空向量，K 为 x 方向 boost B(s)=exp(isK) 的生成元，J 为 x 反射与复共轭之积。任意实有界的右半面 {t=0, x>0} 片迹读数 b 所给出的向量 bΩ 都属于 exp(−πK) 的定义域，并满足 exp(−πK)bΩ=JbΩ，此处指数中的 π 为圆周率。

* 条件：沿用能量界及实时间网的设定，采用锐面分隔和单面重建的全部前件，包括所取的标量 OS 重构前件。
* 范围：固定的一条最近邻实际磁切线，右零时半面的实有界片迹读数作用于真空所得的向量。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L20-L23](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L20-L23)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L15-L16](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L15-L16)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L18](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L18)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/energy.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/energy.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:02:47+08:00

### 有号实键与有号虚部的无零域及有号图的 DSS 型比较

`signed-bond-signed-imaginary-zero-free-comparison` · 候选 · 条件性

在同一有限站集上取比较图键 $J_{ij}\ge0$ 与实际图键 $K_{ij}\in\mathbb R$，$|K_{ij}|\le J_{ij}$；$Z_K(z)=E_{K,0}e^{z\cdot\sigma}$，$M_J(v)=Z_J(iv)$。若实向量 $v\ge|w|$ 且 $v$ 在 $J$ 的正无零域（$M_J(sv)>0$，$0\le s\le1$），则对任意实 $h$：$|Z_K(h+iw)|\ge Z_K(h)M_J(v)$，$|\operatorname{Im}\partial_k\log Z_K(h+iw)|\le\operatorname{Im}\partial_k\log Z_J(iv)$；相位 $\Phi(h)=\arg Z_K(h+iw)$ 满足 $\tfrac12|\Phi(B+h)+\Phi(B-h)|\le\phi(b)$（$b\ge|B|$，$\phi(b)=\arg Z_J(b+iv)<\pi/2$）。推论有任意符号实键的 DSS 型比较 $|m^K_k(h+B)-m^K_k(h-B)|\le2m^J_k(|B|)$ 与 $|\Gamma^K_{ij}(h)|\le G^J_{ij}$；对题定模型实际切线 $X$，若紧支光滑实窗 $|w|\le v$ 且正窗 $v$ 到强度一都在首根前，则任意固定实指数倾斜下 $|E_he^{iX(w)}|\ge Ee^{iX(v)}$。

* 条件：沿用正虚窗稿 tube.md 的有限图输入：20261211-conformal-locality 单元 choice/magnetic/delete.md 的删图系数与多变量 Lee–Yang 定理；切线版另用自由耗尽与矩传递。
* 范围：比较在既定磁单位与同图或逐键控制图之间进行；未对未归一临界场施加固定正带宽，也未把有号窗的实际最近零点与其绝对值窗首根作双向比较。末端碰撞处用一次极限的实秩至多一，作者端已独立重读，未外审。20261211-c4-01-dilation-order 单元另有取 $J=|K|$、$v=|w|$ 的独立无零证明（候选）。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/signed.md#定理](https://github.com/ACACIA0047/research-atlas-cache/blob/6ef8c89cf7b5e313f854e57a5a91a23f8f360e2b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/signed.md#定理)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/signed.md#无穷格与切线](https://github.com/ACACIA0047/research-atlas-cache/blob/6ef8c89cf7b5e313f854e57a5a91a23f8f360e2b/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/signed.md#无穷格与切线)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 每枚实际磁切线的内部位置概率没有单原子层

`single-atom-layer-excluded-per-tangent` · 候选 · 条件性

对每一枚实际磁切线 $X$，在内部空间上 $\ker\kappa_X=0$，$\kappa_X$ 为内部（横向）位置概率的二阶矩；换言之，内部位置概率恰为单一原子的谱投影为零。若上游对完整磁网成立，这覆盖翻号奇、偶两扇区，否则只限偶扇区。证明反设 $\ker\kappa_X\ne0$，经正质量换元与弱极限在一枚极限切线 $X_*$ 中得到非零、交织全部平移、值域与真空正交的对称双腿无质量标量映射 $D$（$D^*D=\lambda>0$），再用对楔并、磁指数酉与局域偶低能界导出矛盾。

* 条件：以本单元独立截锥定位 (commutator/cap.md)、双波支撑延拓 (commutator/double.md)、弱极限 (commutator/twin.md)、有界 Weyl 差商 (commutator/weyl.md)、无奇偶零壳排除 (massless/energy.md) 与换轴稿 (commutator/frame.md)，以及 20261211-ising-c4-08-even-spectrum 的对楔并与磁指数酉 (criterion.md) 和局域偶低能界 (5) (screen.md) 为候选前件。
* 范围：逐枚切线成立，不假设任一切线有伸缩律；多枚原子及含非原子成分的谱部分不在此命题内。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/commutator/exclude.md#命题](https://github.com/ACACIA0047/research-atlas-cache/blob/f89a2caaab862f29b2369d2b2628cd2feee59108/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/commutator/exclude.md#命题)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/commutator/exclude.md#跨切线的一份双波](https://github.com/ACACIA0047/research-atlas-cache/blob/f89a2caaab862f29b2369d2b2628cd2feee59108/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/commutator/exclude.md#跨切线的一份双波)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 实虚两轴调和提升以三阶累积量控制正实场的全部奇阶

`two-axis-harmonic-lift-odd-cumulant-control` · 候选 · 条件性

在有限零场铁磁图上加非负实场 $h$，取非负窗 $v$，$M=E_h\sigma(v)$，$D=-\kappa_{3,h}(\sigma(v))\ge0$，$F$ 为零场首根倒数，$B=F^h(v)$ 为加一枚自由鬼点（键取 $h$）后的首根倒数（$0\le F\le B$），$\phi(h,v)$ 为 $Z(h+iv)$ 的连续提升相位。存在绝对常数 $C\ge1$，对每个整数 $k\ge1$ 有 $|\kappa_{2k+1,h}(\sigma(v))|\le(2k+1)!\,C^{2k+1}DB^{2k-2}$；并有 $c_0>0$ 使 $c_0D\le\phi(h,v)-M\le C_0D$（$B<1$、$F\le1/4$），上盖在 $B\uparrow1$ 时不退化，下盖在全部 $B<1$ 可用。若 $D=0$，全部高阶奇项消失。常数不依赖几何、场与图。

* 条件：用本单元 ghost.md 的加鬼首根与 tube.md 的正虚窗无零域（其有限图输入为删图系数与 Lee–Yang 定理）。
* 范围：有限图结论；两份四维调和提升分别作用于实轴与虚轴，模比较与相位比较方向相反。作者端子任务另行重读两稿通过，未重证上游。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/axis.md#结论](https://github.com/ACACIA0047/research-atlas-cache/blob/53cdd9c194c5bb26b1ac50f7caee8125161cd979/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-09/axis.md#结论)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:22:04+08:00

### 双副本的路径积分恒等式

`two-copy-path-identity` · 候选

设 V 是自旋顶点集，M(h)=E exp(h·σ)，G_{oi}=E[σ_oσ_i]。从 o 到 i 的路径测度 W_{oi} 总质量为 G_{oi}，路径反转给出 W_{io}。以 W_{oi}[·] 表示对路径构造中的一对配置 A、B 积分，则对任意 h,g∈ℂ^V，有 (∂_o M)(h)M(g)+M(h)(∂_o M)(g)=∑_i(h_i+g_i)W_{oi}[exp(h·A+g·B)]。对多项式或闭立方上 C¹ 的 F、H，有 E[σ_oF]EH+EF E[σ_oH]=∑_i W_{oi}[∂_iF(A)H(B)+F(A)∂_iH(B)]，左侧函数在自旋上取值。对独立副本 σ、τ 和联合多项式 P，相应公式为 E[(σ_o+τ_o)P(σ,τ)]=∑_i W_{oi}[(∂_{A_i}+∂_{B_i})P(A,B)]。差表只用一份条件乘积律。

* 范围：V 上的自旋体系及其路径测度。联合函数的延拓陈述针对联合多项式。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/phase/path.md#定理](https://github.com/ACACIA0047/research-atlas-cache/blob/9b85be9f6bb4fee9d8a26b6f0b8603df62c1092e/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-01-dilation-order/phase/path.md#定理)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:51:02+08:00

### 仅凭对楔交换等同两侧场并局域于有限段的旧推理失效

`wedge-commutation-two-sided-field-route-fails` · 已排除的路线 · 候选

在排除实际切线内部位置概率的单原子层（即证明 $\ker\kappa_X=0$）时，旧推理仅凭对楔交换就把两侧场等同，并直接把它局域于有限段；这一推理失效。单原子排除改走有界 Weyl 差商与双波（见 single-atom-layer-excluded-per-tangent）。

* 范围：交接页只记失效结论，未展开反例；逐原子楔变换、多原子比值与光向能量另有用途，多原子或混合测度均未排除。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/HANDOFF.md#其它复用与失效](https://github.com/ACACIA0047/research-atlas-cache/blob/85235164a7da341c4fdaf61001c4728ebeb98b46/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-c4-07-radial-comparison/HANDOFF.md#其它复用与失效)
* 提炼：semantic_extraction，claude-opus-5-5，2026-12-12T17:35:03+08:00

### 实时间磁场的楔对偶

`wedge-duality` · 候选 · 条件性

在固定的最近邻实际磁切线上，令 W 为实时间磁场的局域网。右楔 W₊={(t,x,y): x>|t|} 的代数 W(W₊) 的交换子等于左楔 W₋=−W₊ 的代数 W(W₋)。

* 条件：沿用能量界及实时间网的设定，采用锐面分隔和单面重建的全部前件，包括所取的标量 OS 重构前件。零时重采样代数沿用中间因子稿的设定。
* 范围：固定的一条最近邻实际磁切线上的实时间磁场网及上述一对楔。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L5-L9](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L5-L9)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/energy.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/energy.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:02:47+08:00

### 零时半面重采样代数等于楔区场代数

`wedge-half-plane-algebra` · 候选 · 条件性

在固定的最近邻实际磁切线上，取右楔 W₊={(t,x,y): x>|t|}、左楔 W₋=−W₊，并令 H₊、H₋ 分别为它们的零时半面。零时重采样代数 M(H₊)、M(H₋) 分别等于相应的实时间磁场局域代数 W(W₊)、W(W₋)。

* 条件：沿用能量界及实时间网的设定，采用锐面分隔和单面重建的全部前件，包括所取的标量 OS 重构前件。零时重采样代数沿用中间因子稿的设定。
* 范围：固定的一条最近邻实际磁切线及上述左右楔与零时半面。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L5-L9](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L5-L9)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/energy.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/energy.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:02:47+08:00

### 反射共轭反转 boost 生成元

`wedge-reflection-boost-generator` · 候选 · 条件性

令 π 为固定最近邻实际磁切线的零时面迹律，J 为 L²(π) 上的 x 反射与复共轭之积，U(p) 为时空平移，B(s)=exp(isK) 实现 (t,x,y)↦(t cosh s+x sinh s,x cosh s+t sinh s,y)。设 j(t,x,y)=(−t,−x,y)，则 J U(p) J=U(jp)，J B(s) J=B(s)，且 J K J=−K。

* 条件：沿用能量界及实时间网的设定，采用锐面分隔和单面重建的全部前件，包括所取的标量 OS 重构前件。这里使用法向半群生成元 D 为实算子且与 x 反射可交换，以及实时间场在稠密多项式向量上的协变性。
* 范围：固定的一条最近邻实际磁切线的零时面迹表示，以及 x 方向的 boost。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L15-L16](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L15-L16)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/energy.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/energy.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:02:47+08:00

### 向右楔平移后仍满足 boost 半圈等式

`wedge-translated-boost-half-turn` · 候选 · 条件性

在零时面迹律的 L² 表示中，令 Ω=1，K 为 x 方向 boost B(s)=exp(isK) 的生成元，J 为 x 反射与复共轭之积，U(p) 为时空平移。对任意右楔位移 p∈{(t,x,y):x>|t|} 和任意实有界的右零时半面片迹读数 b，向量 U(p)bΩ 属于 exp(−πK) 的定义域，且 exp(−πK)U(p)bΩ=J U(p)bΩ。

* 条件：沿用能量界及实时间网的设定，采用锐面分隔和单面重建的全部前件，包括所取的标量 OS 重构前件。
* 范围：固定的一条最近邻实际磁切线，右零时半面的实有界片迹读数作用于真空后，以开右楔中的位移平移。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L40-L43](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L40-L43)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L18](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L18)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L38](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/wedge.md#L38)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/energy.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/0400e74553bfe8bd5712945d5fcdfc24c3880bde/problem/0013-three-dimensional-ising-limit/attempt/20261211-ising-kac-fold/modular/energy.md#L3)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T20:02:47+08:00

### 可积密度下线性相位的振荡极限

`weighted-phase-resonance-limit` · 候选 · 条件性

固定实系数 c_1,…,c_m。设 p_ω 为谱点 ω 的标量位置概率，ρ 为谱控制测度，H(ω,\mathbf x) 关于 dρ(ω) dp_ω^m(\mathbf x) 可积。则当 v→+∞ 时，∫ e^{iv∑_i c_i x_i} H(ω,\mathbf x) dp_ω^m dρ 趋于 ∫_{\{∑_i c_i x_i=0\}} H(ω,\mathbf x) dp_ω^m dρ。

* 条件：沿用质量稿的乘法与闭性。假设有界实剖面的二重对易饱和，且 p_ω 的质心为零、二阶矩为 Λ²。
* 范围：对每个预先固定的线性相位及任意一次可积密度，极限成立于对谱点和位置样本的联合积分。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L57-L62](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L57-L62)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L50](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L50)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L55](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L55)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:45:07+08:00

### 总系数为零的相位共振判据

`zero-sum-phase-resonance` · 候选 · 条件性

固定实系数 c_1,…,c_m，且 ∑_i c_i=0。对谱点位置概率 p 的 m 重样本 \mathbf x，将下标按样本位置 x_i 相同分组。线性相位 ∑_i c_i x_i 为零，当且仅当每组系数之和都为零。

* 条件：沿用质量稿的乘法与闭性。假设有界实剖面的二重对易饱和，且 p 的质心为零、二阶矩为 Λ²。
* 范围：对预先固定的系数，在 dρ(ω) dp_ω^m(\mathbf x) 几乎处处成立，ρ 为谱控制测度。例外集可随相位改变。
* 原文：[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L52](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L52)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L3)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L50](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/atom.md#L50)；[research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性](https://github.com/ACACIA0047/research-atlas-cache/blob/944a29b389e852ed90e2bec00074403710b6bcea/problem/0013-three-dimensional-ising-limit/attempt/20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性)
* 提炼：semantic_extraction，gpt-6.2-sol，2026-12-12T19:45:07+08:00
