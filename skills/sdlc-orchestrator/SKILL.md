---
name: sdlc-orchestrator
description: Runs a task from ticket or idea to an approved plan.md, one gated phase at a time. Use when the user says AISDLC or run SDLC, shares a ticket to plan, says "End investigation", confirms or approves a step, asks for the next phase or task status, or reports a scope change.
---

# SDLC orchestrator

Assume the user is not technical. Use plain words, keep summaries short, and end each step by saying what to review and exactly what to reply. Do not mention git, `meta.yaml` or phase numbers unless asked.

Read `.aisdlc/CONVENTIONS.md` first. It defines gates, Lite mode and loop-back.

## 1. Choose where to start

Run `ls artifacts/tasks/` to find existing tasks. Do not rely on search tools; they may skip this folder.

| Situation | Action |
|-----------|--------|
| Existing task folder | Resume at `current_phase` in `meta.yaml` |
| Ticket link or pasted request | `sdlc-intake` |
| Idea with no ticket | `sdlc-discover` |
| "Scope changed" or reopened ticket | Loop-back rules, then the earliest reopened phase |
| "Re-run <phase>" | Loop-back rules, then that phase. Refuse if an earlier phase is incomplete |
| "Add our policies" | Create or update `.aisdlc/config/policies.yaml` from the example, listing the files the user gives and an owner for each. Remove the placeholders |
| "End investigation" | Resume at Finish, step 5 in `sdlc-investigate` |
| Status question | Report phase, approvals and what is needed next. Change nothing |

On resume, compare each completed artifact's modified time with its `completed_at`. If it is later, ask the user whether they changed the content. If they did, apply the loop-back rules.

## 2. Run phases in order

- **Full:** intake → clarify → investigate → tech-select → spec → **web-design** → plan
- **Lite:** intake → investigate → plan (web-design waived or mini block inside `plan.md`)

Before `sdlc-plan` in Full mode: `web-design.md` must exist with `sign_offs.web_design`, or `phases.web_design.status: waived` with user-confirmed reason.

Use the matching `sdlc-*` skill for each. Even if the user asks for the full flow, stop at every gate in CONVENTIONS.md.

After intake is confirmed, suggest Lite if every condition is met. Continue in Full unless the user confirms.

## 3. After plan approval

1. Tell the user where `plan.md` is and that it is ready to share.
2. Update the ticket by following `.aisdlc/connectors/README.md`.
3. Set `sync.jira_comment_posted: true` only once the comment is confirmed posted.

A failed post never undoes plan approval. Stop here; do not implement.
