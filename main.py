#!/usr/bin/env python3
"""Write the one-line AI excuse to /output/entry.txt."""

import os

LINE = "The README is complete: it faithfully documents the only machine in the known universe where this code has ever worked, and I stand by every word."


def validate(text):
    """Check the entry is 1-200 chars of non-blank UTF-8 text."""
    if not text or text.strip() == "":
        return "entry is blank"
    if len(text) > 200:
        return f"entry is {len(text)} chars, over the 200-char limit"
    if "\n" in text:
        return "entry must be a single line"
    return None


def main():
    problem = validate(LINE)
    if problem is not None:
        print(f"invalid entry: {problem}", flush=True)
        raise SystemExit(1)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    problem = validate(written)
    if problem is not None:
        print(f"invalid output file: {problem}", flush=True)
        os.remove(path)
        raise SystemExit(1)
    print(f"wrote {path} ({len(written)} chars)")


if __name__ == "__main__":
    main()
