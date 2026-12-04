#!/usr/bin/env python3
"""Write the newspaper headline from crypto's last day to /output/entry.txt.

Deterministic, no network, no randomness, no LLM calls: the headline is a
constant string, chosen for dark humour and newspaper voice. The obituary
format ("dead at 17", "in lieu of flowers") is the joke: crypto is dead,
yet the family still asks to be paid in crypto.
"""

import os

HEADLINE = "CRYPTO DEAD AT 17; FAMILY ASKS THAT IN LIEU OF FLOWERS, SEND MORE CRYPTO"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
