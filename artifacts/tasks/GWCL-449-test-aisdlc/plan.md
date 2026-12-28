# Plan: Test Tast - AISDLC

- **Task ID:** GWCL-449
- **Spec:** [spec.md](./spec.md) (signed off: provisional 2026-12-28)
- **Approved:** pending — **do not implement until you reply "approve plan"**

## Strategy

Work **Figma → inventory → shortcodes → page → QA**, mirroring Request Demo / Bench deliveries. Keep diffs reviewable: one logical commit per plan task where possible. Resolve slug/nav immediately after Figma inventory (blocker from tech.md).

## Tasks

| ID | Task | Depends on | Owner | LOE |
|----|------|------------|-------|-----|
| P-1 | Connect/read Figma node `2830:16831`; export section list, copy, assets, slug/nav intent | — | Parth + agent (Figma MCP) | S |
| P-2 | Map sections to implementation: reuse existing `ba_*` vs new `class-ba-<page>-*.php` | P-1 | Parth | S |
| P-3 | Scaffold new shortcode class(es) + Fusion parameter defaults from Figma | P-2 | Parth | M |
| P-4 | Add CSS (`assets/css/`) and optional JS; enqueue on page only (body class or `is_page`) | P-3 | Parth | M |
| P-5 | Wire `functions.php` (require + boot); follow existing `ba_*_boot()` pattern | P-3 | Parth | S |
| P-6 | Create WP page in Local admin; insert shortcodes; set permalink + Yoast title/desc | P-3–P-5 | Parth | S |
| P-7 | Menu/footer CTA links if specified | P-6 | Parth | S |
| P-8 | Visual QA vs Figma (desktop + mobile); fix parity issues | P-6 | Parth | M |
| P-9 | Smoke regressions: Request Demo + one Bench URL + homepage | P-8 | Parth | S |
| P-10 | Update `implementation.md`, Jira comment with local URL + screenshot | P-8 | Parth | S |

**Estimated total:** M band (4–16h) — same as prior triage; widens to L if frame has heavy interaction or many net-new sections.

## Sequencing

```mermaid
flowchart TD
  P1[P-1 Figma inventory] --> P2[P-2 Section mapping]
  P2 --> P3[P-3 Shortcodes]
  P3 --> P4[P-4 CSS/JS]
  P3 --> P5[P-5 functions.php]
  P4 --> P6[P-6 WP page]
  P5 --> P6
  P6 --> P7[P-7 Nav optional]
  P6 --> P8[P-8 Visual QA]
  P8 --> P9[P-9 Regression smoke]
  P8 --> P10[P-10 Handoff]
```

## Test plan

| AC ID | Test type | Steps | Automation |
|-------|-----------|-------|------------|
| AC-1 | manual | Open published local URL; 200 OK | — |
| AC-2 | manual | Checklist each Figma section | — |
| AC-3 | manual | Side-by-side Figma vs browser; mobile width 375px | Optional wp-qa skill |
| AC-4 | manual | Load with `WP_DEBUG` true; empty PHP log for page | — |
| AC-5 | manual | Hit `/request-demo/` (or known slug) + Bench page + `/` | — |
| AC-6 | review | Code review escaping in new PHP | — |
| AC-7 | manual | Network tab: no new global enqueues on unrelated pages | — |

## Rollback plan

- Delete or unpublish WP page.
- Revert theme commits touching `inc/`, `assets/`, `functions.php`.
- No DB migration scripts required.

## Definition of done (implementation phase)

- All AC pass or documented waivers in `verify-report.md`.
- `implementation.md` lists branch, files, and local URL.
- Jira GWCL-449 updated with outcome (when MCP connected).

## Assumptions

- **Assumption:** Plan approval from user substitutes for formal PM sign-off on this test ticket.
- **Assumption:** P-1 completes in one session once Figma is connected.