#!/usr/bin/env python3
""" 2026/04: Perilous Pier """

import sys

barcodes = sys.stdin.read().split()

def P(barcode):
    return next(
        L for L in range(1, len(barcode) + 1)
          if all(len(set(barcode[i::L]) - { '?' }) <= 1 for i in range(L))
    )

print("Part 1:", sum(map(P, barcodes)))
print("Part 2:", P("".join(barcodes)))
