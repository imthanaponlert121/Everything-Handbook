---
title: Everyday Git commands
description: The commands for checking, saving and undoing work
updated: 2026-12-12
---

# Everyday Git commands

| I want to | Command |
|-----------|---------|
| See what changed | `git status` then `git diff` |
| Save some files | `git add path` then `git commit -m "message"` |
| Get the latest work | `git pull --ff-only` |
| Send my work | `git push` |
| Start a branch | `git switch -c name` |
| Unstage a file, keep the edit | `git restore --staged path` |
| Undo a pushed commit safely | `git revert <commit>` |
| Read recent history | `git log --oneline -10` |

`git restore path` without `--staged` throws away your edit. There is no undo for it.
