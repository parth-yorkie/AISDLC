---
name: sdlc-tech-select
description: AISDLC phase 4. Confirms the technology for a task and lists blockers in tech.md. Use after investigation, or when the user asks which stack fits a task in the pipeline.
---

# SDLC tech select (phase 4)

**Input:** `intake.md`, `clarify.md`, `investigation.md` · **Output:** `tech.md` · **Gate:** stack confirmed, no P0 blockers

Read `.aisdlc/CONVENTIONS.md` first. Lite skips this phase.

1. Start from what the repo already uses. Recommend something new only when the existing stack cannot meet a requirement, and say why.
2. Fill in every row of the template's stack and aspect tables. Use `Not applicable` where true.
3. List each external system, how it connects and what access it needs.
4. List blockers with an owner and a next step:
   - **P0:** work cannot proceed
   - **P1:** work can start but not finish
   - **P2:** manageable
5. Ask an engineer or tech lead to confirm or change the stack.
6. While any P0 is open, stop.
7. Record `sign_offs.tech` and complete the phase.

**Next:** `sdlc-spec`.
