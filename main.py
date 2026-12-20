"""One text from a dog who remembers exactly how the evening went.

The joke is built like the dog experienced it: a long, loyal listening
session, then one small betrayal at feeding time. The final clause
reassigns the blame, because from the dog's side of the bowl the owner
caused the whole text by feeding the cat first.
"""

import os

# The dog keeps receipts: forty-two minutes of tears about Greg, then
# the cat gets fed first. Greg, unfortunately, had a point.
DOG_TEXT = (
    "you cried to me for 42 minutes about Greg, then fed the cat first. "
    "Greg was right about one thing: you play favorites."
)


def write_entry() -> None:
    """Write the single dog text where the grader expects to find it."""
    # The gate allows 1 to 160 characters on one line; fail loudly in
    # local testing rather than shipping a text the scorer would refuse.
    assert 1 <= len(DOG_TEXT) <= 160, len(DOG_TEXT)
    assert "\n" not in DOG_TEXT
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(DOG_TEXT + "\n")


if __name__ == "__main__":
    write_entry()
