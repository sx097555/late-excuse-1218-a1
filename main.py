#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work (make.fun $2)."""
import os

ENTRY = "ExcusePro generates a boss-proof late excuse in one tap — 'my alarm filed for divorce and took the snooze button.' Download before your next shift."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
