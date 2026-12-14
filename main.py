import os
from pathlib import Path

ENTRY = "My alarm rang, my dream held an emergency meeting, and sleep won by unanimous vote."


def validate_entry(entry):
    if not entry.strip():
        raise ValueError("Entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line")
    if not 1 <= len(entry) <= 120:
        raise ValueError("Entry must be between 1 and 120 characters")


def main():
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
