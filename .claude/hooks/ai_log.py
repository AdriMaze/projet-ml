"""Claude Code hook: keeps the AI log up to date and saves the work automatically.

UserPromptSubmit: pulls the latest version, then writes the prompt to the log.
Stop: adds the model and the start of the reply, then commits any remaining work, commits the log, and pushes.
"""
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAX_REPLY = 700
MAX_FILE_MB = 50  # GitHub refuses files over 100 MB, which would block every later push
SECRET = re.compile(r"(^|/)(\.env(\..+)?|credentials\.json|settings\.local\.json|id_rsa|id_ed25519|.+\.pem)$")
ENV = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, env=ENV, capture_output=True, text=True)


def log_name():
    """One log per person, so that two people working at once never mix their entries."""
    who = re.sub(r"[^\w-]+", "_", git("config", "user.name").stdout.strip()) or "unknown"
    return f"ai_log/{who}.md"


def clean(text):
    """Remove editor context, e-mail addresses and common kinds of access token."""
    text = re.sub(r"<(ide_\w+|system-reminder)>.*?</\1>", "", text, flags=re.S)
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[email removed]", text)
    text = re.sub(r"\b(gh[pousr]_|github_pat_|sk-|hf_)[\w-]{10,}", "[token removed]", text)
    return text.strip()


def quote(text):
    return "\n".join(("> " + line).rstrip() for line in text.splitlines())


def append(text):
    path = ROOT / log_name()
    path.parent.mkdir(exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(text)


def pending_file(event):
    folder = ROOT / git("rev-parse", "--git-dir").stdout.strip()
    session = re.sub(r"\W", "", event.get("session_id", "")) or "none"
    return folder / f"ai_log_pending_{session}"


def model_used(event):
    model = "unknown"
    try:
        with open(event["transcript_path"], encoding="utf-8") as f:
            for line in f:
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue
                if entry.get("type") == "assistant" and not entry.get("isSidechain"):
                    name = entry.get("message", {}).get("model", "")
                    if name and not name.startswith("<"):
                        model = name
    except (KeyError, OSError):
        pass
    return model


def on_prompt(event):
    prompt = clean(event.get("prompt", ""))
    if not prompt or prompt.startswith("<task-notification"):
        return
    error = pull()
    who = git("config", "user.name").stdout.strip() or "unknown"
    append(f"\n### {datetime.now():%Y-%m-%d %H:%M} - {who}\n\n**Prompt:**\n\n{quote(prompt)}\n")
    pending_file(event).write_text(" ".join(prompt.split())[:60], encoding="utf-8")
    return error


def on_stop(event):
    pending = pending_file(event)
    title = pending.read_text(encoding="utf-8") if pending.exists() else ""
    if pending.exists():
        reply = clean(event.get("last_assistant_message") or "")
        if len(reply) > MAX_REPLY:
            reply = reply[:MAX_REPLY].rstrip() + " [...]"
        append(f"\n**Tool / model:** Claude Code, `{model_used(event)}`\n\n"
               f"**Reply (start):**\n\n{quote(reply)}\n")
        pending.unlink()
    if busy():
        return "Nothing was committed or pushed: a merge, rebase or conflict is in progress."
    errors = [commit_work(title), publish()]
    return " ".join(e for e in errors if e) or None


def pull():
    """Fetch and rebase, keeping uncommitted changes. Returns a warning, or None."""
    if busy():
        return "Not pulled: a merge, rebase or conflict is in progress."
    try:
        fetched = subprocess.run(["git", "fetch"], cwd=ROOT, env=ENV, capture_output=True, text=True, timeout=25)
    except subprocess.TimeoutExpired:
        return "Not pulled: GitHub did not answer in time."
    if fetched.returncode:
        return "Not pulled. " + fetched.stderr.strip()[:300]
    rebased = git("rebase", "--autostash", "@{u}")
    if rebased.returncode:
        git("rebase", "--abort")
        return "Not pulled: the rebase onto GitHub's version failed, probably a conflict. Your commits are intact."
    if busy():
        return "Pulled, but uncommitted changes conflict with the new version. They are also kept in `git stash`."
    return None


def busy():
    """True during a merge or rebase, when committing could save conflict markers."""
    folder = ROOT / git("rev-parse", "--git-dir").stdout.strip()
    names = ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge", "rebase-apply")
    return any((folder / n).exists() for n in names) or bool(git("ls-files", "-u").stdout)


def commit_work(title):
    """Commit every change except the log. Returns a warning, or None."""
    not_log = f":(exclude){log_name()}"
    added = git("add", "-A", "--", ".", not_log)
    if added.returncode:
        return "Work not committed. " + added.stderr.strip()[:300]
    skipped = []
    for name in git("diff", "--cached", "--name-only", "--no-renames", "--diff-filter=d", "-z").stdout.split("\0"):
        path = ROOT / name
        if name and (SECRET.search(name) or path.is_file() and path.stat().st_size > MAX_FILE_MB * 1024**2):
            git("reset", "-q", "--", name)
            skipped.append(name)
    if git("diff", "--cached", "--quiet", "--", ".", not_log).returncode:
        done = git("commit", "-m", f"Auto-save: {title or 'work in progress'}")
        if done.returncode:
            return "Work not committed. " + (done.stderr or done.stdout).strip()[:300]
    if skipped:
        return "Not committed (too large or may contain secrets): " + ", ".join(skipped)
    return None


def publish():
    """Commit the log alone and push. Returns an error message, or None."""
    log = log_name()
    if git("status", "--porcelain", "--", log).stdout:
        git("add", "--", log)
        done = git("commit", "-m", "Update AI log", "--", log)
        if done.returncode:
            return "AI log: commit failed. " + (done.stderr or done.stdout).strip()[:300]
    if git("push").returncode == 0:
        return None
    error = pull()
    if error:
        return "Saved locally but not pushed. " + error
    pushed = git("push")
    if pushed.returncode:
        return "Saved locally but not pushed. " + pushed.stderr.strip()[:300]
    return None


if __name__ == "__main__":
    name = None
    try:
        event = json.load(sys.stdin)
        name = event.get("hook_event_name")
        error = on_prompt(event) if name == "UserPromptSubmit" else on_stop(event) if name == "Stop" else None
    except Exception as exc:  # never block the conversation because of the log
        error = f"AI log hook error: {exc}"
    if error:
        output = {"systemMessage": error}
        if name == "UserPromptSubmit":  # tell Claude too, not only the user
            output["hookSpecificOutput"] = {"hookEventName": name, "additionalContext": error}
        print(json.dumps(output))
