# Everything Handbook

Public repository of notes, guides, code snippets and sources, written for the owner and anyone learning the same things.

Stack: Markdown, Python 3 standard library, Bash, GitHub Actions.

## Context Rules
1. Do not read docs to "get oriented". This file is enough to start.
2. Before a task, open only the doc whose "Read when" matches. Usually one, never the whole docs/ folder.
3. Never bulk-read (`cat docs/*`, several docs or folders "just in case"). Search first, then read the part you need.
4. docs/reference/ and .claude/ stay closed unless the task is about them.
5. When you add, move or remove a folder or doc, update the maps below in the same change.
6. Status questions: use docs/plan/roadmap.md, `git log -5` and one test run. Do not read source files to verify. Send broad code exploration to a subagent, and trim long command output with `head` or `grep`.

## Critical Rules
1. This repository is public. Never commit secrets, real IP addresses, hostnames or private writing.
2. Run the check and tests before committing.
3. Only write commands that have been tried or come from official docs.
4. Never force-push to main.
5. Context is limited to 400k tokens by .claude/hooks/token-guard. Run /compact when warned.

## Quick Start
```
python3 scripts/handbook.py new note <slug>
python3 scripts/handbook.py index && python3 scripts/handbook.py check
python3 -m unittest discover -s tests
```

## Folder Map
| Folder | Holds |
|--------|-------|
| [notes/](notes/) | reference notes |
| [guides/](guides/) | how-to pages |
| [code/](code/) | tested scripts |
| [sources/](sources/) | link lists |
| [templates/](templates/) | page starting points |
| [scripts/](scripts/) | new, index and check tool |
| [tests/](tests/) | unit tests |
| [docs/](docs/) | project docs |
| [docs/plan/](docs/plan/) | brief and roadmap |
| [docs/guides/](docs/guides/) | how to work on the repo |
| [docs/reference/](docs/reference/) | troubleshooting |
| [.github/](.github/) | CI and templates |
| [.claude/](.claude/) | hooks and settings |

## Docs
| Doc | Read when |
|-----|-----------|
| [docs/INDEX.md](docs/INDEX.md) | looking for a doc |
| [docs/QUICK_REF.md](docs/QUICK_REF.md) | you need a command |
| [docs/plan/brief.md](docs/plan/brief.md) | deciding what belongs here |
| [docs/plan/roadmap.md](docs/plan/roadmap.md) | asking what is next |
| [docs/guides/HOW_TO_USE.md](docs/guides/HOW_TO_USE.md) | adding or editing pages |
| [docs/guides/TESTING.md](docs/guides/TESTING.md) | changing code or the checker |

## Troubleshooting
| Issue | Fix |
|-------|-----|
| check says index is out of date | `python3 scripts/handbook.py index` |
| check says broken link | fix the path, it is relative to the page |
| new says the page exists | pick another slug |
