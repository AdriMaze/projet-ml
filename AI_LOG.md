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
