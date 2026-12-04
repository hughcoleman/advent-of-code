#!/usr/bin/env python3
""" 2026/04: Perilous Pier """

import itertools as it
import sys

barcodes = sys.stdin.read().strip().split("\n")

def f(barcode):
    return next(
        length for length in it.count(1)
               if all(len(set(barcode[i::length]) - { '?' }) <= 1 for i in range(length))
    )

print("Part 1:", sum(map(f, barcodes)))
print("Part 2:", f("".join(barcodes)))
