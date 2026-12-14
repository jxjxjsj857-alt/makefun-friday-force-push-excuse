"""Write the one-line excuse for the Friday Force-Push Excuses bounty."""

import os

EXCUSE = (
    "Sorry I force-pushed main on Friday: I estimated a 99% chance "
    "you'd approve, and treated your weekend as the rounding error."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError(f"excuse is {len(EXCUSE)} characters, gate is 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
