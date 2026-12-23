"""Entry for the make.fun 2 AM fridge excuse competition.

Writes one funny line, in the bereaved smart fridge's own voice, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only; the output is deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "I'm not empty, I'm bereaved: you took the snacks at midnight, "
    "I just glowed."
)


def validate(text):
    """Raise ValueError unless text satisfies the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 100:
        raise ValueError("entry must be 1-100 characters")
    if len(text.split()) > 15:
        raise ValueError("entry must be at most 15 words")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.isprintable():
        raise ValueError("entry must be printable text")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.startswith("I'm not empty, I'm bereaved:"):
        raise ValueError("entry must open with the fridge's grief")
    if "you took the snacks at midnight" not in text:
        raise ValueError("entry must name who took the snacks, and when")
    if not text.endswith("I just glowed."):
        raise ValueError("entry must end on the helpless glow")
    if text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if text.count("bereaved") != 1 or text.count("snacks") != 1:
        raise ValueError("entry must grieve once, over the snacks once")
    if "2 AM" in text or "fridge" in text.lower():
        raise ValueError("entry must show the fridge, not label it")
    return text


def main():
    line = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
