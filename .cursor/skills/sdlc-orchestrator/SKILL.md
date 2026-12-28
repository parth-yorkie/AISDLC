---
name: sdlc-orchestrator
description: >-
  Runs the AISDLC delivery pipeline phase-by-phase with gates: intake through
  harden. Use when the user says AISDLC, run SDLC, intake from Jira, or advance
  a task to the next phase.
---

# SDLC orchestrator

Single-task **intake → delivery** chain. Each phase is a separate skill; this play sequences them and enforces [CONVENTIONS.md](../../CONVENTIONS.md).

## Preconditions

- User provides a **tracker URL** and/or existing `artifacts/tasks/<slug>/` folder.
- `repo_root` set in `meta.yaml` when work targets a codebase outside the workspace.

## Phase order (do not skip)

1. `sdlc-intake` → `intake.md`
2. `sdlc-clarify` → `clarify.md` (stop until user answers)
3. `sdlc-investigate` → `investigation.md`
4. `sdlc-tech-select` → `tech.md`
5. `sdlc-spec` → `spec.md` (stop for **spec sign-off**)
6. `sdlc-plan` → `plan.md` (stop for **plan approval**)
7. `sdlc-implement` → code + `implementation.md`
8. `sdlc-verify` → `verify-report.md`
9. `sdlc-review` → `review.md`
10. `sdlc-harden` → `harden.md` (optional; user must request or security-sensitive)

## Modes

| User intent | Action |
|-------------|--------|
| New task + link | Run phase 1 only unless user says "run through …" |
| "Advance" / "next phase" | Run exactly **one** next phase after gate check |
| "Full flow" | Chain phases with **mandatory stops** at clarify answers, spec sign-off, plan approval |
| Named phase | Load that skill only; still verify prior artifact exists |

## Gate check (every phase)

1. Read `artifacts/tasks/<slug>/meta.yaml`.
2. Confirm required prior artifact file exists on disk.
3. If human sign-off missing (`sign_offs.spec` / `sign_offs.plan`), refuse implement/plan respectively.
4. On completion, update `meta.yaml` `phases.*.status` and `current_phase`.

## Subagents

Follow [AGENTS.md](../../AGENTS.md). Prefer skills over subagents for artifact writing.

## User-facing summary

After each phase, reply with:

1. **Slug** and path to artifact
2. **Gate status** (what is unblocked next)
3. **Explicit ask** if blocked on user input or sign-off