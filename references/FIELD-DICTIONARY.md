---
schema: fde-flow/v2
doc_type: guide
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
created_at: 2026-12-02
updated_at: 2026-12-02
---

# FIELD DICTIONARY · 全阶段字段字典

> 本文件由 `scripts/build_standalone.py` 从 `assets/field-dictionary.json` 生成，请勿手工编辑。
> 本字典只定义生产所需字段，不包含任何客户字段值。

## 1. 使用原则

字段是各阶段作出可靠判断所需的最小证据接口，不是越完整越好的客户档案。先读授权资料，再按 `required_at` 询问当前阶段缺失字段；每轮最多 4 问，不提供猜测值。

每个真实值必须同时记录值、核实状态、依据与记录日期；需要签字的字段另记确认人与日期。`未提供`不是零或业务事实，公开信息初始只能是`待核实`。

## 2. 客户编码

- 六位字符串，正则 `^[0-9]{6}$`；首个 `000001`，其后递增。
- 由固定生产注册表分配，不可手填、不可修改、不可复用；扩面沿用原客户编码。
- 无固定生产注册表时不得新建客户。

## 3. Gate 必填字段索引

| 必填时点 | 字段键 |
| --- | --- |
| create | `customer_code`, `customer_name`, `fde_owner`, `current_stage`, `document_status`, `change_log` |
| P1a_gate | `industry`, `main_business`, `revenue_model`, `engagement_goal`, `read_scope` |
| P1b_gate | `verification_status`, `maturity_level`, `limiting_dimension`, `interview_record_id`, `participant_role`, `process_id`, `process_step_id`, `actor_role`, `action`, `pain_id`, `pain_description`, `opportunity_id`, `validation_method` |
| P2_gate | `data_asset_id`, `system_name`, `table_name`, `data_owner`, `field_name`, `business_meaning`, `statistical_definition`, `data_grain`, `quality_result`, `permission_role`, `usage_scope`, `authorization_confirmer`, `source_row_locator`, `signoff_status` |
| P3_gate | `human_ai_split`, `stop_condition`, `opportunity_selected`, `mvp_name`, `scope_in`, `scope_out`, `metric_id`, `baseline_value`, `statistical_window`, `target_value`, `acceptance_id`, `acceptance_threshold`, `test_case_id`, `test_question`, `expected_result`, `acceptance_criterion`, `boundary_exception`, `attribution_scope`, `rollback_condition` |
| P4_gate | `evidence_id`, `claim_ref`, `evidence_locator`, `review_result`, `boundary_test_result`, `operating_procedure`, `maintainer_role`, `version_id`, `exit_procedure`, `handover_verification`, `observation_period`, `eligible_user_count`, `active_user_count`, `usage_definition`, `adoption_rate` |
| P5_gate | `decision_maker_involved`, `feedback_status`, `actual_value`, `variance_value`, `sponsor_adoption`, `expansion_decision`, `sanitization_status`, `issue_closure_status`, `retention_disposition` |

`conditional` 表示创建对应记录或满足字段条件时必填；`optional` 不阻断 Gate，但缺失仍须保留状态。

## 4. 分组字段定义

### 客户与项目基本盘（customer_profile）

用于：PROJECT, HANDOFF, MVP-BRIEF。默认隐私级别：confidential。

