#!/usr/bin/env python3
"""Write a one-line Wi-Fi router confession to entry.txt."""

import os

LINE = (
    "I die at 11:58 p.m. because after 6 years of 4K finales, "
    "the microwave, and 47 devices named 'iPhone,' two minutes "
    "of darkness is my only union break."
)


def main() -> None:
    """Write LINE plus a trailing newline, preferring /output."""
    candidates = ["/output", os.path.join(os.getcwd(), "output")]
    last_error = None

    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            return
        except OSError as error:
            last_error = error

    raise last_error


if __name__ == "__main__":
    main()
