# Tech selection: Test Tast - AISDLC

- **Task ID:** GWCL-449
- **Investigation:** [investigation.md](./investigation.md)

## Recommendation

| Layer | Choice | Fit | Alternatives considered |
|-------|--------|-----|-------------------------|
| Language / runtime | PHP 8.x (Local site) | Matches theme | None — repo is WP |
| Framework | WordPress 6.x + Avada + Fusion Builder | Existing stack | Headless React (rejected — out of stack) |
| Theme | Avada-Child-Theme custom shortcodes | Proven for BAG pages | Pure Gutenberg blocks (rejected — inconsistent with site) |
| Data store | MySQL (WP posts/meta) | Native | — |
| Styling | Theme CSS files + Avada options | Matches Request Demo / Bench | Tailwind in theme (not present) |
| Interactivity | Vanilla JS in `assets/js/` if needed | Bench precedent | React embed (unnecessary unless Figma requires) |
| Hosting / deploy | Local by WP Local; prod via WP Engine (inferred) | User deploys when ready | — |
| Testing | Manual visual + optional wp-qa / Lighthouse | No automated theme suite | Playwright (future enhancement) |
| Observability | Browser devtools, existing analytics tags | — | — |

## User preference

No override stated — **confirm** PHP/Avada shortcode approach aligns with how other BAG pages were built.

## Aspect checklist

| Aspect | Status | Notes |
|--------|--------|-------|
| Functional fit | ok | Standard marketing page delivery |
| Performance | ok | Watch global `ba-bench.js` enqueue — avoid heavier JS unless required |
| Security & compliance | ok | Sanitize shortcode attributes; escape output (WP APIs) |
| Operability | ok | Page editable in WP admin after shortcodes exist |
| Team familiarity | ok | Assignee WordPress/Figma |
| Licensing & cost | ok | Avada/Fusion already licensed |
| Third-party dependencies | ok | Figma for spec; user will connect |
| Migration / backwards compatibility | ok | Additive page work |

## Blockers

| Blocker | Severity | Owner | Mitigation |
|---------|----------|-------|------------|
| Figma frame not readable without Figma auth/MCP | P1 | Parth | Connect Figma MCP or export frame specs before pixel QA |
| Live Jira fetch blocked in agent session | P2 | Parth | Connect Jira MCP for future intake reruns |
| Slug/nav not in ticket | P2 | Parth | Read from Figma or confirm in WP admin |

## Dependencies on connectors

| Integration | Needed for | Connection assumed |
|-------------|------------|--------------------|
| Figma | Layout, copy, assets | User will connect |
| Jira | Status updates | User will connect |
| WordPress admin | Page publish | Local access |

## Assumptions

- **Assumption:** Local PHP version matches production sufficiently for Avada shortcodes.