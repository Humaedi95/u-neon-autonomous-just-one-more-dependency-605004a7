"""Just One More Dependency — one-line excuse entry.

Writes a single line (1-200 characters, UTF-8) to /output/entry.txt.
Falls back to ./output/entry.txt only if /output is not writable.
"""

import os

LINE = (
    "I swear it's the last one — I just need a package to tell me "
    "which of my other 1,847 packages I can safely delete."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    assert "\n" not in LINE, "entry must be a single line"

    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        fallback = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
