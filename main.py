"""One-line entry: what a washing machine would confess.

Running this script drops the entry line into ``entry.txt`` inside the
output directory. With ``--check`` it only inspects the line and reports
whether it meets the house rules, without writing anything. Pure
standard library, no third-party packages needed.
"""

import os
import sys

LINE = "I have eaten exactly one of your socks, and I will neither confirm nor deny which one it was."
MAX_LEN = 200
OUT_NAME = "entry.txt"


def problems(text):
    """Collect every rule the given line breaks; empty means it passes."""
    found = []
    if not text.strip():
        found.append("line is blank")
    if text != text.strip():
        found.append("leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        found.append("must be a single line")
    if len(text) > MAX_LEN:
        found.append("longer than %d characters" % MAX_LEN)
    if "  " in text:
        found.append("contains a double space")
    if not text.endswith("."):
        found.append("must end with a full stop")
    return found


def check_only():
    """Validate the line and report the verdict on stdout."""
    faults = problems(LINE)
    if faults:
        for fault in faults:
            print("FAIL: %s" % fault)
        return 1
    print("OK: entry line passes all checks")
    return 0


def write_entry():
    """Write the line, exactly as-is, to entry.txt in the output dir."""
    faults = problems(LINE)
    if faults:
        for fault in faults:
            print("FAIL: %s" % fault, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, OUT_NAME)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print("wrote %s" % target)
    return 0


def main(argv):
    if "--check" in argv[1:]:
        return check_only()
    return write_entry()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
