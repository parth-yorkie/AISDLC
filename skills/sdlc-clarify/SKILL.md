---
name: sdlc-clarify
description: AISDLC phase 2. Asks only the questions that change the work and records answers in clarify.md. Use after intake is confirmed or when the user wants to clarify a task's requirements.
---

# SDLC clarify (phase 2)

**Input:** `intake.md`, plus `intent.md` if present · **Output:** `clarify.md` · **Gate:** every question answered

Read `.aisdlc/CONVENTIONS.md` first.

1. In the target repo, read `CLAUDE.md`, `AGENTS.md`, then `README.md`. Summarise the constraints that matter. If none exist, record an assumption and ask once about build, test and architecture rules.
2. Work out what the ticket and repo already answer.
3. Ask only questions whose answer would change **scope, architecture, security, compliance, deadline or acceptance**. Number them and say why each matters.
4. Do not ask which stack to use; that is phase 4. Asking about constraints is fine.
5. Record each answer with who gave it and when. "You decide" is an answer: record your choice as an assumption.
6. Stop while any question is open.
7. Record decisions and out-of-scope items. Complete the phase.

If nothing needs asking, say so in `clarify.md` and ask the user to confirm.

**Next:** `sdlc-investigate`.
