---
title: Use a Python virtual environment
description: Keep each project's packages separate
updated: 2026-12-12
---

# Use a Python virtual environment

## Steps

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

## Check it worked

`which python` should point inside `.venv`.

## If it fails

A virtual environment stores full paths. If you move or rename the project folder, delete `.venv` and create it again. Do not commit it.
