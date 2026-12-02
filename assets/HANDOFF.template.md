---
schema: fde-flow/v2
doc_type: template
project: shared
stage: all
deliverable: null
status: "n/a"
methodology_version: v1.1
skill: FLOW-H
owner: shared
confirmed_by: null
confirmed_at: null
source_refs: []
created_at: 2026-11-30
updated_at: 2026-12-02
---

# HANDOFF · 阶段交接信封

> 用法：由 `FLOW-H` 在 Gate 确认后生成，命名 `HANDOFF-P<n>.md`。
> 只有状态为 `confirmed` 的交付物才能写入本信封。
> 本文件是「给下一个 Agent 的输入摘要」，不复述全部正文。

## 0. 信封信息

| 项 | 内容 |
| --- | --- |
| 来源阶段 |  |
| 目标阶段 |  |
| 客户编码（六位） |  |
| 生成日期 |  |
| Gate 状态 | 已确认 |

## 1. Gate 签字摘要

<!-- field_keys: gate_id, confirmed_by, confirmed_at, confirmation_scope -->

| 项 | 内容 |
| --- | --- |
| 关卡要求 |  |
| 确认人（业务方角色与姓名） |  |
| 确认日期 |  |
| 确认内容 |  |
| 确认记录位置 |  |

## 2. 输入包清单（下一阶段 Agent 先读这些）

<!-- field_keys: handoff_files -->

| 文件 | 状态 | 说明 |
| --- | --- | --- |
| `PROJECT.md` | confirmed | 当前阶段状态、目标锚、未决问题 |
| `D<n>-*.md` | confirmed | 本阶段标准交付物 |
| `PRE-RESEARCH.md` | confirmed | 仅 P1 交接时 |

## 3. 已确认结论（可直接复用，不需重新论证）

<!-- field_keys: source_refs -->

| 编号 | 结论 | 可核对依据 |
| --- | --- | --- |
| C-01 |  |  |

## 4. 未决问题与需现场核实的假设

<!-- field_keys: open_issue_id, issue_closure_status -->

| 编号 | 问题 | 下一阶段如何处理 |
| --- | --- | --- |
| U-01 |  |  |

## 5. 下一阶段指令

把下列内容复制给你自己的 Agent，并把输入包文件放在同一工作区：

```
（由 FLOW-H 生成的一段自包含引导指令：说明下一阶段目标、先读哪些文件、
  每轮 2–4 问、Gate 要求、停止条件、禁止事项）
```

## 6. 禁止事项（下一阶段同样遵守）

- 不臆测、不编造；不确定信息如实留空。
- 结论必须能定位到原始行或可核对依据，溯不回不答。
- 不替任何人签字，不越过数据权限边界。
- 不在本阶段修改已 `confirmed` 的交付物；需修订时另建 `-v2` 版本。
- 不把公开信息当事实。

## 7. 两次确认记录

| 次序 | 确认内容 | 确认人 | 日期 |
| --- | --- | --- | --- |
| 第一次（整理成果后） | 本批正文 + 附件清单 + 使用范围 |  |  |
| 第二次（交接前） | 交给下一阶段 / AI 系统的范围 |  |  |
