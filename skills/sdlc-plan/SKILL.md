---
name: sdlc-plan
description: AISDLC phase 6 and the final phase. Writes plan.md with exact files, ordered tasks, tests and rollback so any engineer can implement it. Use after spec sign-off, or after investigation in Lite mode.
---

# SDLC plan (phase 6)

**Input:** `spec.md`, `tech.md`, `investigation.md`; in Lite, `intake.md` and `investigation.md` · **Output:** `plan.md` · **Gate:** engineer or tech lead approval

Read `.aisdlc/CONVENTIONS.md` first.

1. Check that the spec is signed off. In Lite, check that investigation is complete.
2. Open the code you plan to change and confirm the paths still exist.
3. Write `plan.md` from the template:
   - Restate the decisions an engineer needs. Link to earlier files only for background.
   - Give each task its exact files, the change in each, and its dependencies. Keep tasks small enough to review.
   - Map every acceptance criterion to a test, with the command and expected output.
   - Give each risk a mitigation or rollback step.
   - In Lite, write 3–5 acceptance criteria here and use the Lite metrics.
4. Check the handoff bar: **could an engineer who never saw this conversation build it from `plan.md` alone?** Fix any gap first.
5. Ask an engineer or tech lead to approve. Record `sign_offs.plan` and complete the phase.

**Next:** follow "After plan approval" in `sdlc-orchestrator`, then stop. Do not write product code.
