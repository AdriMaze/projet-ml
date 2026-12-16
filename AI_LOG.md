# AI usage log

Raw record of AI use, kept as source material for the appendix of the report (which the group writes itself).
Each group member should also add their uses of other AI tools.

- **Tool:** Claude Code (VS Code extension)
- **Subscription plan:** Adriel: Claude Pro (paid)

## 2026-12-16 - Adriel - Claude Opus 5.5 (`claude-opus-5-5`)

### 1. Understanding the brief
**Prompt:** "read the pdf and explain the task to me because it's highly unclear"

**Done:** Read the PDF, computed basic statistics on the learning set (table sizes, distribution of `target`, correlation with salary), and explained the task, data, rules, deliverables and grading. No project code written.

### 2. How to keep the log
**Prompt:** "in order to keep the log, isn't it better to create a git reposirtory?"

**Done:** Recommended a git repository for code history plus this file for prompts. No files changed.

### 3. Repository and logging setup
**Prompt:** "okay, do that
1) keep the logs of this chat updates everytime we talk
2) create the repository
3) everytime i talk to you, complete the task, record in the log, and pull / push in the repository
starting from the first message on this conversation"

**Done:** Created the git repository and a private GitHub remote, `.gitignore`, this log, and `CLAUDE.md` with the standing instructions. No modelling code written.

### 4. Automatic log
**Prompt:** "I have the Pro plan
i will add the group member after thay
is that not possible to make the AI log so that it's an automatic mech to update the log?"

**Done:** Recorded the plan. Added Claude Code hooks that log each prompt, the model and the start of the reply, then commit and push this file. Tested on a throwaway copy.

## Automatic entries

### 2026-12-16 14:12 - AdriMaze

**Prompt:**

> do you have the hook for the AI log?

**Tool / model:** Claude Code, `claude-opus-5-5`

**Reply (start):**

> Yes, the hook is set up, and your question was just logged in [AI_LOG.md](AI_LOG.md) automatically.
>
> It's configured in [.claude/settings.json](.claude/settings.json), and the script is [.claude/hooks/ai_log.py](.claude/hooks/ai_log.py). It runs twice per message:
> - **When you send a message:** it logs the date, your git username and your prompt, with email addresses and common access tokens removed.
> - **When I finish replying:** it adds the model and the first 700 characters of my reply, then commits and pushes the log.
>
> This is the first message it has logged outside the test copy. The second step only runs once this reply ends, so I can't confirm it yet. To check, look for a "Tool / model [...]

### 2026-12-16 14:14 - AdriMaze

**Prompt:**

> but does it also add the takss i ask you whathever?

**Tool / model:** Claude Code, `claude-opus-5-5`

**Reply (start):**

> Yes, every message you send me here is logged word for word, whether it's a task or a question. The second step works too: my last reply was added to the log, committed and pushed.
>
> **For tasks, it doesn't list exactly what I did.** It saves your request and only the first 700 characters of my final reply, so details further down are cut off. The code changes themselves are in the git history, because I commit and push them after each task.
>
> To make the log clearer, I'll start my reply to each task with a short summary of what I did, so it fits in the part that's saved.
>
> Two small exceptions:
> - If you interrupt me before I finish, your prompt is logged but my reply may be missing.
> - Images y [...]

### 2026-12-16 14:15 - AdriMaze

**Prompt:**

> does it also apply the task, and pull / push automatically?

**Tool / model:** Claude Code, `claude-opus-5-5`

**Reply (start):**

> Yes. When you ask for a task, I pull the latest version, do the work, then commit and push it, without you having to ask. Two different mechanisms handle this:
>
> | What | Who does it | How reliable |
> |---|---|---|
> | Committing and pushing the AI log | The hook script | Automatic after each completed reply |
> | Pulling, doing the task, committing and pushing the work | Me, following [CLAUDE.md](CLAUDE.md) | Standing instructions I follow, but not enforced by a script |
>
> So if I ever forgot to push your work, the hook wouldn't commit it for you, because it only commits the log. You can check with `git status`: it should show no uncommitted files and say the branch is up to date with `origin/main [...]

### 2026-12-16 14:16 - AdriMaze

**Prompt:**

> i want the comit as well in the hook

**Tool / model:** Claude Code, `claude-opus-5-5`

**Reply (start):**

> The hook now commits your work as well as the log. After each completed reply, it commits any uncommitted changes, then commits the log and pushes both. I tested it on a throwaway copy, and the change is committed and pushed.
>
> - **Commit messages:** I'll still commit finished work myself with a clear message. The hook catches anything left over and names it after your request, for example `Auto-save: make a model`.
> - **Your own edits are included:** it commits every change in the project folder, including files you're halfway through editing.
> - **What it skips:** it won't commit files over 50 MB, because GitHub refuses files over 100 MB and that would block later pushes. It also skips files [...]
