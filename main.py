"""Wrong-fix apology entry: one line, at most 200 characters."""

import os

MAX_CHARS = 200

ENTRY_LINE = (
    "I fixed the bug with total confidence and deployed it proudly; the "
    "bug was in another file, another service, and arguably another career."
)


def emit_entry() -> None:
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
