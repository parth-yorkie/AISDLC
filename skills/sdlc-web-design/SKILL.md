---
name: sdlc-web-design
description: AISDLC phase 6. Writes web-design.md (technical design) with stack confirmation, UI/a11y/perf/security, and system/data/API/integration/SEO aspects. Use after spec sign-off or when the user approves web design.
---

# SDLC web-design (phase 6)

**Input:** `spec.md` (signed off), `tech.md`, `investigation.md`, `clarify.md`, `intake.md` · **Output:** `web-design.md` · **Gate:** engineer or tech lead approval

Read `.aisdlc/AISDLC-WEB-DESIGN-PLAN.md` for full rules. Read `.aisdlc/CONVENTIONS.md` first. Lite may skip this phase or use the mini block in `plan.md` (see plan skill).

## Before you start

1. Verify `sign_offs.spec.approved`. Lite: skip only if `web_design.status` is `waived` in `meta.yaml` with user confirmation.
2. Read target repo `{repo_root}/CLAUDE.md`, `AGENTS.md`, `README.md` when present.
3. Set `current_phase: web_design` in `meta.yaml`.

## 1. Language and stack

Infer from `tech.md` and investigation. Always ask the user to **confirm or override**:

- Language / runtime
- Delivery surface (SSR, SPA, CMS, static)
- Paths under `repo_root`

Record in **Stack confirmation**. Mark conflicts as **Assumption** until confirmed.

## 2. Clarify (quality bar)

Ask only what changes implementation, perf, a11y, or compliance. Record in **Decisions**:

- Animation, hover/focus, `prefers-reduced-motion`
- Brand guidelines — if **missing**, confirm repo tokens / theme only
- Breakpoints, browsers, analytics, forms, embeds
- Gaps for §3 technical rows (redirects, idempotency, cache TTL, vendor timeouts)

## 3. Write `web-design.md`

Use `.aisdlc/artifacts/templates/web-design.md`. Complete every section.

### UI and quality (mark **N/A** with rationale if no public web UI)

- Accessibility — WCAG 2.2 AA default
- Web standards (presentation)
- Performance — **LCP ≤ 2.5 s**, **INP ≤ 200 ms**, **CLS ≤ 0.1**
- Security and privacy (client/edge)
- Governance — carry forward spec policy rows; no new unresolved conflicts

### Technical design aspects (each row: **applicable** or **N/A** + why)

| Section | Must cover when applicable |
|---------|---------------------------|
| **System / architecture** | Data flow (Mermaid ok), boundaries, sync vs async, caching TTL/invalidation |
| **Database / data** | Tables/indexes/meta, growth, migration/backfill, PII/retention |
| **API / contracts** | Paths, schemas, auth, rate limits, idempotency, errors |
| **Third-party & resilience** | Timeouts, retry/backoff, degradation if down |
| **SEO & URL** | Slugs, 301s, canonical, Schema.org |

Do not leave a row empty. Waive the **whole phase** only when **all** five technical rows are N/A (trivial copy-only tweak).

## 4. Handoff bar

Could an engineer build from `web-design.md` + `spec.md` without guessing stack, interaction/a11y, CWV targets, data/API contracts, redirects, or external failure behaviour?

If not, ask more questions before approval.

## 5. Gate

Ask for: `Web design approved by {name}, {role}` (engineer or tech lead).

Record `sign_offs.web_design`, complete `phases.web_design`, set `current_phase: plan`.

**Next:** `sdlc-plan`. Do not write product code.