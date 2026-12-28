# Investigation: Test Tast - AISDLC

- **Task ID:** GWCL-449
- **Read-only:** yes
- **Clarify artifact:** [clarify.md](./clarify.md)

## Executive summary

Bedrock Analytics runs on **WordPress + Avada** with a rich **Avada-Child-Theme** that registers many custom shortcodes (`ba_*`) for GTM pages. New pages are typically composed in **Avada Fusion Builder** using those shortcodes plus theme CSS/JS. Bench-related work already exists (`ba_bench_*` shortcodes, `ba-bench.css`, `ba-bench.js`). This ticket likely adds or extends a marketing page for the Figma node `2830-16831` using the same pattern as Request Demo (`class-ba-request-demo.php`).

## Architecture map

```mermaid
flowchart TB
  subgraph wp [WordPress]
    Page[WP Page post]
    Avada[Avada Fusion Builder content]
  end
  subgraph child [Avada-Child-Theme]
    FP[functions.php boot]
    SC[inc/class-ba-*.php shortcodes]
    CSS[assets/css/*.css]
    JS[assets/js/*.js]
  end
  Page --> Avada
  Avada -->|shortcodes| SC
  FP --> SC
  SC --> CSS
  SC --> JS
```

## Entry points

| Surface | Path / symbol | Role |
|---------|---------------|------|
| Theme bootstrap | `wp-content/themes/Avada-Child-Theme/functions.php` | Requires section classes, registers shortcodes |
| Request Demo pattern | `inc/class-ba-request-demo.php` | Reference for Figma-id comments + Fusion fields |
| Bench page pattern | `inc/class-ba-bench-*.php` | Multi-section interactive page pattern |
| Global chrome | `inc/class-ba-menu.php`, `class-ba-site-footer.php` | Nav/footer — usually unchanged |
| Styles | `style.css`, `assets/css/request-demo.css`, `assets/css/ba-bench.css` | Page-specific CSS pattern |

## What this touches

- One new or updated **WP Page** in admin (content + template).
- Possibly new `inc/class-ba-<page>.php` shortcode(s) if frame is not composable from existing blocks.
- New or extended CSS under `assets/css/`; optional JS if interactions match Bench/Request Demo.
- `functions.php` requires + `ba_*_boot()` registration (existing pattern ~lines 48–137).
- Menu links if Figma specifies nav entry (`class-ba-menu.php` or Avada menu).

## Must not break

- Existing GTM pages using `ba_request_demo`, homepage sections, and **Bench** shortcodes.
- Global enqueue order in `functions.php` (child styles + `ba-bench` script on all pages — changing this affects site-wide performance).
- Page-id-specific body classes (e.g. `is_page( 2392 )` for request demo).
- Avada/Fusion Builder saved layouts on other pages (no destructive DB migrations).

## Related tests and observability

| Kind | Location | Notes |
|------|----------|-------|
| Manual visual QA | Local `bedrock-analytics.local` | Compare to Figma; team may use wp-qa skill |
| Automated | No dedicated PHPUnit theme tests observed | Rely on checklist + optional Lighthouse |
| Analytics | Yoast / site tags (if present on other pages) | Replicate GTM/analytics hooks per page template |

## Data and integrations

| System | Direction | Notes |
|--------|-----------|-------|
| Figma | Read (design) | File key `WNpVEgXc5ci0cOKx1FqXnW`, node `2830:16831` |
| WordPress DB | Read/write at implement | Page content, Fusion metadata |
| WP Engine / prod | Out of scope unless user deploys | Local-first |

## Unknowns → clarify or spec

| Unknown | Suggested phase to resolve |
|---------|----------------------------|
| Figma frame title and section list | Implement (Figma MCP or export) |
| Page slug and SEO title | Implement / spec AC |
| Reuse vs new shortcodes | Spec / implement |

## Assumptions

- **Assumption:** Figma node `2830-16831` is a full page frame, not a single component — if it is a component only, scope shrinks to embedding in an existing page.