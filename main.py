#!/usr/bin/env python3
"""Write the worst sentence in a code review to /output/entry.txt.

Why this line works as the worst sentence in a code review
-----------------------------------------------------------
The sentence is a small trap in three beats:

1. "Approved, but ..." — the approval is given and instantly taken
   back. The author is told the code is fine and still has to change
   it, which is the most deflating shape a review comment can take.
2. "please rename `doStuff()` to something that explains what it
   does" — a reasonable request on its face. Every reviewer has asked
   for a clearer name, so it sounds like something a real person
   would actually say across a desk.
3. "like `doStuff2()`" — the punchline. The reviewer's own example
   of a descriptive name explains nothing at all: it is the same
   meaningless name with a 2 on the end. The suggested "fix" makes
   the name worse, not better, and the author now has to argue with
   an approval.

It is specific about real review work (a function name in a diff),
it needs no setup, and its angle is fresh — not a stock complaint
about compiling, tests, or "works on my machine".
"""

from pathlib import Path

LINE = "Approved, but please rename `doStuff()` to something that explains what it does, like `doStuff2()`."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(LINE, encoding="utf-8")
