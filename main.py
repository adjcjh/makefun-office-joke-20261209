#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.

Writes exactly one sentence of office humour to /output/entry.txt: a
trust-fall team-building exercise, and the one person holding the
company up is on annual leave.
"""

import os
import sys


class JokeBuilder:
    """Assemble the single-sentence office joke from its clauses."""

    def __init__(self):
        self.clauses = [
            "Our team-building exercise was trust falls",
            "which is fitting",
            "because the only thing holding this company up is the one person who has not quit yet",
            "and she is on annual leave",
        ]

    def build(self):
        joke = ", ".join(self.clauses) + "."
        if joke.count(".") != 1:
            sys.exit("joke must be exactly one sentence")
        # Gate: one sentence, 1 to 199 characters.
        if not 1 <= len(joke) <= 199:
            sys.exit("joke is {} characters, outside the gate".format(len(joke)))
        return joke


def main():
    entry = JokeBuilder().build()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print("{} characters".format(len(entry)))
    print(entry)


if __name__ == "__main__":
    main()
