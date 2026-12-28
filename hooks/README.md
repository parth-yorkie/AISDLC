# Investigate hook

Stops the assistant from changing files while `modes.investigate_read_only` is `true` in a task's `meta.yaml`. At all other times it does nothing.

## What it does

| Action | Result |
|--------|--------|
| Write the active task's `investigation.md` | Allowed |
| Write any other file, including `meta.yaml` and hook settings | Blocked |
| Run a known read-only command, such as `ls`, `rg`, `git log` or `cat` | Allowed |
| Run any other command, or redirect output to a file | Blocked |

Each block tells the assistant why and what to do next. Tests and builds are blocked too, because they can write files. The command list is `READ_COMMANDS` in [investigate_guard.py](investigate_guard.py).

## End read-only mode

Run this in your own terminal, from the project folder. The assistant cannot run it:

```bash
python3 .aisdlc/hooks/investigate_guard.py end <slug>
```

## Setup

`install.sh` does this for you. If the settings file already exists, merge the `hooks` section yourself:

| Tool | Copy from | Into |
|------|-----------|------|
| Claude Code | [claude.settings.json](claude.settings.json) | `.claude/settings.json` |
| Cursor | [cursor.hooks.json](cursor.hooks.json) | `.cursor/hooks.json` |
| Gemini CLI | [gemini.settings.json](gemini.settings.json) | `.gemini/settings.json` |

**Check it works:** during an investigation, ask the assistant to create `test.txt`. It should be blocked.

## Limits

- MCP tools are not checked. Disconnect any that can edit files, or require approval for them.
- If `python3` is missing, the hook cannot run and nothing is blocked.
- Open the project at its root folder, where `.aisdlc/` is.
- This prevents mistakes. It is not a security sandbox.
