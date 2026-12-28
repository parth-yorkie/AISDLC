#!/usr/bin/env python3
"""Keep the project read-only while an AISDLC investigation is active.

As a hook:  investigate_guard.py [cursor]     (tool call or user message as JSON on stdin)
By hand:    investigate_guard.py end <slug>   (ends read-only mode)

A user message that says only "End investigation" or "End investigation <slug>"
also ends read-only mode. The assistant cannot send one.
"""
import json
import re
import shlex
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # <project>/.aisdlc/hooks/<this file>
TASKS = ROOT / "artifacts" / "tasks"
FLAG = re.compile(r"^(\s*investigate_read_only:\s*)true\b", re.M | re.I)

# The whole message must match, so quoted or reported text cannot trigger it.
END_PHRASE = re.compile(r"end investigation(?:\s+(\S+?))?[.!]?", re.I)
IDE_CONTEXT = re.compile(r"<(ide_\w+)\b[^>]*>.*?</\1>", re.S)

SHELL_TOOLS = {"Bash", "PowerShell", "Shell", "run_shell_command"}
PATH_FIELDS = ("file_path", "path", "target_file", "notebook_path")

READ_COMMANDS = {
    "basename", "cat", "cd", "cmp", "cut", "diff", "dirname", "du", "echo", "find",
    "git", "grep", "head", "jq", "ls", "nl", "pwd", "realpath", "rg", "stat",
    "tail", "tr", "wc", "which",
}
GIT_READS = {
    "blame", "cat-file", "describe", "diff", "grep", "log", "ls-files", "ls-tree",
    "rev-parse", "shortlog", "show", "status",
}
# Options that make otherwise read-only commands write files or run programs.
UNSAFE_OPTIONS = {
    "find": re.compile(r"-(exec|ok|delete|fprint|fls)"),
    "rg": re.compile(r"--(pre|hostname-bin)"),
    "git": re.compile(r"--(ou|op|ext|textc)"),
}


def active_tasks():
    return [m.parent for m in TASKS.rglob("meta.yaml") if FLAG.search(m.read_text("utf-8"))]


def write_allowed(tool_input, cwd, tasks):
    paths = [tool_input[f] for f in PATH_FIELDS if isinstance(tool_input.get(f), str)]
    allowed = {task.resolve() / "investigation.md" for task in tasks}
    return bool(paths) and all((Path(cwd) / p).resolve() in allowed for p in paths)


def segment_allowed(words):
    if not words or words[0] not in READ_COMMANDS:
        return False
    name, args = words[0], words[1:]
    unsafe = UNSAFE_OPTIONS.get(name)
    # Braces can expand into a hidden option, such as -{delete,print}.
    if unsafe and any(unsafe.match(a) or "{" in a for a in args):
        return False
    if name == "git":
        if args[:1] == ["-C"]:
            args = args[2:]
        if not args or args[0] not in GIT_READS:
            return False
        if args[0] == "grep" and any(re.match(r"-[^-]*O", a) for a in args):
            return False  # opens matches in a pager program
    return True


def shell_allowed(command):
    command = re.sub(r"(?<!\S)(2>&1|[12]?>\s?/dev/null)(?=\s|$|[|;&])", " ", command.strip())
    if re.search(r"[\n\r`]|\$[({']", command):
        return False
    lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
    lexer.commenters = ""
    try:
        words = list(lexer)
    except ValueError:
        return False
    segments = [[]]
    for word in words:
        if word in {"|", "||", "&&", ";"}:
            segments.append([])
        elif word and set(word) <= set("();<>|&"):
            return False
        else:
            segments[-1].append(word)
    return all(segment_allowed(s) for s in segments)


def check(call, tasks):
    """Return why the tool call is blocked, or None to allow it."""
    names = ", ".join(str(t.relative_to(TASKS)) for t in tasks)
    how = (
        f"Read-only investigation is active for {names}. Finish investigation.md, then ask the "
        f"user to review it and send this message on its own: End investigation {tasks[0].relative_to(TASKS)}"
    )
    try:
        tool_input = call["tool_input"]
        if call["tool_name"] in SHELL_TOOLS:
            if shell_allowed(tool_input["command"]):
                return None
            return f"Blocked: this command is not on the read-only list in hooks/README.md. {how}"
        if write_allowed(tool_input, call.get("cwd") or ROOT, tasks):
            return None
        return f"Blocked: only investigation.md may be written. {how}"
    except (KeyError, TypeError, AttributeError):
        return f"Blocked: the guard could not read this tool call. {how}"


def end(slug):
    """End one investigation. Without a slug, end it only if a single one is active."""
    tasks = active_tasks()
    if slug:
        tasks = [t for t in tasks if str(t.relative_to(TASKS)).lower() == slug.lower()]
    if len(tasks) != 1:
        return False
    meta = tasks[0] / "meta.yaml"
    meta.write_text(FLAG.sub(r"\1false", meta.read_text("utf-8")), "utf-8")
    return True


def main(args):
    if args[:1] == ["end"]:
        if len(args) != 2:
            print("Usage: investigate_guard.py end <slug>", file=sys.stderr)
            return 1
        if end(args[1]):
            print(f"Read-only mode ended for {args[1]}. Tell your assistant to continue.")
            return 0
        print(f"No active investigation found for '{args[1]}'.", file=sys.stderr)
        return 1

    cursor = args[:1] == ["cursor"]
    try:
        call = json.load(sys.stdin)
    except ValueError:
        call = None

    if isinstance(call, dict) and "tool_name" not in call and isinstance(call.get("prompt"), str):
        message = END_PHRASE.fullmatch(IDE_CONTEXT.sub("", call["prompt"]).strip())
        if message:
            end(message[1])
        if cursor:
            print(json.dumps({"continue": True}))
        return 0

    tasks = active_tasks()
    reason = check(call, tasks) if tasks else None
    if cursor:
        reply = {"permission": "allow"}
        if reason:
            reply = {"permission": "deny", "user_message": reason, "agent_message": reason}
        print(json.dumps(reply))
        return 0
    if reason:
        print(reason, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
