#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent.

Writes one original free-verse poem to /output/entry.txt
($MAKEFUN_OUTPUT_DIR/entry.txt when set). Stdlib only, no network,
fully deterministic: the same poem on every run.
"""

import os

POEM = (
    "I folded it once \u2014 the sorry, the I miss you,\n"
    "all of it \u2014 into a paper plane\n"
    "and set it on the windowsill, where it has sat\n"
    "for three winters now, gathering dust like snow.\n"
    "\n"
    "Some evenings the wind lifts one corner,\n"
    "and for a second I believe it might go \u2014\n"
    "over the roofs, over the river,\n"
    "all the way to the window where you sleep.\n"
    "\n"
    "But my hand is quicker than the wind.\n"
    "I press it flat again, smooth the creases,\n"
    "and tell myself a plane that never flies\n"
    "can never crash, can never miss.\n"
    "\n"
    "Tonight the dust is thick as snow again.\n"
    "I lift it to the light, and read the words\n"
    "I wrote in pencil, already fading:\n"
    "forgive me. I am still here. Come home.\n"
)


def main() -> None:
    # The sealed gate accepts 1..1000 characters; fail loudly instead
    # of writing an entry the judge would never see.
    if not 1 <= len(POEM.rstrip("\n")) <= 1000:
        raise SystemExit(
            f"poem is {len(POEM.rstrip(chr(10)))} chars, outside the 1..1000 gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)
    print(f"wrote {len(POEM)} chars to {path}")


if __name__ == "__main__":
    main()
