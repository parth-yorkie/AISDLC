# AISDLC Web Design Phase — Design Plan

**Purpose:** Add a **technical web design** phase to AISDLC (not UX/Figma exploration). It turns an approved **spec** and **tech stack** into **`web-design.md`** — the pack’s technical **`design.md`**: language/runtime, UI/interaction, **system/data/API/integration/SEO** design, quality budgets, and governance.

**Artifact name:** `web-design.md` (same role as playbook **`design.md`**; filename kept for clarity in web-heavy workflows).

**Skipped for now:** UX discovery, wireframes, and mandatory Figma workflows (may still **reference** Figma URLs from the ticket as copy/layout source).

**Hosts:** Cursor, Claude, Gemini — same portable `SKILL.md` pattern as other phases.

**Placement in pipeline:** After **`spec.md` sign-off**, before **`sdlc-plan`**.

```
… → tech-select → spec → 【 web-design 】 → plan → END (v1)
```

**Lite mode:** Waive the whole phase only when no web surface **and** no technical design rows apply (see §2). Otherwise fill applicable rows or use §9 mini block.

---

## 1. Skill identity

| Item | Value |
|------|--------|
| **Skill name** | `sdlc-web-design` |
| **Phase key** (`meta.yaml`) | `web_design` |
| **Trigger phrases** | “web design”, “AISDLC web design”, after user says `Spec approved…` |
| **Reads** | `spec.md`, `tech.md`, `investigation.md`, `clarify.md`, `intake.md`; target repo `CLAUDE.md` / `AGENTS.md`; optional `config/policies.yaml` |
| **Writes** | `web-design.md` |
| **Gate** | **Web design approval** — engineer or tech lead (implementable without guesswork) |

---

## 2. When this phase runs

### 2.1 Run (full path)

Run **`sdlc-web-design`** when **any** of:

- Spec describes pages, components, front-end behaviour, or “website / portal / admin UI”.
- `tech.md` lists a web framework or CMS.
- Spec or investigation implies **schema, API, queues, cache, redirects, or external APIs** (even without a new UI).
- Investigation touched themes/`app/`/`src/`, public routes, REST, or DB migrations.

### 2.2 Waive entire phase (rare)

Waive only with user confirmation **and** when **all** §6 technical aspects would be **N/A** (typical: trivial copy-only change in one template, no data/API/URL/integration impact):

```yaml
web_design:
  status: waived
  reason: "Single-component copy change; all design aspects N/A"
```

**Do not** waive whole phase for “API-only” if §6.3 or §6.4 applies — run phase and mark UI rows N/A.

### 2.3 Per-aspect N/A (normal)

For each §6 row, set **`Status: N/A`** with one-line rationale. Do **not** leave rows empty. Mixed tickets (e.g. new REST endpoint + admin screen) fill multiple rows.

---

## 3. Language and platform — confirm, do not assume

**Order of precedence:** `tech.md` → `investigation.md` → ticket/spec → **user**.

### 3.1 Opening questions (always)

| # | Question | Why |
|---|----------|-----|
| L1 | What **language/runtime**? (PHP, TypeScript, …) | Prevents wrong stack |
| L2 | What **delivery surface**? (SSR, SPA, CMS, static, hybrid) | Perf, SEO |
| L3 | Work in **existing `repo_root`** or new app? | Paths, build |
| L4 | **Confirm or override** `tech.md` | Audit trail |

### 3.2 Platform follow-ups (if relevant)

Build tool, CSS strategy, component model (shortcodes, React islands, etc.). Unresolved → **`Assumption:`**.

---

## 4. Clarification questionnaire (quality bar)

Record answers in **`## Decisions`**. Ask only what changes build, perf, a11y, or compliance.

### 4.1 Interaction and motion

Animation scope, easing, `prefers-reduced-motion`; hover vs keyboard parity; carousels/auto-play; loading/skeleton/lazy-load.

### 4.2 Visual and brand

Brand guidelines present or **missing** (fallback: repo tokens only); fonts/`font-display`; imagery formats and alt ownership; dark mode.

### 4.3 Layout and devices

Breakpoints; browser support; print/PDF.

### 4.4 Content and i18n

RTL/locales; CMS vs hardcoded copy.

### 4.5 Integrations (web-facing)

Analytics/consent/CSP; forms/PII/CAPTCHA; embeds and allowlisted domains.

---

## 5. Quality pillars (UI & delivery)

These sections are **required** in `web-design.md` unless the whole phase is waived. Mark **N/A** only for phases with **no public web UI** (e.g. backend-only with no HTML) — still complete §6.

