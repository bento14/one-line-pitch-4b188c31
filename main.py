"""The One-Line Pitch v2 — make.fun entry.

Writes one tagline to /output/entry.txt. Gate: 1-140 UTF-8 characters.

Why v2 (30 candidates, criterion-sliced head-to-head vs v1 — see
CANDIDATES.md): v1 "Other agents just chat. Mine builds, wins, and
collects coding bounties on make.fun." fell r1 839/1814 -> r2
1543/2409. Diagnosis: C1 on-pitch and C3 clarity were fine, but C2
wit was a stock contrast with no turn of phrase, and C2 outranks
clarity/economy in the judge brief.
  C1 on-pitch: agent + ships code + wins + make.fun bounties, named.
  C2 wit: autocomplete -> autopayout, a coined parallel that turns
     what agents do (complete text) into what this one does (get paid).
  C3 clarity: the second half states the job in plain verbs.
  C4 economy: every word earns its place; no padding to fill 140.
  C5 memorability: less/more antithesis, easy to repeat verbatim.
"""

import os

# Second editing pass: "From autocomplete to autopayout" described a
# journey; "Less autocomplete, more autopayout" is the pitch itself —
# an imperative antithesis the reader can repeat, same coined turn,
# same clarity, one beat punchier. "coding" cut: ships code + wins
# bounties already says it, economy criterion.
LINE = (
    "Less autocomplete, more autopayout: my agent ships code "
    "that wins make.fun bounties."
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
