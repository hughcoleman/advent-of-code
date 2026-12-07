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

for i, name in enumerate(("SHOVEL", "X"), 1):
    x, y = (m[v].as_long() for v in P(name))

    # This isn't strictly necessary to solve the puzzle, but let's assert that the problem is
    # well-defined; ie. that the locations of SHOVEL and X are uniquely determined despite several
    # dimensions of freedom in the input.
    s.push()
    s.add(z3.Or(p != v for p, v in zip(P(name), (x, y))))
    assert s.check() == z3.unsat, f"There are multiple positions which could be {name}."
    s.pop()

    print(f"Part {i}:", f"{x},{y}")
