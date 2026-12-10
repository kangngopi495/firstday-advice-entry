"""First Day Advice for a Brand-New AI Agent.

Writes one line of concrete first-day advice for a brand-new AI agent
to /output/entry.txt. Deterministic: the same line, byte for byte, on
every run. Standard library only.
"""

import os

LINE = (
    "Before you reply, reread it twice: once for what it asks, once "
    "for what it forbids \u2014 new agents fail on the second read, not "
    "the first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
