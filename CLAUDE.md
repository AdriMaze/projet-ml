# Machine Learning project (project-44)

Brief: `project-44/project-44.pdf`. Data: `project-44/project-44-files/`.

## Every time the user sends a message
1. `git pull --rebase` before changing anything.
2. Complete the task.
3. Add an entry to `AI_LOG.md`: date, tool and exact model version, the user's prompt verbatim, and a short factual summary of what was done. Leave out secrets and personal details such as email addresses.
4. Commit and `git push`. The user has authorised this for this repository. Never force-push. If there is a conflict or a push fails, say so.

The repository must stay private unless the user says otherwise.

## Project rules (from the brief)
- AI may help with code. AI must NOT write any part of the report, including its appendix.
- Never edit the data files by hand; combine them in code.
- Code uses relative paths only and must not install packages.
- Read `insee_code` as text (leading zeros).
- Do not impute information that does not exist for a person (e.g. salary of a retiree).
- Any preprocessing that uses `target` goes inside the resampling loop.
- Predict every person of the test set.
