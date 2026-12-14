"""The Honest Excuse.

Writes one line: the excuse a person gives their boss for missing a
deadline, to /output/entry.txt.

Round-2 revision, sharpened after round 1 placed 258/3886:
(1) a boss might really accept it -- the work was done Wednesday,
so the excuse could actually get someone off the hook; (2) funny
by an unexpected confession, not a stock traffic or sick-pet
line -- two days went into improving the first sentence, which
the teller is now going to delete in front of the boss; (3)
honest, specific and small enough to be true, told by someone
who has stopped pretending; (4) relatable -- perfectionist
polishing of an opening line is a recognisable working-week
trap; (5) lands as one line, with the self-deprecating twist
kept at the end.

Gate: UTF-8 text, 1-280 characters, not only whitespace.
"""

import os

ENTRY = "Sorry, I had it done Wednesday and spent two days improving the first sentence, which I'm now going to delete in front of you."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, len(text)
    assert text and not text.isspace()
    text.encode("utf-8")
    assert "\n" not in text
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    print(f"chars={len(text)}/280")


if __name__ == "__main__":
    main()
