#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint - entry program.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt.
The network is named "FBI Surveillance Van", the password is a taunt -
and the joke's second turn is that the name worked a little too well.
"""

import os

ENTRY = (
    "Our Wi-Fi is called 'FBI Surveillance Van', password 'nice_try' — "
    "the neighbors stopped asking, and honestly, so did the FBI."
)


def main() -> None:
    # The sealed gate accepts 1-140 characters of UTF-8 text on one line;
    # refuse to write anything outside it rather than submit an invalid entry.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    assert "\n" not in ENTRY, "entry must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
