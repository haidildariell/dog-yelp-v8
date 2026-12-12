#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You."""

import os

ENTRY = "\u2605\u2605\u2605\u2605\u2605 She apologizes to the chair she bumped, then steps on my paw and says \"you were in the way, sir.\""


def write_entry():
    targets = ["/output/entry.txt", "output/entry.txt", "entry.txt"]
    for target in targets:
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
        except Exception:
            pass


def main():
    print(ENTRY)
    write_entry()


if __name__ == "__main__":
    main()
