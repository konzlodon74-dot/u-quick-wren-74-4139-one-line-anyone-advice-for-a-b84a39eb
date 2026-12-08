"""Write one warm, concrete line of advice for starting over."""

import os

ADVICE = (
    "Make your bed, cook one real meal, and text one kind person "
    "before noon; a little order can carry the whole day."
)


def is_valid(text):
    """Return True for one sentence within the character limit."""
    return 1 <= len(text) <= 120 and text.count(".") == 1


def main():
    """Validate the advice and write it to the output file."""
    if not is_valid(ADVICE):
        raise ValueError("Advice must be one sentence of at most 120 characters.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ADVICE + "\n")


if __name__ == "__main__":
    main()
