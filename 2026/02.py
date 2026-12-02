#!/usr/bin/env python3
""" 2026/02: Fulminating Farmland """

import functools as ft
import sys

program = sys.stdin.read().strip()
assert len(program) > 0 # part 2 fails on empty

print("Part 1:", ft.reduce(lambda i, c: i + ("roygbv".index(c) - i - 1) % 6 + 1, program, 0))
print("Part 2:", 6*len(program) - max(-"roygbv".index(c) % 6 for c in program))
