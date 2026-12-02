#!/usr/bin/env python3
"""Generate FIELD-DICTIONARY.md and INSTALL-STANDALONE.md from source files."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

SKILL_ROOT = Path(__file__).resolve().parents[1]
ASSETS = SKILL_ROOT / "assets"
REFERENCES = SKILL_ROOT / "references"
DICTIONARY_JSON = ASSETS / "field-dictionary.json"
DICTIONARY_MD = REFERENCES / "FIELD-DICTIONARY.md"
STANDALONE_MD = REFERENCES / "INSTALL-STANDALONE.md"

REFERENCE_ORDER = [
    "CONTRACT.md",
    "METHODOLOGY-LOCK.md",
    "FIELD-DICTIONARY.md",
    "FLOW-S0-进场前预研.md",
    "FLOW-S1-首次进场.md",
    "FLOW-S2-数据审计.md",
    "FLOW-S3-窄MVP定制.md",
    "FLOW-S4-嵌入交付.md",
    "FLOW-S5-扩展沉淀.md",
    "FLOW-X-价值与证据守门.md",
    "FLOW-H-阶段交接.md",
    "FLOW-O-多Agent编排.md",
]
ASSET_ORDER = [
    "PROJECT.template.md",
    "PRE-RESEARCH.template.md",
    "HANDOFF.template.md",
    "MVP-BRIEF.template.md",
    "REVIEW.template.md",
    "VALUE-CHECK.template.md",
    "D1-机会地图.template.md",
    "D2-一页方案.template.md",
    "D3-数据审计表.template.md",
    "D4-测试集.template.md",
    "D5-可溯源证据链.template.md",
    "D6-价值核算表.template.md",
    "D7-交接包.template.md",
    "D8-复用资产包.template.md",
    "D9-采用观察.template.md",
]
SCRIPT_ORDER = [
    "init_project.py",
    "validate_project.py",
    "build_standalone.py",
    "validate_skill.py",
]
GATES = ["create", "P1a_gate", "P1b_gate", "P2_gate", "P3_gate", "P4_gate", "P5_gate"]


def load_dictionary() -> dict:
    return json.loads(DICTIONARY_JSON.read_text(encoding="utf-8"))


def flatten_fields(data: dict):
    for group in data["groups"]:
        for field in group["fields"]:
            yield group, field


def field_value(field: dict, group: dict, key: str):
    if key in field:
        return field[key]
    if key == "source_types":
        return group["default_source_types"]
    if key == "verification":
        return group["default_verification"]
    if key == "privacy_level":
        return group["privacy_level"]
    return ""


def render_field_dictionary() -> str:
    data = load_dictionary()
    lines = [
        "---",
        "schema: fde-flow/v2",
        "doc_type: guide",
        "project: shared",
        "stage: all",
        "deliverable: null",
        'status: "n/a"',
        "methodology_version: v1.1",
        "skill: null",
        "owner: shared",
        "confirmed_by: null",
        "confirmed_at: null",
        "source_refs: []",
        "created_at: 2026-12-02",
        "updated_at: 2026-12-02",
        "---",
        "",
        "# FIELD DICTIONARY · 全阶段字段字典",
        "",
        "> 本文件由 `scripts/build_standalone.py` 从 `assets/field-dictionary.json` 生成，请勿手工编辑。",
        "> 本字典只定义生产所需字段，不包含任何客户字段值。",
        "",
        "## 1. 使用原则",
        "",
        "字段是各阶段作出可靠判断所需的最小证据接口，不是越完整越好的客户档案。先读授权资料，再按 `required_at` 询问当前阶段缺失字段；每轮最多 4 问，不提供猜测值。",
        "",
        "每个真实值必须同时记录值、核实状态、依据与记录日期；需要签字的字段另记确认人与日期。`未提供`不是零或业务事实，公开信息初始只能是`待核实`。",
        "",
        "## 2. 客户编码",
        "",
        "- 六位字符串，正则 `^[0-9]{6}$`；首个 `000001`，其后递增。",
        "- 由固定生产注册表分配，不可手填、不可修改、不可复用；扩面沿用原客户编码。",
        "- 无固定生产注册表时不得新建客户。",
        "",
        "## 3. Gate 必填字段索引",
        "",
        "| 必填时点 | 字段键 |",
        "| --- | --- |",
    ]
    for gate in GATES:
        keys = [field["key"] for _, field in flatten_fields(data) if field["required_at"] == gate]
        lines.append(f"| {gate} | {', '.join(f'`{key}`' for key in keys)} |")
    lines.extend([
        "",
        "`conditional` 表示创建对应记录或满足字段条件时必填；`optional` 不阻断 Gate，但缺失仍须保留状态。",
        "",
        "## 4. 分组字段定义",
        "",
    ])
    for group in data["groups"]:
        lines.extend([
            f"### {group['label']}（{group['group']}）",
            "",
            f"用于：{', '.join(group['used_by'])}。默认隐私级别：{group['privacy_level']}。",
            "",
            "| 字段键 | 中文名 | 定义 | 类型 | 必填时点 | 来源 | 核实方式 |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ])
        for field in group["fields"]:
            required = field["required_at"]
            if field.get("condition"):
                required += f"（{field['condition']}）"
            sources = ", ".join(field_value(field, group, "source_types"))
            lines.append(
                f"| `{field['key']}` | {field['label']} | {field['definition']} | {field['type']} | {required} | {sources} | {field_value(field, group, 'verification')} |"
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def source_block(label: str, path: Path) -> str:
    return f"\n\n---\n\n<!-- SOURCE: {label} -->\n\n" + path.read_text(encoding="utf-8").rstrip() + "\n"


def render_standalone() -> str:
    header = """---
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
created_at: 2026-12-01
updated_at: 2026-12-02
---

