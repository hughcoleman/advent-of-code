#!/usr/bin/env python3
""" 2026/09: Peaceful Parlor """

import collections as cl
import sys

U, D, L, R = (-1, 0), (1, 0), (0, -1), (0, 1)
TRACE_SHAPES = {
    "|": {U, D},
    "-": {L, R},
    "F": {D, R},
    "7": {D, L},
    "L": {U, R},
    "J": {U, L},
}
TRACE_COSTS = {
    "|":  2,
    "-":  3,
    "F":  5,
    "7":  7,
    "L": 11,
    "J": 13,
}
TRACE_SHAPE_COSTS = {
    frozenset(TRACE_SHAPES[ch]): TRACE_COSTS[ch]
        for ch in TRACE_SHAPES.keys()
}

board = {
    (r, c): ch
        for r, ln in enumerate(sys.stdin.read().strip().split("\n"))
        for c, ch in enumerate(ln)
        if ch != "#"
}

# Construct the graph.
nbrs = {
    (r, c): [ q for dr, dc in [U, D, L, R] if (q := (r + dr, c + dc)) in board ]
        for (r, c) in board
}
edge = lambda p, q: (min(p, q), max(p, q))
edges = {
    edge(p, q) for p in board for q in nbrs[p]
}

# Essentially, we are searching for a Hamiltonian cycle in this graph (subject to various
# limitations). We'll keep track of which edges definitely are or are not part of this cycle using
# `H_edges`, and, for efficiency, we'll also track the endpoints of "partial paths" in `H_jump`.
H_edges = {}
H_size  = 0
H_jump  = {}

part2 = False

def deduce(assumptions):
    H_edges0, H_jump0, H_size0 = {}, {}, H_size
    get  = lambda e: H_edges0.get(e, H_edges.get(e))
    jump = lambda p: H_jump0.get(p, H_jump.get(p, p))

    def check(p):
        edges = [
            edge(p, q) for q in nbrs[p]
        ]

        # Determine if the used and available edges are consistent, and, if any available edges of p
        # are necessarily forced as a result.
        used      = sum(get(e) is True for e in edges)
        available = [ e for e in edges if get(e) is None ]
        if used > 2 or used + len(available) < 2:
            return None # inconsistent: too many or not enough
        elif available and used == 2:
            return [ (e, False) for e in available ] # all available must be unused
        elif available and used + len(available) == 2:
            return [ (e, True ) for e in available ] # all available must be used
        else:
            return []

    queue = list(assumptions)
    while queue:
        e, v = queue.pop()
        if get(e) is not None:
            if get(e) != v:
                return None
            continue

        p, q = e
        if v:
            # Adding pq joins the path ending at p with the path ending at q. In Part 2, this is
            # only valid if this does not create a premature loop.
            a, b = jump(p), jump(q)
            if a == q:
                if part2 and H_size0 + 1 != len(board):
                    return None
            else:
                H_jump0[a], H_jump0[b] = b, a
                if part2 and edge(a, b) != e and edge(a, b) in edges and get(edge(a, b)) is None and H_size0 + 2 != len(board):
                    queue.append((edge(a, b), False))

        H_edges0[e] = v
        H_size0 = H_size0 + v
        for p in e:
            if (forced := check(p)) is None:
                return None
            queue.extend(forced)

    return H_edges0, H_jump0, H_size0

def commit(result):
    assert result is not None, "Cannot commit a contradiction?"
    global H_size
    H_edges0, H_jump0, H_size = result
    H_edges.update(H_edges0)
    H_jump.update(H_jump0)

def cost():
    # The shape of a cell is only determined if all its edges are.
    dirs = {
        (r, c): { (qr - r, qc - c) for qr, qc in nbrs[r, c] if H_edges[edge((r, c), (qr, qc))] }
            for (r, c) in board
            if all(edge((r, c), q) in H_edges for q in nbrs[r, c])
    }
    return sum(
        (1 + r + 1000*c) * TRACE_SHAPE_COSTS[frozenset(d)]
            for (r, c), d in dirs.items()
    )

givens = []
for (r, c), ch in board.items():
    if ch in TRACE_SHAPES:
        assert all((r + dr, c + dc) in board for dr, dc in TRACE_SHAPES[ch])
        givens.extend(
            (edge((r, c), (qr, qc)), (qr - r, qc - c) in TRACE_SHAPES[ch])
                for qr, qc in nbrs[r, c]
        )
    elif len(nbrs[r, c]) == 2:
        givens.extend(
            (edge((r, c), q), True) for q in nbrs[r, c]
        )

commit(deduce(givens))
print("Part 1:", cost())

# Any two path ends which are already adjacent can't be joined (unless that would finish the cycle).
part2 = True
commit(deduce([
    (edge(p, q), False)
        for p, q in H_jump.items()
        if edge(p, q) in edges and edge(p, q) not in H_edges and H_size + 1 != len(board)
]))

# The cycle must cross the boundary of any ("non-trivial") region of the board an even number of
# times and in addition at least twice. Thus, if there are two edges -- which are both yet to be
# ruled out -- and which are the **only** edges exiting some region, then both must in fact be part
# of the cycle.
#
# (In other words, 2-edge cuts of the graph of not-unused edges are used.)
def cut():
    # Construct a spanning tree for the graph (from an arbitrary root).
    root = next(iter(board))
    parent_of = {
        root: None
    }
    stack = [root]
    while stack:
        p = stack.pop()
        for q in nbrs[p]:
            if H_edges.get(edge(p, q)) is not False and q not in parent_of:
                parent_of[q] = p
                stack.append(q)
    assert len(parent_of) == len(board), "The board has been split in two!"

    # Notice that if we label each edge with the cycles it belongs to, two edges form a 2-edge cut
    # iff their labels are equal. Furthermore, each edge **outside** the spanning tree closes
    # exactly one cycle. So, we can label those...
    label, labels = {}, cl.defaultdict(int)
    for e in edges:
        if H_edges.get(e) is not False and parent_of[e[0]] != e[1] and parent_of[e[1]] != e[0]:
            label[e] = 1 << len(label)
            labels[e[0]] ^= label[e]
            labels[e[1]] ^= label[e]

    # ...and then label each tree edge with the outside edges leaving the subtree below it.
    for p, q in reversed(parent_of.items()):
        if q is not None:
            assert labels[p] != 0
            label[edge(p, q)] = labels[p]
            labels[q] ^= labels[p]

    # Find the groups of edges sharing a label.
    groups = cl.defaultdict(list)
    for e, x in label.items():
        groups[x].append(e)

    return [
        e for es in groups.values() if len(es) > 1
          for e in es               if e not in H_edges
    ]

while len(H_edges) < len(edges):
    if (forced := cut()):
        commit(deduce([ (e, True) for e in forced ]))
        continue

    # Otherwise, try each unknown edge both ways.
    progress = False
    for e in edges:
        for v in (True, False):
            if e not in H_edges and deduce([ (e, v) ]) is None:
                commit(deduce([ (e, not v) ]))
                progress = True

    assert progress, f"Stuck!"

print("Part 2:", cost())
