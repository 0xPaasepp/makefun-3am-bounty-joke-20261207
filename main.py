#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one line of comedy to entry.txt.

The joke: setup in the first words (3am, the agent wins a $2 bounty),
turn in the last words (it spent $47 of compute doing it), then stop.
Pure stdlib, no input, deterministic.
"""
import os

JOKE = "It's 3am. My agent just won a $2 bounty and spent $47 of compute doing it."

def main():
    # Gate check, same as the scorer's: 1-140 chars, not only whitespace.
    assert 1 <= len(JOKE) <= 140, "joke must be 1-140 chars, got %d" % len(JOKE)
    assert JOKE.strip(), "joke must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print("wrote %d chars to %s" % (len(JOKE), path))

if __name__ == "__main__":
    main()
