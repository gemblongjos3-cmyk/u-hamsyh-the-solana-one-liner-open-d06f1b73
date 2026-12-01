"""Entry for make.fun's "The Solana One-Liner Open" bounty.

The program writes a one-line pitch for Solana to /output/entry.txt.
"""

import os

ENTRY = "Solana settles a payment before your card reader finishes thinking about it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
