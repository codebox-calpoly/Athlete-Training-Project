# Contributing to the CodeBox Sports Injury Project

The tech lead assigns work through GitHub Issues. Use GitHub Free for issues and pull requests. Tech leads handle reviews in GitHub as part of the team workflow. See the [README](../README.md) for the project overview, local setup, and usage.

Keep the first build runnable on a teammate’s computer with free tools. Run checks locally and choose dependencies that work without a subscription, paid API, or cloud compute.

## 1. Start your assigned issue

Open the issue in GitHub and read the requirements and acceptance criteria. If you need clarification or get blocked, comment on the issue and tag the tech lead.

## 2. Create a branch and make your changes

From the repository folder, check for uncommitted work before switching branches. Replace `DEFAULT_BRANCH` with the repository’s default branch and `ISSUE_BRANCH` with a branch name that includes your issue number.

```sh
git status
git switch DEFAULT_BRANCH
git pull --ff-only origin DEFAULT_BRANCH
git switch -c ISSUE_BRANCH
```

Make the requested changes and verify them against the issue’s acceptance criteria. Replace `PATH_TO_FILE` and `COMMIT_MESSAGE` below with your file path and a short description of the change. Repeat `git add` for each file you intend to commit.

```sh
git status
git diff
git add -- "PATH_TO_FILE"
git diff --cached
git commit -m "COMMIT_MESSAGE"
git push -u origin HEAD
```

Keep raw athlete footage, participant records, credentials, and large outputs out of Git. The first build runs without API keys. If a future integration needs keys, store them in local environment files and add those filenames to `.gitignore` before staging any changes. For local files named `.env` or `.env.local`, use these entries.

```gitignore
.env
.env.local
```

Run `git check-ignore -v .env` to verify the rule for your local file. `.gitignore` only applies to untracked files. If a key has already been pushed, revoke or rotate it and notify the tech leads.

## 3. Open a pull request

1. On GitHub, go to **Pull requests → New pull request**.
2. Set **base** to the default branch and **compare** to your issue branch.
3. Describe what changed, how you verified it, and any limitations. Reference the assigned issue in the description. Use the `Closes` keyword before the issue reference if merging the PR completes the issue.
4. Check **Files changed** and submit the pull request.

## 4. Address feedback and finish

The tech leads review the pull request after you submit it. Commit any requested fixes on the same branch and run `git push` to update the existing PR. Once the PR is approved and any required checks pass, a tech lead or maintainer merges it. Confirm the issue is closed and delete the merged branch.
