# AISDLC Delivery Pack — Planning Document (v1.5)

**Purpose:** Portable, high-class **AI SDLC** from **greenfield discovery** or **tracker link** → **`plan.md`**.  
**Scope boundary:** Optional **Phase 0** + phases **1–7** (through **Plan**, including **`sdlc-web-design`**). No implement, verify, review, or harden in v1. See [AISDLC-WEB-DESIGN-PLAN.md](./AISDLC-WEB-DESIGN-PLAN.md).  
**Hosts:** Cursor, Claude, Gemini — `SKILL.md` + `AGENTS.md` + MCP + (where available) hooks.  
**Aligned with:** Reference AI-Native SDLC Playbook (PDF) — gaps addressed in [§4](#4-playbook-gap-fixes).  
**Status:** Pack scaffolded; ready for verification — use [§14 Checklist](#14-verification-checklist).

---

## 1. Problem statement

### Path A — Ticket already exists

When a PM/client shares **Jira, Linear, GitHub issue, or paste**:

1. Capture the request **verbatim** (comments + attachments).
2. **Clarify** what changes scope, architecture, security, deadlines, or acceptance.
3. **Investigate** codebase **read-only**.
4. **Confirm tech** (all aspects) + **blockers**.
5. **Spec** with options, risks, NFRs, rollout, policy flags, testable AC.
6. **Web design** (`web-design.md`) — stack, a11y, CWV, system/data/API/SEO design.
7. **Plan** (tasks, tests, metrics) → **stop before code**.

### Path B — Greenfield / pre-ticket

Before a formal ticket, an originator brainstorms with AI: who is affected, what “better” looks like, what is out of scope, market/competitor context, success metrics → **`intent.md`**. Then intake can create or link a tracker issue.

Third-party tools: **assume user connects** MCP; skills fail gracefully with connect-or-paste.

---

## 2. Scope: phases in v1 vs full playbook

| # | Phase (skill) | In v1? | Output |
|---|----------------|--------|--------|
| **0** | `sdlc-discover` (or `sdlc-research`) | **Optional** | `intent.md` |
| 1 | `sdlc-intake` | Yes | `intake.md` |
| 2 | `sdlc-clarify` | Yes | `clarify.md` |
| 3 | `sdlc-investigate` | Yes | `investigation.md` |
| 4 | `sdlc-tech-select` | Yes (skippable in **Lite**) | `tech.md` |
| 5 | `sdlc-spec` | Yes (skippable in **Lite**) | `spec.md` |
| 6 | `sdlc-web-design` | Yes (waivable in **Lite**) | `web-design.md` |
| 7 | `sdlc-plan` | Yes — **terminal** | `plan.md` |
| 8–11 | implement → harden | **No** (future *build* pack) | — |

**Naming**

| Phrase | Meaning |
|--------|---------|
| Plan-boundary AISDLC | Phase 0 (opt) + 1–7 through **`sdlc-plan`**. |
| Plan phase (single row) | Only **`sdlc-plan`** after web-design approval or waiver. |

---

## 3. Phase map (gates)

| # | Skill | Trigger | Reads | Emits | Gate |
|---|--------|---------|-------|--------|------|
| 0 | `sdlc-discover` | No ticket / greenfield; user asks “research” | User prompt, optional web/MCP | `intent.md` | User confirms problem framing |
| 1 | `sdlc-intake` | Tracker URL or paste | Issue, comments, attachments | `intake.md` | Confirm verbatim capture |
| 2 | `sdlc-clarify` | `intake.md` (+ optional `intent.md`) | Target repo **`CLAUDE.md`**, **`AGENTS.md`**, light signals | `clarify.md` | All Q&A answered |
| 3 | `sdlc-investigate` | Clarify complete; in **Lite**, intake confirmed (`clarify.md` not required) | Repo **read-only** + target `CLAUDE.md` / `AGENTS.md` | `investigation.md` | Blast radius acknowledged (recommended, not blocking) |
| 4 | `sdlc-tech-select` | Investigation done | Constraints + investigation | `tech.md` | Stack confirmed; no P0 blockers |
| 5 | `sdlc-spec` | `tech.md` (+ org **policy skills**) | All prior + policies | `spec.md` | **Spec sign-off** |
| 6 | `sdlc-web-design` | Spec signed off | All prior; see [AISDLC-WEB-DESIGN-PLAN.md](./AISDLC-WEB-DESIGN-PLAN.md) | `web-design.md` | **Web design approval** or **waived** |
| 7 | `sdlc-plan` | Web design approved/waived; in **Lite**, investigation done | `web-design.md` (or waiver), `spec.md`, … | `plan.md` | **Plan approval** → **END** |

**Entry routing (orchestrator)**

| Situation | Start at |
|-----------|----------|
| Validated ticket link | Phase **1** (`sdlc-intake`) |
| Greenfield idea, no ticket | Phase **0** → then intake (create/link ticket) |
| **Lite** sizing (see §6) | Phase **1** → **3** → **7** (skip clarify, tech, spec, web-design with waiver in `meta.yaml`) |

**Orchestrator:** `sdlc-orchestrator` — gates, **Lite** mode, **loop-back** invalidation (§7), tracker sync (§4.2).

**Missing inputs:** before starting a phase, the orchestrator checks that each input exists **or** that the phase producing it is listed in `lite.skipped_phases`. Any other missing input blocks the phase.

---

## 4. Playbook gap fixes

### 4.1 Audit trail vs `.gitignore`

| Was (v1.0 draft) | Playbook | **Fix for v1.1** |
|------------------|----------|------------------|
| Gitignore `artifacts/tasks/**` | Commit `intent.md`, `spec.md`, `plan.md` for audit (authors, timestamps, PR review vs plan) | Superseded in v1.5: task files stay local in `artifacts/tasks/<slug>/`, because users do not work in git (§17, decision 7). The audit trail is kept in `meta.yaml`. |

`meta.yaml` records each approver, role and time. When an approval is reopened, it moves to `history` with the reason. This is weaker than git: the earlier file text is not kept, and local files need their own backup.

---

### 4.2 Source of truth & sync

| Was | Playbook | **Fix for v1.1** |
|-----|----------|------------------|
| Read Jira via MCP only | One SoT per artifact; MCP write-back or bidirectional link (Record ID + Commit SHA) | Declare in `meta.yaml`: |

```yaml
source_of_truth:
  requirements: jira | repo   # default jira for intake verbatim; repo for spec/plan after sign-off
  tracker:
    id: GWCL-449
    url: https://...
  repo:
    path: .
    plan_path: artifacts/tasks/GWCL-449/plan.md
sync:
  jira_comment_posted: false
```

**Orchestrator rules (minimum v1):**

1. Always record `tracker.id` + URL in `meta.yaml` at intake.
2. After **plan approval**, post a Jira/Linear comment with the approver and a short summary, attaching `plan.md` where supported (automatic when MCP write is connected; otherwise print a ready-to-paste snippet). Write-back never blocks plan approval: if posting fails, print the snippet and leave `sync.jira_comment_posted: false` until the comment is posted.
3. Document authority: **signed-off `spec.md` / `plan.md` in the task folder** override stale ticket text unless PM explicitly reopens scope in tracker, which triggers loop-back (§7).

---

### 4.3 Policy skills & contradictions

| Was | Playbook | **Fix for v1.1** |
|-----|----------|------------------|
| Spec = options, risks, AC | Load org policy skills (brand, security, compliance, UX) during spec; flag contradictions for owners **before** engineering | `sdlc-spec` step: ingest configured **policy skill list** (e.g. `security-policy`, `brand-voice`) from pack `config/policies.yaml`. |

**Setup:** the pack ships `config/policies.example.yaml`. Copy it to `config/policies.yaml` and list your org's policy skills. If `policies.yaml` is missing, `sdlc-spec` warns the user and records "no policy skills configured" in the section below. It does not load the example file, whose entries are placeholders.

**`spec.md` required section:**

```markdown
## Flagged policy concerns

| Policy source | Requirement | Spec section | Conflict? | Owner to resolve |
|---------------|-------------|--------------|-----------|------------------|
| | | | yes / no | |
```

Gate: **no spec sign-off** while any row is `Conflict? = yes` without documented waiver.

---

### 4.4 Advisory skills vs deterministic hooks

| Was | Playbook | **Fix for v1.1** |
|-----|----------|------------------|
| Skill text says read-only for investigate | Rules that **must** hold need hooks or permission blocks | **Layer 1:** skill refusal. **Layer 2 (recommended):** host hook / permission profile during `sdlc-investigate` — deny all writes except to the task's `investigation.md`. Document in pack `hooks/README.md` with Cursor `hooks.json` example; Claude/Gemini: “read-only mode” + tool allowlist where supported. |

The orchestrator sets `modes.investigate_read_only: true` in `meta.yaml` as its last write before investigation starts.

**What the hook must enforce while the flag is on:**

| Target | Rule | Why |
|--------|------|-----|
| `investigation.md` for the active task | Allow | The phase has to be able to write its own output |
| `meta.yaml` | Deny to the agent | Otherwise the agent could turn the flag off |
| Hook and permission config files | Deny | Same loophole, one level up |
| Every other file, inside or outside `repo_root` | Deny | Read-only investigation; also covers user-level hook settings |
| Shell commands | Allow known read-only commands only | `sed -i`, redirects and `git checkout` bypass write/edit tool blocks |

**Leaving read-only mode:** only the user can clear the flag, whether the task is advancing to the next phase or looping back to clarify. The user sends `End investigation <slug>` as a chat message. A prompt hook sees it and clears the flag; the agent cannot send user messages. A terminal command is the fallback (see `hooks/README.md`). After that, the orchestrator can update `meta.yaml` again.

**Block messages:** every denial must say why it was blocked and how to proceed, on stderr or in the host's hook message field. For example:

> Read-only investigation is active, so this write was blocked. Finish `investigation.md`, then ask the user to advance the phase before editing.

Document these rules, the message format and the exit step in `hooks/README.md`.

---

### 4.5 Success metrics (pack performance)

| Was | Playbook | **Fix for v1.1** |
|-----|----------|------------------|
| No pack metrics | Leading/lagging indicators per stage | Add to **`plan.md` template** (and optionally `meta.yaml`): |

```markdown
## Metrics

### Delivery (this task)
| Metric | Target | How measured |
|--------|--------|--------------|
| Time intake → spec sign-off | | `phases.intake.completed_at` → `sign_offs.spec.approved_at` |
| Time spec sign-off → plan approval | | `sign_offs.spec.approved_at` → `sign_offs.plan.approved_at` |
| Post–plan-approval spec edits (churn) | 0 | `spec.md` entries in `history` |

### Product (feature success — from spec)
| Metric | Target | Telemetry / proof |
|--------|--------|-------------------|
| | | |
```

Leading: cycle time between phase timestamps. Lagging: spec churn after plan approval; production metrics from the spec's observability section (§8). In **Lite**, replace the two spec-based cycle times with intake → plan approval and omit spec churn.

---

### 4.6 Target repo context

| Was | Playbook | **Fix for v1.1** |
|-----|----------|------------------|
| Pack `CONVENTIONS.md` only | Read target repo **`CLAUDE.md`** (build/test, architecture, pitfalls) every session | **`sdlc-clarify`** and **`sdlc-investigate`** must read, in order: `{repo_root}/CLAUDE.md`, `{repo_root}/AGENTS.md`, then `{repo_root}/README.md` (or pack fallback). Summarize “repo constraints” in `clarify.md` / `investigation.md`. If missing, note **Assumption** and ask user once. |

---

## 5. Phase 0 — `sdlc-discover` (optional, not bloat)

**Skill:** `sdlc-discover` (alias `sdlc-research`).

**When:** No ticket; new product/feature idea; PM wants benchmarks before writing Jira.

**Output:** a single `intent.md`. Split findings into a linked `research.md` only when deep-research output exceeds about 2 pages; `intent.md` then keeps a short summary.

**Template contents (minimum):**

- Raw problem (user voice)
- Who is affected / stakeholders
- What “better” looks like (outcomes, not solutions)
- Explicit **out of scope**
- Optional `## Market & Competitor Context` section (**Assumption** if not sourced)
- User pain points (evidence or **Assumption**)
- Success metrics (leading indicators for discovery)
- Open questions → feed **clarify** after intake

**Gate:** User confirms framing → create ticket (manual/MCP) → **`sdlc-intake`** with link, attaching `intent.md` path in intake **Source** section.

**Skip Phase 0:** User provides tracker URL and states requirements are validated.

---

## 6. Operational: Lite (fast-track) mode

**Problem:** Six phases + five human gates is heavy for a 2-hour bugfix.

**Lite path:** `intake` → `investigate` → `plan` (skip `clarify`, `tech-select`, `spec`).

**Eligibility:** the orchestrator may suggest Lite only when **every** row below is in the Lite column. A human confirms every suggestion before `mode: lite` is set. The user may declare Lite otherwise, with the reason recorded in `lite.waiver_reason`.

| Signal | Full | Lite |
|--------|------|------|
| Issue type | Story, Epic, spike | Bug, chore, copy tweak |
| LOE (triage or user) | M/L | S (&lt; 4h) |
| Touch surface | New system / API / schema | Single file or known hotfix |
| Security/compliance | Yes | No |

**Lite requirements:**

- `meta.yaml` `mode: lite` + `lite.waiver_reason` + `lite.skipped_phases: [clarify, tech_select, spec]`
- Clarify is a single optional pass during intake, with questions and answers recorded in `intake.md`. If the user asks for a separate `clarify.md`, run phase 2 and remove `clarify` from `skipped_phases`
- `sdlc-investigate` runs without `clarify.md`, and `sdlc-plan` runs without `tech.md` and `spec.md`
- `plan.md` still meets the handoff bar (§11) with tasks, test plan, rollback — but embeds mini-AC table (3–5 rows) in place of full `spec.md`
- Human gates: intake confirm + **plan approval** only

**Risk:** Lite misuse — orchestrator defaults to **full** until a human confirms Lite; log in `meta.yaml`.

---

## 7. Loop-back & re-entry (invalidating sign-offs)

**Problem:** Forward-only gates break when investigate invalidates clarify, or PM changes scope after spec sign-off.

**Rules (`meta.yaml` + orchestrator):**

1. **Upstream artifact edited** (file modified after completion and confirmed by the user, or explicit “reopen phase X”) → invalidate **all downstream** sign-offs and phase-complete flags:

| Edited artifact | Invalidate |
|-----------------|------------|
| `intent.md` / `research.md` | intake confirmation, clarify, investigate, tech, spec, plan |
| `intake.md` (including a late requirement paste) | intake confirmation, clarify, investigate, tech, spec, plan |
| `clarify.md` | investigate, tech, spec, plan |
| `investigation.md` | tech, spec, plan |
| `tech.md` | spec, plan |
| `spec.md` after sign-off | spec sign-off, plan |
| `plan.md` after approval | plan approval |
| Tracker scope change or reopened ticket | User says “scope changed” → append the comment to `intake.md`, then apply the `intake.md` row |

   In **Lite**, ignore phases listed in `skipped_phases`. Late requirements are **appended** to `intake.md` with a date and source; the original verbatim text is never rewritten.

2. Set `meta.yaml` `invalidated_at`, `invalidated_reason`, reset `current_phase` to earliest affected phase. For each invalidated sign-off, set `approved: false` and clear `approved_by` and `approved_at`, after copying the earlier approval to `history`.

3. **Re-entry:** user says `re-run sdlc-investigate` (etc.); orchestrator refuses to skip invalidated phases.

4. **PM scope change after plan approval:** this overrides rule 1. Use a new ticket or bump version folder `artifacts/tasks/<slug>/v2/` — do not silently overwrite approved plan. Corrections that do not change scope follow rule 1.

Document in `CONVENTIONS.md` and `sdlc-orchestrator` skill.

---

## 8. NFRs, observability & rollout (`sdlc-spec`)

**Beyond rollback (plan):** `spec.md` must prompt:

```markdown
## Non-functional requirements

| NFR | Requirement | Verification |
|-----|-------------|------------|
| Performance | | |
| Security / privacy | | |
| Accessibility | | |
| Reliability | | |

## Observability & telemetry

What metrics/logs prove the feature works in production?

| Signal | Type | Alert? |
|--------|------|--------|

## Rollout & migration

- Feature flags:
- Schema/data migration:
- Backward compatibility:
- Rollback (link plan.md detail):
```

Existing: options, risks, AC — unchanged.

---

## 9. Requirements traceability (your five notes)

| Note | Enforcement |
|------|-------------|
| Verbatim raw request | `intake.md` → `## Verbatim request` |
| Valid clarify questions | `sdlc-clarify` rubric + Q&A table |
| Read-only investigate | Skill + hooks (§4.4) |
| Spec options + risks | Tables + policy concerns (§4.3) + NFRs (§8) |
| Assumptions | Inline + `## Assumptions` every artifact |

---

## 10. Per-task workspace (audit-friendly)

```
artifacts/tasks/<slug>/ # §17, decision 1
  meta.yaml
  intent.md             # optional (phase 0)
  research.md           # only if research exceeds ~2 pages
  intake.md
  clarify.md            # full path; optional in Lite
  investigation.md
  tech.md               # full path only
  spec.md               # full path only
  plan.md
  attachments/
```

**Storage:** local only. The pack never commits or pushes. Do not add `artifacts/tasks/` to a git ignore file: AI search tools then skip it and lose track of tasks. Never store credentials.

### `meta.yaml` state

These fields sit alongside the `source_of_truth` and `sync` blocks in §4.2.

```yaml
mode: full                    # full | lite
current_phase: intake         # discover | intake | clarify | investigate | tech_select | spec | plan
phases:                       # one entry per phase that runs
  intake: { complete: false, completed_at: null }
lite:                         # only when mode is lite
  waiver_reason: null
  skipped_phases: []
modes:
  investigate_read_only: false
sign_offs:
  intent: { approved: false, approved_by: null, approved_at: null }   # only if Phase 0 ran
  tech:   { approved: false, approved_by: null, approved_at: null }   # full only
  spec:   { approved: false, approved_by: null, approved_at: null }   # full only
  plan:   { approved: false, approved_by: null, approved_at: null }
  # once approved: approved_by: { name: ..., role: ... }, approved_at: ISO 8601 timestamp
invalidated_at: null
invalidated_reason: null
history: []                   # past approvals that were reopened
```

The agent records a sign-off only after a person explicitly approves, using the name and role that person gives. It never infers an approver or approves on someone's behalf.

---

## 11. Skill behaviors (summary)

### `sdlc-discover` (optional)

Brainstorm problem/solution/out-of-scope; light market/competitor research (web/MCP if available). Emit `intent.md`, splitting out `research.md` only for long research (§5). No code.

### `sdlc-intake`

Unchanged core + link to Phase 0 artifacts in **Source**; populate `meta.yaml` tracker + sync block (§4.2).

### `sdlc-clarify`

Read target **`CLAUDE.md`**, **`AGENTS.md`** first; then Q&A.

### `sdlc-investigate`

Read-only + hooks; target repo guidance files; may trigger **loop-back** to clarify (§7).

### `sdlc-tech-select`

Full aspects + blockers; ends with stack confirmation; skippable in Lite with waiver.

### `sdlc-spec`

Options, risks, AC, NFRs, observability, rollout, **Flagged policy concerns**; policy skills from config.

### `sdlc-plan`

Tasks, sequencing, test plan, rollback, **Metrics** (§4.5); Lite mini-AC if no spec.

**Handoff bar:** an engineer who has never seen the conversation can implement the change from `plan.md` alone. Before asking for approval, check that the plan states:

- Exact files to create, change or delete, and what changes in each
- Order of work, including dependencies between tasks
- Risks, with a mitigation or rollback step for each
- Proof of completion: test commands to run and the output expected from each

Decisions from earlier artifacts are restated in the plan. Links to them are for background only.

### `sdlc-orchestrator`

Full | Lite | Phase 0 entry; loop-back invalidation; post-plan Jira link comment via MCP, or a copy-paste snippet.

---

## 12. Agents (`AGENTS.md`)

| Agent | When | Why |
|--------|------|-----|
| **explore** | Large repo investigate | Fast map |
| **generalPurpose** | Multi-repo ticket | Parallel read-only |
| **ci-investigator** | Ticket cites failed CI | Blocker before plan |
| **deep-research** (optional) | Phase 0 market/competitor | Structured external research — **only if user wants breadth** |

Main agent always writes artifacts.

---

## 13. Human gates

| Mode | Gates |
|------|--------|
| **Full** | Intake confirm → clarify complete → stack confirmed, no P0 blockers → spec sign-off → plan approval |
| **Lite** | Intake confirm → plan approval |
| **Phase 0** | Intent confirm before intake |

**Who approves**

| Artifact | Approver | Recorded in `meta.yaml` |
|----------|----------|-------------------------|
| `intent.md` (and `research.md` if split out) | Product owner | `sign_offs.intent` |
| `tech.md` | Engineer or tech lead | `sign_offs.tech` |
| `spec.md` | Product owner | `sign_offs.spec` |
| `plan.md` | Engineer or tech lead | `sign_offs.plan` |

Intake and clarify are confirmations by whoever is running the task, recorded in `phases`.

---

## 14. Verification checklist

### Playbook alignment

- [ ] Approvals and reopened approvals recorded in `meta.yaml`, with no git step for the user?
- [ ] A non-technical user can install, review and approve using only the README?
- [ ] SoT + Jira comment (or printed snippet) after approval, without blocking approval?
- [ ] Policy skills config + flagged concerns in spec?
- [ ] Investigate hook allows `investigation.md`, blocks `meta.yaml`, hook config and shell writes, and explains each block?
- [ ] Sign-offs record `approved_by` and `approved_at`?
- [ ] `plan.md` passes the handoff bar (§11)?
- [ ] Metrics in `plan.md`?
- [ ] Target `CLAUDE.md` / `AGENTS.md` read in clarify/investigate?

### Phase 0

- [ ] Skip path for validated tickets clear?
- [ ] Single `intent.md`, with `research.md` split out only for long research?

### Operations

- [ ] Lite eligibility rules match your Jira types/labels?
- [ ] Lite runs end to end without `clarify.md`, `tech.md` or `spec.md`?
- [ ] Loop-back invalidation rules acceptable, including edits to `intent.md` and `intake.md`?
- [ ] NFR + observability + rollout in spec template?

### Product / platform

- [ ] Plan-boundary still correct (no implement in v1)?
- [ ] Inbox pack handoff unchanged? (The separate email-to-work pack passes a ticket link or `intent.md` to Phase 1.)
- [ ] Install path for Cursor / Claude / Gemini?

---

## 15. Repository layout (updated)

```
aisdlc-delivery/
├── AISDLC-DELIVERY-PLAN.md
├── README.md
├── AGENTS.md
├── CONVENTIONS.md
├── install.sh                   # installs into a project for one host
├── connectors/README.md
├── hooks/
│   ├── README.md                # read-only rules, exit step, setup, limits
│   ├── investigate_guard.py     # the hook, and the command that ends read-only mode
│   └── claude.settings.json, cursor.hooks.json, gemini.settings.json
├── config/
│   ├── task.example.yaml
│   └── policies.example.yaml    # copy to policies.yaml; org policy skill names
├── artifacts/templates/
│   ├── intent.md
│   ├── research.md              # used only for long research
│   ├── intake.md … plan.md, web-design.md
└── skills/
    ├── sdlc-orchestrator/
    ├── sdlc-discover/             # optional phase 0
    ├── sdlc-web-design/
    └── sdlc-intake … sdlc-plan/
```

**After installation:** shared files go in the project's `.aisdlc/` folder, skills go in the host's skills folder, and tasks go in `artifacts/tasks/`. The project's own `README.md`, `AGENTS.md` and `CLAUDE.md` are not changed.

---

## 16. Future: build pack

implement → verify → review → harden; reads approved `plan.md` + `spec.md`.

---

## 17. Decisions

Decisions 1–6 settle the open questions from v1.2. Decision 7 was added in v1.5.

| # | Topic | Decision | Why |
|---|-------|----------|-----|
| 1 | **Folder convention** | `artifacts/tasks/<slug>/` | Clearer than `intent/<slug>/` for tasks with six or more files |
| 2 | **Phase 0 template** | Single `intent.md` with an optional `## Market & Competitor Context` section | Avoids two overlapping files; `research.md` is split out only above about 2 pages |
| 3 | **Lite trigger** | Agent suggests, human confirms | Keeps `meta.yaml` auditable without engineers having to remember the flag on small bugs |
| 4 | **Policy skills** | Explicit `config/policies.yaml` | Deterministic and auditable; discovery by naming convention could silently miss a policy |
| 5 | **SoT after sign-off** | Approved `spec.md` / `plan.md` wins over the ticket | Approved files are the agreed version; reopening the ticket triggers loop-back (§7) |
| 6 | **Jira write-back** | Optional: auto-post if MCP write is connected, otherwise print a copy-paste snippet | MCP permission issues cannot block plan approval in v1 |
| 7 | **Git** | Not needed by users; task files stay local | Users install the skills and review files; they do not work in git |

---

## Changelog

| Date | Change |
|------|--------|
| 2026-12-28 | v1.0 — initial plan-boundary doc |
| 2026-12-28 | v1.1 — Phase 0, playbook gaps (audit, sync, policy, hooks, metrics, target CLAUDE.md), Lite, loop-back, NFRs |
| 2026-12-28 | v1.2 — Lite skips clarify without blocking; tech gate aligned; loop-back covers intent, intake and plan; investigate hook rules and exit step; `meta.yaml` state and named approvers; plan handoff bar; policy config setup; defaults for open questions |
| 2026-12-28 | v1.3 — open questions settled (§17): single `intent.md`, human-confirmed Lite, non-blocking Jira write-back |
| 2026-12-28 | v1.4 — pack scaffolded; installer added; one command ends read-only mode on every host; hook blocks all other writes |
| 2026-12-28 | v1.5 — user-centred README; no git or terminal steps for users; investigation ends with a chat message; reopened approvals kept in `history` |
| 2026-12-31 | v1.6 — `sdlc-web-design` phase wired (skill, orchestrator, CONVENTIONS, config, README, install) |

---

**Next step:** Install into a pilot project and work through §14.