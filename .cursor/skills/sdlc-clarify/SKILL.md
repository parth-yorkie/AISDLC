---
name: sdlc-clarify
description: >-
  Phase 2: Read intake.md and repo signals; ask high-value clarification
  questions and record answers in clarify.md. Use after intake or when the user
  wants to clarify requirements.
---

# SDLC clarify (phase 2)

**Reads:** `intake.md`  
**Emits:** `artifacts/tasks/<slug>/clarify.md`  
**Gate:** `intake.md` must exist.

## Step 1 — Gate

If `intake.md` missing → refuse; run `sdlc-intake` first.

## Step 2 — Absorb context

1. Read `intake.md` fully (verbatim + gaps).
2. Light **repo signals** only: README, package manifests, obvious docs—do not deep-dive (that is investigate).
3. List what is **already answered** by ticket vs unknown.

## Step 3 — Questions (quality bar)

Ask only questions that change **scope, architecture, security, compliance, deadline, or acceptance**.

**Do not ask:**

- Anything answered verbatim in the ticket
- Preference questions with a sensible default documented as **Assumption**
- "What stack?" — defer to **`sdlc-tech-select`** (you may ask *constraints*: "must stay on Java 17?")

Batch questions in the chat (numbered). Use **AskQuestion** tool when available.

## Step 4 — Write artifact

Template: [clarify.md](../../artifacts/templates/clarify.md).

- Fill Q&A table; leave `Answer` empty for open rows.
- **Stop** if any row lacks answer—do not mark phase complete.

When user answers, update rows, add **Decisions locked**, **Out of scope**.

## Step 5 — Tech/language preview (optional, short)

If requirements clearly imply a stack mismatch with repo, note in **Decisions locked** as *hypothesis*—full analysis is phase 4.

## Step 6 — Complete gate

All questions answered → `phases.clarify: complete`, `current_phase: investigate`, `phases.investigate: in_progress`.

## User summary

1. Count of open vs answered questions
2. Link to `clarify.md`
3. Next: **`sdlc-investigate`** (read-only code)

No product code edits.