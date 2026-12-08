#!/usr/bin/env python3
""" 2026/08: Word Pass """

import math
import sys

seed, start, length = (ln.split(": ")[1].strip() for ln in sys.stdin.readlines())

def char_at(i):
    while (k := i - len(seed)) >= 0:
        j = (math.isqrt(8*k + 1) + 1) // 2
        i = 2*j - 2 - (k - j*(j - 1) // 2)
    return seed[i]

for i, s in enumerate((int(start), int(start) + 10**14), 1):
    print(f"Part {i}:",
          "".join(map(char_at, range(s - 1, s - 1 + int(length)))))
