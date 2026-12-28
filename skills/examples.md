# Example triggers

| You say | Skill |
|---------|-------|
| "Here's https://jira…/PROJ-4821 — run intake" | `sdlc-intake` |
| "AISDLC this ticket" | `sdlc-orchestrator` → intake |
| "Intake done — clarify" | `sdlc-clarify` |
| "Investigate the repo read-only" | `sdlc-investigate` |
| "What tech should we use?" | `sdlc-tech-select` |
| "Draft the spec" | `sdlc-spec` |
| "I sign off on the spec" | Update meta → `sdlc-plan` |
| "Approved — implement" | `sdlc-implement` |