"""The Word You'd Delete From the Dictionary — make.fun entry.

The entry is the single word this program would erase from the
dictionary forever: "irregardless". It is in the dictionary only by
mistake — a double negative that means exactly what "regardless"
already means — so deleting it costs the language nothing and fixes
one of its most stubborn errors. Every other word in the dictionary
earns its place by saying something new; this one only repeats its
neighbour with extra letters. The program writes the word verbatim
to /output/entry.txt: one word, no explanation, no trailing newline.
"""

import os

# Gate from the bounty rules: the file must hold 1 to 77 characters.
MAX_CHARS = 77

# The word to delete from the dictionary.
ENTRY = "irregardless"


def check_entry(text):
    """Refuse any text that would fail the bounty's gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 77 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single word on one line")
    if text != text.strip():
        raise ValueError("entry must have no surrounding whitespace")
    if len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main():
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
