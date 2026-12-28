---
name: sdlc-orchestrator
description: Runs a task from ticket or idea to an approved plan.md, one gated phase at a time. Use when the user says AISDLC or run SDLC, shares a ticket to plan, asks for the next phase or task status, or reports a scope change.
---

# SDLC orchestrator

Read `.aisdlc/CONVENTIONS.md` first. It defines gates, Lite mode and loop-back.

## 1. Choose where to start

| Situation | Action |
|-----------|--------|
| Existing task folder | Resume at `current_phase` in `meta.yaml` |
| Ticket link or pasted request | `sdlc-intake` |
| Idea with no ticket | `sdlc-discover` |
| "Scope changed" or reopened ticket | Loop-back rules, then the earliest reopened phase |
| "Re-run <phase>" | Loop-back rules, then that phase. Refuse if an earlier phase is incomplete |
| Status question | Report phase, approvals and what is needed next. Change nothing |

On resume, use `git diff` and `git log` to check whether completed artifacts changed after `completed_at` or `approved_at`. If one did, apply the loop-back rules.

## 2. Run phases in order

- **Full:** intake → clarify → investigate → tech-select → spec → plan
- **Lite:** intake → investigate → plan

Use the matching `sdlc-*` skill for each. Even if the user asks for the full flow, stop at every gate in CONVENTIONS.md.

After intake is confirmed, suggest Lite if every condition is met. Continue in Full unless the user confirms.

## 3. After plan approval

1. Ask the user to commit and push the task folder, or offer to do it.
2. Post the plan link to the tracker by following `.aisdlc/connectors/README.md`.
3. Set `sync.last_plan_commit_sha` to the plan's commit. Set `sync.jira_comment_posted: true` only once the comment is confirmed posted.
4. Offer to commit the `meta.yaml` update separately.

A failed post never undoes plan approval. Stop here; do not implement.