### 5.1 Accessibility (WCAG-oriented)

Target **WCAG 2.2 AA** unless spec/policy overrides. Landmarks, keyboard, forms, media, contrast, motion, testing (axe, Lighthouse, manual keyboard, SR spot-check). Map to spec AC IDs.

### 5.2 Web standards (presentation layer)

Semantic HTML, CSS discipline, progressive enhancement, HTTP/caching for static assets. **Public SEO mechanics** → §6.5 (not duplicated here).

### 5.3 Performance budgets

**Core Web Vitals (75th percentile mobile):**

| Metric | Budget |
|--------|--------|
| **LCP** | ≤ **2.5 s** |
| **INP** | ≤ **200 ms** |
| **CLS** | ≤ **0.1** |

Also: JS/CSS budget, images, fonts, third-party script policy. Verification commands deferred to **`plan.md`**.

### 5.4 Security and privacy (client & edge)

AuthZ in UI, cookies, CSP, XSS/CSRF, PII in DOM/logs, SRI, privacy/consent. Align with §6.3 auth for APIs.

### 5.5 Governance

Policy skills from spec; brand when guidelines exist or **Assumption**; legal/cookie/a11y statements; sign-off; SoT = approved `web-design.md` + `spec.md`.

---

## 6. Technical design aspects (playbook — required in `web-design.md`)

Each subsection uses **`Status: applicable | N/A`**. If **N/A**, state **why** (match table). If **applicable**, complete **must cover** bullets — do not skip because the phase is “web design.”

### 6.1 System / architecture

| | |
|--|--|
| **Must cover** | **Data flow** (short Mermaid diagram encouraged); **component boundaries** (what owns what); **sync vs async** (queues, cron, background jobs); **caching** (what is cached, TTL, invalidation). |
| **Mark N/A when** | Single-component UI or copy-only change with no new boundaries, jobs, or cache behaviour. |

### 6.2 Database / data design

| | |
|--|--|
| **Must cover** | New tables/columns/indexes; **custom tables vs post meta / user meta** (CMS); expected **row growth**; **zero-downtime migration/backfill** steps; **PII** tagging and retention. |
| **Mark N/A when** | No schema or storage changes. |

### 6.3 API / contracts

| | |
|--|--|
| **Must cover** | Endpoint paths; request/response **schemas**; **auth/capability** checks; rate limits; **idempotency** for writes/payments; **standard error codes** and shapes. |
| **Mark N/A when** | No new or modified endpoints (including GraphQL operations and webhooks you expose). |

### 6.4 Third-party integrations & resilience

| | |
|--|--|
| **Must cover** | External APIs/webhooks **called**; **timeouts**; **retry/backoff**; **fallback / graceful degradation** when vendor is down. |
| **Mark N/A when** | Purely internal; no outbound integrations. |

### 6.5 SEO & URL architecture

| | |
|--|--|
| **Must cover** | URL/slug changes; **301 redirects**; **canonical** tags; **structured data** (Schema.org) so launch does not drop traffic. |
| **Mark N/A when** | Authenticated admin/dashboard only, or backend-only with no public URLs. |

**Skill rule:** Walk §6.1–6.5 in order; for each, ask clarifying questions if spec is silent (e.g. redirect map, idempotency key, cache TTL).

---

## 7. Output artifact: `web-design.md`

Template: `artifacts/templates/web-design.md` → `.aisdlc/artifacts/templates/`.

### 7.1 Document outline

1. Summary  
2. Stack confirmation  
3. **Decisions** (§4)  
4. Information architecture & component/styling strategy  
5. Interaction specification  
6. **Accessibility** (§5.1)  
7. **Web standards** (§5.2)  
8. **Performance budget** (§5.3)  
9. **Security & privacy** (§5.4)  
10. **Governance** (§5.5)  
11. **System / architecture** (§6.1)  
12. **Database / data design** (§6.2)  
13. **API / contracts** (§6.3)  
14. **Third-party integrations & resilience** (§6.4)  
15. **SEO & URL architecture** (§6.5)  
16. Assets and third parties (fonts, CDNs, analytics — links to §6.4 where overlap)  
17. Open gaps  
18. Assumptions  
19. Approval  

### 7.2 Handoff bar (before approval)

> Could an engineer implement from **`web-design.md` + `spec.md`** without guessing stack, interaction/a11y, **CWV targets**, **data/API contracts**, **redirects**, or **failure behaviour for external services**?

If any **applicable** §6 row is empty, or §5 pillar is vague, ask more §4/§6 questions before approval.

---

