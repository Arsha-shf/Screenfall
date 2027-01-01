# How work gets into main

1. Pick one issue from the current milestone. Work on one build step at a time.
2. Branch from an up-to-date main: `feat/12-short-name`, `fix/...`, `test/...`, `chore/...`
3. Commit small changes: `feat: add coyote time`
4. Open a pull request with `Closes #12`.
5. Merge (squash only) when CI is green, every comment is resolved and you tested it by hand.
6. Close an epic only when its "Done when" line is true.

Only a person can decide that something is fun, looks right or feels fair.
## Setup on a new clone
Run `git config core.hooksPath .githooks`, then `python3 -m venv .venv` and `.venv/bin/pip install -r requirements-dev.txt`.
