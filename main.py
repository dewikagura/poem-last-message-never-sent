#!/usr/bin/env python3
"""Write one original poem about the last message never sent to /output/entry.txt.

Stdlib only. No network. Deterministic: the same poem on every run.
"""

import os

POEM = """Your name still finishes itself
when I type the first letter —
the phone remembers what the world forgot.

I wrote it in the kitchen, steam on the glass,
thank you for teaching me to drive in snow,
for the soup left simmering, for staying on the line
while I learned to say the hard thing out loud.

I never sent it. The number went quiet first —
a disconnected tone, a mailbox full,
a door that opens onto no one now.

So I keep the draft like a candle in a drawer,
lit only when the house is dark enough to need it,
and let the words do what they were always meant to do:

thank you. Thank you. It arrives here after all,
in this poem, where your name still finishes itself.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
