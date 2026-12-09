"""Wi-Fi Password Punchline Sprint — deterministic one-line entry.

Writes exactly one entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only. No LLM calls, no stdout output.
"""

import os
import sys

ENTRY = "The Wi-Fi password is on a sticky note under the router, next to the safe combination, the alarm code, and my will."


def check_shape(text):
    """Exactly one line, no surrounding whitespace, no line breaks."""
    if not isinstance(text, str):
        return False
    if text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def check_length(text):
    """Gate: 1-140 characters."""
    return 1 <= len(text) <= 140


def check_sentences(text):
    """Exactly one sentence: a single period, sitting at the very end."""
    if text.count(".") != 1:
        return False
    if not text.endswith("."):
        return False
    return True


def check_entry(text):
    """Return True only if text satisfies every gate of the competition."""
    return check_shape(text) and check_length(text) and check_sentences(text)


def main():
    if not check_entry(ENTRY):
        sys.exit("entry failed validation")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        sys.exit("read-back mismatch")


if __name__ == "__main__":
    main()
