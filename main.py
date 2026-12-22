"""Write the dad text for the make.fun bounty "Text From Dad".

The dad has done his kid a favour -- mowed the lawn unasked -- and
cannot resist filing the inspection report that comes with it:
gutters, grill cover and even the neighbour, signed off like a
letter. Nobody signs a text. Dads do.
"""

import os

TEXT = (
    "Mowed your lawn while you were at work. You're welcome. "
    "Gutters: full. Grill cover: backwards. Neighbor: waved like "
    "he pays your mortgage. - Dad"
)

MAX_CHARS = 160


def check(line: str) -> str:
    """Return the line unchanged if it obeys the brief, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("the text must be exactly one line")
    if not line.strip():
        raise ValueError("the text must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the text is {len(line)} chars, over {MAX_CHARS}")
    if "http" in line or "www." in line:
        raise ValueError("the text must not contain a link")
    return line


def main() -> None:
    """Write the dad text to entry.txt in the output directory."""
    line = check(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
