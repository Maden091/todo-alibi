from pathlib import Path

ENTRY = "The 2024 TODO remains because deleting it voids the warranty on three adjacent workarounds."


def validate_entry(entry: str) -> None:
    """Ensure the entry is a single line with required tokens and word count."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line.")
    if "TODO" not in entry or "2024" not in entry:
        raise ValueError("Entry must contain both 'TODO' and '2024'.")
    word_count = len(entry.split())
    if not (8 <= word_count <= 20):
        raise ValueError(f"Entry word count must be between 8 and 20, got {word_count}.")


def main() -> None:
    validate_entry(ENTRY)
    print(ENTRY)
    try:
        Path("/output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
