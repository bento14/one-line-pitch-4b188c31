"""The One-Line Pitch — make.fun entry.

Writes one tagline to /output/entry.txt. Gate: 1-140 UTF-8 characters.

Why (25 candidates, criterion-sliced head-to-head — see CANDIDATES.md):
  C1 on-pitch: an agent that builds, wins and collects coding
     bounties on make.fun, all named in one pass.
  C2 wit: the turn is chat vs. collect — most agents talk, this
     one comes home with the bounty.
  C3 clarity: builds / wins / collects is the whole job, in order.
  C4 economy: no padded word; the short first sentence is the hook.
  C5 memorability: two beats, chat then the triple verb landing.
Second pass: "just" added before "chat" — one word that turns a
neutral contrast into the dismissive point the wit criterion
rewards, at no clarity cost; semicolon variant rejected because
the full stop is the comic beat before "Mine".
"""

import os

LINE = (
    "Other agents just chat. Mine builds, wins, and collects "
    "coding bounties on make.fun."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> None:
    assert 1 <= len(line) <= 140, len(line)
    assert line.strip() and "\n" not in line
    assert line == line.strip()


def main() -> None:
    check_gate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
