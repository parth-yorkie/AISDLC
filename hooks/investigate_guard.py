#!/usr/bin/env python3
"""Keep the project read-only while an AISDLC investigation is active.

As a hook:  investigate_guard.py [cursor]     (tool call as JSON on stdin)
For people: investigate_guard.py end <slug>   (ends read-only mode)
"""
import json
import re
import shlex
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # <project>/.aisdlc/hooks/<this file>
TASKS = ROOT / "artifacts" / "tasks"
FLAG = re.compile(r"^(\s*investigate_read_only:\s*)true\b", re.M | re.I)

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


def check(tasks):
    """Return why the tool call is blocked, or None to allow it."""
    names = ", ".join(str(t.relative_to(TASKS)) for t in tasks)
    how = (
        f"Read-only investigation is active for {names}. Finish investigation.md, then ask the "
        "user to run this in their own terminal: "
        f"python3 .aisdlc/hooks/investigate_guard.py end {tasks[0].relative_to(TASKS)}"
    )
    try:
        call = json.load(sys.stdin)
        tool_input = call["tool_input"]
        if call["tool_name"] in SHELL_TOOLS:
            if shell_allowed(tool_input["command"]):
                return None
            return f"Blocked: this command is not on the read-only list in hooks/README.md. {how}"
        if write_allowed(tool_input, call.get("cwd") or ROOT, tasks):
            return None
        return f"Blocked: only investigation.md may be written. {how}"
    except (ValueError, KeyError, TypeError, AttributeError):
        return f"Blocked: the guard could not read this tool call. {how}"


def end(slug):
    for task in active_tasks():
        if str(task.relative_to(TASKS)) == slug:
            meta = task / "meta.yaml"
            meta.write_text(FLAG.sub(r"\1false", meta.read_text("utf-8")), "utf-8")
            print(f"Read-only mode ended for {slug}. Tell your assistant to continue.")
            return 0
    print(f"No active investigation found for '{slug}'.", file=sys.stderr)
    return 1


def main(args):
    if args[:1] == ["end"]:
        if len(args) != 2:
            print("Usage: investigate_guard.py end <slug>", file=sys.stderr)
            return 1
        return end(args[1])

    tasks = active_tasks()
    reason = check(tasks) if tasks else None
    if args[:1] == ["cursor"]:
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