| 字段键 | 中文名 | 定义 | 类型 | 必填时点 | 来源 | 核实方式 |
| --- | --- | --- | --- | --- | --- | --- |
| `customer_code` | 客户编码 | 由固定生产注册表分配的六位顺序编码，永久标识客户。 | string | create | system | none |
| `customer_name` | 客户名称 | 使用者确认的客户主体名称。 | string | create | user_input, authorized_material | human |
| `fde_owner` | 负责 FDE | 对本项目流程推进与状态留痕负责的人。 | string | create | user_input, authorized_material | human |
| `industry` | 所属行业 | 客户实际经营所属行业，不由名称推测。 | string | P1a_gate | user_input, authorized_material | human |
| `employee_count` | 员工人数 | 客户当前员工规模及对应统计时点。 | integer | optional | user_input, authorized_material | on_site |
| `revenue_range` | 营收区间 | 客户授权提供的营收区间及对应期间；未提供不影响非财务诊断。 | string | optional | user_input, authorized_material | human |
| `main_business` | 主要业务 | 客户向谁提供什么产品或服务。 | text | P1a_gate | user_input, authorized_material | human |
| `revenue_model` | 赚钱方式 | 客户收入与主要经营成果如何产生。 | text | P1a_gate | user_input, authorized_material | human |
| `contact_name` | 对接人 | 本次项目实际对接人姓名。 | string | optional | user_input, authorized_material | human |
| `contact_role` | 对接人角色 | 对接人在客户组织中的职责与决策权限。 | string | optional | user_input, authorized_material | human |
| `decision_maker_involved` | 一号位参与状态 | 一号位是否参与、参与到什么决策；未知必须保留未知。 | enum | P5_gate | user_input, authorized_material | sponsor |
| `site_location` | 现场地点 | 首次进场的实际地点。 | string | optional | user_input, authorized_material | human |
| `onsite_date` | 进场日期 | 双方约定的首次进场日期。 | date | optional | user_input, authorized_material | human |
| `commercial_stage` | 商务阶段 | 需求、签约、试点、生产或规模化等实际商务状态。 | enum | optional | user_input, authorized_material | human |
| `engagement_background` | 合作背景 | 本次合作为何发生，记录已知事实，不写销售判断。 | text | optional | user_input, authorized_material | human |
| `engagement_goal` | 合作目标 | 双方当前明确的业务目标；未对齐时保留未提供。 | text | P1a_gate | user_input, authorized_material | human |
| `read_scope` | 允许读取范围 | 使用者明确授权本阶段可读取的资料、目录、系统和字段范围。 | list | P1a_gate | user_input, authorized_material | human |
| `current_stage` | 当前阶段 | 项目当前所处的 P1a、P1b、P2、P3、P4 或 P5。 | enum | create | system | none |

### 资料与读取授权（materials）

用于：PROJECT, PRE-RESEARCH。默认隐私级别：confidential。

| 字段键 | 中文名 | 定义 | 类型 | 必填时点 | 来源 | 核实方式 |
| --- | --- | --- | --- | --- | --- | --- |
| `material_id` | 资料编号 | 资料在项目内的稳定编号。 | string | conditional（登记资料时必填） | user_input, authorized_material | human |
| `material_name` | 资料名称 | 原始资料名称，不改写为结论。 | string | conditional（登记资料时必填） | user_input, authorized_material | human |
| `material_type` | 资料类型 | 文档、表格、访谈、截图、系统记录等资料形态。 | enum | conditional（登记资料时必填） | user_input, authorized_material | human |
| `material_provider` | 资料提供方 | 实际提供资料的人或角色。 | string | conditional（登记资料时必填） | user_input, authorized_material | human |
| `material_location` | 资料位置 | 项目内可核对的路径或原始定位。 | string | conditional（登记资料时必填） | user_input, authorized_material | human |
| `material_coverage` | 覆盖范围 | 资料实际覆盖的业务、期间与字段范围。 | text | optional | user_input, authorized_material | human |
| `read_allowed` | 是否允许读取 | 该资料是否在本次明确授权范围内。 | boolean | conditional（读取任何资料前必填） | user_input, authorized_material | human |

### 进场前研究与假设（pre_research）

用于：PRE-RESEARCH, PROJECT。默认隐私级别：internal。

| 字段键 | 中文名 | 定义 | 类型 | 必填时点 | 来源 | 核实方式 |
| --- | --- | --- | --- | --- | --- | --- |
| `research_id` | 检索记录编号 | 一条公开信息或资料判断的稳定编号。 | string | conditional（记录检索时必填） | public_research, authorized_material | on_site |
| `research_topic` | 检索项 | 为减少哪项不确定性而进行的检索。 | string | conditional（记录检索时必填） | public_research, authorized_material | on_site |
| `source_locator` | 可核对位置 | 公开网页、公开文件或授权资料中的精确定位。 | string | conditional（引用资料时必填） | public_research, authorized_material | on_site |
| `source_published_at` | 来源发布日期 | 来源自身标注的发布日期；没有则未提供。 | date | optional | public_research, authorized_material | on_site |
| `source_accessed_at` | 访问日期 | 实际读取该来源的日期。 | date | conditional（记录检索时必填） | system | on_site |
| `hypothesis` | 初步假设 | 由资料形成但尚未现场确认的判断，不得写成事实。 | text | conditional（形成预研判断时必填） | public_research, authorized_material | on_site |
| `confidence` | 把握程度 | 基于当前证据的低或中等把握，不允许高置信替代现场核实。 | enum | optional | public_research, authorized_material | on_site |
| `verification_status` | 核实状态 | 待核实、已核实、已推翻或待补的现场核实结果。 | enum | P1b_gate | public_research, authorized_material | on_site |
| `verification_plan` | 核实计划 | 问谁、看哪个环节、查哪份资料或哪张表。 | text | conditional（存在待核实假设时必填） | public_research, authorized_material | on_site |
| `maturity_level` | AI 原生成熟度 | 按 S1 到 S4 及最短板原则作出的阶段判定。 | enum | P1b_gate | public_research, authorized_material | human |
| `limiting_dimension` | 最短维度 | 限制成熟度等级且证据最明确的具体维度。 | text | P1b_gate | public_research, authorized_material | human |

