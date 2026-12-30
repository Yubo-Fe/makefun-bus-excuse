#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to entry.txt."""

import os
from pathlib import Path

# The bus saw the wave; it just chose to believe its own destination
# blind. One specific detail, the turn lands on the final words, and
# nothing explains the joke afterwards.
EXCUSE = (
    "Sorry, I saw you waving, but my destination blind had just flipped "
    "to Not in Service, and between us, I believed it a good three "
    "stops before you did."
)


def validate(text: str) -> None:
    """Check the gate rules: length, one line, exactly one sentence."""
    assert 1 <= len(text) <= 280, f"length out of range: {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert "  " not in text, "entry must use single spaces"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.endswith("."), "entry must end with a full stop"
    # A single terminal period and no other sentence-ending punctuation
    # means exactly one sentence (and no abbreviations with periods).
    assert text.count(".") == 1, "entry must contain exactly one period"
    assert "!" not in text and "?" not in text, "no extra sentence enders"


def main() -> None:
    validate(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)
    print(f"{len(EXCUSE)} characters")


if __name__ == "__main__":
    main()