# FDE FLOW · 自包含全量安装指令（生产版）

> 本文件由 `scripts/build_standalone.py` 自动生成，请勿手工编辑。
> 内含入口规范、方法论、字段字典、9 份细则、15 个空白模板、字段定义 JSON 与生产脚本。
> 本文件不包含任何客户内容。无固定生产注册表时不得新建客户编码。

==== 复制以下全文 ====
"""
    parts = [header, source_block("SKILL.md", SKILL_ROOT / "SKILL.md")]
    for name in REFERENCE_ORDER:
        parts.append(source_block(f"references/{name}", REFERENCES / name))
    for name in ASSET_ORDER:
        parts.append(source_block(f"assets/{name}", ASSETS / name))
    parts.append(source_block("assets/field-dictionary.json", DICTIONARY_JSON))
    for name in SCRIPT_ORDER:
        parts.append(source_block(f"scripts/{name}", SKILL_ROOT / "scripts" / name))
    parts.append("\n==== 复制结束 ====\n")
    return "".join(parts)


def check_or_write(path: Path, content: str, check: bool) -> bool:
    if check:
        return path.exists() and path.read_text(encoding="utf-8") == content
    path.write_text(content, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只检查生成物是否与源同步")
    args = parser.parse_args()
    dictionary = render_field_dictionary()
    if args.check:
        stale = []
        if not check_or_write(DICTIONARY_MD, dictionary, True):
            stale.append(str(DICTIONARY_MD))
        if not check_or_write(STANDALONE_MD, render_standalone(), True):
            stale.append(str(STANDALONE_MD))
        if stale:
            print("生成物未同步：")
            for path in stale:
                print(f"- {path}")
            return 1
        print("字段说明与自包含安装版均已同步。")
        return 0
    check_or_write(DICTIONARY_MD, dictionary, False)
    check_or_write(STANDALONE_MD, render_standalone(), False)
    print(f"已生成：{DICTIONARY_MD}")
    print(f"已生成：{STANDALONE_MD}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
