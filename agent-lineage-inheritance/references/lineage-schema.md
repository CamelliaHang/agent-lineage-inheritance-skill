# Lineage Schema

## Root Layout

```text
.codex-lineage/
├── project-manifest.md
├── shared-knowledge.md
├── decision-log.md
├── role-index.md
├── roles/
│   └── <role-slug>/
│       ├── role.md
│       └── generations/
│           └── <NNN>/
│               ├── profile.md
│               ├── knowledge.md
│               ├── decisions.md
│               ├── current-tasks.md
│               ├── risks.md
│               ├── handoff.md
│               └── inheritance-brief.md
└── conversations/
    └── <role-slug>/
        └── <NNN>-to-<MMM>/
            ├── teaching-request.md
            ├── mentor-brief.md
            ├── apprentice-questions.md
            ├── mentor-answers.md
            ├── apprentice-understanding.md
            ├── inheritance-brief.md
            └── transfer-log.md
```

## Project Files

`project-manifest.md`

- Project name, goal, current product direction, active constraints.
- Use for facts every role must know before acting.

`shared-knowledge.md`

- Cross-role knowledge that has been verified.
- Do not store private role thoughts here.
- Each entry should include status, source, owner, last_checked.

`decision-log.md`

- Product, design, technical, schedule, and process decisions.
- Include reason, alternatives rejected, owner, date, and status.

`role-index.md`

- List of roles, active generation, thread/status hints, and current owner.

## Role Files

`role.md`

- Stable role identity across generations.
- Contains responsibility, authority, boundaries, handoff rules, and collaboration interfaces.

`profile.md`

- Generation identity: "backend Lao Li II".
- Includes inherited context, role tone, startup checklist, and first tasks.

`knowledge.md`

- Facts, observations, code locations, product assumptions, and lessons.
- Every item should include status: confirmed, uncertain, stale, rejected, or superseded.

`decisions.md`

- Decisions made by this generation.
- Promote only cross-role decisions into root `decision-log.md`.

`current-tasks.md`

- Active work, blocked work, next actions, and owners.

`risks.md`

- Pitfalls, fragile files, likely regressions, process risks, and known traps.

`handoff.md`

- Final transfer package from this generation to the next.
- Required before closing or replacing a generation.

`inheritance-brief.md`

- What this generation inherited and how it interpreted it.
- Required before the successor starts meaningful project work.

## Knowledge Item Format

Use this compact structure:

```markdown
## K-001 Short Title

- status: confirmed
- source: <role-slug>/<generation>, file path, or conversation session
- owner: <role-slug>
- last_checked: 2026-06-24
- content: The actionable knowledge.
- consequence: Why it matters for future generations.
- verification: How to re-check it.
```

## Decision Item Format

```markdown
## D-001 Short Decision

- status: confirmed
- date: 2026-06-24
- owner: <role-slug>
- scope: project | product | design | frontend | backend | process
- decision: What was decided.
- reason: Why this choice was made.
- rejected_alternatives: What not to do and why.
- review_trigger: When to revisit.
```
