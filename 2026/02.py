#!/usr/bin/env python3
""" 2026/02: Fulminating Farmland """

import functools as ft
import sys

program = sys.stdin.read().strip()

print("Part 1:", ft.reduce(lambda i, ch: i + ("roygbv".index(ch) - i - 1) % 6 + 1, program, 0))
print("Part 2:", 6 * len(program) - max((-"roygbv".index(ch) % 6 for ch in program), default=0))
