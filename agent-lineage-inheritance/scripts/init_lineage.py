#!/usr/bin/env python3
"""Initialize a .codex-lineage folder for a multi-role Codex project."""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path


DEFAULT_ROLES = [
    ("project-manager", "项目经理", "project-management"),
    ("product-manager", "产品经理", "product-management"),
    ("ui-designer", "UI设计师", "ui-design"),
    ("backend-engineer", "后端工程师", "backend"),
    ("frontend-engineer", "前端工程师", "frontend"),
]


def write_missing(path: Path, content: str) -> bool:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        return False
    path.write_text(content, encoding="utf-8", newline="\n")
    return True


def parse_roles(raw_roles: list[str] | None) -> list[tuple[str, str, str]]:
    if not raw_roles:
        return DEFAULT_ROLES
    roles: list[tuple[str, str, str]] = []
    for item in raw_roles:
        parts = [part.strip() for part in item.split("=")]
        if len(parts) != 3 or not all(parts):
            raise SystemExit(f"Invalid role '{item}'. Use slug=display_name=domain.")
        roles.append((parts[0], parts[1], parts[2]))
    return roles


def project_manifest(project_name: str) -> str:
    today = date.today().isoformat()
    return f"""# Project Manifest

- project: {project_name}
- lineage_created: {today}
- current_phase: planning
- product_direction: To be confirmed
- owner: user

## Project Goal

Describe the durable goal every role generation must understand.

## Current Product Direction

Add the agreed direction, target users, platform, and first milestone.

## Global Constraints

- Keep cross-role decisions in `decision-log.md`.
- Keep verified shared knowledge in `shared-knowledge.md`.
- Keep role-specific notes inside that role's generation folder.

## Startup Rule

Every new generation must read this file before acting.
"""


def shared_knowledge() -> str:
    today = date.today().isoformat()
    return f"""# Shared Knowledge

Project-wide facts that every role may inherit after verification.

## K-000 Lineage System Created

- status: confirmed
- source: init_lineage.py
- owner: project
- last_checked: {today}
- content: The project uses `.codex-lineage` to preserve role generations, handoffs, dialogue transfer, and verified knowledge.
- consequence: New role generations should start from lineage files instead of relying only on chat history.
- verification: Check that `.codex-lineage/` exists and passes audit.
"""


def decision_log() -> str:
    return """# Decision Log

Record cross-role decisions here.

## D-000 Use Role Lineage

- status: confirmed
- date: 2026-06-24
- owner: project
- scope: process
- decision: Use `.codex-lineage` for multi-thread role generation inheritance.
- reason: Successor roles need durable handoff files and dialogue-based transfer.
- rejected_alternatives: Chat-only memory because it cannot be audited or reliably inherited.
- review_trigger: If the project moves to a different coordination system.
"""


def role_index(roles: list[tuple[str, str, str]]) -> str:
    lines = [
        "# Role Index",
        "",
        "| Role Slug | Display Name | Domain | Active Generation | Status |",
        "|---|---|---|---|---|",
    ]
    for slug, display, domain in roles:
        lines.append(f"| {slug} | {display} | {domain} | 001 | active |")
    lines.append("")
    return "\n".join(lines)


def role_md(slug: str, display: str, domain: str) -> str:
    return f"""---
role_slug: {slug}
display_name: {display}
domain: {domain}
active_generation: 001
---

# {display}

## Stable Responsibility

Describe what this role owns across all generations.

## Authority

Describe what this role may decide alone and what requires cross-role review.

## Boundaries

Describe what this role should not silently change.

## Collaboration Interfaces

- project-manager: priorities, schedule, risks
- product-manager: requirements, scope, player value
- ui-designer: interaction and visual consistency
- backend-engineer: data, services, storage, APIs
- frontend-engineer: client implementation and integration
- Update these collaboration interfaces to match the actual project roles after initialization.

## Generation Rule

Each generation must write `handoff.md` before a successor starts.
"""


