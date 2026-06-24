#!/usr/bin/env python3
"""Create a mentor-apprentice transfer session folder."""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def write_missing(path: Path, content: str) -> bool:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        return False
    path.write_text(content, encoding="utf-8", newline="\n")
    return True


def require(path: Path, label: str) -> None:
    if not path.exists():
        raise SystemExit(f"Missing {label}: {path}")


def build(project: Path, role: str, mentor_generation: str, apprentice_generation: str) -> list[Path]:
    lineage = project / ".codex-lineage"
    role_dir = lineage / "roles" / role
    mentor_dir = role_dir / "generations" / mentor_generation
    apprentice_dir = role_dir / "generations" / apprentice_generation
    require(role_dir / "role.md", "role")
    require(mentor_dir, "mentor generation")
    require(apprentice_dir, "apprentice generation")

    session = lineage / "conversations" / role / f"{mentor_generation}-to-{apprentice_generation}"
    now = datetime.now().isoformat(timespec="seconds")
    mentor_brief = f"""# Mentor Brief: {role} {mentor_generation} to {apprentice_generation}

Generated from predecessor files. A live mentor may replace or expand this.

## Handoff

{read(mentor_dir / "handoff.md").strip() or "No handoff recorded."}

## Knowledge

{read(mentor_dir / "knowledge.md").strip() or "No knowledge recorded."}

## Risks

{read(mentor_dir / "risks.md").strip() or "No risks recorded."}

## Current Tasks

{read(mentor_dir / "current-tasks.md").strip() or "No current tasks recorded."}
"""
    files = {
        "teaching-request.md": f"""# Teaching Request

- mentor: {role} {mentor_generation}
- apprentice: {role} {apprentice_generation}
- created: {now}
- scope: same-role generation transfer

## Must Cover

- current project state
- confirmed decisions
- uncertain or stale knowledge
- fragile areas and risks
- active tasks and first action
- mistakes the apprentice must not repeat

## Required Outputs

- mentor brief
- apprentice questions
- mentor answers
- apprentice understanding
- verified inheritance brief
""",
        "mentor-brief.md": mentor_brief,
        "apprentice-questions.md": f"""# Apprentice Questions

Status: draft

## Questions For Mentor

1. Which inherited facts are confirmed and safe to use?
2. Which facts are uncertain, stale, rejected, or superseded?
3. What is the first task I should do?
4. Which files or areas are fragile?
5. Which decisions must I not reverse without review?
6. Which other roles must I consult?
""",
        "mentor-answers.md": """# Mentor Answers

Status: empty

Fill from live thread dialogue. If the mentor thread is unavailable, answer only from predecessor files and mark unsupported claims as uncertain.
""",
        "apprentice-understanding.md": """# Apprentice Understanding

Status: empty

## What I Inherited

## What Is Uncertain

## What I Will Verify First

## What I Will Not Repeat

## My First Task

## Open Questions
""",
        "inheritance-brief.md": """# Verified Inheritance Brief

Status: draft

This file becomes final only after apprentice understanding is checked against mentor answers and lineage files.
""",
        "transfer-log.md": f"""# Transfer Log

- created: {now}
- role: {role}
- mentor_generation: {mentor_generation}
- apprentice_generation: {apprentice_generation}
- status: brief_created

## Events

- {now}: transfer session created.

## Unresolved Issues

- Mentor answers not yet verified.
- Apprentice understanding not yet completed.
""",
    }
    created: list[Path] = []
    for name, content in files.items():
        path = session / name
        if write_missing(path, content):
            created.append(path)
    return created


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project")
    parser.add_argument("--role", required=True)
    parser.add_argument("--mentor-generation", required=True)
    parser.add_argument("--apprentice-generation", required=True)
    args = parser.parse_args()

    project = Path(args.project).expanduser().resolve()
    created = build(project, args.role, args.mentor_generation, args.apprentice_generation)
    print(f"Created files: {len(created)}")
    for path in created:
        print(path)


if __name__ == "__main__":
    main()

