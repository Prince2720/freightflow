# Git and GitHub guide

## Once: person B creates the repo
    cd freightflow
    git init -b main
    git add .
    git commit -m "Initial project skeleton"
    git remote add origin https://github.com/OWNER/freightflow.git
    git push -u origin main
Create an empty repository on GitHub first (no README), then add the other person
under Settings > Collaborators. Replace the usernames in `.github/CODEOWNERS`.

## Once: person A
    git clone https://github.com/OWNER/freightflow.git

## Every task
    git switch main
    git pull
    git switch -c ml/delay-baseline      # or agent/..., core/..., web/...
    # edit files
    git status
    git diff
    git add services/ml
    git commit -m "Add delay baseline"
    git push -u origin ml/delay-baseline
Open a Pull Request, the other person reviews it, CI passes, then use Squash and merge.
Delete the branch afterwards.

## If main moved while you worked
    git fetch origin
    git merge origin/main
For a conflict: open the file, keep the right lines, remove the <<<<<<< ======= >>>>>>>
markers, then `git add` the file and `git commit`.

## Rules
- Never push straight to main. Turn on branch protection if your plan allows it
  (on free accounts it works for public repositories).
- Never commit `.env`, passwords, API keys or datasets.
- Keep pull requests small.

## Practice first
Each of you adds your name to `docs/TEAM.md` on your own branch and opens a PR.
The second PR will likely conflict: resolve it together.
