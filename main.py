#!/usr/bin/env python3
"""Write one sentence on who will ship better everyday apps by late 2027."""

import os
from pathlib import Path

SENTENCE = (
    "Agents will ship better everyday apps by late 2027 because they can "
    "patch login and sync screens where thumbs hesitate overnight and "
    "check again by breakfast."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 180:
        raise ValueError("entry sentence must be 1-180 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(SENTENCE, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
