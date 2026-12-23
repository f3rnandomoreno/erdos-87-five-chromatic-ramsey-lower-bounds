"""Checks every certificate of the paper (Python standard library only).

Usage: python3 certificates.py WITNESS_DIR
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graphs import (g6_decode, complement, paley, circulant, join, complete, cycle, from_edges,  # noqa: E402
                    edges, is_connected, chromatic_number, is_edge_critical, colourable)
from subgraph import contains, contains_K2C5, contains_apex, has_clique  # noqa: E402

ok = True


def report(label, value, expected):
    global ok
    good = (value == expected)
    ok &= good
    print(f"  {label}: {value}  [{'ok' if good else 'UNEXPECTED'}]")


def isomorphic(A, B):
    n = len(A)
    if n != len(B) or sorted(bin(x).count('1') for x in A) != sorted(bin(x).count('1') for x in B):
        return False
    EB = edges(B)
    if len(edges(A)) != len(EB):
        return False
    return any(all(A[p[u]] >> p[v] & 1 for u, v in EB) for p in itertools.permutations(range(n)))


def apex_remove(G):
    n = len(G)
    v = next(v for v in range(n) if bin(G[v]).count('1') == n - 1)
    rest = [u for u in range(n) if u != v]
    return [sum(1 << rest.index(w) for w in rest if G[u] >> w & 1) for u in rest]


def read(path):
    return [g6_decode(l) for l in open(path).read().split()]


def plant(H, P, verts):
    """Recolour: make the pattern P red on the given host vertices (a control)."""
    H = list(H)
    for (a, b) in edges(P):
        u, v = verts[a], verts[b]
        H[u] |= 1 << v
        H[v] |= 1 << u
    return H


def main(W):
    K5, K2C5, H8a, H8b = read(os.path.join(W, 'patterns.g6'))
    print("Patterns")
    report("K5 is complete on 5 vertices", K5 == complete(5), True)
    report("K2vC5 isomorphic to join(K2, C5)", isomorphic(K2C5, join(complete(2), cycle(5))), True)
    moser = from_edges(7, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (0, 4), (0, 5), (4, 5), (4, 6), (5, 6), (3, 6)])
    report("H8a = K1 v (Moser spindle)", isomorphic(apex_remove(H8a), moser), True)
    X12 = apex_remove(H8b)
    report("H8b = K1 v X12 with X12 edge-4-critical, 7 vertices, 12 edges",
           (is_edge_critical(X12, 4), len(X12), len(edges(X12))), (True, 7, 12))
    # graph6 codes passed on the command line to circ_apex.c and crit_enum.c (see run_checks.sh)
    report("EUZw is W6 = K1 v C5", isomorphic(g6_decode('EUZw'), join(complete(1), cycle(5))), True)
    report("FQjRo is the Moser spindle", isomorphic(g6_decode('FQjRo'), moser), True)
    report("FEnbo is X12 (H8b minus its apex)", isomorphic(g6_decode('FEnbo'), X12), True)
    for name, P in (("K5", K5), ("K2vC5", K2C5), ("H8a", H8a), ("H8b", H8b)):
        report(f"{name}: (vertices, edges, connected, chi, edge-5-critical)",
               (len(P), len(edges(P)), is_connected(P), chromatic_number(P), is_edge_critical(P, 5)),
               (len(P), {5: 10, 7: 16}.get(len(P), len(edges(P))), True, 5, True))

    print("Certificate 1: Paley graph P37 (red) and its complement (blue)")
    P37 = read(os.path.join(W, 'paley37.g6'))[0]
    B37 = complement(P37)
    report("witness equals the Paley graph on Z_37 (quadratic residues)", P37 == paley(37), True)
    report("x -> 2x maps P37 onto its complement (2 is a non-residue mod 37)",
           all((B37[(2 * i) % 37] >> ((2 * j) % 37) & 1) == (P37[i] >> j & 1) for i in range(37) for j in range(37) if i != j), True)
    report("red contains K5 / blue contains K5", (has_clique(P37, 5), has_clique(B37, 5)), (False, False))
    report("red / blue contain K2vC5 (generic search)", (contains(P37, K2C5), contains(B37, K2C5)), (False, False))
    report("red / blue contain K2vC5 (common-neighbourhood 5-cycle test)", (contains_K2C5(P37), contains_K2C5(B37)), (False, False))
    report("red / blue contain K2vC5 (apex test, X = W6, every vertex)",
           (contains_apex(P37, apex_remove(K2C5)), contains_apex(B37, apex_remove(K2C5))), (False, False))
    print("  => R(K5) >= 38 and R(K2 v C5) >= 38")

    print("Certificate 2: circulant on Z_33, S = +-{1,3,8,10,11,12,14}")
    C33 = read(os.path.join(W, 'circulant33.g6'))[0]
    S = [1, 3, 8, 10, 11, 12, 14]
    report("witness equals Cay(Z_33, S)", C33 == circulant(33, S + [33 - s for s in S]), True)
    report("red / blue contain H8b (generic search)", (contains(C33, H8b), contains(complement(C33), H8b)), (False, False))
    report("red / blue contain H8b (apex test, every vertex)",
           (contains_apex(C33, X12), contains_apex(complement(C33), X12)), (False, False))
    print("  => R(H8b) >= 34")

    print("Certificate 3: Turan colouring of K28 (red = 4 disjoint K7, blue = K_{7,7,7,7})")
    T28 = read(os.path.join(W, 'turan28.g6'))[0]
    comps = []
    seen = 0
    for v in range(28):
        if not seen >> v & 1:
            comp, fr = 1 << v, 1 << v
            while fr:
                nx = 0
                for u in range(28):
                    if fr >> u & 1:
                        nx |= T28[u]
                fr = nx & ~comp
                comp |= nx
            seen |= comp
            comps.append(bin(comp).count('1'))
    report("sizes of the red components", sorted(comps), [7, 7, 7, 7])
    report("blue graph is 4-colourable", colourable(complement(T28), 4), True)
    print("  a connected 8-vertex graph cannot lie in a red component of 7 vertices, and a 5-chromatic")
    print("  graph cannot lie in a 4-colourable graph  => R(H8a) >= 29 and R(H8b) >= 29")

    print("Certificate 0 (EPD report): 25-vertex colouring avoiding K2vC5")
    E25 = read(os.path.join(W, 'epd25.g6'))[0]
    report("(vertices, red edges)", (len(E25), len(edges(E25))), (25, 152))
    report("red / blue contain K2vC5 (generic)", (contains(E25, K2C5), contains(complement(E25), K2C5)), (False, False))
    report("red / blue contain K2vC5 (common-neighbourhood test)", (contains_K2C5(E25), contains_K2C5(complement(E25))), (False, False))

    print("Controls: planted copies must be found")
    bad37 = plant(P37, K2C5, [0, 5, 9, 13, 20, 28, 33])
    report("P37 with a planted red K2vC5: generic / 5-cycle / apex",
           (contains(bad37, K2C5), contains_K2C5(bad37), contains_apex(bad37, apex_remove(K2C5))), (True, True, True))
    bad37b = plant(P37, K5, [1, 2, 6, 17, 30])
    report("P37 with a planted red K5: clique search", has_clique(bad37b, 5), True)
    bad33 = plant(C33, H8b, [0, 4, 9, 15, 16, 22, 27, 31])
    report("circulant33 with a planted red H8b: generic / apex",
           (contains(bad33, H8b), contains_apex(bad33, X12)), (True, True))
    report("K7 contains K2vC5; K6 does not; K2vC5 does not contain K5",
           (contains(complete(7), K2C5), contains(complete(6), K2C5), contains(K2C5, K5)), (True, False, False))

    print("ALL CERTIFICATES VERIFIED" if ok else "SOME CHECK FAILED")
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
