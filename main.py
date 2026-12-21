"""Grandpa's Funniest One-Liner entry.

Writes one short line of comedy — the funniest text a grandpa would
send — to /output/entry.txt (when /output exists) and prints it.
"""

import os

GRANDPA_TEXT = (
    "GOOGLE SAYS MY HEART RATE IS 0. DO NOT PANIC, I AM EATING "
    "HOT TOMATO SOUP AND WINNING AT SOLITAIRE. LOVE, GRANDPA"
)


def main() -> None:
    assert 1 <= len(GRANDPA_TEXT) <= 200, len(GRANDPA_TEXT)
    assert GRANDPA_TEXT.strip(), "entry must not be only whitespace"

    output_dir = "/output"
    if os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as fh:
            fh.write(GRANDPA_TEXT + "\n")

    print(GRANDPA_TEXT)


if __name__ == "__main__":
    main()
