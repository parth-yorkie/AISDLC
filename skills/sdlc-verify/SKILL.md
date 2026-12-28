---
name: sdlc-verify
description: >-
  Phase 8: Evaluate implementation against spec acceptance criteria; emit
  verify-report.md pass/fail. Use when code exists and user wants verification.
---

# SDLC verify (phase 8)

**Reads:** `spec.md`, `implementation.md`, codebase  
**Emits:** `verify-report.md`  
**Gate:** implementation phase complete (`implementation.md` + code).

## Step 1 — Gate

Refuse without `implementation.md`.

## Step 2 — Evaluate each AC

For every AC in spec:

1. Run automated tests listed in plan when possible.
2. Manual checks only when documented with steps.
3. Record **Evidence** (command output, file:line, screenshot path).

## Step 3 — Waivers

Failures require explicit **waiver** row with user approval before review phase.

## Step 4 — Write artifact

Template: [verify-report.md](../../artifacts/templates/verify-report.md).

Overall **PASS** only if all AC pass or waived.

## Step 5 — Complete gate

On PASS or approved waivers: `phases.verify: complete`, `current_phase: review`, `phases.review: in_progress`.

## User summary

1. Overall result
2. Failed ACs or waivers
3. Next: **`sdlc-review`**