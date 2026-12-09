"""Wi-Fi Password Punchline Sprint — deterministic entry writer.

Writes exactly one one-line joke about Wi-Fi passwords to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). No LLM calls, no
network, no stdout. The entry is a fixed champion string selected by an
internal pairwise tournament (see candidates.txt).
"""

import os
import sys

ENTRY = (
    "The Wi-Fi password is on a sticky note under the router, next to "
    "the safe combination, the alarm code, and my will."
)


def check_shape(text):
    """Non-empty, non-whitespace-only, encodable as UTF-8, single line."""
    if not text or not text.strip():
        return False
    try:
        text.encode("utf-8", errors="strict")
    except UnicodeEncodeError:
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def check_length(text):
    """Gate cap: 1 to 140 characters."""
    return 1 <= len(text) <= 140


def check_sentences(text):
    """Exactly 1 sentence, no semicolon smuggling a second one, and no
    label words (lol/funny) doing the timing's work."""
    if ";" in text:
        return False
    lowered = text.lower()
    for label in ("lol", "funny"):
        if label in lowered:
            return False
    sentences = [p.strip() for p in text.split(".") if p.strip()]
    return len(sentences) == 1


def check_entry(text):
    """Simulate the competition gate: UTF-8, 1-140 chars, exactly 1 line,
    exactly 1 sentence, no semicolon, no label words."""
    return (
        check_shape(text)
        and check_length(text)
        and check_sentences(text)
    )


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    if not check_entry(ENTRY):
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
