#!/usr/bin/env python3
"""Statically validate the production fde-flow skill without creating customers."""

from __future__ import annotations

import json
from pathlib import Path
import re
import sys

SKILL_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL_ROOT / "scripts"))
import build_standalone  # noqa: E402

REQUIRED_REFERENCES = [
    "CONTRACT.md", "METHODOLOGY-LOCK.md", "FIELD-DICTIONARY.md", "INSTALL-STANDALONE.md",
    "FLOW-S0-进场前预研.md", "FLOW-S1-首次进场.md", "FLOW-S2-数据审计.md",
    "FLOW-S3-窄MVP定制.md", "FLOW-S4-嵌入交付.md", "FLOW-S5-扩展沉淀.md",
    "FLOW-X-价值与证据守门.md", "FLOW-H-阶段交接.md", "FLOW-O-多Agent编排.md",
]
REQUIRED_SCRIPTS = ["init_project.py", "validate_project.py", "build_standalone.py", "validate_skill.py"]
REQUIRED_FRONT_MATTER = [
    "schema", "doc_type", "project", "stage", "deliverable", "status",
    "methodology_version", "skill", "owner", "confirmed_by", "confirmed_at",
    "source_refs", "created_at", "updated_at",
]
FORBIDDEN_DOCUMENT_MARKERS = ["DEMO-", "演示设定", "按演示口径确认", "examples/demo-customer"]


def front_matter(text: str) -> dict[str, str]:
    match = re.match(r"\A---\n(.*?)\n---(?:\n|$)", text, re.DOTALL)
    if not match:
        return {}
    result = {}
    for line in match.group(1).splitlines():
        if line.startswith((" ", "-", "\t")) or ":" not in line:
            continue
        key, value = line.split(":", 1)
        result[key.strip()] = value.strip().strip('"').strip("'")
    return result


def table_cells(line: str) -> list[str]:
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def validate() -> list[str]:
    errors = []
    required_files = [SKILL_ROOT / "SKILL.md"]
    required_files += [SKILL_ROOT / "references" / name for name in REQUIRED_REFERENCES]
    required_files += [SKILL_ROOT / "assets" / name for name in build_standalone.ASSET_ORDER]
    required_files.append(SKILL_ROOT / "assets" / "field-dictionary.json")
    required_files += [SKILL_ROOT / "scripts" / name for name in REQUIRED_SCRIPTS]
    for path in required_files:
        if not path.is_file():
            errors.append(f"缺少必备文件：{path.relative_to(SKILL_ROOT)}")
    if errors:
        return errors

    markdown_files = sorted(set((SKILL_ROOT / "references").glob("*.md")) | set((SKILL_ROOT / "assets").glob("*.md")) | {SKILL_ROOT / "SKILL.md"})
    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(SKILL_ROOT)
        fm = front_matter(text)
        if not fm:
            errors.append(f"{relative} 缺少 front matter")
            continue
        for key in REQUIRED_FRONT_MATTER:
            if key not in fm:
                errors.append(f"{relative} 缺少 front matter 字段 {key}")
        if fm.get("schema") != "fde-flow/v2":
            errors.append(f"{relative} schema 必须为 fde-flow/v2")
        if fm.get("methodology_version") != "v1.1":
            errors.append(f"{relative} methodology_version 必须为 v1.1")
        if path.name != "INSTALL-STANDALONE.md":
            for marker in FORBIDDEN_DOCUMENT_MARKERS:
                if marker in text:
                    errors.append(f"{relative} 含非生产标记 {marker}")
            if "methodology_version: v1.0" in text or "shared-methodology v1.0" in text:
                errors.append(f"{relative} 含旧方法论版本")
            if "templates/" in text:
                errors.append(f"{relative} 含旧模板路径 templates/")

    try:
        data = build_standalone.load_dictionary()
    except json.JSONDecodeError as exc:
        return errors + [f"字段字典 JSON 非法：{exc}"]
    if data.get("schema") != "fde-flow/v2" or data.get("methodology_version") != "v1.1":
        errors.append("字段字典版本不符合 v2 / v1.1")
    keys = []
    for group, field in build_standalone.flatten_fields(data):
        keys.append(field.get("key", ""))
        for property_name in ["label", "definition", "type", "required_at"]:
            if not field.get(property_name):
                errors.append(f"字段 {field.get('key', '<空>')} 缺少 {property_name}")
        if field.get("required_at") not in data["required_at_values"]:
            errors.append(f"字段 {field.get('key')} 的 required_at 非法")
        for source in build_standalone.field_value(field, group, "source_types"):
            if source not in data["source_types"]:
                errors.append(f"字段 {field.get('key')} 的来源类型非法：{source}")
        verification = build_standalone.field_value(field, group, "verification")
        if verification not in data["verification_values"]:
            errors.append(f"字段 {field.get('key')} 的核实方式非法：{verification}")
    if len(keys) != len(set(keys)) or any(not re.fullmatch(r"[a-z][a-z0-9_]*", key) for key in keys):
        errors.append("字段键必须唯一且采用小写蛇形命名")
    known_keys = set(keys)
    for path in markdown_files:
        if path.name == "INSTALL-STANDALONE.md":
            continue
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(SKILL_ROOT)
        for match in re.finditer(r"<!--\s*field_keys:\s*([^>]+?)\s*-->", text):
            for key in [item.strip() for item in match.group(1).split(",")]:
                if key not in known_keys:
                    errors.append(f"{relative} 引用了未定义字段键 {key}")
        lines = text.splitlines()
        index = 0
        while index + 1 < len(lines):
            if lines[index].startswith("|") and re.fullmatch(r"\|(?:\s*:?-+:?\s*\|)+", lines[index + 1]):
                expected = len(table_cells(lines[index]))
                separator_count = len(table_cells(lines[index + 1]))
                if separator_count != expected:
                    errors.append(f"{relative} 第 {index + 1} 行表头与分隔列数不一致")
                row = index + 2
                while row < len(lines) and lines[row].startswith("|"):
                    if len(table_cells(lines[row])) != expected:
                        errors.append(f"{relative} 第 {row + 1} 行表格列数不一致")
                    row += 1
                index = row
            else:
                index += 1
    if data.get("customer_code_rule", {}).get("first_code") != "000001":
        errors.append("客户编码首号必须为 000001")
    if data.get("customer_code_rule", {}).get("pattern") != "^[0-9]{6}$":
        errors.append("客户编码必须为六位字符串")

    if build_standalone.DICTIONARY_MD.read_text(encoding="utf-8") != build_standalone.render_field_dictionary():
        errors.append("FIELD-DICTIONARY.md 未与字段 JSON 同步")
    if build_standalone.STANDALONE_MD.read_text(encoding="utf-8") != build_standalone.render_standalone():
        errors.append("INSTALL-STANDALONE.md 未与源文件同步")
    return errors


def main() -> int:
    try:
        errors = validate()
    except (OSError, KeyError, TypeError) as exc:
        print(f"静态校验无法执行：{exc}", file=sys.stderr)
        return 2
    if errors:
        print("fde-flow 静态契约校验不通过：")
        for error in errors:
            print(f"- {error}")
        return 1
    field_count = sum(1 for _ in build_standalone.flatten_fields(build_standalone.load_dictionary()))
    print(f"fde-flow 静态契约校验通过：{field_count} 个字段定义，15 个空白模板，9 份阶段/横切细则。")
    print("未创建客户、未运行模拟项目；业务测试由使用者执行。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
