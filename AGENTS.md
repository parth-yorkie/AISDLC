# AISDLC agent guide

Turn a request into an approved `plan.md`. Never write product code.

Paths below are relative to the project root after installation.

1. Start with the `sdlc-orchestrator` skill unless the user names a phase.
2. Read `.aisdlc/CONVENTIONS.md` before any phase.
3. Stop at every human gate. Never approve on a person's behalf.

| Phase | Skill | Output |
|-------|-------|--------|
| 0 (optional) | `sdlc-discover` | `intent.md` |
| 1 | `sdlc-intake` | `intake.md` |
| 2 | `sdlc-clarify` | `clarify.md` |
| 3 | `sdlc-investigate` | `investigation.md` |
| 4 | `sdlc-tech-select` | `tech.md` |
| 5 | `sdlc-spec` | `spec.md` |
| 6 | `sdlc-web-design` | `web-design.md` |
| 7 | `sdlc-plan` | `plan.md` |

## Subagents

Use one only when it helps and the host supports it. Names vary by host.

| Need | Type |
|------|------|
| Map a large repo | Read-only explorer |
| Investigate several repos | One read-only agent per repo |
| Ticket cites a failed CI run | CI investigator |
| User wants broad market research | Deep research |

The main agent writes every artifact and `meta.yaml`.
