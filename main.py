import os

LINE = "Five stars for the food, one star for the career: you work all day, come home late, and still expect me to pretend the laptop is not my bed."


def write_entry(line: str) -> str:
    """Return the entry as one clean line."""
    # Collapse any extra whitespace so the joke stays a single clean line.
    # The cat's verdict is final: food five stars, career one star.
    cleaned = " ".join(line.split())
    if not 1 <= len(cleaned) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(cleaned)}")
    return cleaned


def main() -> None:
    entry = write_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
