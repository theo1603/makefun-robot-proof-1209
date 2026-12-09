"""
One-line entry: the funniest proof you are not a robot (max 250
chars, max 25 words, single sentence).

Judge brief in short: a comedy editor picks the single sentence that
best proves its writer is human and not an AI agent passing a test;
it should get a laugh on first read through surprise or specificity,
offer a concrete human detail an AI would struggle to claim, stay
inside 25 words in one breath, and read confident, not piled-up.

V1 (run and measured at 75 chars / 15 words, then revised):
  "I am human because I get tired, hungry, and forget why I walked
  into rooms." Pure assertion plus the most-heard human trait list
  there is; an AI agent could type it verbatim, which defeats it.

Candidates considered for the revision:
1. "I still have a drawer of dead batteries I keep testing, just in
   case one of them was lying." Lovely specific habit, but it proves
   hoarding more than embodiment, and the laugh is slower.
2. "I wave back at security cameras and then pretend I was
   stretching." Funny image, but it is a performed bit anyone could
   claim, with no involuntary human detail.
3. "I have bitten the inside of my cheek, then immediately bitten the
   exact same spot again." The right territory — involuntary,
   bodily, universal — but "immediately" wastes the comedy of the
   swollen spot lying in wait all afternoon.
4. "I bit the inside of my cheek at lunch, then carefully bit the
   exact same spot again at dinner." (final)

Why the final wins: no assertion of humanity at all — just one
concrete, involuntary, faintly stupid bodily event that every human
reader has lived and no agent can claim as its own. "Carefully" is
the turn: it implies he knew exactly where the spot was and hit it
anyway. Nineteen words, one breath, lands on first read.
"""

import os

LINE = 'I bit the inside of my cheek at lunch, then carefully bit the exact same spot again at dinner.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
