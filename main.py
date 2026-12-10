#!/usr/bin/env python3
"""Write a one-line Wi-Fi password joke to the entry file.

The joke turns on the password itself: a cafe that makes the login
double as an order. Stdlib only and deterministic.
"""

import os
from pathlib import Path

MAX_CHARS = 140
# Revised for economy: the colon lets the punchline snap in one breath,
# with no explanatory clause between the password and the turn.
LINE = "The café Wi-Fi password is 'buyacoffee': not security, just the menu with consequences."


def main() -> None:
    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")

    # Verify exactly what landed on disk against the gate.
    written = destination.read_text(encoding="utf-8")
    assert written == LINE + "\n", "entry file does not match the joke"
    body = written.strip()
    assert body, "entry must not be blank"
    assert "\n" not in body and "\r" not in body, "entry must be one line"
    assert 1 <= len(body) <= MAX_CHARS, f"entry is {len(body)} chars, limit {MAX_CHARS}"
    print(f"wrote {len(body)} chars to {destination}")


if __name__ == "__main__":
    main()
