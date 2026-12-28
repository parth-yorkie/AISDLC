---
name: sdlc-tech-select
description: >-
  Phase 4: Recommend or confirm technology/language for the task; cover all
  aspects and list blockers in tech.md. Use after investigation or when user asks
  which stack fits.
---

# SDLC tech-select (phase 4)

**Reads:** `investigation.md`, `clarify.md`, `intake.md`  
**Emits:** `tech.md`  
**Gate:** `investigation.md` exists and investigate phase complete.

## Step 1 — Gate

Refuse without completed investigation artifact.

## Step 2 — Discovery conversation

1. State **recommendation** grounded in repo reality (investigation) and requirements (clarify).
2. Ask user to **confirm or override** language, framework, data, hosting, test strategy.
3. If user says "you decide," record choice and mark as **Assumption** with rationale.

Cover **all rows** in the template aspect checklist—not only language.

## Step 3 — Third parties

For each external system in ticket/investigation: note integration approach; **assume user will connect** MCP/credentials unless ticket says otherwise—list under dependencies, not as blocker unless technically impossible without secret.

## Step 4 — Blockers

List **Blockers** table honestly (access, missing API, legal, capacity). P0 blockers → stop chain and tell user; do not write fake "complete" tech gate.

## Step 5 — Write artifact

Template: [tech.md](../../artifacts/templates/tech.md).

## Step 6 — Complete gate

If no P0 blockers: `phases.tech_select: complete`, `current_phase: spec`, `phases.spec: in_progress`.

## User summary

1. One-line recommended stack
2. Blockers table (or "none")
3. Next: **`sdlc-spec`**

No product code edits.