"""make.fun entry: The Router's Alibi.

Writes one original comedic line to /output/entry.txt: the excuse a WiFi
router gives for dropping the connection at the worst possible moment.
"""

import os

LINE = (
    "I cut out during your job interview because I overheard you claim "
    "'advanced Excel' and, honestly, I couldn't be complicit."
)


def main() -> None:
    # Guard the gate: 1-140 characters, not only white space.
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    assert text.strip(), "line must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
