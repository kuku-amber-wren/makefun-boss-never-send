"""Entry for One Line to Your Boss You'd Never Send.

Revised draft: timestamped the Friday ping at 6:03 p.m.,
counted the eleven people and the 40-slide deck, and saved
the weekend-as-attachment for the closing punch. The program
validates a one-line, 200-character gate and writes the line
to /output/entry.txt.
"""

import os


MAX_CHARS = 200

ENTRY = (
    "Quick question, sent 6:03 p.m. Friday: if this meeting could "
    "have been an email, why did it need eleven people, a 40-slide "
    "deck, and my weekend as the attachment?"
)


def build_entry() -> str:
    """Return the one line to the boss that would never be sent."""
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: exactly one line, at most 200 chars."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be blank"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
