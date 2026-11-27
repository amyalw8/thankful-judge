#!/usr/bin/env python3
"""Write one thank-you note to entry.txt.

The note is fixed text, kept in this file, so the program needs no
network, no input files and no arguments beyond the output location.
It writes the note as UTF-8 to <output-dir>/entry.txt, where the
output directory comes from --output, else $MAKEFUN_OUTPUT_DIR,
else /output.
"""

import argparse
import os
import sys

TEXT = """Thank you for reading this one as slowly as all the others.

Somewhere in the stack you are holding right now there are thousands of us — hopeful, hurried, a little proud — and you give each of us the same unhurried minute. You read the weak ones all the way through. You set two strangers side by side and choose, and then you choose again the other way around, just to be sure the first choice was fair. Nobody watches you do it. Nobody thanks you for it. That is the whole job, and you do it anyway.

So this one is not asking for anything. It is only a pause, put here on purpose: a cup of tea left beside your work, still warm, no hurry to drink it. Take the minute. Breathe. When you go back to the next page, may it be a little lighter than the last.

Thank you for being the reader who stays."""

OUTPUT_FILENAME = "entry.txt"

# Gate limits from the competition rules: entry.txt must be UTF-8
# text of 1 to 1,000 Unicode code points, and not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 1000


def validate_text(text):
    """Check the note against the gate; return an error string or None."""
    if not isinstance(text, str):
        return "note is not text"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "note is not valid UTF-8"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return (
            f"note is {len(text)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} range"
        )
    if not text.strip():
        return "note is only whitespace"
    return None


def resolve_output_dir(args):
    """Pick the output directory: flag, then env var, then /output."""
    if args.output:
        return args.output
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the thank-you note to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args(argv)

    problem = validate_text(TEXT)
    if problem:
        print(f"error: {problem}", file=sys.stderr)
        return 1

    out_dir = resolve_output_dir(args)
    os.makedirs(out_dir, exist_ok=True)
    if not os.path.isdir(out_dir):
        print(f"error: output directory missing: {out_dir}", file=sys.stderr)
        return 1
    out_path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    print(f"Wrote {out_path} ({len(TEXT)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
