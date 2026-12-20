"""Toddler bedtime negotiation, one line.

Candidates considered:
1. A straight plea for extra minutes, simple but predictable.
2. A bribe involving tomorrow's breakfast, funny yet off topic.
3. A loophole deal where the stuffed animal stays awake instead.

Judge reasoning: the third idea wins because the child sounds
clever without breaking the bedtime rule outright. The parent
gets compliance on paper, the toddler keeps a story within
earshot, and the accidental listening twist lands the joke.
It fits one line, needs no setup, and the voice is distinct.
"""

import os
from pathlib import Path


LINE = (
    "Deal: I go bed now, but Teddy stays up, so read him one "
    "story and I will just listen by accident."
)


def build_entry() -> str:
    """Return the final single line entry."""
    text = LINE.strip()
    assert text
    assert "\n" not in text
    assert len(text.split()) >= 10
    return text


def output_dir() -> Path:
    """Resolve where the entry file should be written."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> None:
    entry = build_entry()
    target = output_dir() / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
