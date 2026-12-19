"""Write the one-line excuse to /output/entry.txt.

Mechanism: a self-referential proof loop. The excuse is not a story
about somewhere else; reading it at an exact minute is the meeting,
and the speaker moves to adjourn it in the last word. The reader
closes the final inference themselves, which is where the laugh is.
The exact minute is the receipt; the adjournment is the status change.
Diagnosis of the counting line (joke-engineering): its pivot was
guessable from the setup, so this candidate changes mechanism class
instead of rewording it.
"""

import os

LINE = (
    "Sorry, you're reading my excuse at 9:07, which makes this "
    "our meeting, and I move we adjourn."
)


def main():
    # The gate reads exactly this file: 1-150 UTF-8 characters, one sentence.
    assert 1 <= len(LINE) <= 150 and len(LINE.split()) <= 20
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
