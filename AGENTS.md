# AISDLC agent roles

Logical agents are **plays** encoded as skills under `skills/`. The host runs one conversation; skills swap in procedure and gates.

## Delivery plays (use skills, not ad-hoc prompts)

| Play | Skill | Output |
|------|-------|--------|
| **Intake** | `sdlc-intake` | Verbatim ticket capture |
| **Clarify** | `sdlc-clarify` | High-value Q&A |
| **Investigate** | `sdlc-investigate` | Read-only architecture map |
| **Tech select** | `sdlc-tech-select` | Stack + blockers |
| **Spec** | `sdlc-spec` | Scope, AC, options, risks |
| **Plan** | `sdlc-plan` | Tasks + test plan |
| **Implement** | `sdlc-implement` | Diffs + `implementation.md` |
| **Verify** | `sdlc-verify` | AC pass/fail report |
| **Review** | `sdlc-review` | Checklist + PR description |
| **Harden** | `sdlc-harden` | Security/permissions pass |

**Orchestrator** (`sdlc-orchestrator`) walks the chain and enforces gates.

## When to spawn subagents

| Subagent | When | Why |
|----------|------|-----|
| **explore** | Investigate or clarify needs wide repo search | Fast map without loading full tree |
| **generalPurpose** | Multi-repo or >20k LOC touch surface | Parallel read-only passes |
| **ci-investigator** | Ticket cites failing CI | Root cause before planning |
| **security-review** | User asks explicit security review on diff | Deep pass; optional vs `sdlc-harden` skill |
| **bugbot** | User asks Bugbot-style review on local diff | Pre-PR quality |

Do **not** spawn subagents for: writing artifacts from templates, updating `meta.yaml`, or single-file investigations.

## Human gates (non-negotiable)

1. **Intake** — user confirms verbatim capture and attachments list.
2. **Clarify** — user answers open questions (skill stops until answered).
3. **Spec** — user **sign-off** (`meta.yaml` `sign_offs.spec: true`).
4. **Plan** — user **approval** before `sdlc-implement`.
5. **Verify** — user accepts failures/waivers before review.
6. **Review** — user opens/merges PR; optional **harden** before merge.

## Connectors

See [connectors/README.md](./connectors/README.md). If MCP is missing, skills instruct the user to connect or paste exports—never invent ticket text.