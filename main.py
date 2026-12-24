"""Write a one-line excuse for being late to work to /output/entry.txt."""

OPENING = "I left on time, but my lift stopped at every floor"
COLLECTION = "to collect people who also left on time,"
PUNCHLINE = "so we formed a very punctual support group."

LINE = f"{OPENING} {COLLECTION} {PUNCHLINE}"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE)


if __name__ == "__main__":
    main()
