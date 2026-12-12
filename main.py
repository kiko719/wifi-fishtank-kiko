"""Wi-Fi excuse line, written to /output/entry.txt.

Peer critique (Roy, Mode 3) said two punchlines were competing,
so the optimism tag was cut and the single surviving image is
the signal itself drowning after asking the goldfish for help.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Sorry I dropped you; your signal swam through three walls and "
    "a fish tank, asked the goldfish for directions, and drowned."
)

MAX_CHARS = 200
ANCHORS = ("Sorry I dropped you", "fish tank", "goldfish", "drowned")


def validate(line):
    """Fail loudly unless the excuse fits the live brief exactly."""
    problems = []
    if not line or line != line.strip():
        problems.append("line is empty or padded with whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line must be exactly one line")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if "  " in line:
        problems.append("line contains a double space")
    if "http" in line.lower() or "www." in line.lower():
        problems.append("line must not contain a link")
    for anchor in ANCHORS:
        if anchor not in line:
            problems.append(f"missing anchor phrase: {anchor!r}")
    return problems


def output_path():
    """Grader writes to /output; local runs may redirect via env var."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(override) if override else Path("/output")
    return base / "entry.txt"


def main():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"invalid line: {problem}", file=sys.stderr)
        return 1
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = LINE.encode("utf-8")
    target.write_bytes(payload)
    readback = target.read_bytes()
    if readback != payload:
        print("readback mismatch: written bytes differ from line", file=sys.stderr)
        return 1
    print(f"wrote {len(payload)} bytes, {len(LINE)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
