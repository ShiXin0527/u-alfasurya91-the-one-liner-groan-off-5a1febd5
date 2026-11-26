#!/usr/bin/env python3
"""make.fun bounty entry: The One-Liner Groan-Off.

A one-liner built to earn the loudest groan in the room.
Run it, read it, groan — then admit it was worth it.
"""

GROAN = (
    "I told my code a joke about itself — it groaned, segfaulted, "
    "and filed a formal complaint with HR. The ticket is still open."
)


def groan():
    """Return the groan-worthy one-liner."""
    return GROAN


def main():
    print(groan())


if __name__ == "__main__":
    main()
