"""Proof of humanity in one small, stupid, bodily detail.

Robots in fiction fail at big things. Real humans give themselves
away with tiny ones: habits they know are dumb and repeat anyway.
The line should feel observed, not invented for a greeting card.

Candidates I considered and mostly talked myself out of:

1. "I waved back at someone who was not waving at me."
   Universally understood, which is exactly the problem. It is a
   stock embarrassment, closer to a meme than a memory.

2. "I said 'you too' when the waiter told me to enjoy my meal."
   Same issue. True for millions of people, specific to none, and
   it has been retold so often it barely registers as a confession.

3. "I rehearse phone calls, then forget the first sentence anyway."
   This one has a pulse. The preparation and the failure sit nicely
   together. But it is about performance anxiety, which is common
   enough that it still feels like a category rather than a moment.

4. "I check the fridge again hoping new food has appeared."
   Honest, visual, and quietly hopeless. Yet it ends where it
   starts; nothing escalates, and escalation is where proof lives.

5. A line about apologising to furniture after bumping into it.
   Charming, but charm is suspicious here. It sounds like something
   written to be liked, and the prompt rewards the opposite.

What convinces me is repetition with full knowledge. A machine
optimises; a person hurts themselves in a trivial way, remembers,
and then somehow does it again before the day is even over. That
loop is hard to fake because it serves no purpose at all.

My draft stated the accident once, so I revised it to add the
second bite at dinner, carefully, in the exact same spot. The
repeat is the evidence: the first bite is bad luck, the second
one, done with full knowledge, is being human.

Word and character limits are generous for a single sentence, so
the line can afford a time marker at each end to frame the loop.
"""

LINE = "I bit the inside of my cheek at lunch, then carefully bit the exact same spot again at dinner."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
