#!/usr/bin/env python3
"""Sum the squares of the even integers given on standard input.

Input:  one line of space-separated integers (extra whitespace and
        newlines are tolerated; empty input counts as no integers).
Output: the sum of n*n over every even n, as a single decimal number.
        Odd integers contribute nothing.  Negative even integers count
        the same as their positive counterparts because they are squared.

Design notes
------------
* The whole of stdin is read once as bytes and split on arbitrary
  whitespace, so hundreds of thousands of numbers parse in one pass
  with no per-line or decoding overhead.
* Parity is decided from a token's final digit before any conversion:
  an integer is odd exactly when its last decimal digit is odd,
  whatever its sign or leading zeros.  Odd tokens are therefore never
  converted at all, which keeps huge odd values cheap to ignore.
* Python's arbitrary-precision integers keep very large values exact.
  The interpreter's decimal string-conversion cap (4300 digits by
  default) is lifted so that a legitimately huge input integer, or a
  huge squared sum on output, is handled instead of raising ValueError.
"""

import sys

_ODD_LAST_DIGITS = b"13579"


def even_square_sum(data: bytes) -> int:
    """Return sum(n*n for even n in the whitespace-separated integers)."""
    total = 0
    for token in data.split():
        if token[-1:] in _ODD_LAST_DIGITS:
            continue
        value = int(token)
        total += value * value
    return total


def main() -> int:
    if hasattr(sys, "set_int_max_str_digits"):
        # 0 disables the cap; exactness for huge integers is the brief.
        sys.set_int_max_str_digits(0)
    total = even_square_sum(sys.stdin.buffer.read())
    sys.stdout.write(f"{total}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
