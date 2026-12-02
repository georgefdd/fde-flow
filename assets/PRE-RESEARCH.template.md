---
schema: fde-flow/v2
doc_type: template
project: shared
stage: P1a
deliverable: null
status: "n/a"
methodology_version: v1.1
skill: FLOW-S0
owner: shared
confirmed_by: null
confirmed_at: null
source_refs: []
created_at: 2026-11-30
updated_at: 2026-12-02
---

# PRE-RESEARCH · 进场前预研简报

> 由 `FLOW-S0` 产出。**仅内部使用，不对外承诺**。
> 公开信息一律标为「待核实」；不得写成事实，不估算金额。真实项目生成时 `doc_type: research`、`status: draft`，FDE 内部确认后才可改为 `confirmed`。

## 1. 录入资料盘点

<!-- field_keys: material_id, material_name, material_type, material_provider, material_location, material_coverage, read_allowed -->

| 资料编号 | 资料名称 | 类型 | 提供方 | 项目内位置 | 覆盖范围 | 允许读取 | 来源 / 记录日期 |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |

## 2. 本次允许读取范围

<!-- field_keys: read_scope -->

```
（只记录使用者明确圈定的范围；范围外不读取）
```

## 3. 公开信息检索记录

<!-- field_keys: research_id, research_topic, source_locator, source_published_at, source_accessed_at, hypothesis, verification_status -->

| 检索编号 | 检索项 | 可核对位置 | 来源发布日期 | 访问日期 | 初步假设（非事实） | 核实状态 |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  | 待核实 |

只取公开信息，不批量抓取、不用于模型训练、不商业转售，不读取需登录或明确禁止自动访问的内容。

## 4. 初步判断（全部为假设）

<!-- field_keys: hypothesis, confidence, maturity_level, limiting_dimension -->

| 维度 | 初步假设 | 依据编号 | 把握程度 | 核实状态 |
| --- | --- | --- | --- | --- |
| 行业与赚钱方式 |  |  | 低 / 中 | 待核实 |
| 可能的流程卡点 |  |  | 低 / 中 | 待核实 |
| 数据可得性 |  |  | 低 / 中 | 待核实 |
| 已有系统与接入难度 |  |  | 低 / 中 | 待核实 |
| 成熟度初判（S1–S4） |  |  | 低 / 中 | 待核实 |
| 关键风险与进场注意事项 |  |  | 低 / 中 | 待核实 |

成熟度由最短维度决定，不能跳级；P1a 不填写金额或预计降本数字。

## 5. 待现场核实清单

<!-- field_keys: verification_plan, verification_status, source_refs -->

| 编号 | 待核实事项 | 关联假设 / 依据 | 计划怎么核实（问谁 / 看哪里 / 查哪份资料） | 核实结果 |
| --- | --- | --- | --- | --- |
|  |  |  |  | 待核实 |

## 6. 本次不做的判断

- 不估算金额、不推测财务数字、不写预计降本金额。
- 不把公开信息当事实，不替客户下结论。
- 不读取范围外资料，不推测内部流程或数据权限。
- 不生成客户、人员、字段值或成效内容。

## 7. 确认记录

<!-- field_keys: confirmation_scope, confirmed_by, confirmed_at -->

| 项 | 内容 |
| --- | --- |
| 预研结论使用范围 | 仅内部使用，不对外承诺 |
| 第一次确认（正文 / 附件 / 使用范围） |  |
| 第二次确认（交给 P1b 的输入包） |  |
| FDE 确认人 / 日期 |  |
| 文档状态 | draft / confirmed |
| 下一步 | 进入 P1b 首次进场，逐条核实上述假设 |
