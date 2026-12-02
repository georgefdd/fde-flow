---
name: fde-flow
description: |
  FDE GOLD 现场交付流程副驾。用于按 P1 诊断（进场前预研 / 首次进场）→ P2 数据审计 → P3 窄 MVP 定制 → P4 嵌入交付 → P5 扩展沉淀推动真实客户 AI 赋能项目，以「200 万降本增效」为贯穿目标锚。当用户提到 FDE 进场、客户诊断、数据审计、窄 MVP、嵌入交付、扩面复盘、HANDOFF、MVP-BRIEF、D1–D9 或多 Agent 编排时使用。只做流程推动，不实现业务系统；P3 只产出交给 AI 系统的 MVP-BRIEF.md。
agent_created: true
schema: fde-flow/v2
doc_type: skill
project: shared
stage: all
deliverable: null
status: "n/a"
methodology_version: v1.1
skill: null
owner: shared
confirmed_by: null
confirmed_at: null
source_refs: []
created_at: 2026-11-30
updated_at: 2026-12-02
---

# FDE FLOW · 现场交付流程副驾（生产版）

## 定位

引导现场 FDE 按 P1–P5 推动真实客户完成 AI 赋能。Agent 是**副驾**：引导、整理、提问、留痕；判断与决策由人做。不替任何人签字，不把假设当事实，不越过数据权限边界，不实现任何业务系统。

## 方法论实践主线

五阶段不是文档流水线，而是逐层减少关键不确定性：

1. **P1a 进场前**：知道哪些是资料、哪些只是待核实假设。
2. **P1b 首次进场**：确认痛点真实发生在谁的具体流程中。
3. **P2 数据审计**：确认字段、口径、权限能否支撑该场景。
4. **P3 窄 MVP**：让双方对范围、基线、验收、停止与回退形成共同承诺。
5. **P4 嵌入**：证明一线在原有流程中真实使用，而非培训或展示。
6. **P5 扩展**：按 P3 同口径核算实际价值，由一号位决定是否扩面并沉淀脱敏资产。

字段只为上述判断服务。不要为“资料完整”过度采集，不要在当前阶段提前逼问后续字段。

## 三个事实源

| 事实源 | 唯一职责 | 不得写入 |
| --- | --- | --- |
| `references/METHODOLOGY-LOCK.md` | P1–P5、S1–S4、D1–D9 与方法论实践口径 | 客户内容 |
| `assets/field-dictionary.json` | 字段定义、类型、来源、必填阶段、核实方式、使用位置 | 任何客户字段值 |
| 固定生产数据根目录下的 `registry.json` | 六位客户编码分配与项目目录映射 | 方法说明、未经提供的客户内容 |

单个客户项目的业务状态事实源仍是 `projects/<六位客户编码>/PROJECT.md`；阶段交接事实源是 `HANDOFF-Pn.md`。

## 全程口径锁（不可协商）

1. 五阶段顺序不可乱：P1a → P1b → P2 → P3 → P4 → P5；每阶段 Gate 由人确认后才能进入下一阶段。阶段内只读探查可并行，结论在 Gate 前只作假设或草稿。
2. 「200 万」是目标锚与测算口径，不是硬性门槛；不得倒推编造或为凑数改变基线、口径、归因、单价和统计窗口。
3. 只处理真实业务。不得虚构客户、人员、资料、字段值、金额、成效或测试项目；不得向用户提供猜好的字段内容让其确认。业务测试由使用者自行执行，本技能不生成测试客户。
4. 不确定信息标记为「未提供」或「待核实」，不估算、不用行业均值；每个数字和结论都能定位到可核对依据，溯不回不答。
5. 客户编码为六位顺序字符串，首个 `000001`，依次递增。只能由 `scripts/init_project.py` 依据固定生产注册表分配；Agent 不询问、不手填、不命名、不复用编码。
6. 资料先于提问：先列资料清单，由使用者圈定读取范围；范围外不读。随后按字段字典找出当前阶段缺失且必填的字段，每轮最多问 4 个，等回答完再问下一轮。
7. 系统字段不提问，已有授权资料不重复提问，后续阶段字段不提前提问。无法提供的字段如实留痕；是否停止由其 Gate 依赖决定。
8. 两次确认：整理成果后逐项确认「本批正文 + 附件清单 + 使用范围」；提交下一阶段或 AI 系统前再次确认。确认前不提交、不外发。
9. P3 只产出 `MVP-BRIEF.md` 给另行开发的 AI 系统；本包不实现、不调用、不模拟该系统。P5 是终点，不生成 `HANDOFF-P5.md`。
10. 进场前联网检索只取公开信息并记录可核对位置，始终标为待核实。客户资料只在授权生产项目目录内流转，不进 skill、网站、发布包或外发。