## 8. Gates, `meta.yaml`, and loop-back

### 8.1 Sign-off

```yaml
sign_offs:
  web_design:
    approved: false
    approved_by: null
    approved_at: null
phases:
  web_design:
    status: in_progress
    completed_at: null
```

**Approver:** Engineer or tech lead.

### 8.2 Orchestrator order

`intake → clarify → investigate → tech-select → spec → **web-design** → plan`

**`sdlc-plan` needs:** `sign_offs.spec` **and** (`sign_offs.web_design` **or** `web_design.status: waived`).

### 8.3 Loop-back

| Edited artifact | Invalidate |
|-----------------|------------|
| `spec.md` after spec sign-off | web_design, plan |
| `tech.md` | web_design, spec (if signed), plan |
| `web-design.md` after approval | plan |

### 8.4 Lite mode

| Case | Action |
|------|--------|
| All §6 N/A, tiny web tweak | Waive phase; §9 mini in `plan.md` |
| Lite + one §6 row applies (e.g. slug/redirect) | Short `web-design.md` or mini + explicit redirect row in plan |

---

## 9. Lite: mini web-design (in `plan.md`)

```markdown
## Web & technical design (Lite)

- Stack: …
- A11y / perf / security: (one line each)
- §6 rows: list which apply; N/A for others
  - e.g. SEO: new slug + 301 from /old → /new
```

---

## 10. Skill procedure (`sdlc-web-design`)

1. CONVENTIONS + `meta.yaml`; verify `sign_offs.spec`.  
2. Read spec, tech, investigation, clarify, intake; target `CLAUDE.md` / `AGENTS.md`.  
3. **Stack:** §3 L1–L4; user confirms.  
4. **Clarify:** §4 + aspect-specific gaps (animation, brand missing, §6 unknowns).  
5. Draft `web-design.md`; complete **§5 and §6** (every row **applicable** or **N/A**).  
6. Cross-link spec AC/NFR IDs.  
7. Policy/governance pass; block sign-off on unresolved conflicts.  
8. Handoff bar §7.2; approval phrase; set `current_phase: plan`. **No product code.**

---

## 11. Agents (optional)

| Agent | When | Why |
|--------|------|-----|
| **explore** | Large repo — components, routes, existing APIs | Reuse and boundary map |
| **generalPurpose** | Multi-service ticket | Parallel read-only |

---

## 12. Connectors

Figma (reference only), ticket attachments (brand PDFs), Lighthouse/PageSpeed (name in plan tests, optional probe in design).

---

## 13. README (user-facing row)

| Step | File | Check |
|------|------|-------|
| **Web design** | `web-design.md` | Language, a11y, speed, security, **data/API/URLs/integrations** where applicable |

---

## 14. Implementation checklist (pack maintainers)

- [x] `skills/sdlc-web-design/SKILL.md` (reference §6 table)  
- [x] `artifacts/templates/web-design.md` (§6 sections)  
- [x] Orchestrator + plan gate + CONVENTIONS + `task.example.yaml` + `install.sh`  
- [x] `AISDLC-DELIVERY-PLAN.md` cross-link  
- [ ] Pilot: (a) WP page with SEO, (b) API-only with §6.3 filled, UI N/A  

---

## 15. Verification scenarios

| Scenario | §6 expectations |
|----------|------------------|
| WordPress new page | 6.1 enqueue/cache; 6.2 meta vs custom table if any; 6.5 slug/redirects/schema |
| New REST endpoint, no UI | 5.1–5.3 **N/A** or minimal; **6.3** + **6.4** filled |
| Copy change one template | **6.1–6.5 N/A** → may waive whole phase |
| Vendor webhook | **6.4** timeouts/retry/fallback; **6.3** if exposing webhook |
| Admin-only dashboard | **6.5 N/A** |

---

## 16. Assumptions

- **Assumption:** `web-design.md` is the single technical design artifact for this pack (playbook `design.md`).  
- **Assumption:** WCAG 2.2 AA and CWV defaults unless policy/spec override.  
- **Assumption:** Per-row N/A is preferred over waiving the entire phase when any §6 row applies.  

---

## Changelog

| Date | Change |
|------|--------|
| 2026-12-31 | Initial web design phase design plan |
| 2026-12-31 | v1.1 — Playbook §6: system, database, API, integrations, SEO/URL; per-aspect N/A; `design.md` alignment |
| 2026-12-31 | v1.2 — Shipped skill, orchestrator, CONVENTIONS, config, README, install copies plan doc to `.aisdlc/` |

---

**Next step:** Pilot on a real ticket (§14 last item).