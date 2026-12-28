---
name: sdlc-discover
description: Optional AISDLC phase 0. Shapes an idea into intent.md before a ticket exists. Use when the user has a new product or feature idea, no ticket, or asks for early research (also called sdlc-research).
---

# SDLC discover (phase 0)

**Output:** `intent.md` · **Gate:** product owner approves the problem framing

Read `.aisdlc/CONVENTIONS.md` first. Skip this phase if the user has a validated ticket.

1. Create the task folder and `meta.yaml`. Add `discover` under `phases` and set it as `current_phase`.
2. Ask in small batches: what the problem is, who has it, what better looks like, what is out of scope, and how success is measured.
3. Research the market only if it helps. Cite sources; mark anything unsourced as an assumption.
4. Write `intent.md` from the template. Describe outcomes, not solutions. Move research into `research.md` only if it exceeds about two pages, and leave a short summary with a link.
5. Ask the product owner to approve the framing. Record `sign_offs.intent` and complete the phase.
6. Offer to create a ticket, or let the user create one. If the folder needs the new ticket key, rename it before continuing. If there will be no ticket, set `source_of_truth.requirements: repo`.

**Next:** `sdlc-intake` in the same task folder.
