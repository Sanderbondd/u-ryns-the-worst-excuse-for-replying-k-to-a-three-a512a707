#!/usr/bin/env python3
"""Write the make.fun entry for "The Worst Excuse for Replying k to a
Three-Paragraph Message" (u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707).

The program writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset), then reads the file
back and verifies it matches the intended entry and passes the
competition gate: UTF-8 text, 1 to 280 characters, not only whitespace.

Standard library only. Deterministic: the same bytes on every run.
No network, no randomness, no input files.
"""

import argparse
import os
import sys

# The entry: one line, chosen after comparing several candidates
# (see NOTES.md for the candidates and the reasoning).
ENTRY = (
    "My therapist told me to set boundaries, so I drew the line right after "
    "your third paragraph and named it 'k'."
)

MAX_CHARS = 280


def gate_ok(text):
    """Return (True, '') if text passes the competition gate, else
    (False, reason)."""
    if not isinstance(text, str):
        return False, "entry is not text"
    if len(text) < 1:
        return False, "entry is empty (gate needs 1 to 280 characters)"
    if len(text) > MAX_CHARS:
        return False, "entry is %d characters, over the 280 limit" % len(text)
    if text.strip() == "":
        return False, "entry is only white space"
    if "\n" in text or "\r" in text:
        return False, "entry must be a single line"
    return True, ""


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=(
            "Write the one-line excuse entry to entry.txt in the output "
            "directory ($MAKEFUN_OUTPUT_DIR, or /output when unset)."
        )
    )
    parser.add_argument(
        "--output-dir",
        default=None,
        help="output directory (overrides $MAKEFUN_OUTPUT_DIR)",
    )
    args = parser.parse_args(argv)

    output_dir = (
        args.output_dir
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )

    ok, reason = gate_ok(ENTRY)
    if not ok:
        print("gate check failed before writing: %s" % reason, file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # Write exactly the entry bytes: no trailing newline, so the file
    # holds precisely the one line the judge is shown.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Post-write verification: read the file back and confirm it is
    # byte-for-byte the intended entry and still passes the gate.
    with open(path, "rb") as f:
        raw = f.read()
    try:
        back = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print("verification failed: entry.txt is not valid UTF-8: %s" % exc,
              file=sys.stderr)
        return 1
    if back != ENTRY:
        print("verification failed: entry.txt does not match the intended "
              "entry", file=sys.stderr)
        return 1
    ok, reason = gate_ok(back)
    if not ok:
        print("verification failed: written entry fails the gate: %s" % reason,
              file=sys.stderr)
        return 1

    print("wrote %s (%d characters, %d bytes); gate passed; "
          "read-back verified" % (path, len(back), len(raw)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
