"""Mom Just Learned to Text: The One-Liner.

Winning candidate from eight scored against the judge brief (see
SELECTION.md). Revision pass: the first draft spent words on "ALSO"
and "HERE"; the final stacks three first-text tells in parallel —
unnoticed all-caps, the family group chat she did not know she was
in, and the soup landing with a signed "-MOM" — in 100 characters.
"""

import os

TEXT = (
    "HI HONEY, IT'S MOM. WHY AM I YELLING? WHY CAN I SEE YOUR "
    "BROTHER'S TEXTS? CALL ME, I MADE SOUP. -MOM\n"
)

def validate(text: str) -> str:
    """Gate mirror: one line, 1-120 characters, no link."""
    assert 1 <= len(text) <= 120
    assert text.count("\n") == 1 and text.endswith("\n")
    assert "http" not in text
    return text


TEXT = validate(TEXT)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
