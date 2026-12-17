"""Generate the submission file for the Works on My Machine bounty."""

import os


ENTRY = "It works on my machine because I never closed the terminal where it worked. That terminal is load-bearing."

MAX_CHARACTERS = 280


def validate_entry(entry: str) -> None:
    """Reject entries that violate the bounty's one-line format."""
    if not entry:
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError(f"entry must be at most {MAX_CHARACTERS} characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def write_entry(entry: str) -> None:
    """Validate the entry and write it without a trailing newline."""
    validate_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as output_file:
        output_file.write(entry)


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
