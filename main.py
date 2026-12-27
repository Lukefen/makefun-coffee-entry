"""Entry for 'Two Drops Left: The Passive-Aggressive Coffee Machine Note'.

Writes the note to the contest output path. The entry is a single
family-friendly line of at most 180 characters, validated before writing.
"""

from pathlib import Path

ENTRY = (
    "Thank you for leaving two drops — just enough to prove coffee "
    "existed, not enough to share it. The pot sends its regards."
)
MAX_CHARS = 180  # brief cap for the taped note


def validate(entry: str) -> None:
    if entry != entry.strip() or "\n" in entry:
        raise ValueError("entry must be one line with no edge whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")


def main() -> None:
    validate(ENTRY)
    for out in (Path("output/entry.txt"), Path("/output/entry.txt")):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(ENTRY, encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
