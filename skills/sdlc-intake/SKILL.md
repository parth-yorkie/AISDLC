---
name: sdlc-intake
description: AISDLC phase 1. Captures a Jira, Linear, GitHub or pasted request word for word in intake.md. Use when the user shares a ticket to plan or asks to run intake.
---

# SDLC intake (phase 1)

**Output:** `intake.md` · **Gate:** user confirms the capture is complete

Read `.aisdlc/CONVENTIONS.md` first.

1. Find or create the task folder. If `meta.yaml` exists, resume it; never overwrite it.
2. Load the request by following `.aisdlc/connectors/README.md`. If it cannot be loaded, stop and ask for a paste.
3. Fill in `source_of_truth.tracker` and `source_of_truth.repo` in `meta.yaml`. Set `requirements: repo` if there is no tracker.
4. Write `intake.md` from the template:
   - Copy the description exactly, and quote comments that add requirements or decisions.
   - List every attachment, noting any you could not read.
   - Link `intent.md` under Source if it exists.
   - List gaps, but do not fill them with guesses.
5. Show the summary, attachments and gaps. Ask the user to confirm nothing is missing.
6. Complete the phase, then assess Lite mode. In Lite, you may ask one short round of questions; record the answers in `intake.md`.

Do not discuss solutions or technology yet.

**Next:** `sdlc-clarify`, or `sdlc-investigate` in Lite.
