# AISDLC Delivery Pack

Turn a ticket or a rough idea into an approved `plan.md` that any engineer can build from.

Your AI assistant does the reading, asking and writing. You confirm each important step. The pack **stops at the plan**: it never writes product code.

Works with Claude Code, Cursor and Gemini CLI.

## How it works

| Step | What happens | File created | What you do |
|------|--------------|--------------|-------------|
| 0. Discover *(optional)* | Shape an idea that has no ticket yet | `intent.md` | Confirm the problem |
| 1. Intake | Copy the ticket word for word | `intake.md` | Confirm nothing is missing |
| 2. Clarify | Ask only questions that change the work | `clarify.md` | Answer them |
| 3. Investigate | Read the code without changing it | `investigation.md` | Review the impact, then end read-only mode |
| 4. Tech select | Confirm the stack and find blockers | `tech.md` | Confirm the stack |
| 5. Spec | Define scope, acceptance criteria and risks | `spec.md` | Product owner signs off |
| 6. Plan | List exact files, tasks and tests | `plan.md` | Engineer or tech lead approves |

**Small bug or chore?** Use **Lite mode**: Intake → Investigate → Plan. The assistant may suggest it, but you decide.

## Install

You need `python3` and a project to install into. From this folder, run:

```bash
./install.sh /path/to/your-project claude
```

Use `cursor` or `gemini` instead of `claude` if that is your tool. Run it once per tool if your team uses several.

This adds:

- `.aisdlc/`: shared rules, templates and settings
- The skills, in your tool's skills folder
- A hook that blocks code changes during Investigate

If your project already has a hook settings file, the installer leaves it alone and tells you what to merge.

Then:

1. **Restart your AI tool** so it finds the skills.
2. **Connect your tracker** (Jira, Linear or GitHub) if you want tickets loaded automatically. Otherwise, paste the ticket. See [connectors](connectors/README.md).
3. **Add company policies** *(optional)*: copy `.aisdlc/config/policies.example.yaml` to `.aisdlc/config/policies.yaml` and list them.

## Start your first task

Open your project in your AI tool and say one of these:

| You have | Say |
|----------|-----|
| A ticket | `Run sdlc-orchestrator for https://your-site.atlassian.net/browse/PROJ-123` |
| Ticket text only | `Run sdlc-orchestrator for this request:` and paste it |
| Just an idea | `Run sdlc-discover. I want to…` |
| A small fix | `Run sdlc-orchestrator in Lite mode for <ticket link>` |

The assistant stops whenever it needs you. Useful replies:

- `Confirmed, next phase`
- `Spec approved by Asha, Product Owner`
- `Plan approved by Sam, Tech Lead`
- `Scope changed: <what changed>`
- `Where are we on PROJ-123?`

Approvals need a name and role, because they are saved as the audit trail.

### Ending read-only mode

During Investigate the assistant cannot turn off its own write block. When you are happy with `investigation.md`, run this in your own terminal, from your project folder:

```bash
python3 .aisdlc/hooks/investigate_guard.py end PROJ-123
```

Then tell the assistant to continue.

## Where your work is saved

```
your-project/artifacts/tasks/PROJ-123/
  meta.yaml        progress and approvals
  intake.md … plan.md
  attachments/     not committed
```

Commit this folder, except attachments. After the plan is approved and committed, the assistant posts its link to the ticket, or gives you a comment to paste.

## Common questions

**Something changed after I approved it.** Say `Scope changed: …`. Affected steps are reopened and their approvals cleared. If the plan was already approved, a new ticket or `v2/` folder is used so the original stays intact.

**The assistant says a write was blocked.** Investigate is still active. Finish it and run the command above.

**The assistant cannot open my ticket.** Connect the tracker, or paste the description and comments.

**The skills do not appear.** Check that you ran the installer for the right tool, then restart it.

**How do I update the pack?** Run `./install.sh` again. Your `policies.yaml` and tasks are kept.

## What is in this repo

| Path | Purpose |
|------|---------|
| [skills/](skills/) | Instructions for each step |
| [artifacts/templates/](artifacts/templates/) | Blank version of each file |
| [CONVENTIONS.md](CONVENTIONS.md) | Rules every step follows |
| [AGENTS.md](AGENTS.md) | Entry point for AI agents |
| [hooks/](hooks/README.md) | Read-only protection and its limits |
| [config/](config/) | Task and policy examples |
| [AISDLC-DELIVERY-PLAN.md](AISDLC-DELIVERY-PLAN.md) | Design decisions behind the pack |
