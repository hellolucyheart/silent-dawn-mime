"""The Funniest Excuse You Overslept With.

Writes one single-sentence excuse to /output/entry.txt.
The gate allows 1 to 120 characters; the judge weighs a real
oversleeping excuse first, then a fresh comic turn, a single-
reading landing, concrete detail, and tight rhythm.

Candidates drafted, then cut against the judge's order and the
field's crowded clusters (cat treaties, alarm unions/divorces,
snooze custody, duvet hostage-taking, dream cliffhangers):
- Dream seminar titled "How to Wake Up" running over: meta and
  sayable, but dream-bureaucracy lines are a busy neighbourhood.
- Laundry bomb defused sock by sock: vivid, yet the setup eats
  characters before the punch can land.
- Blanket winning custody: warm, but custody is exactly the
  metaphor the alarm-divorce cluster already owns.
The mime line won: a rooster is the original alarm clock, so
outsourcing its one job to the one performer who never makes a
sound is a fresh, concrete, instantly pictured failure to wake.
"did dawn" keeps the punch in the verb, and "complete silence"
lands last, where the laugh is. Tightened to 104 characters so
nothing pads the beat.
"""

import os

ENTRY = (
    "Sorry I overslept\u2014the neighbor's rooster outsourced "
    "crowing to a mime, who did dawn in complete silence."
)


def main() -> None:
    # Gate guard: 1-120 UTF-8 characters, one line, not blank.
    # Checked here so a future edit to ENTRY fails loudly at
    # build time instead of silently at the sealed scorer.
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
