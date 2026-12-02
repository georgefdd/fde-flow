#!/usr/bin/env python3
"""Initialize a real customer project with a sequential six-digit customer code.

This command must only be run after the user explicitly requests a new real
customer and supplies the real customer name and responsible FDE. It never
invents field values and it must not be used to create test customers.
"""

from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import json
import os
from pathlib import Path
import re
import sys
import uuid

CODE_RE = re.compile(r"^[0-9]{6}$")
MAX_SERIAL = 999999
REGISTRY_VERSION = "2.0.0"
SKILL_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_TEMPLATE = SKILL_ROOT / "assets" / "PROJECT.template.md"


class InitError(RuntimeError):
    pass


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-root", default=os.environ.get("FDE_FLOW_DATA_ROOT"))
    parser.add_argument("--customer-name", required=True)
    parser.add_argument("--owner", required=True)
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE)
    return parser.parse_args()


def clean_required_text(value: str, label: str) -> str:
    value = " ".join(value.split())
    if not value:
        raise InitError(f"{label} 不能为空")
    return value


def markdown_cell(value: str) -> str:
    return value.replace("|", "\\|")


def is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


@contextlib.contextmanager
def registry_lock(lock_path: Path):
    """Use an OS lock where available; the lock file also makes writes explicit."""
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+", encoding="utf-8") as handle:
        try:
            if os.name == "nt":
                import msvcrt

                handle.seek(0)
                handle.write("0")
                handle.flush()
                handle.seek(0)
                msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
            else:
                import fcntl

                fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
            yield
        finally:
            try:
                if os.name == "nt":
                    import msvcrt

                    handle.seek(0)
                    msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
                else:
                    import fcntl

                    fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
            finally:
                handle.flush()


def empty_registry() -> dict:
    return {"registry_version": REGISTRY_VERSION, "next_serial": 1, "customers": []}


def load_registry(path: Path) -> dict:
    if not path.exists():
        return empty_registry()
    try:
        registry = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise InitError(f"注册表无法读取：{exc}") from exc

    if not isinstance(registry, dict) or not isinstance(registry.get("customers"), list):
        raise InitError("注册表结构非法")
    next_serial = registry.get("next_serial")
    if not isinstance(next_serial, int) or isinstance(next_serial, bool) or next_serial < 1:
        raise InitError("注册表 next_serial 非法")

    codes = []
    for item in registry["customers"]:
        if not isinstance(item, dict) or not CODE_RE.fullmatch(str(item.get("customer_code", ""))):
            raise InitError("注册表存在非法客户编码")
        codes.append(str(item["customer_code"]))
    if len(codes) != len(set(codes)):
        raise InitError("注册表存在重复客户编码")
    maximum = max((int(code) for code in codes), default=0)
    if next_serial <= maximum:
        raise InitError("注册表序号已回退，停止分配并交人核查")
    return registry


def atomic_write_json(path: Path, value: dict) -> None:
    temp = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    try:
        with temp.open("x", encoding="utf-8") as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp, path)
    finally:
        if temp.exists():
            temp.unlink()


def render_project(template_path: Path, mapping: dict[str, str]) -> str:
    try:
        text = template_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise InitError(f"项目模板无法读取：{exc}") from exc
    required = {"customer_code", "customer_name", "owner_text", "owner_yaml", "created_at", "updated_at"}
    missing = [key for key in sorted(required) if "{{" + key + "}}" not in text]
    if missing:
        raise InitError(f"项目模板缺少占位符：{', '.join(missing)}")
    for key, value in mapping.items():
        text = text.replace("{{" + key + "}}", value)
    metadata = [
        ("doc_type: template", "doc_type: project"),
        ("stage: all", "stage: P1a"),
        ('status: "n/a"', "status: draft"),
        ("skill: null", "skill: FLOW-S0"),
    ]
    for old, new in metadata:
        if old not in text:
            raise InitError(f"项目模板缺少元数据标记：{old}")
        text = text.replace(old, new, 1)
    if re.search(r"\{\{[a-z_]+\}\}", text):
        raise InitError("项目模板仍有未解析占位符")
    return text


def initialize(args: argparse.Namespace) -> tuple[str, Path]:
    if not args.data_root:
        raise InitError("未指定固定生产数据根目录；使用 --data-root 或 FDE_FLOW_DATA_ROOT")
    root = Path(args.data_root).expanduser().resolve()
    if is_within(root, SKILL_ROOT):
        raise InitError("生产数据根目录不得位于 skill 安装目录内")
    customer_name = clean_required_text(args.customer_name, "客户名称")
    owner = clean_required_text(args.owner, "负责 FDE")
    today = dt.date.today().isoformat()

    projects_root = root / "projects"
    projects_root.mkdir(parents=True, exist_ok=True)
    registry_path = root / "registry.json"
    lock_path = root / ".registry.lock"

    with registry_lock(lock_path):
        registry = load_registry(registry_path)
        serial = registry["next_serial"]
        if serial > MAX_SERIAL:
            raise InitError("六位客户编码已用尽，停止分配并交人处理")
        code = f"{serial:06d}"
        if not CODE_RE.fullmatch(code):
            raise InitError("内部编码生成错误")

        relative_dir = Path("projects") / code
        target = root / relative_dir
        if target.exists():
            raise InitError(f"目标项目目录已存在：{target}")

        content = render_project(
            args.template,
            {
                "customer_code": code,
                "customer_name": markdown_cell(customer_name),
                "owner_text": markdown_cell(owner),
                "owner_yaml": json.dumps(owner, ensure_ascii=False),
                "created_at": today,
                "updated_at": today,
            },
        )
        temp_dir = projects_root / f".{code}.{uuid.uuid4().hex}.tmp"
        temp_dir.mkdir()
        registered = False
        renamed = False
        try:
            (temp_dir / "PROJECT.md").write_text(content, encoding="utf-8")
            temp_dir.rename(target)
            renamed = True
            registry["customers"].append(
                {
                    "customer_code": code,
                    "project_dir": relative_dir.as_posix(),
                    "created_at": today,
                    "status": "active",
                }
            )
            registry["next_serial"] = serial + 1
            atomic_write_json(registry_path, registry)
            registered = True
        finally:
            if not registered:
                # Roll back only the newly created blank project; never remove
                # any pre-existing directory or customer material recursively.
                if renamed and target.exists():
                    project_file = target / "PROJECT.md"
                    if project_file.exists():
                        project_file.unlink()
                    target.rmdir()
                if temp_dir.exists():
                    project_file = temp_dir / "PROJECT.md"
                    if project_file.exists():
                        project_file.unlink()
                    temp_dir.rmdir()

    return code, target


def main() -> int:
    try:
        code, target = initialize(parse_args())
    except (InitError, OSError) as exc:
        print(f"初始化失败：{exc}", file=sys.stderr)
        return 1
    print(json.dumps({"customer_code": code, "project_dir": str(target)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
