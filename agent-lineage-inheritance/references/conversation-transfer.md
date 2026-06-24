# Conversation Transfer Protocol

## Purpose

Use dialogue when a predecessor generation can actively teach a successor generation. Use files when the predecessor thread is closed, unavailable, or unreliable.

## Transfer States

| State | Meaning |
|---|---|
| `not_started` | No transfer session exists |
| `brief_created` | Mentor brief has been prepared |
| `questions_sent` | Apprentice questions are written or sent |
| `answered` | Mentor answers exist |
| `understood` | Apprentice has restated understanding |
| `verified` | Main thread or mentor approved the understanding |
| `archived` | Session is complete and preserved |

## Live Thread Transfer

If thread tools are available:

1. Send mentor the `teaching-request.md`.
2. Ask mentor to produce `mentor-brief.md` content.
3. Send apprentice the mentor brief and ask for `apprentice-questions.md`.
4. Send questions back to mentor.
5. Ask apprentice to produce `apprentice-understanding.md`.
6. Verify against files and mentor response.
7. Write final `inheritance-brief.md`.

If thread tools are unavailable:

1. Write the same messages into the session folder.
2. Ask the user to paste or route content between threads if needed.
3. Use predecessor files as the source of mentor answers.

## Teaching Request Template

```markdown
# Teaching Request

- mentor: <role> <generation>
- apprentice: <role> <generation>
- scope: what must be transferred
- must_cover:
  - current project state
  - confirmed decisions
  - fragile areas
  - open questions
  - next action for successor
- output_required:
  - mentor brief
  - apprentice questions
  - apprentice understanding
  - verified inheritance brief
```

## Apprentice Questions

The apprentice should ask about:

- Why previous decisions were made.
- Which facts are confirmed, uncertain, stale, rejected, or superseded.
- What the first task should be.
- Which files, modules, designs, or project areas are fragile.
- What must not be repeated.
- Which other roles must be consulted.

## Verification Rules

- The apprentice must restate inherited knowledge in its own words.
- Any contradiction between files and mentor answer becomes `uncertain`.
- Any claim without source becomes `uncertain`.
- Decisions that affect multiple roles must be promoted to root `decision-log.md`.
- Shared knowledge must not depend on one role's private memory only.

