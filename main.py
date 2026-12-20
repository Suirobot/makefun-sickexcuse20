"""One-line excuse for calling in sick.

The joke: the coffee coughs back, so both the narrator and the
drink need a doctor to talk about boundaries.
"""

from pathlib import Path

ENTRY = (
    "I can't come in today: I coughed into my coffee, it coughed back, "
    "and now we're both seeing a doctor about boundaries."
)
MAX_CHARS = 160


def validate(text: str) -> str:
    """Check the entry obeys the one-line contract."""
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit {MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    return text


def emit(text: str) -> None:
    """Write the entry to the output file and stdout."""
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


def main() -> None:
    emit(validate(ENTRY))


if __name__ == "__main__":
    main()
