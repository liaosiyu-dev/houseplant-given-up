"""Write the houseplant entry line to /output/entry.txt."""

import os
from pathlib import Path

# Final pick: the fake-plant insult is the most specific, accusatory grievance.
ENTRY = (
    "You watered me in March, called it a routine, then bought a fake plant "
    "for the shelf I can see from here — honestly, just turn me toward the wall."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
