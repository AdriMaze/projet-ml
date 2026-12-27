# AI usage log

Raw record of AI use, kept as source material for the appendix of the report (which the group writes itself).
Filled in automatically by the hooks in `.claude/settings.json`.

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

### 2026-12-16 14:16 - AdriMaze

**Prompt:**

> apply in the hook

**Tool / model:** Claude Code, `claude-opus-5-5`

**Reply (start):**

> The hook now pulls the latest version from GitHub every time you send a message, before I start working. Everything is pushed, and I tested it with two throwaway copies acting as two group members.
>
> **The full cycle is now automatic:**
> 1. **You send a message:** the hook pulls, then logs your prompt.
> 2. **I do the task.**
> 3. **I finish replying:** the hook logs my reply, commits any remaining work and pushes.
>
> **If the pull fails** (no internet, or a conflict), both you and I get a warning, and your files and commits are kept. I'll sort it out with you before changing anything.
>
> **The log is now one file per person.** In testing, when two people used Claude at the same time, their entries go [...]

### 2026-12-16 14:20 - AdriMaze

**Prompt:**

> okay now start by doing all the data vizualisation, statistics, it must be very complete and in a separate file

### 2026-12-16 14:21 - AdriMaze

**Prompt:**

> also, add detailed explanations in the code as comments (in the notebook) for how it works

**Tool / model:** Claude Code, `claude-opus-5-5`

**Reply (start):**

> The full data analysis is in its own notebook, [project-44/eda.ipynb](project-44/eda.ipynb): 45 code cells and 50 figures, plus tables. Every cell has run and the results are saved in it, so you can read it without running anything. Comments in the code explain how each step works and why. It's pushed to GitHub.
>
> **It covers:** missing values, consistency checks, the target, every group of variables (persons, jobs, retirees, sport clubs, geography), statistical tests, links between variables, interactions, learning set vs test set, and extreme values.
>
> **What matters most for the model:**
> - **The target is very skewed.** The 1% highest values make up 32% of the variance, so they will weigh h [...]

### 2026-12-16 14:27 - AdriMaze

**Prompt:**

> so now did you automatically updated the log, commited, pulled / pushed,

**Tool / model:** Claude Code, `claude-opus-5-5`

**Reply (start):**