def generation_files(display: str, gen: str) -> dict[str, str]:
    today = date.today().isoformat()
    return {
        "profile.md": f"""# {display} {gen} Profile

- generation: {gen}
- created: {today}
- status: active

## Identity

This generation inherits the stable role in `../../role.md`.

## Startup Checklist

- Read project manifest.
- Read shared knowledge.
- Read decision log.
- Read this role's prior generation handoff if one exists.
- State inherited facts, uncertain items, and first task before acting.
""",
        "knowledge.md": f"""# {display} {gen} Knowledge

## K-001 Initial Knowledge

- status: uncertain
- source: generation scaffold
- owner: {display}
- last_checked: {today}
- content: No role-specific working knowledge has been recorded yet.
- consequence: This generation should add verified observations during work.
- verification: Replace this scaffold entry after real work begins.
""",
        "decisions.md": f"""# {display} {gen} Decisions

Role-local decisions made by this generation. Promote cross-role decisions to root `decision-log.md`.
""",
        "current-tasks.md": f"""# {display} {gen} Current Tasks

## Active

- No active role task recorded yet.

## Blocked

- No blockers recorded yet.

## Next

- Confirm role responsibility and first project task.
""",
        "risks.md": f"""# {display} {gen} Risks

## R-001 Empty Risk Register

- status: uncertain
- source: generation scaffold
- owner: {display}
- last_checked: {today}
- risk: No role-specific risks have been recorded yet.
- mitigation: Add risks as soon as work reveals fragile areas.
""",
        "handoff.md": f"""# {display} {gen} Handoff

## Current State

Initial generation scaffold. No completed work has been handed off yet.

## Confirmed Decisions

- See root `decision-log.md`.

## Uncertain Knowledge

- Replace scaffold knowledge after real work begins.

## Active Tasks

- See `current-tasks.md`.

## Risks And Fragile Areas

- See `risks.md`.

## First Day Advice For Next Generation

- Read all lineage files before acting.
""",
        "inheritance-brief.md": f"""# {display} {gen} Inheritance Brief

## Inherited Identity

This is the first recorded generation for this role.

## Inherited Confirmed Knowledge

- Root project lineage exists.

## Uncertain Or Stale Items To Verify

- Role-specific project facts have not been recorded yet.

## First Task

- Confirm what this role should do next in the current project.
""",
    }


def init_project(project: Path, roles: list[tuple[str, str, str]]) -> list[Path]:
    lineage = project / ".codex-lineage"
    created: list[Path] = []
    project.mkdir(parents=True, exist_ok=True)
    if write_missing(lineage / "project-manifest.md", project_manifest(project.name)):
        created.append(lineage / "project-manifest.md")
    if write_missing(lineage / "shared-knowledge.md", shared_knowledge()):
        created.append(lineage / "shared-knowledge.md")
    if write_missing(lineage / "decision-log.md", decision_log()):
        created.append(lineage / "decision-log.md")
    if write_missing(lineage / "role-index.md", role_index(roles)):
        created.append(lineage / "role-index.md")
    (lineage / "roles").mkdir(parents=True, exist_ok=True)
    (lineage / "conversations").mkdir(parents=True, exist_ok=True)

    for slug, display, domain in roles:
        role_dir = lineage / "roles" / slug
        if write_missing(role_dir / "role.md", role_md(slug, display, domain)):
            created.append(role_dir / "role.md")
        gen_dir = role_dir / "generations" / "001"
        for name, content in generation_files(display, "001").items():
            if write_missing(gen_dir / name, content):
                created.append(gen_dir / name)
    return created


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project", help="Project directory to initialize")
    parser.add_argument("--role", action="append", help="Role as slug=display_name=domain. May repeat.")
    args = parser.parse_args()

    project = Path(args.project).expanduser().resolve()
    roles = parse_roles(args.role)
    created = init_project(project, roles)
    print(f"Lineage root: {project / '.codex-lineage'}")
    print(f"Created files: {len(created)}")
    for path in created:
        print(path)


if __name__ == "__main__":
    main()
