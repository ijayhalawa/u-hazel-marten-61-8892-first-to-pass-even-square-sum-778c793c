"""First-to-Pass Even-Square Sum entry.

Reads the single input file the grader mounts (``/input/<id>.in``; outside
the container the directories come from ``MAKEFUN_INPUT_DIR`` /
``MAKEFUN_OUTPUT_DIR``), and writes the sum of the squares of the even
integers on that line to ``/output/<id>.out`` as one decimal line.

The input is one line of 1 to 500,000 space-separated integers, each up to
1,000 digits, at most 5,000,000 bytes in all.  Parity is read from the last
digit of each token, so odd integers -- however large -- are never
converted; only even ones go through ``int()``, whose exact arithmetic
handles the 1,000-digit values and their roughly 2,000-digit squares.
Zero and negative even integers count; odd integers are ignored.
"""

import os
import sys

# Byte values of the even decimal digits '0', '2', '4', '6', '8'.
EVEN_LAST_DIGITS = frozenset((48, 50, 52, 54, 56))


def solve(data):
    """Return the sum of the squares of the even integers in ``data``.

    ``data`` is the raw input bytes; tokens are split on any whitespace,
    so a missing final line feed (or extra whitespace) is harmless.
    """
    total = 0
    # Squares of even tokens already seen: a line may repeat the same
    # value thousands of times, and re-squaring a 1,000-digit integer
    # each time is the only expensive step left.  The cache holds at
    # most one entry per distinct even token in a 5,000,000-byte line,
    # so it stays small.
    squares = {}
    even_last = EVEN_LAST_DIGITS
    for token in data.split():
        if token[-1] in even_last:
            square = squares.get(token)
            if square is None:
                value = int(token)
                square = value * value
                squares[token] = square
            total += square
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(name for name in os.listdir(input_dir)
                   if name.endswith(".in"))
    if not names:
        return 1
    name = names[0]
    stem = name[:-len(".in")]

    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()

    answer = solve(data)

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "w",
              encoding="ascii", newline="\n") as handle:
        handle.write(str(answer))
        handle.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
