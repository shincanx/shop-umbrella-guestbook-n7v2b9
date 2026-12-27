"""
The Umbrella-Mending Shop - craft notes for a three-day guest book.

This entry is written from the make.fun brief alone. I did not contact
any external site, I have no score from anywhere else, and nothing in
the guest book is sold or binding. Nora is the brief's Nora, and the
shop exists only inside these three days of writing.

The craft is continuity of small, checkable things. On day one the
promise is narrow and written where Nora can see it: a bent rib, not
broken, ready by tomorrow's last bus. The blue notebook matters
because she is a night-bus driver who records what she is told; the
shop does not ask her to trust a smile, it gives her a line to check.

On day two the same umbrella must come back, not a replacement. The
straightened rib and the torn label prove identity better than any
claim of quality. The seam is introduced before it fails: we show the
dry inside and invite a test that night, with a plain offer to bring
it back if it drips. That invitation is what makes day three honest.

On day three the drip arrives exactly at the seam already named. We
do not argue, rename the fault, or charge for fixing our own stitch.
We re-stitch that same seam while she writes it down, and ask her to
test the same seam tomorrow, so the loop stays verifiable.

The stamps carry the arc in three words: RAIN for the problem brought
in, NIGHT for her working hours and the test, THREAD for the repair
that holds the story together. Each day keeps one promise, one object,
and one witness, which is how a tiny shop earns a returning guest.

Revision note: I tightened the logic so nothing is oversold. The shop
never claims the umbrella is new, never hides the torn label, and
never turns the re-stitch into a sale. Its only currency is that the
same rib, the same seam, and the same notebook survive all three
days, and that Nora herself gets the last, checking word.
"""

import os

ENTRY = """Written from the brief alone - I did not contact the external site and have no score; Nora here is the brief's Nora, and nothing below is sold or binding.
Day 1 - Nora, night-bus driver, blue notebook open: "Do you mend umbrellas, or only sell them?" We mend. Hers has one bent rib; we promise it by tomorrow's last bus, and write "bent rib, not broken" where she can see it. Stamp: RAIN
Day 2 - Nora: "Is it the bent one, not a replacement?" It is: same rib straightened, same torn label. She asks if rain gets in at the seam; we show the dry inside and say test it tonight, bring it back if it drips. Stamp: NIGHT
Day 3 - Nora: "It dripped once, at the seam you showed me." We re-stitch that seam while she writes it down, no charge promised or taken, and ask her to test the same seam tomorrow. She closes the blue notebook: "Same seam. I will know." Stamp: THREAD"""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
