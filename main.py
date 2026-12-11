"""Restart Required to Update: The Honest One-Line Popup.

Writes the single honest popup line to /output/entry.txt.
"""

import os

LINE = (
    "Restart required: this update moves the search bar 6 pixels left "
    "so your 40 unsaved tabs, the tax form on page 9, and "
    "'flights to Lisbon' close in 10 seconds. "
    "[Restart now] [Remind me in 10 seconds]"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
