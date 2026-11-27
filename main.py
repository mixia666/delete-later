"""No More Later — the word I'd delete from the dictionary.

Erase "later" and procrastination loses its only hiding place:
nothing can be postponed, deferred or saved for a rainy day,
because the language no longer has a word for putting it off.
Every promise, chore and deadline becomes a now-or-never.

The entry itself is exactly that one word, nothing attached.
"""

import os

WORD = "later"


def main():
    # One word, spelled correctly, with nothing added around it.
    assert WORD == WORD.strip() and " " not in WORD and WORD.islower()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
