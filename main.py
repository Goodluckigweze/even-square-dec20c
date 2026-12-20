"""Sum of squares of the even integers in one long line.

Reads the only file in /input (<id>.in): integers separated by single
spaces, each up to 1,000 digits with an optional minus sign.  Writes
the sum of the squares of the even ones, plus a line feed, to
/output/<id>.out.

Parity is read from the last byte of each token before any conversion:
the byte for '0' is 48 (even), so a digit byte is odd exactly when the
digit is odd.  Odd tokens, however huge, are never parsed; even tokens
go through Python's exact int() (1,000 digits is well inside the
default conversion limit), so negatives, zero and thousand-digit
values are all handled exactly.  Squaring drops the sign, as it should.
"""

from os import listdir, makedirs


def solve(data):
    """Return the sum of squares of the even integers in data (bytes)."""
    return sum((value := int(token)) * value
               for token in data.split()
               if not token[-1] & 1)


def main():
    names = listdir("/input")
    name = next((n for n in names if n.endswith(".in")), names[0])
    stem = name[:-3] if name.endswith(".in") else name
    with open("/input/" + name, "rb") as handle:
        data = handle.read()
    answer = str(solve(data)).encode()
    try:
        out = open("/output/" + stem + ".out", "wb")
    except FileNotFoundError:
        makedirs("/output", exist_ok=True)
        out = open("/output/" + stem + ".out", "wb")
    with out:
        out.write(answer)
        out.write(b"\n")


if __name__ == "__main__":
    main()
