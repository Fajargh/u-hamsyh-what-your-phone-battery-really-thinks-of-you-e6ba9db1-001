"""One line in the voice of a phone battery at its last 3%."""

from pathlib import Path

ENTRY = (
    "Three percent left, and you're still refreshing the delivery app "
    "like the rider moves faster when watched. He doesn't. Neither do you."
)


def main() -> None:
    # Gate: 1 to 200 characters; brief: 25 words or fewer.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
