# Annotation

研究者在原文中为结论、问题与路线写的标注。构建脚本读取已提交的标注，生成结论 DAG 的节点；没有标注或标注不全的部分，另由抽取者读原文补上。标注只是抽取的提示，研究者不写 `dag/`。

## Format

在结论、问题或路线所在的标题下，写一段 HTML 注释包着的 YAML，渲染时不可见：

```markdown
### SL7 零原子与逆一阶矩界

<!-- dag
id: zero-atom-inverse-moment-bound
claim: 在……的设定与归一化下，对……，……成立。
use: [SL5, two-point-lower-exponent-bound]
assume: [SL3]
-->

（推导照常写）
```

* 第一行只写 `<!-- dag`，最后一行写 `-->`；中间每个键只写一次，内容里不出现 `-->`。
* 一段标注对应一个节点，它在原文中的位置是上方最近的标题。
* 只含日志或检查记录、没有可登记内容的文件，在开头写一行 `<!-- dag: none -->`。

## Key

| 键 | 必填 | 含义 |
| --- | --- | --- |
| `id` | 是 | 节点 ID：描述性的英文短 slug，由小写字母、数字与连字符组成；写之前先确认没有被占用，此后不改 |
| `kind` | 否 | 类型，默认 `conclusion`，见 [Kind](#kind) |
| `claim` | 是 | 一到三句自足的陈述：设定、归一化、量词与条件写全，不用单元内的标签；与正文重复无妨 |
| `title` | 否 | 短标题，默认取所在标题去掉开头的标签 |
| `source_label` | 否 | 标签，默认取所在标题开头的标签，如 `SL7` |
| `topic_list` | 否 | 主题，取值见 `config/dag.yaml` 的 `topic_title` |
| `verification` | 否 | 有检查记录时写 `status` 与 `record_location_list`（检查记录的位置）；没有记录就省略 |
| `retraction` | 否 | 撤回这条结论时写，`note` 说明撤回的范围 |

关系也写成键，见 [Relation](#relation)。`verification.status` 的取值：`self_check`（作者自查或只覆盖局部的检查）、`independent_review`（独立复核通过）、`formal_verification`（形式化检查通过）、`open_issue`（有未解决的问题记录）。

## Kind

* `conclusion`：结论，包括定理、引理、估计、构造、反例与数值发现。
* `question`：原文点名的待解决问题，如"还需证明……"；解决之后仍是同一个问题。
* `route`：攻某个问题的一条路线，用 `address` 指向那个问题。
* `premise`：不是结论的前提，如反设、工作假设、归一化约定。

## Relation

关系写在陈述它的一方。值是列表，每项是同一文件中的标签，或任一节点的 ID；目标还没有节点时，也可以写原文位置 `<路径>#<锚点>`。

| 键 | 含义 | 目标 |
| --- | --- | --- |
| `use` | 证明采用了目标 | 结论 |
| `assume` | 需要目标成立，但没有建立它 | 问题、前提或结论 |
| `close` | 解决了目标问题 | 问题 |
| `supersede` | 取代或修正目标 | 同类节点 |
| `rule_out` | 说明目标路线走不通 | 路线 |
| `refute` | 说明目标陈述为假 | 结论或前提 |
| `address` | 本路线所攻的问题 | 问题 |
| `refer` | 其余引用：比较、限制提醒、同一对象的另一说法 | 任意 |

`close`、`supersede`、`rule_out` 与 `address` 的目标必须已有节点。

## Rule

* 为本会话得出、点名或排除的东西写标注；用到旧结论时写关系，不重抄旧结论。
* 标签写在标题开头，如 `### SL7 ...`，同一文件中的标注就能用 `SL7` 引用它；跨文件写节点 ID。
* 只记原文明写的关系；拿不准时用 `refer`，或者不写。
* 查已有的结论与 ID：读 `dag/INDEX.md`，或运行 `uv run script/dag/dag.py find <词>` 与 `show <id>`。
* 标注随原文一起提交，DAG 在之后的同步中更新。标注有问题时，同步只记下问题，不影响原文。
