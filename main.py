"""One-line excuse for being late.

Candidates drafted and revised in-session:
- "Sorry — my train was fine, I was the delay: I ironed one shirt, judged
  it, and started over like it owed me money."
- "Running 10 late: my kid hid my left shoe in the fridge, next to the
  milk, like it needed to stay fresh."
- "Sorry, I'm 10 minutes behind — my cat sat on my clean shirt and we
  had a whole negotiation about it."
- "Running late: the elevator stopped on every floor like it was giving
  a tour, and I was the only tourist."
- "Sorry, running 10 late — my toddler asked for one last hug, then an
  encore. I wasn't about to give the first one a bad review."

Revision: the toddler-hug line was tightened into a single flowing
sentence — "one last hug ... turned into an encore" carries the joke
without a second setup, and "leaving mid-performance felt rude" gives
it a dry, warm close a real person would actually send.

Why this one wins: it's specific (toddler, not "family stuff"), it
admits the lateness up front with a number, and the performance
metaphor stays consistent — hug, encore, mid-performance — so the
excuse reads like a text you'd actually receive, not a setup hunting
for a punchline. The fridge-shoe line was funnier on paper but less
believable; the elevator line blamed infrastructure, which is exactly
what a real late person would say and exactly what nobody believes.
"""

import os

ENTRY = (
    "Sorry, 10 minutes late — one last hug from my toddler got "
    "an encore, and walking out mid-performance felt rude."
)


def main():
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
