"""One-Sentence Moon Restaurant Review entry.

Writes a single-sentence restaurant review of the Moon to
/output/entry.txt. Standard library only, no network, no input files.
"""

import os

def build_review():
    """Assemble the single-sentence review from its clauses."""
    parts = [
        "Four stars for the Apollo 11 Café: our table wobbles on "
        "Armstrong's footprint under glass and the heritage-dust fee "
        "stings, but the Aldrin booth's Earthshine tart is worth it, "
        "as my napkin slid into a bootprint and looked like a flag.",
    ]
    return "".join(parts)


def write_entry(text, path):
    """Write the review text to path as UTF-8 with no added newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    write_entry(build_review(), "/output/entry.txt")


if __name__ == "__main__":
    main()
