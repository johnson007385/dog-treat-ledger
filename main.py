"""Deterministic one-line entry: writes the line to /output/entry.txt."""
import os

LINE = 'I have been a good boy for 11 straight minutes, a personal record. Please update the treat ledger immediately.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