> Yes, it all worked, and I just checked it against GitHub:
>
> | Step | Result |
> |---|---|
> | **Log** | All your prompts since the hook was set up are logged, including this one, along with my replies |
> | **Commit** | The notebook (`ad9e82a`), then the log (`4cfd80c`), both at 14:26 |
> | **Push** | Your project is in sync with GitHub, with nothing waiting to be sent |
> | **Pull** | Runs when you send a message. It only leaves a trace if it fails, and there was no warning |
>
> I committed the notebook myself with a clear message, and the hook committed the log.
>
> **You have `AI_LOG.md` open, but new entries no longer go there.** Yours are in [ai_log/AdriMaze.md](ai_log/AdriMaze.md). [AI_LOG.md](AI_LOG. [...]

### 2026-12-16 14:28 - AdriMaze

**Prompt:**

> why is there a ai_log file and then the AI_LOG.md ?

**Tool / model:** Claude Code, `claude-opus-5-5`

**Reply (start):**

> They hold two different things:
>
> - **[AI_LOG.md](AI_LOG.md)** is the part you fill in by hand: the tool and subscription plan, plus any other AI your group uses (ChatGPT, Copilot and so on). It also has the first four entries, from before the log was automatic.
> - **[ai_log/](ai_log/)** is a folder the hook fills in, with one file per person. Yours is [ai_log/AdriMaze.md](ai_log/AdriMaze.md), and each group member will get their own.
>
> I split them when I added the automatic pull. With a single file, two people using Claude at the same time got their entries mixed together in my test, so you couldn't tell which reply belonged to whom. With one file each, that can't happen, as long as everyone [...]

### 2026-12-16 14:28 - AdriMaze

**Prompt:**

> reconcile them and keep just one
> everything will be done automatically, no need by hand

**Tool / model:** Claude Code, `claude-opus-5-5`

**Reply (start):**

> There is now just one log, [AI_LOG.md](AI_LOG.md), and the hook fills it in automatically. I moved all your entries into it, checked that none were lost, and deleted the `ai_log` folder. It's all pushed to GitHub.
>
> **Working at the same time is safe.** The hook now merges the log one whole entry at a time. I tested it with two throwaway copies sending messages at once, and each reply stayed under the right prompt.
>
> **Two things the hook can't do:**
> - **Other AI tools:** it only sees Claude Code used in this project. If someone in your group uses ChatGPT, Copilot or claude.ai, it won't be logged, and the brief asks you to declare all AI use in the appendix.
> - **Subscription plans:** the log o [...]

### 2026-12-16 14:35 - AdriMaze

**Prompt:**

> install modules that are needed to run

**Tool / model:** Claude Code, `claude-opus-5-5`

**Reply (start):**

> The notebook now runs in both of your Python versions. The only missing module was `jinja2`, used to display the statistics tables, and I installed it for Python 3.13.
>
> | Python | Before | Now |
> |---|---|---|
> | **3.14** | Had everything | All 45 code cells run |
> | **3.13** | `jinja2` missing | All 45 code cells run |
>
> I compared the two: the tables and printed results show the same numbers.
>
> **To run it in VS Code:** open [project-44/eda.ipynb](project-44/eda.ipynb), click **Select Kernel** at the top right, choose **Python Environments**, then **Python 3.14** (or 3.13), and click **Run All**. Don't pick **3.9**, the one that comes with macOS: it has none of the modules.
>
> If you still get an [...]

### 2026-12-16 14:45 - AdriMaze

**Prompt:**

> yes, install them in Python 3.14

**Tool / model:** Claude Code, `claude-opus-5-5`

**Reply (start):**

> All four modules are installed in Python 3.14 and working. I trained a small test model with each, and they also run alongside scikit-learn.
>
> | Module | Version |
> |---|---|
> | `lightgbm` | 4.7.0 |
> | `xgboost` | 3.4.1 |
> | `catboost` | 1.2.10 |
> | `shap` | 0.54.1 |
>
> **One extra install:** `lightgbm` and `xgboost` first failed to load because they need `libomp`, a macOS system library that pip doesn't provide. I added it with Homebrew, without updating your other Homebrew packages. To remove it later, run `brew uninstall libomp`, but those two modules would stop working.
>
> **If the notebook is already open,** click **Restart** at the top so it picks up the new modules, and keep **Python 3.14** sel [...]

### 2026-12-27 16:24 - AdriMaze

**Prompt:**

> yo i am back

**Tool / model:** Claude Code, `claude-opus-5-6`

**Reply (start):**

> Welcome back! The repo is in sync with GitHub, but your notebook is currently running on the wrong Python.
>
> **What happened:** [eda.ipynb](project-44/eda.ipynb) was last run with the project's `.venv`, which doesn't have `matplotlib`. The first code cell failed with `No module named 'matplotlib'`. None of your code changed, and the results from the other cells are still there.
>
> **To fix it:**
> 1. Open the notebook and click the kernel name at the top right (`.venv (3.14.2)`).
> 2. Choose **Python 3.14** from `/Library/Frameworks/Python.framework/Versions/3.14`, or `/usr/local/bin/python3`. I checked that this one has everything: `matplotlib`, `pandas`, `scikit-learn`, `lightgbm`, `xgboost`, `ca [...]

### 2026-12-27 16:27 - AdriMaze

**Prompt:**

> tu penses bien a tout mettre dans le log hein a chaque interaction

**Tool / model:** Claude Code, `claude-opus-5-6`

**Reply (start):**

> Oui, et c'est automatique : je viens de vérifier, tes deux messages d'aujourd'hui (16:24 et 16:27) sont bien dans [AI_LOG.md](AI_LOG.md).
>
> - **Quand tu envoies un message :** la date, ton nom et ton prompt sont ajoutés au log.
> - **Quand j'ai fini de répondre :** le modèle utilisé et le début de ma réponse sont ajoutés, puis tout est commité et poussé sur GitHub. La réponse à ton message actuel apparaîtra donc à la fin de ce tour.
>
> **Les limites à connaître :**
> - **Réponses coupées :** seuls les 700 premiers caractères de mes réponses sont gardés. Tes prompts sont enregistrés en entier, sauf les adresses e-mail et les tokens, qui sont masqués.
> - **Interruptions :** si tu m'arrêtes en pleine r [...]

### 2026-12-27 16:28 - AdriMaze

**Prompt:**

> oui enleve la limite, ça sera utile pour toi comme pour moi

**Tool / model:** Claude Code, `claude-opus-5-6`

**Reply:**

> C'est fait : la limite est enlevée, et mes réponses seront gardées en entier dans [AI_LOG.md](AI_LOG.md) à partir de celle-ci. J'ai testé avec une réponse de 5 000 caractères sur une copie à part, puis poussé la modification sur GitHub.
>
> - **Message final seulement :** le log garde ma réponse finale complète, mais pas les petits messages que j'écris en cours de travail ni les commandes que je lance. Les changements de code restent visibles dans l'historique git.
> - **Anciennes réponses :** celles d'avant restent coupées. Je peux essayer de les compléter à partir de l'historique des conversations gardé sur ton Mac, si tu veux.
> - **Travail en groupe :** les autres auront cette version dès leur prochain pull, qui se fait automatiquement à leur prochain message dans Claude Code.

### 2026-12-27 17:18 - AdriMaze

**Prompt:**

> in the eda, did you use all variables present in the csv's of the teacher?

**Tool / model:** Claude Code, `claude-opus-5-6`

**Reply:**

> **Yes, every variable describing the people is used at least once in the EDA**, across all the learn, test and city files. I compared the columns of every CSV with the notebook's code.
>
> **Only two things aren't used, and neither loses information:**
> - `Categorie` in `code_club.csv`: this is just the category's code. The notebook uses its label, `Nom catégorie`, instead.
> - `example_predictions.csv`: this is the teacher's example submission file, not data to explore.
>
> **Some variables are covered less than others.** These are in the summary table, the statistical tests and the learn/test comparison, but have no detailed chart against `target`:
>
> | Topic | Variables |
> |---|---|
> | Last job of retirees | contract type, job category, working conditions, company size, job description |
> | Departments of work | current job department, last job department, `former_department` |
> | Retirement | `retirement_age` (histogram and correlations only) |
>
> The current job department is also compared with the home department, through `works_elsewhere`.
>
> **Some columns are renamed in the notebook**, so searching for the original name may find nothing. For example, `working_hours` becomes `job_working_hours` for the current job and `last_working_hours` for a retiree's last job.
>
> I don't think the EDA needs a chart for each of these, since the tests already measure how strongly they relate to `target`. Leaving out a chart doesn't mean dropping the variable: they can all still go into the model.
>
> If you'd like the retirees section to be as detailed as the jobs one, I can add the missing charts.

### 2026-12-27 17:45 - AdriMaze

**Prompt:**

> make it so that everytime i save the doc it always automatically:
> - pull if something was changed
> - commit and push after tjhat

**Tool / model:** Claude Code, `claude-opus-5-6`

**Reply:**

> The sync is set up and pushed, but **you need to turn it on once**. Press `Cmd+Shift+P`, choose "Developer: Reload Window", then click **Allow** when VS Code asks about automatic tasks. If it doesn't ask, run "Tasks: Manage Automatic Tasks" from the same menu and allow them there. After that it starts whenever you open this folder.
>
> Within a few seconds of each save of [report.tex](project-44/report.tex), it:
> 1. commits the report, and only that file
> 2. pulls if GitHub has something new
> 3. pushes
>
> I put the commit before the pull, the reverse of what you asked. The result on GitHub is the same, but a conflict can't damage the text you just saved.
>
> - **If something goes wrong:** you get a Mac notification. If you're offline, it retries every minute. If you and someone else changed the same lines, your version stays committed on your Mac and nothing is pushed until the conflict is resolved; ask me to do that.
> - **Testing:** I tried it on throwaway copies with a normal save, a change from someone else, a conflict and being offline, and all four worked. I haven't tested the automatic start in VS Code, since that needs your click.
> - **Other files:** your notebook and other files aren't synced on save. They're still saved at the end of each Claude reply, as before.
> - **Your teammates:** they get this when they pull, and VS Code will ask them for the same permission. It works on Mac and Linux, but not Windows.
>
> **Error in the report:** `\usepackage{captions}` will stop it compiling, because that package isn't in your LaTeX installation. You probably meant `\usepackage{caption}`, which is. I left it alone.
>
> The script is [sync_on_save.py](.vscode/sync_on_save.py), and [tasks.json](.vscode/tasks.json) is what starts it.

### 2026-12-27 17:49 - AdriMaze

**Prompt:**

> it's done, now when i save using command + s it's gonna push and commit right?

**Tool / model:** Claude Code, `claude-opus-5-6`

**Reply:**

> **Not yet.** The sync has never started on your Mac: your save at 17:49:59 is only on your computer. VS Code doesn't seem to have reloaded, and automatic tasks still aren't allowed.
>
> **1. Start it now**
> - Press `Cmd+Shift+P`, type **Tasks: Run Task** and press Enter.
> - Choose **Sync report on save**. If it asks about scanning the output, choose "Continue without scanning".
>
> It will sync the save that's waiting straight away.
>
> **2. Make it start by itself from now on**
> - Press `Cmd+Shift+P`, type **Tasks: Manage Automatic Tasks** and press Enter.
> - Choose **Allow Automatic Tasks**. This applies to every folder you trust in VS Code, not just this one.
>
> After step 1, yes: each `Cmd+S` on `report.tex` will commit and push within a few seconds, as long as VS Code stays open on this folder. Without step 2, you'd have to repeat step 1 each time you open it.
>
> Tell me when you've done it and I'll check that it's running and that your save reached GitHub.

### 2026-12-27 18:33 - AdriMaze

**Prompt:**

> why doesn't it produce a pdf ?

**Tool / model:** Claude Code, `claude-opus-5-6`

**Reply:**

> The problem is in VS Code, not in your LaTeX. `report.tex` compiles without errors when I run it from the terminal.
>
> **Cause:** the LaTeX Workshop extension only looks for the main file when you first open a `.tex` file. When you opened `report.tex` at 17:42, it found no `\documentclass`, most likely because the file was still empty. Saving doesn't make it look again, so every save since then has failed silently. Its log says `Cannot find LaTeX root file`.
>
> **Fix (once):** with `report.tex` open and your cursor in it, do a manual build, which makes it search again:
> - Press **Cmd+Option+B**, or press Cmd+Shift+P and choose **LaTeX Workshop: Build LaTeX project**.
> - Then press **Cmd+Option+V** to see the PDF.
>
> After that, Cmd+S should build the PDF each time. If it doesn't, press Cmd+Shift+P and choose **Developer: Reload Window**, then save again.
>
> `project-44/report.pdf` will show boxes with file names where the figures and tables go, because the `figures/` and `tables/` folders don't exist yet. Your template does this on purpose.
>
> I also added LaTeX's temporary files (`.aux`, `.fls`, etc.) to [.gitignore](.gitignore) and pushed it, so the auto-save doesn't commit them. `report.pdf` isn't ignored, so the auto-save will commit it. I didn't change `report.tex`.

### 2026-12-27 18:36 - AdriMaze

**Prompt:**

> do it yourself, it doesn't work

**Tool / model:** Claude Code, `claude-opus-5-6`

**Reply:**

> Your PDF now exists, and I opened it in VS Code: [project-44/report.pdf](project-44/report.pdf).
>
> - **Why the shortcut failed:** VS Code had no active editor when you ran the build command, probably because the cursor was in the Claude panel. My instructions didn't stress that enough.
> - **What I fixed:** I built the PDF myself, then got LaTeX Workshop to look for the main file again. Its log now says `Found root file from active editor: report.tex`, so the error that blocked every save is gone.
> - **What to do now:** click in `report.tex` and press Cmd+S. The PDF should update in its tab. I couldn't test a real save from here, so tell me if it doesn't.
>
> **PDF not on GitHub:** I changed my mind about letting the auto-save commit `report.pdf`, and it's now in [.gitignore](.gitignore). It changes on every save, so it would cause conflicts between you and Louis. Each of you builds your own copy from `report.tex`. If you want the final version on GitHub when you submit, I can add it then.
>
> If VS Code is showing a message about trusting a file called `refresh.tex` or `refresh2.tex`, or has a tab open for one, just close it. Those were my temporary files, and I've deleted them.

### 2026-12-27 19:12 - AdriMaze

**Prompt:**

> i don't get why the tables and figures called in my tex are not generating in my pdf

**Tool / model:** Claude Code, `claude-opus-5-6`

**Reply:**

> Your LaTeX is fine: **the files it calls don't exist**. `report.tex` looks for them in `project-44/figures/` and `project-44/tables/`, but neither folder exists on your Mac or on GitHub.
>
> Your `\fig` and `\tab` commands ([report.tex:15-20](project-44/report.tex#L15-L20)) print a box with the file name when a file is missing, which is why you get boxes and no error. The plots and tables in [eda.ipynb](project-44/eda.ipynb) only show inside the notebook, because no cell saves them to disk.
>
> The report needs 16 files:
>
> | Files | Status |
> |---|---|
> | Tables `files`, `checks`, `effects`<br>Figure `target_distribution` | Already computed in the notebook, so they only need exporting |
> | Figure `city_age` | Both halves exist as separate plots and need combining into one figure |
> | Tables `features`, `missing` | They describe your preprocessing choices, so you need to write them |
> | Tables `grid`, `models`, `ablation`, `performance`, `subgroups`<br>Figures `predicted_vs_actual`, `residuals_vs_predicted`, `shap_beeswarm`, `shap_waterfalls` | Can't be made yet: there is no modelling code in the repo |
>
> So the first five can be fixed now, and the rest will stay as boxes until the preprocessing and models are done. Once a file exists under the right name, it replaces its box the next time you build the PDF.
>
> I haven't changed anything. For the first five, I'd add export code to the notebook, using `savefig` for figures and `to_latex` for tables. The brief bans AI from writing the report, so I'd only export your computed results and leave the captions and text to you.
>
> Do you want me to add that export code to `eda.ipynb`, run the notebook to create the five files, then commit and push them?
