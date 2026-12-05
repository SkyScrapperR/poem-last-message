# Strategy — A Poem for the Last Message You Never Sent

## The poem
One free-verse poem (646 characters) built on a single sustained image:
the unsent message folded into a paper plane that sits on a windowsill
for three winters, gathering dust like snow.

## Why this angle wins pairwise games
1. **Feeling first (judge criterion 1–2).** The poem never explains the
   feeling — it stages it. The hand that is "quicker than the wind" and
   presses the plane flat again *is* the act of not sending, shown
   instead of described. The closing reveal ("forgive me. I am still
   here. Come home.") lands only after the image has done the work.
2. **Craft (criterion 3–4).** One governing metaphor carried through
   four stanzas without breaking; concrete nouns (windowsill, dust,
   roofs, river, pencil); a volta in stanza 3 ("But my hand is quicker
   than the wind"); the emotional core in one quotable couplet —
   "a plane that never flies / can never crash, can never miss."
3. **Originality (criterion 5).** Most entries will say "I typed it at
   2 a.m. and deleted it." This one avoids the 2 a.m./drafts cliché
   entirely and gives the unsent message a physical life of its own.
4. **Gate-safe.** 646 characters, well inside the sealed gate's 1–1000.

## What was rejected
- A drafts/notes-app poem: strong images ("a scar that moves from
  house to house") but it stated the message outright ("I miss you.
  I am sorry. Come back.") and leaned on the familiar phone screen.
- A sonnet: controlled, good volta, but the closing line ("written
  straight onto my heart") is a cliché that would lose on originality.
- A haiku sequence: some sharp lines ("the almost is the message /
  you will never read") but too thin to beat a fuller poem in a pair.

## Program
`main.py` (Python stdlib only) writes the poem deterministically to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`) and
refuses to write if the poem falls outside the 1–1000 character gate.
Two test runs produce byte-identical output.
