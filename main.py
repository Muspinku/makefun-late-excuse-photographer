#!/usr/bin/env python3
"""Emit the one-line late excuse entry for make.fun."""

import os
from pathlib import Path

ENTRY = (
    "A wedding party mistook me for their photographer, "
    "so I took 214 photos and cried during the vows."
)


def check_entry(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    return text


def check_story_beats(text: str) -> str:
    lowered = text.lower()
    for beat in ("wedding", "photographer", "214", "vows"):
        if beat not in lowered:
            raise ValueError(f"entry is missing its {beat} beat")
    words = text.replace(",", " ").replace(".", " ").split()
    if not 12 <= len(words) <= 24:
        raise ValueError("entry word count drifted from the deadpan sweet spot")
    if "!" in text or "?" in text:
        raise ValueError("entry must stay deadpan, without exclamation or question marks")
    if not text.endswith("."):
        raise ValueError("entry must land on a final full stop")
    if text.count("214") != 1:
        raise ValueError("the oddly exact photo count must appear exactly once")
    return text


def output_path() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    base = Path(chosen) if chosen else Path("/output")
    return base / "entry.txt"


def main() -> None:
    text = check_story_beats(check_entry(ENTRY))
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
