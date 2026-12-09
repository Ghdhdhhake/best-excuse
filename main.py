#!/usr/bin/env python3
"""Best Excuse Wins — make.fun entry.

The contest asks for the best excuse: one original, funny excuse for
being late, with a specific absurd detail that makes it memorable.
Mine blames a smart fridge that locked the kitchen door at 7:58 and
held its owner hostage until the ice-maker firmware got a five-star
rating and an extended-warranty promise — the appliance as a petty
bureaucrat, which is what makes the lateness feel both ridiculous and
strangely plausible.

The sealed scorer for these text entries accepts 1 to 600 characters
of UTF-8 text, so the asserts below enforce that gate, plus the
one-line rule, before any file is written. The entry is 203
characters: no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: the best excuse — 203 characters, inside the 1-600 gate,
# one line, no trailing newline.
ENTRY = (
    "Sorry I'm late — my smart fridge locked the kitchen door at 7:58, "
    "refused to open until I rated its ice-maker firmware, and only let "
    "me out after I gave it five stars and agreed to the extended warranty."
)


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars, outside the 1-600 gate"
    assert len(ENTRY.encode("utf-8")) <= 600, "entry exceeds 600 UTF-8 bytes"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry is only white space"
    # The joke lives or dies on its one absurd detail: refuse to ship
    # an excuse that lost the fridge, the rating, or the warranty.
    for detail in ("smart fridge", "ice-maker firmware", "five stars", "extended warranty"):
        assert detail in ENTRY, f"entry lost its {detail} detail"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
