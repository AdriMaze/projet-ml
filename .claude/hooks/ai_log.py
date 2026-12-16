"""Claude Code hook: keeps the AI log up to date and saves the work automatically.

UserPromptSubmit: pulls the latest version, then writes the prompt to the log.
--merge (called by git): merges two versions of the log entry by entry.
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
LOG = "AI_LOG.md"
MARKER = "## Automatic entries\n"  # the hooks only write below this line
MAX_REPLY = 700
MAX_FILE_MB = 50  # GitHub refuses files over 100 MB, which would block every later push
SECRET = re.compile(r"(^|/)(\.env(\..+)?|credentials\.json|settings\.local\.json|id_rsa|id_ed25519|.+\.pem)$")
ENV = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, env=ENV, capture_output=True, text=True)


def clean(text):
    """Remove editor context, e-mail addresses and common kinds of access token."""
    text = re.sub(r"<(ide_\w+|system-reminder)>.*?</\1>", "", text, flags=re.S)
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[email removed]", text)
    text = re.sub(r"\b(gh[pousr]_|github_pat_|sk-|hf_)[\w-]{10,}", "[token removed]", text)
    return text.strip()


def quote(text):
    return "\n".join(("> " + line).rstrip() for line in text.splitlines())


def write_entry(text):
    with (ROOT / LOG).open("a", encoding="utf-8") as f:
        f.write(text)


def write_reply(heading, text):
    """Add the reply under its own prompt, even if someone else's entry was merged after it."""
    path = ROOT / LOG
    head, entries = split_log(path.read_text(encoding="utf-8"))
    for i in reversed(range(len(entries))):
        if heading and entries[i].startswith(heading + "\n") and "\n**Tool / model:**" not in entries[i]:
            entries[i] = entries[i].rstrip("\n") + "\n" + text
            path.write_text(join_log(head, entries), encoding="utf-8")
            return
    write_entry(text)


def split_log(text):
    """Return the top of the file and the list of entries. Quoted lines start with ">", so "### " is always a heading."""
    head, marker, rest = text.partition(MARKER)
    parts = re.split(r"^(?=### )", rest, flags=re.M)
    return head + marker, [e.strip("\n") + "\n" for e in parts if e.strip()]


def join_log(head, entries):
    return head + "".join("\n" + e for e in entries)


def keyed(entries):
    """Identify each entry by its heading and prompt: the reply may be added later."""
    out = {}
    for e in entries:
        key = e.split("\n**Tool / model:**")[0].strip()
        n = 0
        while (key, n) in out:
            n += 1
        out[key, n] = e
    return out


def merge(base_file, ours_file, theirs_file):
    """Git merge driver: keep the entries of both sides whole, in order of date. Returns 1 on conflict."""
    (h0, e0), (h1, e1), (h2, e2) = (split_log(Path(f).read_text(encoding="utf-8")) for f in (base_file, ours_file, theirs_file))
    if h1 != h2 and h0 not in (h1, h2):
        return 1  # both sides rewrote the top of the file: a person must choose
    base, ours, theirs = keyed(e0), keyed(e1), keyed(e2)
    merged = []
    for k in list(ours) + [k for k in theirs if k not in ours]:
        if k in base and (k not in ours or k not in theirs):
            continue  # removed on one side
        merged.append(max(ours.get(k, ""), theirs.get(k, ""), key=len))  # the longer one has the reply
    merged.sort(key=lambda e: e[4:20])  # "### 2026-01-31 14:05 - name"; the sort keeps ties in order
    Path(ours_file).write_text(join_log(h2 if h1 == h0 else h1, merged), encoding="utf-8")
    return 0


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
    heading = f"### {datetime.now():%Y-%m-%d %H:%M} - {who}"
    write_entry(f"\n{heading}\n\n**Prompt:**\n\n{quote(prompt)}\n")
    pending_file(event).write_text(heading + "\n" + " ".join(prompt.split())[:60], encoding="utf-8")
    return error


def on_stop(event):
    pending = pending_file(event)
    heading, _, title = (pending.read_text(encoding="utf-8") if pending.exists() else "").rpartition("\n")
    if pending.exists():
        reply = clean(event.get("last_assistant_message") or "")
        if len(reply) > MAX_REPLY:
            reply = reply[:MAX_REPLY].rstrip() + " [...]"
        write_reply(heading, f"\n**Tool / model:** Claude Code, `{model_used(event)}`\n\n"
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
    not_log = f":(exclude){LOG}"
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
    if git("status", "--porcelain", "--", LOG).stdout:
        git("add", "--", LOG)
        done = git("commit", "-m", "Update AI log", "--", LOG)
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
    if sys.argv[1:2] == ["--merge"]:
        sys.exit(merge(*sys.argv[2:5]))
    name = None
    try:
        event = json.load(sys.stdin)
        # .gitattributes names this merge method, but each copy of the repository must be told how to run it.
        git("config", "merge.ailog.driver", f'"{sys.executable}" .claude/hooks/ai_log.py --merge %O %A %B')
        name = event.get("hook_event_name")
        error = on_prompt(event) if name == "UserPromptSubmit" else on_stop(event) if name == "Stop" else None
    except Exception as exc:  # never block the conversation because of the log
        error = f"AI log hook error: {exc}"
    if error:
        output = {"systemMessage": error}
        if name == "UserPromptSubmit":  # tell Claude too, not only the user
            output["hookSpecificOutput"] = {"hookEventName": name, "additionalContext": error}
        print(json.dumps(output))
