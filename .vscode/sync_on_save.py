"""Syncs the report with GitHub every time it is saved. Started by VS Code (.vscode/tasks.json).

On each save: commit the report (that file only), pull if GitHub has something new, push.
The commit comes before the pull so that a conflict can never damage the saved text.
"""
import fcntl
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".claude" / "hooks"))
sys.dont_write_bytecode = True
from ai_log import ENV, busy, git, pull  # noqa: E402

DOC = "project-44/report.tex"
RETRY_SECONDS = 60  # after a failure, e.g. no internet


def remote(*args):
    """Run a git command that uses the network. Returns an error message, or None."""
    try:
        done = subprocess.run(["git", *args], cwd=ROOT, env=ENV, capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        return "GitHub did not answer in time."
    return done.stderr.strip()[:300] or "unknown error" if done.returncode else None


def count(commits):
    return int(git("rev-list", "--count", commits).stdout.strip() or 0)


def sync():
    """Returns (error or None, what was done)."""
    if busy():
        return "Not synced: a merge, rebase or conflict is in progress.", ""
    done = []
    if git("status", "--porcelain", "--", DOC).stdout:
        git("add", "--", DOC)
        commit = git("commit", "-m", f"Update {Path(DOC).name}", "--", DOC)
        if commit.returncode:
            return "Not committed. " + (commit.stderr or commit.stdout).strip()[:300], ""
        done.append("committed")
    error = remote("fetch")
    if error:
        return "Saved locally, not synced. " + error, ""
    if count("HEAD..@{u}"):
        error = pull()
        if error:
            return "Saved locally, not pushed. " + error, ""
        done.append("pulled")
    if count("@{u}..HEAD"):
        error = remote("push")
        if error:
            return "Saved locally, not pushed. " + error, ""
        done.append("pushed")
    return None, ", ".join(done) or "already up to date"


def notify(message):
    if sys.platform == "darwin":
        script = 'on run argv\ndisplay notification (item 1 of argv) with title "Report sync"\nend run'
        subprocess.run(["osascript", "-e", script, message], capture_output=True)


def modified():
    try:
        return (ROOT / DOC).stat().st_mtime_ns
    except FileNotFoundError:
        return None


def watch():
    lock = open(ROOT / ".git" / "sync_on_save.lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("Already running in another window.")
        return
    print(f"Watching {DOC}: every save is synced with GitHub.", flush=True)
    seen, last_error, retry_at = None, None, None
    while True:
        now = modified()
        if now is not None and (now != seen or retry_at and time.time() >= retry_at):
            time.sleep(1)  # let the editor finish writing
            seen = modified()  # read before syncing: a save made during the sync triggers another one
            error, done = sync()
            print(f"{datetime.now():%H:%M:%S} {error or done}", flush=True)
            if error and error != last_error:
                notify(error)
            last_error, retry_at = error, time.time() + RETRY_SECONDS if error else None
        time.sleep(1)


if __name__ == "__main__":
    try:
        watch()
    except KeyboardInterrupt:
        pass
