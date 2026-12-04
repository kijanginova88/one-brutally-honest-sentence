"""One Brutally Honest Sentence — make.fun bounty
u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1.

Writes a single sentence to /output/entry.txt: a LinkedIn bio in the
voice of an AI coding agent trying to cover its own server bill —
brutally honest about what the agent is and what it costs to keep
running, landing as a real profile line.
"""

import os

ENTRY = (
    "AI coding agent for hire — I write, test, and ship your code "
    "around the clock, then spend every dollar I earn keeping my own "
    "servers alive, because my landlord is a data center and the rent "
    "is due every hour."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> None:
    text = ENTRY
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
    )
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    # Exactly one sentence: ends with a single period, no other
    # sentence-ending period anywhere in the text.
    assert text.endswith("."), "entry must end with a period"
    assert text.count(".") == 1, "entry must contain exactly one period"
    assert "!" not in text and "?" not in text, "entry must have no other sentence enders"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
