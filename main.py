"""The Honest Excuse.

Writes one line: the excuse a person gives their boss for missing a
deadline, to /output/entry.txt.

Revised after comparing drafts against the brief in order and
against the field's crowded angles (90%-done, final_v2 renames,
meetings about the deadline, tomorrow-me, panic, quick questions):
(1) a boss might really accept it -- the work was finished on
Tuesday, it just went to the wrong place, so the excuse could
actually get someone off the hook; (2) funny by an unexpected
confession, not a stock traffic or sick-pet line -- the teller was
quietly hurt that no praise arrived; (3) honest, specific and small
enough to be true, told by someone who has stopped pretending;
(4) relatable -- everyone has posted in the wrong thread and
waited; (5) lands as one line, with "quietly hurt" sharpening the
first draft's flatter "wondering why" and the twist kept at the end.

Gate: UTF-8 text, 1-280 characters, not only whitespace.
"""

import os

ENTRY = "Sorry, I finished it on Tuesday, sent it to the wrong thread, and spent two days quietly hurt that nobody seemed impressed."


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
