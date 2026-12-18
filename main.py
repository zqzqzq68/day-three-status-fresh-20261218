"""Write the one-line status update for the make.fun bounty."""

from pathlib import Path


LINE = (
    "Day three update: the five-minute task is finished, and I am "
    "spending today drafting the apology for calling it five minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
