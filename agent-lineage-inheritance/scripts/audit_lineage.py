#!/usr/bin/env python3
"""Audit a .codex-lineage folder for required files and transfer gaps."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


ROOT_REQUIRED = [
    "project-manifest.md",
    "shared-knowledge.md",
    "decision-log.md",
    "role-index.md",
    "roles",
    "conversations",
]

GEN_REQUIRED = [
    "profile.md",
    "knowledge.md",
    "decisions.md",
    "current-tasks.md",
    "risks.md",
    "handoff.md",
    "inheritance-brief.md",
]

TRANSFER_REQUIRED = [
    "teaching-request.md",
    "mentor-brief.md",
    "apprentice-questions.md",
    "mentor-answers.md",
    "apprentice-understanding.md",
    "inheritance-brief.md",
    "transfer-log.md",
]


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def audit(project: Path) -> tuple[list[str], list[str]]:
    lineage = project / ".codex-lineage"
    errors: list[str] = []
    warnings: list[str] = []

    if not lineage.exists():
        errors.append(f"Missing lineage root: {lineage}")
        return errors, warnings

    for name in ROOT_REQUIRED:
        path = lineage / name
        if not path.exists():
            errors.append(f"Missing root item: {path}")

    roles_dir = lineage / "roles"
    if roles_dir.exists():
        for role_dir in sorted(item for item in roles_dir.iterdir() if item.is_dir()):
            if not (role_dir / "role.md").exists():
                errors.append(f"Missing role.md: {role_dir}")
            gen_root = role_dir / "generations"
            if not gen_root.exists():
                errors.append(f"Missing generations folder: {role_dir}")
                continue
            generations = sorted(item for item in gen_root.iterdir() if item.is_dir() and re.fullmatch(r"\d{3}", item.name))
            if not generations:
                errors.append(f"No generations found: {role_dir}")
            for gen in generations:
                for name in GEN_REQUIRED:
                    path = gen / name
                    if not path.exists():
                        errors.append(f"Missing generation file: {path}")
                knowledge = read(gen / "knowledge.md")
                if "status: uncertain" in knowledge:
                    warnings.append(f"Uncertain knowledge remains: {gen / 'knowledge.md'}")
                if "status: rejected" in read(gen / "inheritance-brief.md"):
                    warnings.append(f"Rejected item appears in inheritance brief: {gen / 'inheritance-brief.md'}")

    conv_dir = lineage / "conversations"
    if conv_dir.exists():
        for session in sorted(path for path in conv_dir.rglob("*") if path.is_dir()):
            if not re.fullmatch(r"\d{3}-to-\d{3}", session.name):
                continue
            for name in TRANSFER_REQUIRED:
                path = session / name
                if not path.exists():
                    errors.append(f"Missing transfer file: {path}")
            log = read(session / "transfer-log.md")
            if "status: verified" not in log and "status: archived" not in log:
                warnings.append(f"Transfer not verified: {session}")

    shared = read(lineage / "shared-knowledge.md")
    if shared and "source:" not in shared:
        warnings.append("shared-knowledge.md has no visible source fields.")
    decisions = read(lineage / "decision-log.md")
    if decisions and "status:" not in decisions:
        warnings.append("decision-log.md has no visible decision status fields.")

    return errors, warnings


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("project")
    parser.add_argument("--strict", action="store_true", help="Exit with non-zero status when warnings exist.")
    args = parser.parse_args()

    project = Path(args.project).expanduser().resolve()
    errors, warnings = audit(project)
    print(f"Audit project: {project}")
    print(f"Errors: {len(errors)}")
    for item in errors:
        print(f"ERROR: {item}")
    print(f"Warnings: {len(warnings)}")
    for item in warnings:
        print(f"WARNING: {item}")
    if errors or (args.strict and warnings):
        raise SystemExit(1)


if __name__ == "__main__":
    main()

