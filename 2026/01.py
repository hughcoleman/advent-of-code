#!/usr/bin/env python3
""" 2026/01: Dusty Shed """

import collections as cl
import math
import sys

containers = cl.Counter(map(int, sys.stdin.readlines()))

print("Part 1:", math.prod(i for i, _ in containers.most_common(3)))
print("Part 2:", math.prod(i for i, _ in containers.most_common()[-3:]))
