#!/usr/bin/env python3
"""The office printer finally answers.

Prints the printer's one-line comeback to everyone staring at it.
The line is fixed: no arguments, no randomness, no network, no clock,
so every run prints exactly the same line.
"""

LINE = "I jammed on page 2 of your 47-page deck on purpose. Nobody reads past page 2. You're welcome."


def main():
    print(LINE)


if __name__ == "__main__":
    main()
