# Audit Rules

Run an audit before claiming a lineage setup, generation creation, or transfer is complete.

## Required Root Files

- `project-manifest.md`
- `shared-knowledge.md`
- `decision-log.md`
- `role-index.md`
- `roles/`
- `conversations/`

## Required Role Files

Each role needs:

- `role.md`
- `generations/<NNN>/profile.md`
- `generations/<NNN>/knowledge.md`
- `generations/<NNN>/decisions.md`
- `generations/<NNN>/current-tasks.md`
- `generations/<NNN>/risks.md`
- `generations/<NNN>/handoff.md`
- `generations/<NNN>/inheritance-brief.md`

## Required Transfer Files

Each transfer session needs:

- `teaching-request.md`
- `mentor-brief.md`
- `apprentice-questions.md`
- `mentor-answers.md`
- `apprentice-understanding.md`
- `inheritance-brief.md`
- `transfer-log.md`

## Red Flags

- A successor generation exists without `inheritance-brief.md`.
- A predecessor has no `handoff.md`.
- `shared-knowledge.md` includes unsourced claims.
- Cross-role decisions exist only inside one role folder.
- `rejected` knowledge appears in active guidance.
- Transfer status is `answered` but not `understood` or `verified`.

