---
schema: fde-flow/v2
doc_type: template
project: "{{customer_code}}"
stage: all
deliverable: null
status: "n/a"
methodology_version: v1.1
skill: null
owner: {{owner_yaml}}
confirmed_by: null
confirmed_at: null
source_refs: []
created_at: {{created_at}}
updated_at: {{updated_at}}
---

# PROJECT · 项目主档（唯一业务状态事实源）

> 只能由 `scripts/init_project.py` 初始化为真实客户项目。不得手工复制后自编客户编码。
> 字段定义见 `assets/field-dictionary.json`。未提供的信息保持空值并标「未提供」，不得估算或编造。

## 1. 客户企业资料（P1a 起按阶段录入）

| 字段键 | 项 | 内容 | 来源 | 核实状态 | 记录日期 / 依据 |
| --- | --- | --- | --- | --- | --- |
| customer_code | 客户编码* | {{customer_code}} | system | 已提供 | 生产注册表 |
| customer_name | 客户名称* | {{customer_name}} | user_input | 已提供 | {{created_at}} |
| fde_owner | 负责 FDE* | {{owner_text}} | user_input | 已提供 | {{created_at}} |
| industry | 所属行业（P1a Gate） |  |  | 未提供 |  |
| employee_count | 员工人数 |  |  | 未提供 |  |
| revenue_range | 营收区间 |  |  | 未提供 |  |
| main_business | 主要业务（P1a Gate） |  |  | 未提供 |  |
| revenue_model | 赚钱方式（P1a Gate） |  |  | 未提供 |  |
| contact_name | 对接人 |  |  | 未提供 |  |
| contact_role | 对接人角色 |  |  | 未提供 |  |
| decision_maker_involved | 一号位参与状态（P5 Gate） |  |  | 未提供 |  |
| site_location | 现场地点 |  |  | 未提供 |  |
| onsite_date | 进场日期 |  |  | 未提供 |  |
| commercial_stage | 商务阶段 |  |  | 未提供 |  |
| engagement_background | 合作背景 |  |  | 未提供 |  |
| engagement_goal | 合作目标（P1a Gate） |  |  | 未提供 |  |
| read_scope | 允许读取范围（P1a Gate） |  |  | 未提供 |  |
| current_stage | 当前阶段 | P1a | system | 已提供 | {{created_at}} |

## 2. 进场前预研摘要

| 项 | 内容 |
| --- | --- |
| 预研简报路径 | `PRE-RESEARCH.md` |
| 初步判断摘要 | 未提供 |
| 待现场核实清单条数 | 未提供 |
| 预研结论使用范围 | 仅内部使用，不对外承诺 |

## 3. 企业 AI 原生成熟度判定（S1–S4）

| 字段键 | 项 | 内容 | 依据 / 核实状态 |
| --- | --- | --- | --- |
| maturity_level | 初判（P1a） | 未提供 |  |
| maturity_level | 现场核实后判定（P1b） | 未提供 |  |
| limiting_dimension | 最短维度 | 未提供 |  |
| decision_maker_involved | S2→S3 是否需要一号位下场 | 未提供 |  |

## 4. 阶段状态表

| 阶段 | 状态 | Gate 要点 | 确认人 | 确认日期 | 交接信封 |
| --- | --- | --- | --- | --- | --- |
| P1a 进场前 | draft | FDE 确认预研仅内部使用 |  |  | — |
| P1b 首次进场 | 未开始 | 流程图与痛点清单经业务方确认 |  |  | `HANDOFF-P1.md` |
| P2 数据审计 | 未开始 | 字段 / 口径 / 权限三者签字 |  |  | `HANDOFF-P2.md` |
| P3 窄 MVP | 未开始 | 基线与验收标准双方共定 |  |  | `HANDOFF-P3.md` |
| P4 嵌入 | 未开始 | 一线真实使用 |  |  | `HANDOFF-P4.md` |
| P5 扩展 | 未开始 | 一号位采纳 + 价值可核算 |  |  | — |

阶段状态取值：`未开始 / draft / confirmed / handed-off`。文档 front matter 不使用「未开始」。

## 5. 200 万降本增效 · 目标锚

> 贯穿目标锚，不是硬性准入门槛。P1a 不估算金额；不足如实写差距，不得倒推编造。

| 项 | 内容 | 可核对依据 |
| --- | --- | --- |
| 目标值 | 200 万 / 年（降本增效合计） | 本包口径 |
| P1b 粗算可达成空间 | 未提供 |  |
| 粗算结论标注 | 粗算，待 P3 核定 | — |
| 效率提升锚点 | 未提供 |  |
| 增收锚点 | 未提供 |  |
| 工作方式变化锚点 | 未提供 |  |
| P3 核定基线 | 未提供 |  |
| P3 核定验收标准 | 未提供 |  |
| P5 复盘实际值 | 未提供 |  |
| 差距说明 | 未提供 |  |

## 6. 交付物清单

| 编码 | 文件 | 状态 | 确认人 | 确认日期 |
| --- | --- | --- | --- | --- |
| D1 | `D1-机会地图.md` | 未开始 |  |  |
| D2 | `D2-一页方案.md` | 未开始 |  |  |
| D3 | `D3-数据审计表.md` | 未开始 |  |  |
| D4 | `D4-测试集.md` | 未开始 |  |  |
| D5 | `D5-可溯源证据链.md` | 未开始 |  |  |
| D6 | `D6-价值核算表.md` | 未开始 |  |  |
| D7 | `D7-交接包.md` | 未开始 |  |  |
| D8 | `D8-复用资产包.md` | 未开始 |  |  |
| D9 | `D9-采用观察.md` | 未开始 |  |  |

## 7. 未决问题与待核实清单

| 编号 | 问题 / 假设 | 提出阶段 | 来源依据 | 核实状态 | 处理 / 去向 |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## 8. 两次确认记录

| 次序 | 时点 | 确认内容（本批正文 / 附件清单 / 使用范围） | 确认人 | 日期 |
| --- | --- | --- | --- | --- |
| 第一次 | 阶段成果整理后 |  |  |  |
| 第二次 | 交给下一阶段或 AI 系统前 |  |  |  |

## 9. 交接记录

| 信封 | 来源阶段 | 目标 | 生成日期 | 状态 |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

## 10. 变更记录

| 日期 | 变更内容 | 操作人 |
| --- | --- | --- |
| {{created_at}} | 由生产初始化程序创建空白真实客户项目 | {{owner_text}} |
