#!/usr/bin/env python3
"""curtfb: metres of fabric for gathered curtains."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: window_cm, drop_cm, fullness."""
    return round(ceil(a*c/137)*(b+30)/100,2)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: curtfb.py window_cm drop_cm fullness")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "metres")
