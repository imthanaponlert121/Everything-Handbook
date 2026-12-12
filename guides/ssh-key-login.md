---
title: Log in to a server with an SSH key
description: Create a key, copy it to the server, then turn off password login
updated: 2026-12-12
---

# Log in to a server with an SSH key

## Steps

1. On your own computer, make a key and give it a passphrase:

   ```sh
   ssh-keygen -t ed25519
   ```

2. Copy the public key to the server:

   ```sh
   ssh-copy-id user@server
   ```

3. Log in again. It should ask for the passphrase of the key, not the server password:

   ```sh
   ssh user@server
   ```

## Turn off password login

Keep your current session open while you do this, so a mistake cannot lock you out.

1. On the server, create `/etc/ssh/sshd_config.d/00-keys-only.conf` containing:

   ```
   PasswordAuthentication no
   KbdInteractiveAuthentication no
   ```

2. Check the settings, then reload:

   ```sh
   sudo sshd -t
   sudo systemctl reload ssh
   ```

   On Fedora and Red Hat the service is named `sshd`.
3. Open a second terminal and confirm you can still log in.
