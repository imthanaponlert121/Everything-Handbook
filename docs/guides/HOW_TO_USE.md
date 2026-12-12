# How to use

Read when adding or editing pages.

## Add a page
1. `python3 scripts/handbook.py new guide my-topic` (or `note`, `source`).
2. Fill in `title`, `description` and `updated`, then write.
3. `python3 scripts/handbook.py index` updates the folder list.
4. `python3 scripts/handbook.py check`, then commit and push.

## Page header
| Field | Meaning |
|-------|---------|
| `title` | Shown in the folder list |
| `description` | One sentence |
| `updated` | `YYYY-MM-DD` of the last real change |

## Add a script
Put it in `code/`, add a row to [code/README.md](../../code/README.md) and a test in `tests/`.

## Settings
There are none. Claude Code users get a token guard from `.claude/`; `CLAUDE_TOKEN_LIMIT` changes its limit.
