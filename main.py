# SPDX-License-Identifier: MIT
"""Entry for make.fun: The Printer Apology.

Writes one line (at most 120 characters): an apology note from an
office printer to the people who keep jamming it, feeding it cheap
paper and swearing at it, to /output/entry.txt. Deterministic:
no randomness, no network, no input.

The joke: the printer apologises for the jam, lists its genuine
grievances (the cheapest paper, the screaming, being hit), then lands
the punch at the end -- it retaliated by eating the deadline itself.
Flat appliance voice, one idea, and the funny part is the printer
quietly going on strike, not the jam.
The line is 109 characters (verified by the assertion in main), inside
the 1-120 gate.
"""

import os

ENTRY = "I apologise for the jam. You fed me the cheapest paper, screamed, and hit me. So I ate your deadline instead."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, "entry must fit the 120-character gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
