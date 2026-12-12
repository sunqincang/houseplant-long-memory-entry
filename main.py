"""Write the houseplant's one-line note to the person who forgot it.

The note is printed to /output/entry.txt (the make.fun program/v1
harness path). One line, passive-aggressive through courtesy, one
concrete piece of plant life, no setup and no explanation.
"""

import os


NOTE = (
    "No rush -- my leaves have only drooped far enough to see the "
    "floor now, and the floor is lovely company."
)


def main() -> None:
    text = NOTE.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"note is {len(text)} chars, must be 1-200")
    if "\n" in text:
        raise SystemExit("note must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
