#!/usr/bin/env python3
"""Create a successor generation for an existing lineage role."""

from __future__ import annotations

import argparse
import re
from datetime import date
from pathlib import Path


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def write_missing(path: Path, content: str) -> bool:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        return False
    path.write_text(content, encoding="utf-8", newline="\n")
    return True


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    result: dict[str, str] = {}
    for line in parts[1].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip()
    return result


def next_generation(role_dir: Path) -> str:
    gen_root = role_dir / "generations"
    existing = []
    if gen_root.exists():
        for item in gen_root.iterdir():
            if item.is_dir() and re.fullmatch(r"\d{3}", item.name):
                existing.append(int(item.name))
    return f"{(max(existing) if existing else 0) + 1:03d}"


def update_role_active_generation(role_file: Path, generation: str) -> None:
    text = read(role_file)
    if "active_generation:" in text:
        text = re.sub(r"active_generation:\s*\d{3}", f"active_generation: {generation}", text, count=1)
    role_file.write_text(text, encoding="utf-8", newline="\n")


def inheritance_brief(display: str, from_gen: str, to_gen: str, source_dir: Path) -> str:
    today = date.today().isoformat()
    handoff = read(source_dir / "handoff.md").strip()
    knowledge = read(source_dir / "knowledge.md").strip()
    risks = read(source_dir / "risks.md").strip()
    tasks = read(source_dir / "current-tasks.md").strip()
    return f"""# {display} {to_gen} Inheritance Brief

- created: {today}
- predecessor: {from_gen}
- successor: {to_gen}
- status: draft

## Inherited Identity

Inherits stable role identity from `../../role.md`.

## Predecessor Handoff Summary

{handoff or "No predecessor handoff found. Treat inherited knowledge as uncertain."}

## Knowledge To Verify

{knowledge or "No predecessor knowledge found."}

## Risks To Preserve

{risks or "No predecessor risks found."}

## Active Or Pending Tasks

{tasks or "No predecessor tasks found."}

## Successor Startup Statement

Before doing project work, this generation should state:

- what it inherited
- what is uncertain
- what it will verify first
- what its first action is
"""


def generation_files(display: str, from_gen: str, to_gen: str, predecessor_dir: Path) -> dict[str, str]:
    today = date.today().isoformat()
    return {
        "profile.md": f"""# {display} {to_gen} Profile

- generation: {to_gen}
- created: {today}
- predecessor: {from_gen}
- status: active

## Identity

Successor generation for {display}. Read `inheritance-brief.md` before acting.

## Startup Checklist

- Read root project files.
- Read role.md.
- Read predecessor handoff.
- Read this inheritance brief.
- Ask transfer questions if uncertainty remains.
""",
        "knowledge.md": f"""# {display} {to_gen} Knowledge

Add this generation's verified knowledge here.
""",
        "decisions.md": f"""# {display} {to_gen} Decisions

Role-local decisions by this generation. Promote cross-role decisions to root `decision-log.md`.
""",
        "current-tasks.md": f"""# {display} {to_gen} Current Tasks

## Active

- Review inheritance brief and verify uncertain items.

## Blocked

- None recorded.

## Next

- Complete successor startup statement.
""",
        "risks.md": f"""# {display} {to_gen} Risks

Carry forward predecessor risks and add new ones discovered by this generation.
""",
        "handoff.md": f"""# {display} {to_gen} Handoff

This generation has not completed a handoff yet.
""",
        "inheritance-brief.md": inheritance_brief(display, from_gen, to_gen, predecessor_dir),
    }


def create_generation(project: Path, role: str, from_generation: str | None, to_generation: str | None) -> list[Path]:
    lineage = project / ".codex-lineage"
    role_dir = lineage / "roles" / role
    role_file = role_dir / "role.md"
    if not role_file.exists():
        raise SystemExit(f"Role not found: {role}")
    metadata = parse_frontmatter(read(role_file))
    display = metadata.get("display_name", role)
    from_gen = from_generation or metadata.get("active_generation") or "001"
    to_gen = to_generation or next_generation(role_dir)
    predecessor_dir = role_dir / "generations" / from_gen
    if not predecessor_dir.exists():
        raise SystemExit(f"Predecessor generation not found: {from_gen}")
    target_dir = role_dir / "generations" / to_gen
    created: list[Path] = []
    for name, content in generation_files(display, from_gen, to_gen, predecessor_dir).items():
        path = target_dir / name
        if write_missing(path, content):
            created.append(path)
    update_role_active_generation(role_file, to_gen)
    return created


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project")
    parser.add_argument("--role", required=True)
    parser.add_argument("--from-generation")
    parser.add_argument("--to-generation")
    args = parser.parse_args()

    project = Path(args.project).expanduser().resolve()
    created = create_generation(project, args.role, args.from_generation, args.to_generation)
    print(f"Created files: {len(created)}")
    for path in created:
        print(path)


if __name__ == "__main__":
    main()

