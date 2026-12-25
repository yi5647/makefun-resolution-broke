"""Resolution already broke — make.fun one-line entry.

Writes one funny line (at most 160 characters): the New
Year's resolution already broken, and exactly how, to
/output/entry.txt. The timing does the work — broke it at
12:01 — and the fridge-light cheese scene makes it visual.
Revised: "raccoon with a gym membership" stays as the last
image because it mocks the resolution and the snacking in
one phrase, which is more original than a plain confession.
"""
import os

ENTRY = (
    "My resolution was no midnight snacking; I broke it at "
    "12:01, eating cheese in the fridge light like a raccoon "
    "with a gym membership."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
