"""Office Artifacts: the office printer as an ancient temple oracle.

A one-line museum placard for an ordinary office object, written as if
the object were an ancient artifact dug from a lost civilisation.
The program writes the placard to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, or /output by default), where the gate reads it.
"""

import os

TEXT = (
    "Printer, c. 2009. Steel and resentment. "
    "Oracle of the open-plan temple, consulted daily "
    "and understood never, fed paper and curses in equal measure."
)


def main() -> None:
    """Write the placard to entry.txt and echo it to stdout."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
