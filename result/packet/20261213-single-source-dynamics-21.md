# 任务包 20261213-single-source-dynamics-21：20261213-single-source-dynamics 的结果

为三维临界 Ising 的结果列表登记原文中的结果。只转述原文：不做数学推导、证明复核、数值计算或文献检索。

## 输入项

原文在 `$HOME/Project/Research/research-atlas-cache/` 下，按本机工作区读取。输入项是下列 3 个位置，写作 `<仓库>/<仓库内路径>#<锚点>`：锚点为标题时是一节原文，读到下一个同级或更高级标题为止；锚点为 `L<起>-L<止>` 时是这几行的一段或一个列表项，可另读它所在一节的标题以明确语境。

* `research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-single-source-dynamics/work/fisherface.md#体压可能退化时固定长方窗仍有表面阶-fisher-零`
* `research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-single-source-dynamics/work/fishermesh.md#真实温度窗的零点数和热臂尺度`
* `research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261213-single-source-dynamics/work/fisherodd.md#同一非负热窗中的-fisher-零与奇阶变号`

每个输入项都要在 `disposition` 中给出处置：登记为结果（`record`，列出记录 ID）、不是可登记的结果（`skip`，写明理由，如只有推导步骤、日志或计划）、或拿不准（`unresolved`，写明原因）。

## 可以读的

* 上述各节与各段原文。
* 这些节直接链接的同单元文件中被链接的那一段，只用来确定陈述的条件；不再顺着读下去。

## 记录的写法

* `id`：描述性的英文短 slug，小写字母、数字与连字符，在本包内不重复。
* `kind`：`conclusion` 结论，`counterexample` 反例，`route` 已排除的路线或障碍，`erratum` 勘误。
* `title`：能区分条目的短标题，与 `claim` 同一种语言。
* `claim`：尽量沿用原文措辞，但要自足：补全设定与记号，不用单元内的标签；读者不看原文也知道说了什么。
* `condition`：原文写明的全部未证前提与引用的候选输入，原样保留；没有写 null。其它单元的结论凡原文称候选、待复核或条件性的，都是前提。
* `scope`：适用边界。只对单条实际切线、子列、选出的尺度、有限盒或平均意义成立的，必须写明；逐格精确守恒的结论与带平移荷的极限应力要分开写，不能混为一谈。没有写 null。
* `status`：按原文记录的证据：只有作者自查或没有复核记录为 `candidate`；另一研究端留有核对记录、且只覆盖部分步骤为 `partial_review`，`record_location_list` 写那份记录的位置。同一研究端子任务的自查、只作汇总的综述、以及标签与引用次数，都不算证据。不确定就写 `candidate`。
* `topic_list`：从 `screening`（原格筛选）、`non_gaussian`、`full_law`（全律及唯一性）、`stress`、`comparison`、`two_point`、`conformal`、`formalization`、`other` 中选，第一项为主。
* `source_location_list`：第一项就是该输入项的位置，照抄；需要时再加同单元的其它位置，格式相同，锚点为标题的 GitHub 锚点（小写，空格换成 `-`，去掉标点，中文保留）。
* 原文撤回的结论照样登记，`retraction_location` 与 `retraction_note` 写撤回的位置与说明；否则为 null。
* `target_id`：勘误所更正的、本包内的记录 ID；`duplicate_id`：本包内与之相同的记录 ID；没有为 null。
* 不写线程号、终端地址、账号与运维记录。

## 限制

* 不派子代理，不写脚本或中间文件，不计算哈希，不做第二遍检查，不复核证明，不追二级链接。
* 工具调用不超过 40 次，用时不超过 20 分钟。到上限时，已处置的照常输出，其余输入项处置为 `unresolved`，原因写 limit。
* 全部输入项处置完就停止。

## 输出

只输出符合给定 schema 的 JSON。

## 本批范围

按首标题整篇作为一项，逐篇只提炼最可复用的主结论、反例、障碍或勘误。目标是为后续研究提供精炼索引。每项通常一条，只有确实独立的结果才分列。纯过渡推算、重复综述和无新结论的辅助页可以跳过，理由具体。每条标题、陈述、条件和范围用中文，数学用 $...$。主陈述通常 160–320 字。先说物理量与结论，给关键公式的编号。条件只列有实质作用的数学输入，范围注明未证方向，避免复述整条依赖链。禁止写内部人员、终端代号及其变体，保留必要定义、同一子列和极限次序。不要将引用的上游结论当成本页新结果。判据说明欠缺的方向，不能把待证上界写成成立。已有更正按最后采用的表述。
全批均为三维最近邻临界 Ising 的纸面候选，未完成整链复核，唯一性 C 仍未证。各正文若另有温度、格距、模型或抽象前提，以其实际范围为准。C 为归一化后非零全格距极限在正倍数下唯一。只标 candidate，record_location_list 为空。引用其他稿时逐项保留关键数学输入与候选条件，可写来源文件名或式号。每条的 source_location_list 只用该输入项所列的一个原文位置，精确照抄。版本为 research-atlas-cache@687d90df0c30。
