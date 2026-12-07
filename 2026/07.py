#!/usr/bin/env python3
""" 2026/07: Lava Flows """

import sys
import z3

instructions = sys.stdin.read().strip().split("\n")

s = z3.Solver()
P = lambda S: z3.Reals(f"{S}_x {S}_y")
for instruction in instructions:
    match instruction.split():
        case [a, "is", "at", xy]:
            s.add(*(p == int(v) for p, v in zip(P(a), xy.split(","))))
        case [a, "is", d, "from", b]:
            s.add(*(p == q + int(v) for p, q, v in zip(P(a), P(b), d.split(","))))
        case [a, "is", "between", b, "and", c]:
            s.add(*(2 * p == q + r for p, q, r in zip(P(a), P(b), P(c))))
        case _:
            assert False

assert s.check() == z3.sat

m = s.model()
print("Part 1:", ",".join(m[v].as_string() for v in P("SHOVEL")))
print("Part 2:", ",".join(m[v].as_string() for v in P("X")     ))
