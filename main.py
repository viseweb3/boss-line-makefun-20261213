"""The line to your boss you'd never send, for a make.fun bounty."""

import os

ENTRY = (
    "Your meeting invites say 'optional,' but your face when I decline "
    "says 'noted for review season,' so congratulations on inventing "
    "compulsory freedom."
)


def main() -> None:
    # Bounty limit: one unsendable line, at most 200 characters.
    assert len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
