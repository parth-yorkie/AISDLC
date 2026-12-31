# AISDLC: Give your AI assistant an idea

Give your AI assistant a ticket or an idea. It asks the right questions, studies the project and writes a clear plan. **You review each step, and nothing moves forward without your OK.**

You don't need to write code or use git. The assistant never changes your project's code; it stops when the plan is approved.

## 1. Install (once per project)

You need Claude Code, Cursor or Gemini CLI, and Python 3 on your computer.

1. Download this folder and unzip it if needed.
2. Open **your project** in your AI tool.
3. Send this message, with the real folder location and your tool's name:

   > Install the AISDLC pack from `/Users/me/Downloads/AISDLC` into this project for Claude. Use its install.sh.

4. Approve the install if asked, then restart your AI tool.

To load tickets from a link, connect Jira, Linear or GitHub in your AI tool. You can also just paste the ticket text.

## 2. Start

| You have | Say |
|----------|-----|
| A ticket link | `Run AISDLC for https://your-site.atlassian.net/browse/PROJ-123` |
| Ticket text | `Run AISDLC for this request:` then paste it |
| Only an idea | `Run AISDLC discover. I want to…` |
| A small fix | `Run AISDLC in Lite mode for` then the link or text |

**Lite mode** is a shorter route for small, low-risk fixes. It has three steps: Intake, Investigation and Plan.

## 3. Review each step

After each step the assistant gives you a short summary and a file. Open the file, or say `Show it to me here`.

| Step | File | Check that | If it looks right, say |
|------|------|-----------|------------------------|
| **Intake** | `intake.md` | Your request is copied correctly and nothing is missing | `Intake confirmed` |
| **Clarify** | `clarify.md` | Your answers are recorded correctly | `Clarify confirmed` |
| **Investigation** | `investigation.md` | The affected areas, and what must not break, make sense | `End investigation` |
| **Technology** | `tech.md` | The tools are right and nothing is blocking the work | `Tech approved by Sam, Tech Lead` |
| **Spec** | `spec.md` | It describes what you want, what is excluded and how success is checked | `Spec approved by Asha, Product Owner` |
| **Web design** | `web-design.md` | Language, accessibility, speed, security, and technical design (data, APIs, URLs) are clear | `Web design approved by Sam, Tech Lead` |
| **Plan** | `plan.md` | The tasks, tests and risks are clear enough to hand over | `Plan approved by Sam, Tech Lead` |

In **Lite mode**, the web design step is usually skipped or folded into `plan.md`.

If you started from an idea, you first review `intent.md`. Say `Intent approved by Asha, Product Owner`.

Use the real approver's name and role. Technology and Plan should be checked by an engineer or tech lead.

**Something wrong?** Say what to change, for example: `The deadline is 15 March, not 15 May`. The assistant updates the file and asks you to review it again.

## 4. Use the plan

Your files are saved in your project folder:

```
artifacts/tasks/PROJ-123/
```

Share `plan.md` with whoever will build it. It is written so they can start without reading the whole conversation. If your tracker is connected, the assistant also adds a short comment to the ticket; otherwise it gives you one to paste.

Nothing is uploaded to git. Keep a copy of this folder if you need a backup.

## Useful things to say

| When you want to | Say |
|------------------|-----|
| See progress | `Where are we on PROJ-123?` |
| Continue another day | `Continue AISDLC for PROJ-123` |
| Change the request | `Scope changed:` then what changed |
| Understand something | `Explain this in simple words` |

If the request changes, the assistant reopens the affected steps so you can review them again. An already approved plan is kept, and the change becomes a new version.

## Help

#### 1. The assistant doesn't recognise AISDLC.
Restart your AI tool. If that doesn't help, install again and check the tool name.

#### 2. It can't open my ticket.
Connect your tracker, or paste the ticket text and comments.

#### 3. It says a change was blocked.
This protects your project during Investigation. Review `investigation.md`, then send `End investigation` as a message on its own.

#### 4. "End investigation" didn't work.
Include the task name: `End investigation PROJ-123`. If it still doesn't work, see [ending it manually](hooks/README.md#end-read-only-mode).

#### 5. My company has security or brand rules.
Tell the assistant: `Add our policies to AISDLC`, and give it the files. It will check each spec against them.

#### 6. I want the latest version.
Download it and repeat the install step. Your tasks and policies are kept.

---

Maintaining this pack? See [CONVENTIONS.md](CONVENTIONS.md), [hooks](hooks/README.md), the [delivery plan](AISDLC-DELIVERY-PLAN.md), and the [web design phase plan](AISDLC-WEB-DESIGN-PLAN.md).
