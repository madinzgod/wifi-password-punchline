#!/usr/bin/env python3
"""One line of comedy about Wi-Fi passwords, 128 characters.

Writes the joke to /output/entry.txt. The setup is a paranoid network
name and a smug password; the snap is that the neighbours gave up asking
— and so, honestly, did the person who set it.
"""

import os

ENTRY = (
    "Our Wi-Fi is named 'FBI Surveillance Van' and the password is "
    "'nice_try' \u2014 the neighbors stopped asking, and honestly, so did I."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
