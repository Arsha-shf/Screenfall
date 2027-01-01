# Screenfall (working title)

> Your desktop is being deleted. Climb out before the Recycle Bin gets you.

A desktop platformer built from a screenshot of your own screen.
Status: Step 1 of 9 (repo and window). The full plan is in SCREENFALL.md.

## Run (Windows, PowerShell, Python 3.11+)

    py -3.13 -m venv .venv
    .venv\Scripts\python -m pip install -r requirements-dev.txt
    .venv\Scripts\python -m pip install -e .
    .venv\Scripts\python -m screenfall

Esc or the close button quits.
