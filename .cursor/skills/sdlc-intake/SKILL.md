---
name: sdlc-intake
description: >-
  Phase 1: Load a Jira/Linear/GitHub (or paste) task into intake.md with verbatim
  request text, comments, and attachments. Use when the user shares a PM ticket
  link or says run intake / AISDLC phase 1.
---

# SDLC intake (phase 1)

**Emits:** `artifacts/tasks/<task-slug>/intake.md`  
**Gate:** None (entry phase). **Blocks:** clarify until `intake.md` exists.

## Step 1 — Resolve task identity

1. From URL or user input, derive `task_id` (e.g. `PROJ-4821`) and `task-slug` (see [CONVENTIONS.md](../../CONVENTIONS.md)).
2. Create `artifacts/tasks/<task-slug>/` and initialize `meta.yaml` from [config/task.example.yaml](../../config/task.example.yaml).
3. Set `meta.phases.intake.status: in_progress`.

## Step 2 — Fetch source (MCP)

Follow [connectors/README.md](../../connectors/README.md).

1. Discover Jira / Linear / GitHub / forge MCP or CLI (`gh`, `origin`, etc.).
2. Load: title, description, status, priority, assignee, labels, **full comments**, **attachment list** (download to `attachments/` when tools allow).
3. If fetch fails: emit standard connector warning; **stop** unless user pastes content or connects.

## Step 3 — Write artifact

Use [artifacts/templates/intake.md](../../artifacts/templates/intake.md).

**Non-negotiable:**

1. **Verbatim request** — copy description/body **exactly** as in the ticket (no paraphrase).
2. Material comments quoted or copied verbatim when they carry requirements.
3. Honest **Connector** status in frontmatter table.
4. **Assumptions** section at end (e.g. attachment content not yet read).

## Step 4 — Complete gate

- Set `phases.intake.status: complete`, `current_phase: clarify`, timestamp.
- Set `phases.clarify.status: in_progress` (was blocked).

## Step 5 — User summary

Reply with:

1. Structured summary table (type, priority, gaps)
2. Attachment inventory
3. **Ask:** confirm verbatim capture is complete, then run **`sdlc-clarify`**

Do **not** choose technology stack or edit application code in this phase.