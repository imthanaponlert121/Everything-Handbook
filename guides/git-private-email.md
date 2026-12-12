---
title: Keep your email private in Git
description: Commit with your GitHub noreply address instead of your real one
updated: 2026-12-12
---

# Keep your email private in Git

Every commit stores an email address, and anyone can read it in a public repository.

## Steps

1. On GitHub, open Settings, then Emails, and turn on "Keep my email addresses private". Copy the address ending in `@users.noreply.github.com`.
2. In the repository, set it:

   ```sh
   git config user.email "ID+username@users.noreply.github.com"
   ```

   Add `--global` to use it in every repository.
3. If your last commit is not pushed yet, give it the new address:

   ```sh
   git commit --amend --reset-author --no-edit
   ```

## Check it worked

```sh
git log -1 --format=%ae
```

## Good to know

Older commits keep the old address. Changing them means rewriting history, so think twice on a shared repository.
