# Result

结果列表的提炼与维护。列表是一份逐条可查的单一列表，不建依赖图：每条记录说明原文证明或否定了什么、在什么条件与范围下成立、证据到哪一级、原文在哪里。脚本与命令见 `uv run script/result/result.py --help`，取值与来源见 `config/result.yaml`。

## Layer

检索同时覆盖三层，输出时标明所属层：

* **记录**：提炼记录，由模型或人从原文提炼，提炼者写在文件的 `extraction`；提炼本身不是复核。写在 `result/record/<名字>.yaml`，生成的列表为 [RESULT.out.md](../result/RESULT.out.md)。
* **旧版**：Phase 1 Finding DAG 的只读投影，检索时直接读取，标为旧版、未复核，不重誊。
* **原文索引**：配置中各来源的全部原文的可定位条目，即 Markdown 标题、带标签的 TeX 定理与 Lean 定理声明。未提炼成记录的条目只是指向原文的索引，不是结论。

旧版与原文索引存放在本机的 SQLite 文件中，由 `index` 增量更新；`query` 只读，不解码或重写整份索引。

覆盖按来源与研究单元统计，见 [COVERAGE.out.md](../result/COVERAGE.out.md)；收录了目录不等于覆盖了其中的结果。

## Record

一份记录文件对应一个研究单元或一组原文：

```yaml
unit: research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information
extraction:
  method: semantic_extraction
  model: <提炼者的模型>
  extracted_at: '2026-12-12T18:00:00+08:00'
result_list:
  - id: radial-second-moment-monotonicity
    kind: conclusion
    title: 径向二阶矩沿尺度单调
    claim: 在……的设定与归一化下，对……，……成立。
    condition: 依赖的未证前提，原样保留；没有则不写。
    scope: 适用边界，如只对子列、只对某一归一化、只在某参数区间。
    verification:
      status: candidate
      record_location_list: []
    topic_list: [comparison]
    source_location_list:
      - research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261211-scale-information/x.md#结论
```

* `id`：描述性的英文短 slug，小写字母、数字与连字符；先用 `query` 确认没有被占用，此后不改。
* `kind`：`conclusion` 结论，`counterexample` 反例，`route` 已排除的路线或障碍，`erratum` 勘误；勘误用 `target_id` 指向被更正的记录，或在 `claim` 中写明被更正的原文。
* `claim` 自足，读者不看原文也知道说了什么；记号在句中交代。用原文的语言。
* `condition` 写全部未证前提与引用的候选输入，不能省略或改写成已证。其它单元尚未复核的结论作为前提写入；已发表的文献结果不作前提。
* `scope` 写适用边界。只对单条实际切线、只对子列、只对选出的尺度列或只在平均意义下成立的结论，在 `claim` 或 `scope` 中写明，不写成全尺度或全律。
* `verification.status` 按证据定，不因被引用的次数升格：
    * `candidate`：只有作者自查，或找不到复核记录。研究端标为“候选”“待复核”的一律如此。同一研究端的子任务所做的审读或复算不算独立复核，可在 `scope` 中提及；只作汇总、或声明未重推的综述也不算复核证据。
    * `partial_review`：部分步骤有独立复核或复算，复核的范围写进 `scope` 或 `note`。
    * `chain_review`：整条证明链有独立复核记录。
    * `formal_verification`：所列陈述在 Lean 中证明；量词范围以 `scope` 为准，与原题不同处写明。
  后三级须在 `record_location_list` 中给出复核或证明所在的位置。
* `retraction`：原文撤回的结论保留记录，写 `{location, note}`；列表醒目标出。
* `duplicate_id`：同一结果在别处重复出现时，较晚的一条指向较早的一条。
* `source_location_list`：`<仓库>/<仓库内路径>#<锚点>`，锚点为 Markdown 标题的 GitHub 锚点、TeX 的 `\label` 或 Lean 声明名，可用 `query` 的输出照抄。
* 不写线程号、终端地址、账号与运维记录。

## Extraction

0. 索引久未更新时先运行 `index`；检索只读索引，不会自行更新。
1. 从单元的入口读起：`ATTEMPT.md` 的状态与一句话结论、复用入口、`INDEX.md`、`REFERENCE.md`、`result.md` 与各子目录的 README，再沿链接到写出结论的原文段落。
2. 每条可复用的结论、反例、排除的路线与勘误写一条记录；推导中间步骤、日志与检查记录不写。一个单元通常有十到数十条。重点是原格筛选、非高斯、全律、应力与比较五个方向；不属于这些方向的单元只记主要结论。
    * 复评中发现的更正写成 `erratum`，被更正的结论有记录时用 `target_id` 指向它。
    * 同一段落中的两个不同结论可以共用位置。
3. 只记录本单元原文陈述的结果；跨端引用的结论记在原作者的单元下，引用方不重复记录；发现重复时用 `duplicate_id`。
4. 写完运行 `check`，再运行 `pin` 记下原文的版本。`check` 报原文已改的记录，复核后 `pin --refresh`。
5. `build` 生成列表与覆盖，提交 `result/` 中的改动。

## Packet

批量的语义抽取按 ising-dag 任务的旧法切成小包，交给 `config/result.yaml` 的 `extraction` 所指账号与模型，不用 Claude 的子代理：

1. `packet --unit <单元>`：从单元入口及其一级索引页链接的原文中，取写出结果的各节为输入项，每包至多 3 份原文、60 项，分母固定；已被记录引用或已入台账的原文不再切入。包写在 `result/packet/<单元>-<序号>.md`。
2. `run <包>`：每包单独只读运行一次 `codex exec`，禁用子代理，不续派，按 `config/result-packet.schema.json` 输出 JSON；单路串行。
3. `ingest`（`run` 结束时自动执行）：合并为 `result/record/<单元>.yaml` 的记录并去重 ID。一份文件只记一位提炼者，该文件已由别的提炼者写过时，改为写入 `result/record/<单元>-<模型>.yaml`。把逐项处置与 token 用量记入 `result/packet/ledger.jsonl`。合并、去重与入库只由工程者做。
4. 每批开始时记下账号的周余额度；共享账号的降幅不算作抽取实耗，实耗以台账中的 token 为准。批次的上限与停点由协调者给定，停下时保存台账与断点，不续派。

复核惰性进行：只在具体疑点、冲突、关键依赖或交付时核必要部分；工程检查照常，标签不自动升级证据。

## Boundary

* 只读原文，不改研究目录；研究端照常在各自目录写作。
* 结果列表只做导航，结论以原文为准；与原文不符时改记录，不改原文。