### 现场流程、痛点与机会（diagnosis）

用于：D1, PROJECT, D4。默认隐私级别：confidential。

| 字段键 | 中文名 | 定义 | 类型 | 必填时点 | 来源 | 核实方式 |
| --- | --- | --- | --- | --- | --- | --- |
| `interview_record_id` | 现场记录编号 | 访谈或现场观察原始记录的稳定编号。 | string | P1b_gate | on_site_record | on_site |
| `participant_role` | 参与角色 | 实际执行或说明该流程的岗位角色。 | string | P1b_gate | on_site_record | on_site |
| `process_id` | 流程编号 | 被现场核实的端到端业务流程编号。 | string | P1b_gate | on_site_record | on_site |
| `process_step_id` | 流程步骤编号 | 流程内具体动作的编号，供痛点和数据引用。 | string | P1b_gate | on_site_record | on_site |
| `actor_role` | 执行角色 | 执行该流程步骤的人或角色。 | string | P1b_gate | on_site_record | on_site |
| `action` | 实际动作 | 员工在该步骤真实执行的动作。 | text | P1b_gate | on_site_record | on_site |
| `system_or_form` | 系统或表单 | 该步骤实际使用的系统、表单或线下载体。 | string | optional | on_site_record | on_site |
| `handoff_to` | 交接对象 | 该步骤完成后交给哪个角色或环节。 | string | optional | on_site_record | on_site |
| `pain_id` | 痛点编号 | 连接现场记录、机会和测试集的痛点编号。 | string | P1b_gate | on_site_record | on_site |
| `pain_description` | 具体困难 | 在哪个步骤出现什么可观察的困难。 | text | P1b_gate | on_site_record | on_site |
| `occurrence_frequency` | 发生频率 | 有现场依据的发生频次及统计窗口。 | object | optional | on_site_record | source_row |
| `current_solution` | 当前解决方式 | 当前由谁如何兜底或完成该动作。 | text | optional | on_site_record | on_site |
| `opportunity_id` | 机会编号 | 候选改进机会的稳定编号。 | string | P1b_gate | on_site_record | on_site |
| `candidate_solution` | 候选方向 | 针对痛点可能的改进方向，不等同技术选型。 | text | optional | on_site_record | on_site |
| `human_ai_split` | 人机分工 | AI、程序和人分别保留或承担的动作。 | text | P3_gate | on_site_record | human |
| `validation_method` | 验证方式 | 如何用真实工作证据验证候选机会。 | text | P1b_gate | on_site_record | on_site |
| `stop_condition` | 停止条件 | 出现何种情况必须停止验证或实现。 | text | P3_gate | on_site_record | dual_signoff |
| `value_anchor` | 价值锚点 | 效率、增收或工作方式变化中的可归因锚点。 | enum | optional | on_site_record | on_site |
| `opportunity_selected` | 是否入选 | 业务方是否选择该机会进入 P3，Agent 不得代为决定。 | boolean | P3_gate | on_site_record | human |

### 数据、口径、权限与溯源（data_audit）

用于：D3, MVP-BRIEF, D6。默认隐私级别：restricted。

