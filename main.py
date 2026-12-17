"""Excuse for eating the last Christmas cookie, framed as heroism."""
import os
from pathlib import Path

TEXT = (
    "I ate it to save you from temptation; heroism is just "
    "snacking with better PR."
)
CHAR_LIMIT = 120  # family-friendly, no brands, no links


def write_entry() -> str:
    assert len(TEXT) <= CHAR_LIMIT
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    return TEXT


if __name__ == "__main__":
    print(write_entry())
