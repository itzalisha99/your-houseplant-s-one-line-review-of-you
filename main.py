"""Your Houseplant's One-Line Review of You.

Writes the one-line performance review the houseplant would give its
caretaker to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

The line is the plant as an employee reviewing its manager: three
specific caretaking failures, then a dated punchline that proves
the neglect. Deterministic: the same line every run, no dates,
no randomness, no environment-dependent output.
"""

import os
import sys

LINE = (
    "Manager review: he waters me when he feels guilty, "
    "moves me into the sun for photos, and calls the brown "
    "leaves 'character'. I have not grown since March."
)

MAX_CHARS = 199


def validate(text):
    """Check the entry against the gate: 1-199 chars, not only whitespace."""
    if not isinstance(text, str):
        return False, "entry is not text"
    if not text.strip():
        return False, "entry is only whitespace"
    if len(text) < 1 or len(text) > MAX_CHARS:
        return False, "entry is %d chars, must be 1-%d" % (len(text), MAX_CHARS)
    if "\n" in text or "\r" in text:
        return False, "entry must be a single line"
    return True, "valid: %d chars" % len(text)


def verify_written(path, expected):
    """Read the file back and confirm it holds exactly the validated line."""
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != expected:
        return False, "read-back mismatch: file holds %r" % written
    ok, message = validate(written)
    if not ok:
        return False, "read-back failed validation: %s" % message
    return True, "read-back verified: %s" % message

def main():
    ok, message = validate(LINE)
    if not ok:
        print("invalid entry: %s" % message, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    verified, verify_message = verify_written(path, LINE)
    if not verified:
        print("write verification failed: %s" % verify_message, file=sys.stderr)
        return 1

    print("wrote %s (%s; %s)" % (path, message, verify_message))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