| 字段键 | 中文名 | 定义 | 类型 | 必填时点 | 来源 | 核实方式 |
| --- | --- | --- | --- | --- | --- | --- |
| `data_asset_id` | 数据资产编号 | 数据表或系统资产的稳定编号。 | string | P2_gate | authorized_material, system_log | dual_signoff |
| `system_name` | 来源系统 | 数据实际所在系统，不由客户所用产品推测。 | string | P2_gate | authorized_material, system_log | dual_signoff |
| `table_name` | 数据表 | 被审计数据表或等效数据载体名称。 | string | P2_gate | authorized_material, system_log | dual_signoff |
| `source_process_step_id` | 来源流程步骤 | 数据产生或使用的流程步骤引用。 | reference | optional | authorized_material, system_log | dual_signoff |
| `data_owner` | 数据负责人 | 有权解释数据并参与口径裁定的人或角色。 | string | P2_gate | authorized_material, system_log | dual_signoff |
| `update_frequency` | 更新频率 | 数据实际更新周期与时点。 | string | optional | authorized_material, system_log | dual_signoff |
| `field_name` | 字段名 | 目标场景所需的真实字段名称。 | string | P2_gate | authorized_material, system_log | dual_signoff |
| `business_meaning` | 业务含义 | 字段在业务中的实际含义。 | text | P2_gate | authorized_material, system_log | dual_signoff |
| `statistical_definition` | 统计口径 | 字段或指标如何计算、包含和排除什么。 | text | P2_gate | authorized_material, system_log | dual_signoff |
| `unit` | 单位 | 数值字段的计量单位或币种。 | string | conditional（数值字段必填） | authorized_material, system_log | dual_signoff |
| `data_grain` | 数据粒度 | 一行数据代表什么业务对象或事件。 | string | P2_gate | authorized_material, system_log | dual_signoff |
| `quality_result` | 质量结果 | 完整性、一致性、时效性与异常检查的实际结果。 | object | P2_gate | authorized_material, system_log | source_row |
| `permission_role` | 可读取角色 | 获得明确授权可读取该表或字段的角色。 | list | P2_gate | authorized_material, system_log | dual_signoff |
| `usage_scope` | 使用范围 | 授权允许的使用目的、范围和限制。 | text | P2_gate | authorized_material, system_log | dual_signoff |
| `authorization_confirmer` | 授权确认人 | 实际确认数据权限的人及确认日期。 | object | P2_gate | authorized_material, system_log | dual_signoff |
| `source_row_locator` | 原始行定位 | 结论可复核到的表、行、主键、记录或查询位置。 | string | P2_gate | authorized_material, system_log | source_row |
| `signoff_status` | 签字状态 | 字段、口径、权限三项各自的人员、日期和确认状态。 | object | P2_gate | authorized_material, system_log | dual_signoff |

### 窄 MVP 共同承诺（mvp_contract）

用于：D2, D4, D6, MVP-BRIEF。默认隐私级别：confidential。

| 字段键 | 中文名 | 定义 | 类型 | 必填时点 | 来源 | 核实方式 |
| --- | --- | --- | --- | --- | --- | --- |
| `mvp_name` | 窄 MVP 名称 | 业务方选定的一条端到端窄场景名称。 | string | P3_gate | on_site_record, derived | dual_signoff |
| `scope_in` | 范围内 | 本次明确实现和验证的工作边界。 | list | P3_gate | on_site_record, derived | dual_signoff |
| `scope_out` | 范围外 | 本次明确不实现、不承诺的事项。 | list | P3_gate | on_site_record, derived | dual_signoff |
| `metric_id` | 指标编号 | 贯穿基线、目标、验收和 P5 实际值的同一指标编号。 | string | P3_gate | on_site_record, derived | dual_signoff |
| `baseline_value` | 基线值 | 按双方确认口径测得的现状值。 | decimal | P3_gate | on_site_record, derived | source_row |
| `statistical_window` | 统计窗口 | 基线、目标和实际值共同遵守的统计期间。 | object | P3_gate | on_site_record, derived | dual_signoff |
| `target_value` | 目标值 | 双方共定且可归因的目标结果。 | decimal | P3_gate | on_site_record, derived | dual_signoff |
| `acceptance_id` | 验收标准编号 | 一条验收要求的稳定编号。 | string | P3_gate | on_site_record, derived | dual_signoff |
| `acceptance_threshold` | 通过判据 | 明确可观察、可核对的通过条件。 | object | P3_gate | on_site_record, derived | dual_signoff |
| `test_case_id` | 测试条目编号 | 连接真实高频问题与验收判据的测试编号。 | string | P3_gate | on_site_record, derived | dual_signoff |
| `test_question` | 真实高频问题 | 来自 P1 现场记录的真实问题或任务。 | text | P3_gate | on_site_record, derived | on_site |
| `expected_result` | 期望结果 | 双方认可的输出或业务行为。 | text | P3_gate | on_site_record, derived | dual_signoff |
| `acceptance_criterion` | 测试判据 | 判断该测试条目是否通过的规则。 | text | P3_gate | on_site_record, derived | dual_signoff |
| `boundary_exception` | 边界与例外 | 不适用、失败和需要人工兜底的情形。 | text | P3_gate | on_site_record, derived | dual_signoff |
| `unit_price` | 单价 | 价值换算所用单价及其依据，不得为凑数调整。 | object | conditional（货币化核算时必填） | on_site_record, derived | source_row |
| `attribution_scope` | 归因范围 | 仅属于本窄 MVP 的价值归因边界。 | text | P3_gate | on_site_record, derived | dual_signoff |
| `value_formula` | 价值公式 | 由基线、目标、单价和窗口计算价值的明确公式。 | text | conditional（货币化核算时必填） | on_site_record, derived | dual_signoff |
| `investment` | 投入 | 成本、时间和等待等投入及依据。 | object | optional | on_site_record, derived | source_row |
| `risk_id` | 风险编号 | 需要监控的风险及其触发信号编号。 | string | optional | on_site_record, derived | dual_signoff |
| `rollback_condition` | 回退条件 | 触发退出或恢复原流程的具体条件。 | text | P3_gate | on_site_record, derived | dual_signoff |

