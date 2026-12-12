# Testing

Read when changing code or the checker.

```
python3 -m unittest discover -s tests
python3 scripts/handbook.py check
```

Tests use `unittest` and temporary folders, so they never touch real pages. `backup.sh` is tested through Bash. CI runs both commands on every push and pull request.
