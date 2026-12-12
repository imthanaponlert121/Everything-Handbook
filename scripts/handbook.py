#!/usr/bin/env python3
"""Create, index and check handbook pages. Python 3 standard library only.

  handbook.py new <note|guide|source> <slug>   copy a template into place
  handbook.py index                            rewrite each folder's README.md
  handbook.py check                            fail on bad fields, links or index
"""
import datetime
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KINDS = {"note": "notes", "guide": "guides", "source": "sources"}
TITLES = {"notes": "Notes", "guides": "Guides", "sources": "Sources"}
FIELDS = ("title", "description", "updated")
SLUG = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*\Z")
LINK = re.compile(r"\]\(([^)\s]+)\)")
FENCE = re.compile(r"^```.*?^```", re.M | re.S)


def fields(path):
    match = re.match(r"\A---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S)
    if not match:
        return {}
    pairs = (line.split(":", 1) for line in match[1].splitlines() if ":" in line)
    return {key.strip(): value.strip() for key, value in pairs}


def pages(root, folder):
    return sorted(p for p in (root / folder).glob("*.md") if p.name != "README.md")


def index_text(root, folder):
    rows = [f"| [{fields(p).get('title', p.stem)}]({p.name}) | {fields(p).get('description', '')} |"
            for p in pages(root, folder)]
    return (f"# {TITLES[folder]}\n\nThis list is generated. Run `python3 scripts/handbook.py index`.\n\n"
            "| Page | About |\n|------|-------|\n" + "".join(row + "\n" for row in rows))


def write_index(root):
    for folder in TITLES:
        (root / folder / "README.md").write_text(index_text(root, folder), encoding="utf-8")


def check(root):
    errors = []
    for folder in TITLES:
        for page in pages(root, folder):
            name = page.relative_to(root)
            if not SLUG.match(page.stem):
                errors.append(f"{name}: file name must be lowercase words joined by hyphens")
            data = fields(page)
            errors += [f"{name}: missing field '{key}'" for key in FIELDS if not data.get(key)]
            if data.get("updated"):
                try:
                    datetime.date.fromisoformat(data["updated"])
                except ValueError:
                    errors.append(f"{name}: 'updated' must be YYYY-MM-DD")
        index = root / folder / "README.md"
        if not index.is_file() or index.read_text(encoding="utf-8") != index_text(root, folder):
            errors.append(f"{folder}/README.md: out of date, run 'index'")
    for md in sorted(root.rglob("*.md")):
        parts = md.relative_to(root).parts
        if parts[0] in (".git", ".claude", "templates", "node_modules"):
            continue
        for target in LINK.findall(FENCE.sub("", md.read_text(encoding="utf-8"))):
            if re.match(r"[a-z]+:", target) or target.startswith("#"):
                continue
            if not (md.parent / target.split("#")[0]).exists():
                errors.append(f"{md.relative_to(root)}: broken link {target}")
    return errors


def new(root, kind, slug):
    if kind not in KINDS or not SLUG.match(slug):
        raise SystemExit("usage: new <note|guide|source> <lowercase-slug>")
    target = root / KINDS[kind] / f"{slug}.md"
    if target.exists():
        raise SystemExit(f"{target.relative_to(root)} already exists")
    shutil.copy(root / "templates" / f"{kind}.md", target)
    text = target.read_text(encoding="utf-8")
    target.write_text(text.replace("YYYY-MM-DD", datetime.date.today().isoformat()), encoding="utf-8")
    return target


def main(argv, root=ROOT):
    command = argv[0] if argv else ""
    if command == "new" and len(argv) == 3:
        print(new(root, argv[1], argv[2]).relative_to(root))
    elif command == "index":
        write_index(root)
    elif command == "check":
        errors = check(root)
        print("\n".join(errors) or "all pages ok")
        return 1 if errors else 0
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
