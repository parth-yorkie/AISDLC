# AISDLC conventions

## Task workspace

Each task gets an isolated folder:

```
artifacts/tasks/<task-slug>/
  meta.yaml           # Gate state (machine + human readable)
  intake.md
  clarify.md
  investigation.md
  tech.md
  spec.md
  plan.md
  implementation.md
  verify-report.md
  review.md
  harden.md           # optional
  attachments/        # downloaded or user-provided files (gitignore large binaries)
```

**Task slug:** Prefer tracker key (`PROJ-4821`). If no key, `kebab-case-short-title` plus date suffix.

## Phase gates

| Gate | Required file | Human approval typically needed |
|------|---------------|----------------------------------|
| G1 | `intake.md` | Confirm capture is complete |
| G2 | `clarify.md` | Answer all open questions |
| G3 | `investigation.md` | Acknowledge risks / blast radius |
| G4 | `tech.md` | Confirm stack + accept blockers |
| G5 | `spec.md` | **Sign-off** on scope and AC |
| G6 | `plan.md` | **Approve** plan before code |
| G7 | Implementation | Branch/PR exists |
| G8 | `verify-report.md` | All AC pass or waivers documented |
| G9 | `review.md` | PR ready |
| G10 | `harden.md` | Optional security pass |

Before running phase *N*, the skill **must**:

1. Read `meta.yaml` and confirm phase *N−1* artifact exists.
2. Refuse to skip ahead (no `spec.md` without `tech.md`, etc.).
3. Update `meta.yaml` when the phase completes.

### `meta.yaml` shape

```yaml
task_id: PROJ-4821
title: Short title from tracker
source_url: https://...
repo_root: /absolute/or/relative/path   # code under investigation
current_phase: clarify
phases:
  intake: { status: complete, at: "2026-12-28T12:00:00+05:30" }
  clarify: { status: in_progress }
  investigate: { status: blocked, reason: "awaiting clarify" }
sign_offs:
  spec: false
  plan: false
```

`status` values: `blocked` | `in_progress` | `complete` | `waived`

## Verbatim intake

Phase 1 **must** include a section **Verbatim request** with the client/manager wording unchanged (copy from ticket description, not paraphrased). Structured parsing lives in other sections below it.

## Assumptions

Any fact not confirmed by ticket, user, or repo evidence is an assumption. Tag inline:

```markdown
**Assumption:** We will use the existing auth middleware; ticket does not specify.
```

Every phase artifact ends with **## Assumptions** (bullet list; use `None` if empty).

## Options and risks

`spec.md` requires **Options considered** and **Risks** tables. `tech.md` requires **Blockers** (empty table if none).

## Investigation discipline

Phases 1–6 and investigate: **no product code edits** unless the user explicitly overrides. Implementation starts only after **plan sign-off**.

## Quality bar for questions (clarify)

Ask only questions that **change scope, architecture, security, deadlines, or acceptance**. Do not ask trivia the tracker or repo already answers.