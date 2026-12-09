"""A cat's one-line review of its human's life choices.

Candidate lines considered:

1. "I sleep 16 hours a day and you still can't manage eight -- your
   life choices are a mess."
   Rejected: the sleep-hours bit is the most tired cat cliché there is,
   and it reviews the human's sleep schedule, not their life choices.
   There is no turn -- it just complains in a straight line.

2. "You chose the job over me, the money over naps, and you wonder
   why I knock things off tables."
   Rejected: knocking things off tables is a stock cat meme, and the
   ending only restates the complaint instead of turning it. The
   verdict never lands anywhere new.

3. "Feed me."
   Rejected: two words, no review of any life choice at all, and the
   single most overused cat line in existence.

Chosen line (178 characters):

"You traded the sunniest windowsill for a glowing rectangle, married
a spreadsheet, and ghosted every warm lap in your life -- all to
afford the expensive kibble you serve me late."

Why this one: it covers the whole brief in a single breath -- the
career (a glowing rectangle, a spreadsheet spouse), the hours (the
best sunbeam hours sold off), the relationships (every warm lap
ghosted), the money (the expensive kibble) -- and the punchline
turns at the very end, where all that striving collapses into the
one thing the cat actually grades on: the food still arrives late.
"""

import os

LINE = (
    "You traded the sunniest windowsill for a glowing rectangle, "
    "married a spreadsheet, and ghosted every warm lap in your life "
    "\u2014 all to afford the expensive kibble you serve me late."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
