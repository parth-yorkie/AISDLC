---
name: sdlc-investigate
description: AISDLC phase 3. Reads the codebase without changing it and records what the task touches and must not break in investigation.md. Use after clarify, or after intake in Lite mode.
---

# SDLC investigate (phase 3)

**Input:** `intake.md`, `clarify.md` (not needed in Lite) · **Output:** `investigation.md` · **Gate:** user ends read-only mode

Read `.aisdlc/CONVENTIONS.md` first.

## Start

1. Pass the phase start checks.
2. Set `current_phase: investigate`, then set `modes.investigate_read_only: true` as your **last** `meta.yaml` write.

From now on, write only `investigation.md`. Use only read-only shell commands. Never work around a blocked write or change the flag, hooks or permissions.

## Investigate

1. In the target repo, read `CLAUDE.md`, `AGENTS.md`, then `README.md`.
2. Trace the entry points, code paths, data and integrations involved.
3. Find related tests, feature flags, migrations and monitoring.
4. Write `investigation.md` from the template, citing `path:line` for findings. Separate what you saw from what you infer.

## Finish

1. Summarise the impact and the top things that must not break. Ask the user to acknowledge them; this is recommended, not blocking.
2. If a finding changes the requirements, recommend looping back to clarify, or to intake in Lite.
3. In Lite, if the work no longer fits the Lite conditions, recommend Full. If the user agrees, after step 5 set `mode: full`, clear the `lite` values and go to `sdlc-clarify`, then recheck this investigation.
4. Ask the user to review the file and send this message on its own: `End investigation <slug>`
5. That message clears the flag through the hook. Check that `modes.investigate_read_only` is now `false`, then complete the phase or loop back. If it is still `true`, do not change it yourself; point the user to "End read-only mode" in `.aisdlc/hooks/README.md`.

**Next:** `sdlc-tech-select`, or `sdlc-plan` in Lite.
