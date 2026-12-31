# Plan: {{title}}

<!-- An engineer who never saw the conversation must be able to build from this file alone. -->

## Goal and context

<!-- What to build, why, and the decisions already made. -->

**Background:** <!-- Link spec.md; link web-design.md when Full and not waived -->

## Web and technical design (Lite only)

<!-- Omit in Full when web-design.md exists. In Lite, one block: stack, a11y/perf/security, which technical design rows apply. -->

## Acceptance criteria

<!-- Copy from spec.md. In Lite, write 3–5 here. -->

| ID | Criterion |
|----|-----------|
| AC-1 | |

## Files to change

| File | Create / change / delete | What changes | Task |
|------|--------------------------|--------------|------|
| | | | T-1 |

## Tasks in order

| ID | Task | Depends on | Size | Done when |
|----|------|------------|------|-----------|
| T-1 | | None | S / M / L | |

## Test plan

| AC | Command or manual steps | Expected output |
|----|-------------------------|-----------------|
| AC-1 | | |

## Risks

| Risk | Mitigation or rollback step |
|------|-----------------------------|
| | |

## Rollout and rollback

1.

## Metrics

### Delivery

<!-- Full mode: delete the Lite row. Lite mode: keep only the Lite row. -->

| Metric | Target | How measured |
|--------|--------|--------------|
| Intake → spec sign-off | | `phases.intake.completed_at` → `sign_offs.spec.approved_at` |
| Spec sign-off → plan approval | | `sign_offs.spec.approved_at` → `sign_offs.plan.approved_at` |
| Spec edits after plan approval | 0 | `spec.md` entries in `history` in `meta.yaml` |
| Lite: intake → plan approval | | `phases.intake.completed_at` → `sign_offs.plan.approved_at` |

### Product

| Metric | Target | How measured |
|--------|--------|--------------|
| | | |

## Assumptions
