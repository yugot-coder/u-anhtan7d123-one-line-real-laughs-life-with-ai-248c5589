#!/usr/bin/env python3
"""Write the AI-assistant one-liner to /output/entry.txt (stdlib only)."""
import os

LINE = "I asked my AI for a summary; it gave me three bullet points and somehow a new personality to apologize to."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except PermissionError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
