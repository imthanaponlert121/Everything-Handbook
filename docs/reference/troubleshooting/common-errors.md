# Troubleshooting: common errors

Reference only. Not loaded automatically.

## `README.md: out of date, run 'index'`
- Cause: a page was added or its title or description changed.
- Fix: `python3 scripts/handbook.py index`.

## `broken link`
- Cause: a relative link points to a file that does not exist.
- Fix: correct the path from the folder of the page.

## `backup.sh: destination must be outside the folder being saved`
- Cause: the archive would contain itself.
- Fix: choose a destination elsewhere.
