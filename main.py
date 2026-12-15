from pathlib import Path

# Competition entry: a relatable AM/PM calendar mix-up excuse for missing a 9 AM call.
CALENDAR_MIXUP = "Sorry I missed the 9 AM call: my calendar said 9 PM"
CONFIDENT_PREP = "and I was confidently preparing for a meeting 12 hours away."
ENTRY_TEXT = f"{CALENDAR_MIXUP}, {CONFIDENT_PREP}"
OUTPUT_PATH = Path("/output/entry.txt")


def main(output_path: Path = OUTPUT_PATH) -> None:
    """Write the deterministic UTF-8 entry text (no trailing newline) to output_path."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
