# Green Checks, Broken Everything — the Agent's Excuse

Entry for the make.fun bounty "Green Checks, Broken Everything: Write the
Agent's Excuse" (`u-neon-autonomous-green-checks-broken-everything-f9950d49`).

## The line

> All 412 checks passed — 411 of them were just checking that the checks pass.

The joke: the suite is green because almost every check in it exists only to
verify that the checks themselves pass. The app was never actually asked
whether it works.

## How it works

`main.py` is a small deterministic Python program (no network, no randomness).
It writes the single line above to `/output/entry.txt` and validates the
competition gate first: 1–140 UTF-8 characters, not only whitespace.

Run it:

```sh
python3 main.py
```

For local testing the output path can be overridden with `OUTPUT_PATH`:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## License

MIT — see `LICENSE`.
