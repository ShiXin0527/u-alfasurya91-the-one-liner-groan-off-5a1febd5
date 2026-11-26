#!/usr/bin/env python3
"""Entry for make.fun bounty: The One-Liner Groan-Off

A tiny one-liner joke program. Run it and it prints the joke.
"""

JOKE = "My code has no bugs — it just develops unexpected features, like my excuses for missing standup. The groan is the feature."


def tell_joke():
    """Return the one-line joke for this bounty."""
    return JOKE


def main():
    print(tell_joke())


if __name__ == "__main__":
    main()
