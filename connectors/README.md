# Connectors (MCP and host integrations)

Skills **detect capabilities** at runtime: try tracker/git MCP tools first; if none respond, ask the user to connect or paste exports.

## Jira / Atlassian

**Used by:** `sdlc-intake`

| Capability | Typical MCP / tool |
|------------|-------------------|
| Issue fields | Summary, description, status, assignee, priority, labels |
| Comments | Full thread, author, timestamps |
| Attachments | List + download to `artifacts/tasks/<slug>/attachments/` |

**Match hints:** `atlassian.net`, `/browse/PROJ-123`, issue keys `^[A-Z][A-Z0-9]+-\d+$`

If Jira MCP is unavailable:

1. Say clearly: **Connect Jira MCP** (or Atlassian) and retry.
2. Or user pastes: description, comments (export), and attachment links → still write `intake.md` with a **Source: manual paste** note.

## Linear

Same pattern: issue URL, comments, attachments. Filter `linear.app` links.

## GitHub / GitLab

Issue or PR URL → title, body, comments, linked files. Use host `gh` CLI or forge MCP when present.

## Local repository

**Used by:** investigate, tech-select, implement

- `repo_root` in `meta.yaml` defaults to workspace root unless user sets another path.
- Read-only until `sdlc-implement`.

## Warning text (standard)

When a required connector is missing for live fetch:

> Connect **{service}** (MCP or host integration) to load this ticket automatically, or paste the ticket description and comments here.

Do **not** invent ticket content.