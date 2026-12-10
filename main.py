"""One Line, One Whole Story.

A complete tiny story in one line: a character (the night guard), a
forty-year ritual that looks like loneliness, a turn (someone was
listening all along), and an ending that reframes every page he read.
"""

import os

ENTRY = (
    "For forty years the library's night guard read one page aloud to the "
    "empty chairs; on his last shift, a voice in the dark asked him to "
    "start the book again."
)


def validate(text: str) -> None:
    """Gate mirror: UTF-8 text, 1..240 chars, one line, non-blank."""
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, gate is 1..240"
    assert text.endswith("."), "the story must land on a full stop"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, gate 1..240)")


if __name__ == "__main__":
    main()
