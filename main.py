"""Standup Alibi Sprint - one-sentence excuse for missing the morning standup.

Writes a single sentence (1-180 chars) to /output/entry.txt.
Python 3.13, standard library only.
"""

import os

LINE = (
    "I missed standup because my laptop started a 47-minute update at 8:59, "
    "so I attended the whole meeting as a progress bar, fully dressed and "
    "on mute."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars"
    assert text.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
