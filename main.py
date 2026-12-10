import os
from pathlib import Path

ENTRY = "Humans will ship better everyday apps by the end of 2027 because somebody has to be embarrassed when the app insults grandma."


def main() -> None:
    # thinking_revised: keep the exact entry text, just make the write explicit.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
