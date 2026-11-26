"""Write the one word for the whole internet to /output/entry.txt.

Stdlib only. Deterministic: the entry is a fixed literal, and the program
asserts its own gate (one word, 1-30 characters, lowercase letters only,
no spaces, numbers or punctuation) before writing.

Nothing is written unless every assertion passes, so a bad entry fails
loudly instead of producing a bad file.
"""

import os
import re

ENTRY = "feral"


def main() -> None:
    assert 1 <= len(ENTRY) <= 30, f"entry length {len(ENTRY)} outside 1-30"
    assert re.fullmatch(r"[a-z]+", ENTRY), "entry must be one lowercase word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