### 真实使用、证据与接手（embedding）

用于：D5, D7, D9, D6。默认隐私级别：confidential。

| 字段键 | 中文名 | 定义 | 类型 | 必填时点 | 来源 | 核实方式 |
| --- | --- | --- | --- | --- | --- | --- |
| `evidence_id` | 证据编号 | 一条结论或数字的证据链编号。 | string | P4_gate | system_log, on_site_record | source_row |
| `claim_ref` | 结论引用 | 被证据支持的结论、数字及其文档位置。 | reference | P4_gate | system_log, on_site_record | source_row |
| `evidence_locator` | 证据定位 | 可打开复核的原始行、日志或观察记录位置。 | string | P4_gate | system_log, on_site_record | source_row |
| `review_result` | 复核结果 | 复核人实际核对的结果与日期。 | object | P4_gate | system_log, on_site_record | human |
| `boundary_test_result` | 边界测试结果 | 预期行为、实际行为和是否通过。 | object | P4_gate | system_log, on_site_record | source_row |
| `operating_procedure` | 运行说明 | 一线在原有流程中的实际操作方式与异常处理。 | text | P4_gate | system_log, on_site_record | human |
| `maintainer_role` | 维护责任 | 维护角色、职责、联系人和响应约定。 | object | P4_gate | system_log, on_site_record | human |
| `version_id` | 版本编号 | 交付版本的编号、变更内容和确认记录。 | string | P4_gate | system_log, on_site_record | source_row |
| `exit_procedure` | 退出机制 | 停用条件、业务继续方式、数据处理和回退步骤。 | text | P4_gate | system_log, on_site_record | human |
| `handover_verification` | 接手验证 | 非原开发者能否独立运行及验证依据。 | object | P4_gate | system_log, on_site_record | human |
| `observation_period` | 观察周期 | 真实使用观察的起止时间。 | object | P4_gate | system_log, on_site_record | source_row |
| `eligible_user_count` | 应使用人数 | 按观察范围应使用该能力的人数及依据。 | integer | P4_gate | system_log, on_site_record | source_row |
| `active_user_count` | 实际使用人数 | 观察周期内符合使用定义的人数及依据。 | integer | P4_gate | system_log, on_site_record | source_row |
| `usage_definition` | 使用统计定义 | 什么行为计为一次真实使用，排除哪些行为。 | text | P4_gate | system_log, on_site_record | source_row |
| `adoption_rate` | 真实使用率 | 按同一统计定义由应使用和实际使用人数计算的比例。 | decimal | P4_gate | derived | source_row |
| `feedback_id` | 反馈编号 | 一线或业务方反馈的稳定编号。 | string | optional | system_log, on_site_record | source_row |
| `feedback_status` | 反馈闭环状态 | 反馈来源、处理动作、结果、日期和是否关闭。 | object | P5_gate | system_log, on_site_record | human |

