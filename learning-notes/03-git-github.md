# Git and GitHub

## Git vs GitHub
Git is version control that records file changes. GitHub hosts Git repositories and supports collaboration.

## Three main areas
1. Working tree: current files on disk.
2. Staging area (index): changes selected for the next commit.
3. Repository history: saved commits.

Usual flow: edit → stage → commit → push.

## Inspect changes
```powershell
git status
git diff
git diff -- path\to\file.py
git diff --cached
git diff --cached --stat
```
`git diff` shows unstaged changes; `git diff --cached` shows staged changes.

## Stage, commit, push
```powershell
git add app\classifier.py
git add tests\
git add .
git add -u
git commit -m "Add ticket classification tests"
git push origin main
```
`git add .` stages changes under the current directory. Use it only after reviewing status. `git add -u` stages tracked modifications and deletions.

## Remote and branches
```powershell
git remote -v
git fetch origin
git pull origin main
git branch
git switch -c feature/ticket-search
git switch main
git branch -d feature/ticket-search
```
A branch is a separate line of development. `fetch` downloads remote history without integrating it; `pull` fetches and integrates.

## Ignore generated files and secrets
Typical `.gitignore`:
```gitignore
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.env
.env.*
!.env.example
```
`.gitignore` does not untrack a file already tracked by Git. `.env.example` should contain placeholders only.

## Troubleshooting
- **Nothing to commit:** inspect `git status`; changes may already be committed or there may be no changes.
- **Push rejected:** remote may contain commits you do not have. Fetch and inspect; do not force-push as a first fix.
- **Wrong file staged:** `git restore --staged path\to\file` unstages it but keeps the working file.
- **Want to discard edits:** `git restore path\to\file` is destructive; inspect `git diff` first.
- **Secret committed:** rotate the credential. Removing it in a later commit does not make the exposed secret safe.

## Before every commit
Run `git status`, `git diff`, and `git diff --cached`. Confirm `.env`, credentials, `.venv`, caches, and generated files are not staged.
