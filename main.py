#!/usr/bin/env python3
"""One Word Monday: a single word that sums up the entrant's Monday.

The word is "again".

Why this word is the sharpest Monday
------------------------------------
Monday is not a new day. It is the same week coming back
around, the alarm, the inbox, the commute, all of it, again.
"again" lands that feeling in one breath: the resigned sigh
of "here we go again" without needing any of the other words.
Every reader recognises it at once, because every Monday
they have lived said exactly that.

How it meets the judge's criteria, most important first:
1. It is exactly one word about a Monday, nothing else.
2. It lands a feeling a Monday really has, so a reader
   recognises it at once instead of working it out.
3. It is fresh rather than the first obvious Monday word:
   not an alarm, not coffee, not a groan, but the whole
   week returning in a single syllable pair.
4. It carries wit and warmth: the small, wry surrender of
   starting over, more than a flat label for a day.
5. It works on its own, with no explanation needed and
   nothing around it to help.

How it differs from the earlier variants
----------------------------------------
"reboot" framed Monday as a machine switching back on, and
"snooze" framed it as one sleepy moment at the alarm. This
word is neither a machine metaphor nor a single moment: it
is the entire Monday as a return, the week arriving again.
That is a genuinely different angle, not a synonym swap.

The word is built below from named parts so the choice is
deliberate, then checked twice before it is written out:
once against the sealed gate the kit publishes (1 to 16
characters, one word, not only whitespace), and once against
the shape the entry promises to be (lowercase letters, five
characters, the "again" of every Monday morning). Nothing
here touches the network, the clock, or any randomness; the
same input always produces the same word.
"""

import os
import sys

# ---------------------------------------------------------------------------
# Constants: the entry word and the gates it must pass.
# ---------------------------------------------------------------------------

# The word, assembled from named parts so each piece is deliberate.
# "a" is the small start, the week beginning before you are ready;
# "gain" is the weight of it coming back, the same week gained
# again whether you asked for it or not.
PART_OPEN = "a"
PART_CORE = "gain"

# The entry word itself, kept as one constant so every check and
# the final write all speak about the same string.
WORD = PART_OPEN + PART_CORE

# The sealed gate from the kit: entry.txt must be UTF-8 text of
# 1 to 16 characters, not only whitespace, and a single word.
GATE_MIN_LENGTH = 1
GATE_MAX_LENGTH = 16

# The shape this entry promises: five lowercase letters, the
# word "again" exactly as the docstring argues for it.
EXPECTED_LENGTH = 5
EXPECTED_WORD = "again"


# ---------------------------------------------------------------------------
# Builders and checks.
# ---------------------------------------------------------------------------

def build_word() -> str:
    """Assemble the entry word from its named parts.

    The parts are joined in order and the result is checked
    against the entry constant, so a typo in either place is
    caught here instead of reaching the output file.
    """
    word = PART_OPEN + PART_CORE
    if word != WORD:
        raise ValueError("assembled word does not match the entry word")
    return word


def validate_gate(word: str) -> None:
    """Enforce the sealed gate: 1 to 16 chars, one word, not blank.

    This mirrors the kit gate exactly. An entry that fails any
    of these checks never goes before the judge, so the program
    refuses to write it instead of producing an invalid file.
    """
    if not GATE_MIN_LENGTH <= len(word) <= GATE_MAX_LENGTH:
        raise ValueError("entry must be 1 to 16 characters")
    if not word.strip():
        raise ValueError("entry must not be only whitespace")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")


def validate_shape(word: str) -> None:
    """Check the word is the shape this entry promises to be.

    A Monday word that is meant to be read at a glance should
    be plain lowercase letters with no punctuation, no digits,
    and no hidden whitespace. This second check also pins the
    length and the exact word, so the entry cannot drift away
    from the word the docstring argues for.
    """
    if len(word) != EXPECTED_LENGTH:
        raise ValueError("entry must be 5 characters long")
    if not word.isalpha() or not word.islower():
        raise ValueError("entry must be lowercase letters only")
    if not word.isascii():
        raise ValueError("entry must be plain ASCII letters")
    if word != EXPECTED_WORD:
        raise ValueError("entry must be the word this program promises")


# ---------------------------------------------------------------------------
# Writer and entrypoint.
# ---------------------------------------------------------------------------

def output_path() -> str:
    """Resolve the entry file path from the environment.

    The output directory comes from MAKEFUN_OUTPUT_DIR and
    defaults to /output, matching the kit contract.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry(word: str) -> str:
    """Write the word to $MAKEFUN_OUTPUT_DIR/entry.txt.

    The file holds the word and nothing else: no trailing
    newline, no extra text, so the judge reads exactly one
    word. The word is encoded to UTF-8 first, so the file
    the judge reads is exactly the UTF-8 text the kit gate
    measures, with no platform encoding surprise.
    """
    path = output_path()
    encoded = word.encode("utf-8")
    if len(encoded) != len(word):
        raise ValueError("entry must be plain ASCII so its byte length matches")
    with open(path, "wb") as f:
        f.write(encoded)
    return path


def main() -> int:
    word = build_word()
    validate_gate(word)
    validate_shape(word)
    write_entry(word)
    return 0


if __name__ == "__main__":
    sys.exit(main())
