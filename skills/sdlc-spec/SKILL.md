---
name: sdlc-spec
description: >-
  Phase 5: Draft spec.md with scope, acceptance criteria, options, risks; mark
  assumptions. Use after tech selection or when user wants a specification.
---

# SDLC spec (phase 5)

**Reads:** `tech.md`, `investigation.md`, `clarify.md`, `intake.md`  
**Emits:** `spec.md`  
**Gate:** `tech.md` complete.

## Step 1 — Gate

Refuse without `tech.md`.

## Step 2 — Draft spec

Template: [spec.md](../../artifacts/templates/spec.md).

Requirements:

1. **Acceptance criteria** — each AC testable; map to verify phase.
2. **Options considered** — at least two for non-trivial design forks.
3. **Risks** — technical and delivery.
4. Every inferred fact → **Assumptions** section (and inline tags where helpful).
5. **Non-goals** explicit to prevent scope creep.

## Step 3 — Sign-off stop

Set `sign_offs.spec: false`. Present spec to user; **do not** run `sdlc-plan` until user explicitly signs off.

On sign-off: `sign_offs.spec: true`, `phases.spec: complete`, `current_phase: plan`, `phases.plan: in_progress`, update spec header **Sign-off:** approved + date.

## User summary

1. AC count and top risks
2. Options table verdict summary
3. **Ask:** spec sign-off, then **`sdlc-plan`**

No implementation.