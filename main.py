from pathlib import Path

OPENING_CLAUSE = "Sorry I missed the 9 AM call: my calendar said 9 PM"
CLOSING_CLAUSE = "and I was confidently preparing for a meeting 12 hours away."
ENTRY_TEXT = ", ".join((OPENING_CLAUSE, CLOSING_CLAUSE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
