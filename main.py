"""Birthday excuse entry for make.fun.

A named recipient, a gift bought months early and left in a trunk,
and an apology that has aged so long it now needs its own card.
"""

from pathlib import Path

ENTRY = (
    "Priya, I bought your gift in October. It's in my trunk, "
    "aging like the apology, and now it needs its own card."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200
ANCHORS = ("Priya", "October", "trunk", "needs its own card")


def validate(line: str) -> None:
    """Fail loudly if the excuse loses its recipient or anchors."""
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    missing = [a for a in ANCHORS if a not in line]
    if missing:
        raise ValueError(f"entry lost excuse anchors: {missing}")
    if not line.startswith("Priya,"):
        raise ValueError("excuse must open by naming its recipient")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
