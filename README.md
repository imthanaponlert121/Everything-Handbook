# Everything Handbook

Notes, guides, code snippets and useful sources from learning to build and run things.

[![Check](https://github.com/imthanaponlert121/Everything-Handbook/actions/workflows/ci.yml/badge.svg)](https://github.com/imthanaponlert121/Everything-Handbook/actions/workflows/ci.yml)
[![License: CC BY 4.0](https://img.shields.io/badge/writing-CC%20BY%204.0-blue)](LICENSE)
[![Code: MIT](https://img.shields.io/badge/code-MIT-green)](code/LICENSE)

I am a Chemical Engineering student moving into cloud infrastructure and cybersecurity. This is where I keep what I want to find again. My blog posts are in [personal-website-blog](https://github.com/imthanaponlert121/personal-website-blog).

## Find something

| Folder | What is inside |
|--------|----------------|
| [notes/](notes/README.md) | Short reference notes: networking, Git, Linux |
| [guides/](guides/README.md) | Step by step instructions |
| [code/](code/README.md) | Small tested scripts |
| [sources/](sources/README.md) | Docs and courses worth keeping |

You can also press `t` on GitHub to search by file name, or `/` to search the text.

## Requirements

Reading needs only a browser. To add pages or run the scripts you need Git and Python 3.10 or newer. `backup.sh` needs Bash and `tar`.

## Add a page

```sh
git clone https://github.com/imthanaponlert121/Everything-Handbook.git
cd Everything-Handbook
python3 scripts/handbook.py new note my-topic
# write the page, then:
python3 scripts/handbook.py index
python3 scripts/handbook.py check
```

Use `guide` or `source` in place of `note` for the other kinds. More detail is in [How to use](docs/guides/HOW_TO_USE.md).

## Contributing, security and license

- Found a mistake? See [CONTRIBUTING.md](CONTRIBUTING.md).
- Found a security problem? See [SECURITY.md](SECURITY.md).
- Writing is licensed [CC BY 4.0](LICENSE). Code in `code/` and `scripts/` is [MIT](code/LICENSE).

© 2026 Thanapon Lertsintanakorn
