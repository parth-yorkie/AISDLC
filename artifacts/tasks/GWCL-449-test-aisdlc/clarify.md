# Clarify: Test Tast - AISDLC

- **Task ID:** GWCL-449
- **Intake artifact:** [intake.md](./intake.md)

## Context used

- Repo signals: `Avada-Child-Theme` with `class-ba-*` shortcodes, existing Request Demo and Bench page patterns.
- Local site path from recent workspace activity: `/Users/parths/Local Sites/bedrock-analytics/app/public`.

## Questions and answers

| # | Question | Rationale (why this matters) | Answer | Answered by | Date |
|---|----------|------------------------------|--------|-------------|------|
| 1 | Is this real client delivery or an AISDLC pipeline test? | Affects priority, QA depth, and whether to close after validation | Proceed with implementation intent: comment says **"go ahead"**; title indicates AISDLC test — treat as **real build on local/staging** for pipeline validation | Parth Shah (Jira comment) | 2026-12-25 |
| 2 | Which WordPress codebase/environment? | Wrong repo = wasted implementation | **Assumption:** Bedrock Analytics Local site (`bedrock-analytics`), theme `Avada-Child-Theme` | Agent + workspace signals | 2026-12-28 |
| 3 | What is the page slug and primary nav placement? | Routing, menus, redirects | **Open** — must be taken from Figma node `2830-16831` during implement | — | — |
| 4 | Pixel-perfect vs component reuse acceptable? | LOE and pattern | **Assumption:** Match existing BAG pattern — PHP shortcodes + Avada Builder + dedicated CSS, same as Request Demo / Bench | Prior BAG tickets pattern | 2026-12-28 |
| 5 | Must global assets (header/footer/CTAs) stay unchanged? | Regression scope | **Assumption:** Yes — page body only unless Figma shows header/footer deltas | Standard marketing page work | 2026-12-28 |

## Decisions locked

| Decision | Source (ticket / user / default) |
|----------|----------------------------------|
| Implement Figma-linked page in WordPress | Ticket description |
| Authorized to proceed without further PM ping | Jira comment |
| Use child-theme shortcode architecture | Repo convention |
| Figma is source of truth for layout/copy | Ticket description |

## Out of scope (explicit)

- Jira/GWCL process changes or AISDLC skill pack edits (unless separate ask)
- Production deploy without explicit user request
- Content migration unrelated to this frame

## Assumptions

- **Assumption:** Row 3 (slug/nav) will be resolved at implement time via Figma MCP or human confirmation — not blocking plan draft.
- **Assumption:** P1 label is administrative; schedule is flexible for this test ticket.