---
name: sdlc-plan
description: >-
  Phase 6: Build plan.md with sequenced tasks and test plan from signed-off
  spec. Use after spec sign-off.
---

# SDLC plan (phase 6)

**Reads:** `spec.md`  
**Emits:** `plan.md`  
**Gate:** `sign_offs.spec: true` in `meta.yaml`.

## Step 1 — Gate

Refuse if spec not signed off or `spec.md` missing.

## Step 2 — Decompose work

1. Tasks small enough for reviewable PRs (align with user preference if stated).
2. Map every **AC** to test plan rows.
3. Note dependencies between tasks.

## Step 3 — Write artifact

Template: [plan.md](../../artifacts/templates/plan.md).

## Step 4 — Approval stop

`sign_offs.plan: false` until user approves. Then `sign_offs.plan: true`, `phases.plan: complete`, `current_phase: implement`, `phases.implement: in_progress`.

## User summary

1. Task count and critical path
2. Test plan highlight
3. **Ask:** plan approval, then **`sdlc-implement`**