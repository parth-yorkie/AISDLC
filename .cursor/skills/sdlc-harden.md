---
name: sdlc-harden
description: >-
  Phase 10 (optional): Security and permissions pass on the diff; emits harden.md.
  Use before merge for sensitive changes or when user requests hardening.
---

# SDLC harden (phase 10, optional)

**Reads:** diff, `spec.md`, `investigation.md`  
**Emits:** `harden.md`  
**Gate:** review complete (or user explicitly requests early harden on draft diff—note risk in artifact).

## Step 1 — Scope

Focus: authz, secrets, injection, SSRF, dependency risk, PII, supply chain.

Optional **security-review** subagent when user asks.

## Step 2 — Write artifact

Template: [harden.md](../../artifacts/templates/harden.md).

**Harden gate:** PASS | FAIL | DEFER with explicit follow-ups.

## Step 3 — Complete gate

`phases.harden: complete`.

## User summary

1. Harden result
2. Must-fix vs defer
3. Safe to merge when PASS and review complete