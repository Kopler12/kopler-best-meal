"""Write the entry sentence to /output/entry.txt.

One sentence, at most 200 characters, about the best meal ever had.
No title, no explanation, no list -- just the sentence, standing alone.
"""

import os

ENTRY = (
    "At a plastic table in Yogyakarta, my grandmother ladled gudeg over warm rice, "
    "and the jackfruit's sweet smoke stayed on my tongue long after she went back inside."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text and not text.isspace()
    # One clean sentence: exactly one sentence-ending full stop, at the end.
    assert text.count(".") == 1 and text.endswith("."), "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
