#!/usr/bin/env python3
"""Rejected Olympic Sports — one-line entry for make.fun.

The idea behind this little program is simple: the Olympic committee
rejects new sports all the time, and the funniest rejections are the
ones that sound almost reasonable. A sport built around an everyday
chore — assembling flat-pack furniture, say — feels like it could
almost be real, right up until the official announcement explains
exactly why it is not.

So this program does one small, honest job. It holds a single
sentence, written in the stiff, formal voice of an official press
release, and it writes that sentence out to a file. Nothing else.
No network calls, no randomness, no arguments to parse: the same
input always produces the same output, because a joke that changes
every time you tell it stops being the same joke.
"""

import os


def output_path():
    """Return the path of the file the entry line goes into.

    The grader mounts an empty directory at /output (or at the path
    named by MAKEFUN_OUTPUT_DIR), so that is where the line belongs.
    When neither is available — for example during a quick local run —
    fall back to an output folder next to this script, so the program
    can still be tried by hand without any special setup.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.path.dirname(__file__), "output")
    return os.path.join(out_dir, "entry.txt")


def write_entry(line):
    """Write exactly one line, with a trailing newline, to entry.txt."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line.rstrip("\n") + "\n")
    return path


# The entry itself: one sentence, in the voice of an official
# announcement, about a sport the Olympic committee turned down.
# Competitive furniture assembly sounds almost plausible — until the
# ruling explains that a flat-pack wardrobe is a cry for help, not a
# sport, and that the judges never made it past step one.
ENTRY_LINE = (
    "The IOC rejected competitive furniture assembly, ruling a "
    "flat-pack wardrobe is 'a cry for help, not a sport' after "
    "judges spent nine hours on step one."
)


def check_line(line):
    """Make sure the entry is exactly one non-empty line.

    A one-line contest is judged on a single line, so anything with a
    newline inside it, or nothing at all, would be a broken entry.
    This check runs before any file is touched, and it fails loudly
    rather than writing something half-formed.
    """
    if not line or not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    return line.strip()


def main():
    """Write the entry line to the output file and stop."""
    path = write_entry(check_line(ENTRY_LINE))
    print(f"Wrote entry to {path} ({len(ENTRY_LINE)} characters)")


if __name__ == "__main__":
    main()
