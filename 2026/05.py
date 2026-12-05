#!/usr/bin/env python3
""" 2026/05: Rhythmic Factory """

import functools as ft
import itertools as it
import re
import sys

iterate = lambda f, x: it.accumulate(it.repeat(f), lambda acc, f: f(acc), initial=x)
fix_pt  = lambda f, x: next(t for t, t0 in it.pairwise(iterate(f, x)) if t == t0)

def button_of(S):
    if (m := re.search(r"^\[(\d)\]$", S)):
        return lambda n: 10*n + int(m.group(1))
    elif (m := re.search(r"^\[\*(\d)\]$", S)):
        return lambda n: n * int(m.group(1))
    elif (m := re.search(r"^\[/(\d)\]$", S)):
        return lambda n: n // int(m.group(1))
    elif (m := re.search(r"^\[(\d)\->(\d)\]$", S)):
        return lambda n: int(str(n).replace(m.group(1), m.group(2)), 10)
    elif S == "[oct]":
        return lambda n: int(oct(n)[2:], 10)
    elif S == "[bksp]":
        return lambda n: n // 10
    else:
        assert False

buttons = [
    button_of(button) for button in sys.stdin.read().split()
]
button_presses = lambda n: (b(n) for b in buttons)

print("Part 1:", sum(
    ft.reduce(lambda S, _:
                { m for n in S for m in button_presses(n) },
              range(3),
              { 0 })
))
print("Part 2:", sum(
    fix_pt(lambda S:
             S | { m for n in S for m in button_presses(n) if m < 10000 },
           { 0 })
))

# Alternatively, one can express Part 2 using a mutation-free breadth-first search like so. This is
# /very/ slighly more efficient since it does not redundantly explore paths, but the cost is
# negligible. (This is likely easier to understand, but, in my opinion, the previous solution is
# easier to understand since its state is only "one-dimensional".)
if False:
    step = lambda S, H: (
        S | (H0 := { m for n in H for m in button_presses(n) if m < 10000 } - S),
        H0,
    )
    iterate = lambda f, x: it.accumulate(it.repeat(f), lambda acc, f: f(*acc), initial=x)
    #                                                             note: ^
    print("Part 2:", sum(next(S for S, H in iterate(step, (set(), {0})) if not H)))
