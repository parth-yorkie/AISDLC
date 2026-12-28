# Connectors

Connect your tracker to your AI tool with its MCP server or command-line tool. Without one, paste the ticket.

| Tracker | Recognise it by | Load with |
|---------|-----------------|-----------|
| Jira | `atlassian.net/browse/PROJ-123` | Atlassian MCP |
| Linear | `linear.app/.../issue/ABC-123` | Linear MCP |
| GitHub | `github.com/.../issues/123` | GitHub MCP or `gh` |

## Agent rules

**Reading:** load the title, description, all comments, status, priority, labels and attachment list. Follow pagination to the end. Save attachments to the task's `attachments/` folder when possible.

**If loading fails,** say this and wait. Never invent ticket content:

> I could not load this ticket. Connect {service}, or paste the description and comments here.

**Writing:** after the plan is approved, post this comment and attach `plan.md` if the tool supports it. If posting is unavailable or fails, give the user the comment to paste and ask them to attach `plan.md`:

> Implementation plan approved by {name}, {role}. Summary: {one or two sentences}. Full plan: plan.md