### 价值复盘、扩面与资产沉淀（expansion）

用于：D6, D8, REVIEW, PROJECT。默认隐私级别：confidential。

| 字段键 | 中文名 | 定义 | 类型 | 必填时点 | 来源 | 核实方式 |
| --- | --- | --- | --- | --- | --- | --- |
| `actual_value` | 实际值 | 按 P3 同一指标 ID、口径和窗口取得的实际结果。 | decimal | P5_gate | system_log, on_site_record, derived | source_row |
| `variance_value` | 差异值 | 实际值与核定目标的同口径差值。 | decimal | P5_gate | derived | sponsor |
| `variance_reason` | 差异原因 | 有证据支持的差异解释，不做事后美化。 | text | optional | system_log, on_site_record, derived | sponsor |
| `sponsor_adoption` | 一号位采纳 | 一号位是否采纳及决策方式变化的实际证据。 | object | P5_gate | system_log, on_site_record, derived | sponsor |
| `expansion_decision` | 扩面决定 | 由一号位作出的扩面、暂缓或停止决定。 | enum | P5_gate | system_log, on_site_record, derived | sponsor |
| `next_opportunity_id` | 下一候选机会 | 从 D1 选择的下一候选机会引用，沿用同一客户编码。 | reference | optional | system_log, on_site_record, derived | sponsor |
| `asset_id` | 资产编号 | 可复用资产的稳定编号。 | string | conditional（沉淀资产时必填） | system_log, on_site_record, derived | sponsor |
| `asset_type` | 资产类型 | Skill、模板、提示词、规则或其他可迁移资产。 | enum | conditional（沉淀资产时必填） | system_log, on_site_record, derived | sponsor |
| `asset_location` | 资产位置 | 经确认的资产存放位置。 | string | conditional（沉淀资产时必填） | system_log, on_site_record, derived | sponsor |
| `sanitization_status` | 脱敏状态 | 资产是否已移除客户名称、人名、金额和真实单据。 | enum | P5_gate | system_log, on_site_record, derived | human |
| `open_issue_id` | 未决问题编号 | 贯穿阶段的未决问题或假设编号。 | string | optional | system_log, on_site_record, derived | sponsor |
| `issue_closure_status` | 问题收口状态 | 已关闭或遗留，以及遗留原因和承接方。 | object | P5_gate | system_log, on_site_record, derived | human |
| `retention_disposition` | 资料处置方式 | 客户资料留存、归档或按约定销毁的双方确认结果。 | text | P5_gate | system_log, on_site_record, derived | human |

### 状态、确认与交接控制（governance）

用于：ALL。默认隐私级别：internal。

| 字段键 | 中文名 | 定义 | 类型 | 必填时点 | 来源 | 核实方式 |
| --- | --- | --- | --- | --- | --- | --- |
| `document_status` | 文档状态 | draft、confirmed、handed-off 或 n/a，按状态机单向迁移。 | enum | create | system, user_input | human |
| `gate_id` | 关卡编号 | 当前申请或已经通过的 P1a 到 P5 Gate。 | enum | conditional（申请 Gate 时必填） | system, user_input | human |
| `confirmed_by` | 确认人 | 实际作出确认的人及角色，不得为 Agent。 | string | conditional（状态为 confirmed 或 handed-off 时必填） | system, user_input | human |
| `confirmed_at` | 确认日期 | 实际确认日期。 | date | conditional（状态为 confirmed 或 handed-off 时必填） | system, user_input | human |
| `confirmation_scope` | 确认范围 | 本批正文、附件清单与使用范围，或提交下一阶段前的输入包范围。 | text | conditional（两次确认时必填） | system, user_input | human |
| `source_refs` | 依据清单 | 支持正文结论的现场记录、原始行、公开定位或确认记录。 | list | conditional（存在事实、数字或结论时必填） | system, user_input | human |
| `handoff_files` | 交接输入包 | 交给下一阶段或 AI 系统的文件、状态与使用范围。 | list | conditional（交接或提交 MVP-BRIEF 前必填） | system, user_input | human |
| `change_log` | 变更记录 | 日期、变更内容、操作人与版本关系。 | list | create | system, user_input | human |
