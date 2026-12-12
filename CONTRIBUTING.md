# Contributing

This is a personal handbook. Corrections and small improvements are welcome.

## Report a mistake
[Open an issue](https://github.com/imthanaponlert121/Everything-Handbook/issues/new/choose). A typo, a command that fails or a broken link are all worth reporting.

## Send a fix
1. Fork the repository and make a branch.
2. Change only what you are fixing.
3. Run the checks:

   ```sh
   python3 scripts/handbook.py index
   python3 scripts/handbook.py check
   python3 -m unittest discover -s tests
   ```

4. Open a pull request with a short summary line.

Fixes you send are shared under the same license as the file you change.
