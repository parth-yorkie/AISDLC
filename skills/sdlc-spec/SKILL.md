---
name: sdlc-spec
description: AISDLC phase 5. Writes spec.md with scope, testable acceptance criteria, options, risks, non-functional needs, rollout and policy conflicts. Use after the stack is confirmed or when a task in the pipeline needs a specification.
---

# SDLC spec (phase 5)

**Input:** all earlier artifacts · **Output:** `spec.md` · **Gate:** product owner sign-off

Read `.aisdlc/CONVENTIONS.md` first. Lite skips this phase.

1. Read every policy listed in `.aisdlc/config/policies.yaml`. If the file is missing, warn the user and write "No policy skills configured" in the policy section. If a listed policy cannot be read, stop and tell the user. Never use the example file.
2. Write `spec.md` from the template:
   - Give each acceptance criterion an ID and a clear pass/fail test.
   - Compare at least two options for any real design choice, and say which you recommend.
   - Fill in non-functional requirements, observability and rollout. Use measurable targets.
   - Add a row for each relevant policy requirement and mark conflicts.
3. Resolve every policy conflict with its owner, or record the waiver with who approved it and why.
4. Ask the product owner to sign off. Point out the main risks, assumptions and options.
5. Record `sign_offs.spec` and complete the phase.

Do not ask for sign-off while a policy conflict is unresolved.

**Next:** `sdlc-web-design` (Full). Lite skips spec; web-design is waived or folded into plan.
