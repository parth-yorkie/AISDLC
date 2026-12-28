---
name: sdlc-implement
description: >-
  Phase 7: Implement plan.md with small reviewable diffs and tests-first where
  practical; write implementation.md. Use only after plan approval.
---

# SDLC implement (phase 7)

**Reads:** `plan.md`, `spec.md`  
**Emits:** code changes + `implementation.md`  
**Gate:** `sign_offs.plan: true`.

## Step 1 — Gate

Refuse without plan approval.

## Step 2 — Execution rules

1. Follow [plan.md](../../artifacts/templates/plan.md) task order unless user reprioritizes.
2. Prefer **tests-first** when plan lists automated tests for an AC.
3. **Small diffs** — commit logical chunks; avoid drive-by refactors.
4. Deviations → record in `implementation.md` deviations table; if spec impact, flag before continuing.

## Step 3 — Write implementation.md

Template: [implementation.md](../../artifacts/templates/implementation.md).

Include branch name, PR link when created, plan task mapping.

## Step 4 — Complete gate

`phases.implement: complete`, `current_phase: verify`, `phases.verify: in_progress`.

## User summary

1. What shipped vs plan
2. How to run tests
3. Next: **`sdlc-verify`**