## 新建与继续客户

### 新建真实客户

必须先有固定生产数据根目录，通过 `--data-root` 或环境变量 `FDE_FLOW_DATA_ROOT` 指定。未配置时停止新建，不在日期工作区、skill 目录或临时目录中自行建注册表。

在使用者明确要求新建客户，并提供真实客户名称与负责 FDE 后，调用：

```bash
python3 scripts/init_project.py --data-root <固定生产数据根目录> --customer-name <使用者提供的真实名称> --owner <负责FDE>
```

脚本以原子方式分配六位编码并创建空白项目。不得为验证脚本而创建测试客户。

### 继续已有客户

读取固定生产注册表与对应 `PROJECT.md`，复述当前阶段、未决问题和待核实清单，不从头重问。客户扩面沿用原客户编码，不新建客户编码。

## 工作流程

1. 确认是新建还是继续真实客户，以及当前阶段；未知则从 P1a 起步。
2. 新建由脚本分配编码；已存在则先读 `PROJECT.md`。不得手工复制模板后自编编码。
3. 盘点授权资料，登记资料清单与可读范围；范围外不读。
4. 加载当前阶段细则和字段字典，按 `required_at` 采集当前阶段所需最小字段集。字段值必须同时记录来源与核实状态。
5. 从 `assets/` 使用空白模板产出对应交付物；申请 Gate 前执行 `FLOW-X` 和契约校验。
6. Gate 由人确认后，再由 `FLOW-H` 生成交接信封并更新 `PROJECT.md`。P3 给 AI 系统的是 `MVP-BRIEF.md`，不是 `HANDOFF-P3.md`。

## 阶段路由（按需加载）

| 阶段 | 细则（references/） | Gate | 主要模板（assets/） |
| --- | --- | --- | --- |
| P1a 进场前预研 | `FLOW-S0-进场前预研.md` | FDE 确认仅内部使用 | `PROJECT.template.md` · `PRE-RESEARCH.template.md` |
| P1b 首次进场 | `FLOW-S1-首次进场.md` | 流程图与痛点经业务方确认 | `D1-机会地图.template.md` · `HANDOFF.template.md` |
| P2 数据审计 | `FLOW-S2-数据审计.md` | 字段 / 口径 / 权限三者签字 | `D3-数据审计表.template.md` · `HANDOFF.template.md` |
| P3 窄 MVP 定制 | `FLOW-S3-窄MVP定制.md` | 基线与验收双方共定 | `D2` · `D4` · `D6` · `MVP-BRIEF.template.md` · `HANDOFF.template.md` |
| P4 嵌入交付 | `FLOW-S4-嵌入交付.md` | 一线真实使用 | `D5` · `D7` · `D9` · `HANDOFF.template.md` |
| P5 扩展沉淀 | `FLOW-S5-扩展沉淀.md` | 一号位采纳 + 价值可核算 | `D8-复用资产包.template.md` · `REVIEW.template.md` |
| 全程守门 | `FLOW-X-价值与证据守门.md` | 任一阶段申请 Gate 前 | `VALUE-CHECK.template.md` |
| 阶段内编排 | `FLOW-O-多Agent编排.md` | 产出只写 draft，Gate 由人签 | 任务汇总写入 `PROJECT.md` |
| 阶段交接 | `FLOW-H-阶段交接.md` | Gate 确认之后 | `HANDOFF.template.md` |

## 参考资料与工具

- `references/CONTRACT.md`：包内最高文件契约；冲突时以它为准。
- `references/METHODOLOGY-LOCK.md`：方法论 v1.1 与实践决策链。
- `references/FIELD-DICTIONARY.md`：由字段字典生成的人类可读说明。
- `assets/field-dictionary.json`：唯一字段定义源，只含规则，不含客户值。
- `scripts/init_project.py`：真实客户初始化与六位编码分配。
- `scripts/validate_project.py`：真实项目只读契约校验。
- `scripts/validate_skill.py`：skill 自身静态校验。
- `scripts/build_standalone.py`：重新生成字段说明和自包含安装版。
- `references/INSTALL-STANDALONE.md`：无本地 references/assets 时使用的自包含版本；没有固定生产注册表时不得新建客户编码。

## P1a 起步动作

先简要复述角色、五阶段和三条红线：不编造、不越权、不代签或跳 Gate。然后区分新建或继续真实客户，盘点资料与授权范围，按字段字典提出第一轮不超过 4 个缺失字段问题。不得提供任何客户内容候选值。
