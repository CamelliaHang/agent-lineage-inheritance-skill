---
name: agent-lineage-inheritance
description: Use when managing multi-thread Codex roles or agents across generations, creating N/N+1 handoffs, preserving role knowledge, starting mentor-apprentice transfer conversations, initializing .codex-lineage project memory, or auditing inherited decisions, risks, tasks, and shared knowledge.
---

# Agent Lineage Inheritance

## Overview

Use this skill to manage role generations in a Codex project: project manager I, UI designer II, backend engineer III, and so on. The core pattern is:

```text
conversation teaches -> files preserve -> successor restates -> owner verifies -> knowledge is inherited
```

Never treat a prior role's chat reply as permanent truth until it has been written to lineage files and marked with a knowledge status.

## When To Use

Use this skill when the user asks for:

- 多线程角色协作, 多角色开发, 角色一世/二世/N世
- 角色传承, 交接, 师徒传授, 新一世继承旧一世
- Generate startup prompts for a successor role
- Preserve role knowledge, decisions, risks, current tasks, or cross-role consensus
- Audit whether each role has inherited correct knowledge
- Initialize or maintain a `.codex-lineage/` folder in a project

Do not use it for ordinary project notes without role generations.

## Quick Workflow

1. Locate the project root and `.codex-lineage/`.
2. If missing and the user asked to start lineage, run `scripts/init_lineage.py`.
3. For a new generation, run `scripts/create_generation.py` and read the generated `inheritance-brief.md`.
4. For dialogue transfer, run `scripts/build_transfer_session.py`, then fill the session files from live thread dialogue or file-based messages.
5. After transfer, promote verified facts to `shared-knowledge.md` or `decision-log.md` only when they apply beyond one role.
6. Before claiming complete, run `scripts/audit_lineage.py`.

## File Protocol

Project lineage state lives in:

```text
<project>/.codex-lineage/
```

Load only the relevant files:

- Project-wide: `project-manifest.md`, `shared-knowledge.md`, `decision-log.md`, `role-index.md`
- Role identity: `roles/<role-slug>/role.md`
- Current generation: `roles/<role-slug>/generations/<NNN>/`
- Dialogue transfer: `conversations/<role-slug>/<NNN>-to-<MMM>/`

For exact schema and file meanings, read `references/lineage-schema.md`.

## Knowledge Status

Every inherited claim should carry one status:

| Status | Meaning |
|---|---|
| `confirmed` | Verified and safe to inherit |
| `uncertain` | Plausible but successor must verify |
| `stale` | May be outdated |
| `rejected` | Known wrong, do not inherit |
| `superseded` | Replaced by a newer decision |

Do not promote `uncertain`, `stale`, `rejected`, or `superseded` items into shared project truth without explicit review.

## Dialogue Transfer

When N and N+1 generations can talk through Codex threads, use live dialogue. When live thread tools are not available, use file-based messages in the transfer session folder.

Required stages:

1. `mentor-brief.md`: N writes what must be taught.
2. `apprentice-questions.md`: N+1 asks targeted questions.
3. `mentor-answers.md`: N answers or files substitute for N.
4. `apprentice-understanding.md`: N+1 restates what was learned.
5. `inheritance-brief.md`: verified inherited knowledge.
6. `transfer-log.md`: state changes and unresolved issues.

Read `references/conversation-transfer.md` before running a live or file-based transfer.

## Common Commands

Initialize a project:

```bash
python scripts/init_lineage.py "<project-root>"
```

Create a successor generation:

```bash
python scripts/create_generation.py "<project-root>" --role <role-slug> --from-generation 001 --to-generation 002
```

Start a teaching session:

```bash
python scripts/build_transfer_session.py "<project-root>" --role <role-slug> --mentor-generation 001 --apprentice-generation 002
```

Audit completeness:

```bash
python scripts/audit_lineage.py "<project-root>"
```

## Guardrails

- Do not fabricate what a closed prior generation said. Read its files or say the source is unavailable.
- Do not let one role's private note silently become project consensus.
- Do not overwrite previous generations. Create a new generation folder.
- Preserve rejected decisions so successors know not to repeat them, but never inherit them as active guidance.
- A successor starts only after it can answer: "What did I inherit, what is uncertain, and what is my first task?"
- End a generation by producing `handoff.md`; start a generation by reading `inheritance-brief.md`.
