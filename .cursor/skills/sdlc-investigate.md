---
name: sdlc-investigate
description: >-
  Phase 3: Read-only codebase investigation producing investigation.md—what
  changes touch and what must not break. Use after clarify is complete.
---

# SDLC investigate (phase 3)

**Reads:** `clarify.md`, `intake.md`  
**Emits:** `investigation.md`  
**Gate:** `clarify.md` complete (no open Q&A rows).

## Step 1 — Gate

Refuse if `clarify.md` missing or clarify phase not `complete` in `meta.yaml`.

## Step 2 — Read-only exploration

**Hard rule:** no edits to product code, configs that affect runtime, or dependencies.

1. Resolve `repo_root` from `meta.yaml` or workspace.
2. Map modules, entry points, and call paths related to the task.
3. Identify tests, feature flags, migrations, external integrations.
4. Spawn **explore** subagent when breadth is large ([AGENTS.md](../../AGENTS.md)).

## Step 3 — Write artifact

Template: [investigation.md](../../artifacts/templates/investigation.md).

Must include:

- **What this touches**
- **Must not break** (regression-sensitive areas)
- **Unknowns** routed to spec or back to clarify

## Step 4 — Complete gate

`phases.investigate: complete`, `current_phase: tech_select`, `phases.tech_select: in_progress`.

## User summary

1. Short blast-radius statement
2. Top 3 must-not-break items
3. Next: **`sdlc-tech-select`**