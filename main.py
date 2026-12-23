#!/usr/bin/env python3
"""One Image Prompt That Always Works - make.fun entry.

Writes a two-line entry.txt. Line 1 is a reusable image prompt with a
[subject] slot. Line 2 names the one detail the prompt forces.
Gate: UTF-8 text, 1 to 140 characters in total, exactly two lines.

Tournament, 16 candidates scored 1-5 on reusability / detail
believability / paste-readiness, totals counted with the newline:
  peeling sage-green paint by a plaster wall   5/5/5 = 15, 135 chars
  fence-slat stripes in a long shadow          5/4/5 = 14, 132 chars
  taped crack in a lower windowpane            4/5/5 = 14, 135 chars
  line drawn in window condensation            4/5/5 = 14, 135 chars
  peeling poster corner on a brick wall        4/5/5 = 14, 137 chars
  taped X on studio floorboards                4/5/5 = 14, 130 chars
  clear track pressed in dust                  5/4/5 = 14, 138 chars
  dust motes in a shaft of window light        4/4/5 = 13, 138 chars
  long shadow on plain ground                  5/3/5 = 13, 130 chars
  worn shiny spot where hands touch most       5/3/4 = 12, 137 chars
  curled brown leaf, cobweb strand, scuffed threshold and chipped
  terracotta saucer all ran over 140 chars in total and were cut.

Winner notes: eye level and a plaster wall hold for a person, a dog,
a cake, a watch, a plant, a bicycle or a car. Raking sun is light,
not a second detail. The one forced detail is a curl of peeling
sage-green paint, named in the same words on line 2. Variants with
palm-sized or beside it were tried; they cost the photo grammar or
landed on exactly 140 chars, so the shorter text kept the tie-break.
"""

import os
import sys

ENTRY = (
    "Eye-level photo of [subject] by a plaster wall, raking sun, "
    "one curl of peeling sage-green paint.\n"
    "One curl of peeling sage-green paint."
)


def targets():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        yield os.path.join(out_dir, "entry.txt")
    yield "/output/entry.txt"
    yield os.path.join("output", "entry.txt")


def main() -> int:
    if not 1 <= len(ENTRY) <= 140 or len(ENTRY.splitlines()) != 2:
        print(f"error: entry is {len(ENTRY)} chars, gate is 1-140, two lines",
              file=sys.stderr)
        return 1
    for path in targets():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            # Read it back: the file on disk is what gets judged, so a
            # short or altered write must not pass as success.
            with open(path, "r", encoding="utf-8") as handle:
                if handle.read() != ENTRY:
                    continue
        except OSError:
            continue
        print(f"wrote {len(ENTRY)} chars, 2 lines, to {path}")
        return 0
    print("error: no writable output target", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
