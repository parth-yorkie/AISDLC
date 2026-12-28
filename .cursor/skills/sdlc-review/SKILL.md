---
name: sdlc-review
description: >-
  Phase 9: AI-aware review checklist and paste-ready PR description in review.md.
  Use after verify passes.
---

# SDLC review (phase 9)

**Reads:** diff (branch vs base), `verify-report.md`, `spec.md`  
**Emits:** `review.md`  
**Gate:** verify phase complete with PASS or approved waivers.

## Step 1 — Gate

Refuse if verify not complete or FAIL without waivers.

## Step 2 — Review diff

Check against spec scope and [AGENTS.md](../../AGENTS.md) checklist themes. Optional: user-requested **bugbot** subagent.

## Step 3 — Write artifact

Template: [review.md](../../artifacts/templates/review.md).

Fill **PR description** block completely.

## Step 4 — Complete gate

`phases.review: complete`, `current_phase: harden` (optional) or **done**.

## User summary

1. Checklist highlights (fail items if any)
2. PR title + body ready to paste
3. Offer optional **`sdlc-harden`** before merge