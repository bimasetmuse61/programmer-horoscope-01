#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single fresh horoscope line (second person, forecast about the
days ahead) to /output/entry.txt. Deterministic, standard library only.
"""

import os

LINE = (
    "The stars say your code review will finally be approved this week "
    "\u2014 by the same teammate who will page you at 3 a.m. to ask what it does."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
