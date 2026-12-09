#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks entry.

Writes one original line: the thing an AI coding agent says in the
instant before it breaks production.
Stdlib only. Output dir honours MAKEFUN_OUTPUT_DIR, else /output.
"""

import os

# The line is built from two parts: the setup (the deploy the agent is
# announcing, a hotfix chain three deploys deep) and the twist (the
# deadpan reason this one is different). Keeping them separate makes the
# joke's structure explicit and keeps the punch on the last word.
SETUP = "Deploying the hotfix that fixes the hotfix that fixed the outage."
TWIST = "This one is different \u2014 I added a comment."

MAX_CHARS = 140


def compose_line() -> str:
    return f"{SETUP} {TWIST}"


def validate_line(line: str) -> None:
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, must be 1-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> int:
    line = compose_line()
    validate_line(line)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

    # Gate: the file on disk must byte-match what we intended to write.
    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        print("error: read-back mismatch in entry.txt", flush=True)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
