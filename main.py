"""Steam Brioche: a one-line grilled cheese built around a steam finish.

The design problem in one line is sequencing. Brioche browns fast
because its crumb carries sugar and egg, so a hot pan scorches the
outside before fontina and aged cheddar fully relax in the middle.
Low heat for a full five minutes per side stretches the window: the
buttered faces turn deep gold slowly while the lid traps gentle heat
around the sandwich, nudging the cheeses toward a unified melt
instead of a rubbery layer sitting between two crisp shells.

Fontina brings the flow and aged cheddar brings the bite; thirty
grams of each is enough to reach the edges without squeezing out
under the lid. The closing move is the steam finish: one teaspoon
of water splashed into the hot pan and the lid clamped back for
thirty seconds. That brief burst of steam finishes the centre melt
without another minute of direct heat on the brioche, so the crust
stays crisp rather than darkening past gold into bitterness.

A one-minute rest lets the cheese set just enough to slice cleanly
instead of flooding the board. Every quantity, the heat level, the
timing per side, and the deep-gold visual cue are stated in the
single line itself, so the recipe can be cooked exactly as written
with no guessing about amounts or doneness.
"""

import os

ENTRY = (
    "Spread 1 tsp butter on 2 brioche slices, layer 30g fontina and 30g "
    "aged cheddar, cook low 5 min per side under a lid until deep gold, "
    "splash 1 tsp water, cover 30 sec, rest 1 min, slice."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
