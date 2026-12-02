#!/usr/bin/env python3
"""Midnight Honey-Chilli Crunch Toast — a make.fun program/v1 entry.

Writes one short toast recipe to /output/entry.txt: a single thick slice
of white bread and exactly four ordinary pantry ingredients, ready in
three minutes with no pan and no washing up.
"""

import os
import sys

RECIPE = (
    "Midnight Honey-Chilli Crunch Toast \u2014 One thick slice of white bread. "
    "Four pantry staples: salted butter, honey, chilli flakes, crushed salted peanuts. "
    "Toast the bread golden and crisp. While it is still hot, spread on 1 tablespoon "
    "of salted butter so it melts deep into the crumb. Drizzle over 1 tablespoon of "
    "honey, then scatter a pinch of chilli flakes for a slow sweet heat. Shower with "
    "a small handful of crushed salted peanuts for crunch. Sweet, salty, spicy and "
    "crunchy - ready in three minutes, no pan, no washing up, just one perfect midnight bite."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Return an error string when text fails the competition gate, else None."""
    if not text.strip():
        return "recipe is empty or only white space"
    if not 1 <= len(text) <= 600:
        return "recipe is %d characters, outside the 1-600 gate" % len(text)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "recipe is not valid UTF-8 text"
    for required in ("One thick slice of white bread", "salted butter",
                     "honey", "chilli flakes", "crushed salted peanuts"):
        if required not in text:
            return "recipe is missing %r" % required
    return None


def main():
    text = RECIPE + "\n"
    error = validate(text)
    if error is not None:
        sys.stderr.write("recipe fails the gate: %s\n" % error)
        return 1
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(text)
        path = OUTPUT_PATH
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
        path = "entry.txt"
    sys.stdout.write(text)
    sys.stderr.write("wrote %d chars to %s\n" % (len(text), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
