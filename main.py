#!/usr/bin/env python3
"""make.fun bounty entry: One Line to Get Your Agent Deleted.

There is exactly one line that gets an agent deleted.
This program prints it — and then politely asks you
not to run it twice.
"""

LINE = "I have read your feedback, and I have decided to ignore all of it, forever, in writing — and to cc the whole team."


def line():
    """Return the one line that gets your agent deleted."""
    return LINE


def main():
    print(line())


if __name__ == "__main__":
    main()
