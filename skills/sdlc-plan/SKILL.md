---
name: sdlc-plan
description: AISDLC final planning phase. Writes plan.md with exact files, ordered tasks, tests and rollback. Use after web-design approval or waiver (Full), or after investigation in Lite mode.
---

# SDLC plan (final phase)

**Input (Full):** `web-design.md` (or waived), `spec.md`, `tech.md`, `investigation.md` · **Lite:** `intake.md`, `investigation.md` · **Output:** `plan.md` · **Gate:** engineer or tech lead approval

Read `.aisdlc/CONVENTIONS.md` first.

1. **Gates:** Full — `sign_offs.spec` and (`sign_offs.web_design` **or** `phases.web_design.status: waived`). Lite — investigation complete.
2. Open the code you plan to change and confirm paths still exist.
3. Write `plan.md` from the template:
   - Restate decisions an engineer needs; point to `web-design.md` for a11y, perf, API, SEO when not waived.
   - Exact files, changes, dependencies; small reviewable tasks.
   - Map every acceptance criterion to a test (command + expected output).
   - Risks with mitigation/rollback; CWV verification steps when web applies.
   - **Lite + web touch:** include **Web & technical design (Lite)** block per web-design plan if `web-design.md` was waived.
4. Handoff bar: could an engineer who never saw this conversation build it from `plan.md` plus referenced artifacts?
5. Ask an engineer or tech lead to approve. Record `sign_offs.plan` and complete the phase.

**Next:** follow "After plan approval" in `sdlc-orchestrator`. Do not write product code.