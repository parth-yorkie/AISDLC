# AISDLC — Portable delivery harness

**Machine-readable task delivery** from intake through merge-ready code, built only from open formats: `SKILL.md`, `AGENTS.md`, and MCP connectors. The same pack runs in **Cursor**, **Claude**, and **Gemini**—point the agent at a skill or load the orchestrator.

Each phase is a **skill** that runs when the task state allows it, **reads** the previous artifact, and **emits** the next. **Nothing advances without the prior artifact** (phase gates).

## Phase map

| # | Phase (skill) | Trigger | Reads | Emits |
|---|---------------|---------|-------|-------|
| 1 | [`sdlc-intake`](skills/sdlc-intake/SKILL.md) | PM/Jira (or tracker) link | Issue + comments + attachments (MCP) | `intake.md` — request captured **verbatim** |
| 2 | [`sdlc-clarify`](skills/sdlc-clarify/SKILL.md) | Intake exists | Intake + repo signals | `clarify.md` — high-value Q&A only |
| 3 | [`sdlc-investigate`](skills/sdlc-investigate/SKILL.md) | Clarify done | Relevant code (**read-only**) | `investigation.md` — map + must-not-break |
| 4 | [`sdlc-tech-select`](skills/sdlc-tech-select/SKILL.md) | Investigation done | Stack + constraints | `tech.md` — stack choice, coverage, **blockers** |
| 5 | [`sdlc-spec`](skills/sdlc-spec/SKILL.md) | Tech chosen | All above | `spec.md` — scope, AC, **options + risks** |
| 6 | [`sdlc-plan`](skills/sdlc-plan/SKILL.md) | Spec signed off | Spec | `plan.md` — tasks, order, test plan |
| 7 | [`sdlc-implement`](skills/sdlc-implement/SKILL.md) | Plan approved | Plan | Code + `implementation.md` summary |
| 8 | [`sdlc-verify`](skills/sdlc-verify/SKILL.md) | Implementation exists | Spec acceptance criteria | `verify-report.md` |
| 9 | [`sdlc-review`](skills/sdlc-review/SKILL.md) | Verify passed | Diff | `review.md` + PR body |
| 10 | [`sdlc-harden`](skills/sdlc-harden/SKILL.md) | Optional pre-merge | Diff | `harden.md` |

See [CONVENTIONS.md](./CONVENTIONS.md) for task folders, gates, and assumption tagging.

## Works on

| Platform | Install |
|----------|---------|
| **Cursor** | Copy `skills/*` → `.cursor/skills/` or `~/.cursor/skills/` (this repo includes `.cursor/skills/` mirrors) |
| **Claude** | Add `skills/` to project knowledge or reference `SKILL.md` paths in project instructions |
| **Gemini** | Point the agent at `skills/<name>/SKILL.md` |

Connect third-party tools when a skill asks (Jira, Linear, GitHub, etc.). Skills **assume you will connect** MCP and fail gracefully with explicit next steps when not connected.

## Quick start (one task)

1. Give the agent a **tracker URL** (Jira, Linear, GitHub issue, etc.) and say: **run `sdlc-intake`** (or **run AISDLC from intake**).
2. Artifacts land under `artifacts/tasks/<task-slug>/` (see [artifacts/tasks/README.md](./artifacts/tasks/README.md)).
3. After each artifact, **approve** or answer questions before the next phase.
4. Load **`sdlc-orchestrator`** for the full chain with human gates between phases.

Example slug: `PROJ-4821-fix-checkout` from issue key `PROJ-4821`.

## Repository layout

```
AGENTS.md              # Roles, subagents, human gates
CONVENTIONS.md         # Gates, assumptions, artifact rules
connectors/            # Jira, Linear, GitHub MCP patterns
config/                # Optional task meta examples
artifacts/
  templates/           # Copy source for each phase output
  tasks/<slug>/        # Per-task artifacts + meta.yaml
skills/                # Phase skills + orchestrator
```

## Relation to other AISDLC packs

This repo is the **single-task delivery** harness (intake → ship). A separate **email-to-work** skills pack (inbox → triage) can feed tasks here: copy its `intent`/ticket link and start at **phase 1**.# AISDLC
