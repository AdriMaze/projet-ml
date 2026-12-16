# Machine Learning project (project-44)

Brief: `project-44/project-44.pdf`. Data: `project-44/project-44-files/`.

## Every time the user sends a message
1. The UserPromptSubmit hook pulls automatically. If it reports that the pull failed, tell the user and resolve it before changing anything.
2. Complete the task.
3. Commit the work and `git push`. The user has authorised this for this repository. Never force-push. If there is a conflict or a push fails, say so.

The Stop hook also commits and pushes any work left uncommitted (`Auto-save: ...`). It is a safety net: still commit finished work yourself with a clear message.

`ai_log/<git user name>.md` is filled in automatically by the hooks in `.claude/settings.json` (script: `.claude/hooks/ai_log.py`): do not add entries by hand. If the latest prompt is missing from the log, tell the user and add it.

The repository must stay private unless the user says otherwise.

## Project rules (from the brief)
- AI may help with code. AI must NOT write any part of the report, including its appendix.
- Never edit the data files by hand; combine them in code.
- Code uses relative paths only and must not install packages.
- Read `insee_code` as text (leading zeros).
- Do not impute information that does not exist for a person (e.g. salary of a retiree).
- Any preprocessing that uses `target` goes inside the resampling loop.
- Predict every person of the test set.
