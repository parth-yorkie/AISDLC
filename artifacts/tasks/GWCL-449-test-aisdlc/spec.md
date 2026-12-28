# Specification: Test Tast - AISDLC

- **Task ID:** GWCL-449
- **Status:** draft | **Sign-off:** approved (provisional — AISDLC walkthrough 2026-12-28)
- **Upstream:** [tech.md](./tech.md), [clarify.md](./clarify.md), [investigation.md](./investigation.md)

## Problem statement

Marketing needs the Bedrock Analytics **Figma design** (node `2830-16831`) available as a **published WordPress page** consistent with existing GTM pages (Avada child shortcodes, typography, spacing).

## Goals

- New or updated WP page visually aligned with the linked Figma frame.
- Implementation follows existing `class-ba-*` shortcode patterns for maintainability.
- No regressions on Request Demo, Bench, homepage, or global header/footer.

## Non-goals

- Redesigning unrelated pages
- Changing AISDLC harness markdown in `/Users/parths/Documents/SDLC` as part of this ticket
- Automated deploy to production

## Scope

### In scope

- Figma review for node `2830-16831` (sections, copy, imagery, breakpoints).
- Theme changes: shortcode(s), CSS, optional JS, `functions.php` wiring.
- WP admin: create page, Fusion layout, permalink, basic Yoast fields if used elsewhere.
- Menu update **if** Figma or product owner specifies placement.

### Out of scope

- Net-new design system outside Bedrock patterns
- Backend API work
- Multilingual unless frame specifies

## User-visible behavior

- Visitor can load the new page at its published slug on local/staging.
- Layout matches Figma at desktop and mobile breakpoints within team QA tolerance.
- Interactive elements (tabs, accordions, CTAs) behave as designed and link to correct internal URLs.

## Interfaces

### API / contracts

- N/A (static marketing page unless frame embeds existing forms).

### UI (if applicable)

- Fusion Builder page content referencing `[ba_*]` shortcodes.
- Shortcode attributes mirror Fusion field patterns in sibling classes (e.g. `class-ba-request-demo.php`).

### Events / messages

- **Assumption:** Reuse sitewide CTA/analytics patterns from sibling pages.

## Data model changes

- Add/update one `page` post + post meta (Fusion / Avada storage).
- Media library uploads for exported Figma assets.

## Edge cases

| Case | Expected behavior |
|------|-------------------|
| Long headlines | Wrap without layout break; test mobile |
| Missing images in Figma export | Placeholder or blocked until assets supplied |
| CTA URL TBD | Use `#` or `/request-demo/` per product default; document in implementation |
| Frame is subset not full page | Embed in designated parent page instead of new top-level route |

## Acceptance criteria

| ID | Criterion | Testable how |
|----|-----------|--------------|
| AC-1 | Page exists in WP and is viewable on local site | Load URL in browser |
| AC-2 | All sections from Figma node `2830-16831` are represented | Section checklist vs Figma |
| AC-3 | Typography/colors/spacing match Figma within agreed QA tolerance | Visual compare / wp-qa |
| AC-4 | No PHP notices/warnings on page load | `WP_DEBUG` log / browser console |
| AC-5 | Request Demo page (`ba-request-demo`) and Bench shortcodes still render | Smoke test two existing URLs |
| AC-6 | Shortcode output escapes user-editable fields | Code review `esc_html`, `esc_url`, etc. |
| AC-7 | New CSS/JS loaded only on this page when possible | View source / network tab |

## Options considered

| Option | Pros | Cons | Verdict |
|--------|------|------|---------|
| A — New dedicated shortcode class(es) | Consistent with BAG; editor-friendly | More PHP/CSS files | **Selected** |
| B — Pure Avada/Fusion native elements only | Faster initial paste | Harder to match Figma; brittle | Rejected |
| C — Elementor section import | Different builder stack | Not theme pattern | Rejected |

## Risks

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Figma inaccessible to agent | Medium | High | User connects Figma MCP; Parth validates |
| Unknown slug breaks nav/SEO | Medium | Medium | Confirm slug before publish; redirect if replacing URL |
| Global `ba-bench.js` weight | Low | Low | Page-specific enqueue for new JS |
| Test ticket priority noise (P1) | High | Low | Close or re-prioritize after validation |

## Rollout / feature flags

- Local → staging → production per team WP Engine workflow.
- **Assumption:** No feature flag; unpublished draft until QA pass.

## Assumptions

- **Assumption:** Exact frame content will be enumerated during implement task P-2.
- **Assumption:** QA tolerance matches prior BAG page launches (visual, not pixel-bot).