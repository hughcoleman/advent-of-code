#!/usr/bin/env python3
""" 2026/11: Sprawling Warehouse """

import math
import re
import sys

# Each instruction sets acc to sgn*acc + X, but only if Y0 <= acc <= Y1.
program = [
    (
        1 if X_add else -1,
        int(X_add or X_sub),
        int(Y) + 1 if op == ">" else -math.inf,
        int(Y) - 1 if op == "<" else  math.inf,
    )
        for X_add, X_sub, op, Y in
            re.findall(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?", sys.stdin.read())
]

acc = 2026
for sgn, X, Y0, Y1 in program:
    if Y0 <= acc <= Y1:
        acc = sgn*acc + X
print("Part 1:", acc)

# For Part 2, we run the program backwards, tracking the ranges of possible values of acc at each
# instruction.
intervals = [
    (2026, 2026),
]
for sgn, X, Y0, Y1 in reversed(program):
    intervals0 = [
        (a, b) for lo, hi in intervals
               for lo0, hi0 in [
                    sorted([sgn*(lo - X), sgn*(hi - X)])
               ]
               for a, b in [
                    # The instruction was skipped, so acc was in [lo, hi] but not [Y0, Y1].
                    (lo, min(hi, Y0 - 1)),
                    (max(lo, Y1 + 1), hi),
                    # The instruction was not skipped, so acc was in [Y0, Y1] and lands in [lo, hi].
                    (max(lo0, Y0), min(hi0, Y1)),
               ]
               if a <= b
    ]

    # Merge overlapping and adjacent intervals.
    intervals = []
    for lo, hi in sorted(intervals0):
        if intervals and lo <= intervals[-1][1] + 1:
            intervals[-1] = (intervals[-1][0], max(intervals[-1][1], hi))
        else:
            intervals.append((lo, hi))

print("Part 2:", sum(hi - lo + 1 for lo, hi in intervals))
