#!/usr/bin/env python3
"""Read-only validation of a real fde-flow customer project.

The validator reads project files and reports contract violations. It never
creates, completes, repairs or deletes customer content.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
import re
import sys

CODE_RE = re.compile(r"^[0-9]{6}$")
STAGES = ["P1a", "P1b", "P2", "P3", "P4", "P5"]
DOC_STATUSES = {"draft", "confirmed", "handed-off"}
REQUIRED_FRONT_MATTER = [
    "schema", "doc_type", "project", "stage", "deliverable", "status",
    "methodology_version", "skill", "owner", "confirmed_by", "confirmed_at",
    "source_refs", "created_at", "updated_at",
]
STAGE_INPUTS = {
    "P1b": ["PRE-RESEARCH.md"],
    "P2": ["PRE-RESEARCH.md", "D1-机会地图.md", "HANDOFF-P1.md"],
    "P3": ["D1-机会地图.md", "D3-数据审计表.md", "HANDOFF-P2.md"],
    "P4": ["D2-一页方案.md", "D4-测试集.md", "D6-价值核算表.md", "MVP-BRIEF.md", "HANDOFF-P3.md"],
    "P5": ["D5-可溯源证据链.md", "D7-交接包.md", "D9-采用观察.md", "HANDOFF-P4.md"],
}
GATE_OUTPUTS = {
    "P1a": ["PRE-RESEARCH.md"],
    "P1b": ["D1-机会地图.md"],
    "P2": ["D3-数据审计表.md"],
    "P3": ["D2-一页方案.md", "D4-测试集.md", "D6-价值核算表.md", "MVP-BRIEF.md"],
    "P4": ["D5-可溯源证据链.md", "D7-交接包.md", "D9-采用观察.md"],
    "P5": ["D8-复用资产包.md", "REVIEW.md"],
}
FORBIDDEN_MARKERS = ["DEMO-", "演示设定", "虚构企业", "虚构客户"]
SKILL_ROOT = Path(__file__).resolve().parents[1]
FIELD_DICTIONARY = SKILL_ROOT / "assets" / "field-dictionary.json"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_dir", type=Path)
    parser.add_argument("--data-root", help="可选：同时核对生产注册表映射")
    parser.add_argument("--gate", choices=STAGES, help="可选：额外检查该 Gate 的客户主档必填字段")
    return parser.parse_args()


def front_matter(text: str) -> dict[str, str]:
    match = re.match(r"\A---\n(.*?)\n---(?:\n|$)", text, re.DOTALL)
    if not match:
        return {}
    result = {}
    for line in match.group(1).splitlines():
        if line.startswith((" ", "-", "\t")) or ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
            value = value[1:-1]
        result[key.strip()] = value
    return result


def is_missing(value: str) -> bool:
    return value.strip() in {"", "暂无", "未提供", "—", "-", "null"}


def profile_fields(text: str) -> dict[str, list[str]]:
    result = {}
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if len(cells) >= 5 and re.fullmatch(r"[a-z][a-z0-9_]*", cells[0]):
            result[cells[0]] = cells
    return result


def dictionary_customer_fields() -> dict[str, dict]:
    data = json.loads(FIELD_DICTIONARY.read_text(encoding="utf-8"))
    for group in data["groups"]:
        if group["group"] == "customer_profile":
            return {field["key"]: field for field in group["fields"]}
    return {}


def validate(args: argparse.Namespace) -> list[str]:
    errors = []
    project_dir = args.project_dir.expanduser().resolve()
    code = project_dir.name
    if not CODE_RE.fullmatch(code):
        return [f"项目目录名必须是六位客户编码：{project_dir}"]
    project_file = project_dir / "PROJECT.md"
    if not project_file.is_file():
        return [f"缺少 PROJECT.md：{project_file}"]

    texts = {path.name: path.read_text(encoding="utf-8") for path in project_dir.glob("*.md")}
    project_text = texts["PROJECT.md"]
    project_fm = front_matter(project_text)
    current_stage = project_fm.get("stage", "")

    if current_stage not in STAGES:
        errors.append("PROJECT.md 的 stage 非法")
        current_stage = "P1a"

    for name, text in texts.items():
        fm = front_matter(text)
        if not fm:
            errors.append(f"{name} 缺少合法 front matter")
            continue
        for key in REQUIRED_FRONT_MATTER:
            if key not in fm:
                errors.append(f"{name} 缺少 front matter 字段 {key}")
        if fm.get("schema") != "fde-flow/v2":
            errors.append(f"{name} schema 必须为 fde-flow/v2")
        if fm.get("project") != code:
            errors.append(f"{name} project 必须与目录编码 {code} 一致")
        if fm.get("methodology_version") != "v1.1":
            errors.append(f"{name} methodology_version 必须为 v1.1")
        if is_missing(fm.get("owner", "")) or fm.get("owner") == "shared":
            errors.append(f"{name} 缺少真实负责人")
        for date_key in ["created_at", "updated_at"]:
            try:
                dt.date.fromisoformat(fm.get(date_key, ""))
            except ValueError:
                errors.append(f"{name} 的 {date_key} 不是合法日期")
        status = fm.get("status", "")
        if status not in DOC_STATUSES:
            errors.append(f"{name} 的真实项目文档状态非法：{status or '空'}")
        if status in {"confirmed", "handed-off"}:
            confirmer = fm.get("confirmed_by", "")
            confirmed_at = fm.get("confirmed_at", "")
            if is_missing(confirmer) or confirmer.lower() == "agent":
                errors.append(f"{name} 已确认但缺少真实确认人")
            try:
                dt.date.fromisoformat(confirmed_at)
            except ValueError:
                errors.append(f"{name} 已确认但 confirmed_at 不是合法日期")
        if "{{" in text or "}}" in text:
            errors.append(f"{name} 含未解析模板占位符")
        for marker in FORBIDDEN_MARKERS:
            if marker in text:
                errors.append(f"{name} 含禁止的非生产标记 {marker}")

    if "HANDOFF-P5.md" in texts:
        errors.append("P5 是终点，不得生成 HANDOFF-P5.md")
    if texts.get("MVP-BRIEF.md") and front_matter(texts["MVP-BRIEF.md"]).get("status") == "draft":
        errors.append("MVP-BRIEF.md 只能在 P3 Gate 确认后生成，不得保留 draft 任务书")

    stage_index = STAGES.index(current_stage)
    for required_stage in STAGES[1:stage_index + 1]:
        for filename in STAGE_INPUTS[required_stage]:
            if filename not in texts:
                errors.append(f"当前阶段 {current_stage} 缺少前序输入 {filename}")
    if stage_index >= 1 and "PRE-RESEARCH.md" in texts:
        pre_status = front_matter(texts["PRE-RESEARCH.md"]).get("status")
        if pre_status not in {"confirmed", "handed-off"}:
            errors.append("进入 P1b 前 PRE-RESEARCH.md 必须经 FDE 内部确认")
    for name, text in texts.items():
        if name.startswith("HANDOFF-") and front_matter(text).get("status") != "confirmed":
            errors.append(f"{name} 必须为 confirmed 状态")
    if args.gate:
        for filename in GATE_OUTPUTS[args.gate]:
            if filename not in texts:
                errors.append(f"申请 {args.gate} Gate 缺少产出 {filename}")

    dictionary = dictionary_customer_fields()
    profile = profile_fields(project_text)
    current_stage_row = profile.get("current_stage")
    if not current_stage_row or current_stage_row[2] != current_stage:
        errors.append("PROJECT.md 客户主档 current_stage 与 front matter 不一致")
    required_at = {"create"}
    if args.gate:
        required_at.add(f"{args.gate}_gate")
    elif stage_index > 0:
        required_at.add("P1a_gate")

    for key, field in dictionary.items():
        if field["required_at"] not in required_at or key in {"customer_code", "current_stage"}:
            continue
        cells = profile.get(key)
        if not cells:
            errors.append(f"PROJECT.md 客户主档缺少字段行 {key}")
            continue
        value = cells[2]
        status = cells[4] if len(cells) > 4 else ""
        if is_missing(value) or status == "未提供":
            errors.append(f"Gate 必填客户字段 {key} 未提供")
        if "P1a_gate" in required_at and key in {"industry", "main_business", "revenue_model", "engagement_goal", "read_scope"} and not is_missing(value) and status not in {"已提供", "已核实"}:
            errors.append(f"客户字段 {key} 状态不足以申请 P1a Gate：{status or '空'}")

    if args.data_root:
        root = Path(args.data_root).expanduser().resolve()
        registry_file = root / "registry.json"
        try:
            registry = json.loads(registry_file.read_text(encoding="utf-8"))
            matches = [item for item in registry.get("customers", []) if item.get("customer_code") == code]
            if len(matches) != 1:
                errors.append("生产注册表中客户编码不存在或重复")
            elif matches[0].get("project_dir") != f"projects/{code}":
                errors.append("生产注册表项目目录映射不一致")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"生产注册表无法核对：{exc}")

    return errors


def main() -> int:
    args = parse_args()
    try:
        errors = validate(args)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"校验无法执行：{exc}", file=sys.stderr)
        return 2
    if errors:
        print("项目契约校验不通过：")
        for error in errors:
            print(f"- {error}")
        return 1
    print("项目契约静态校验通过；业务真实性与 Gate 仍须由人确认。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
