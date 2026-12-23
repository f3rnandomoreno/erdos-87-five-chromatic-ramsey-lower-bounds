"""Connected edge-5-critical graphs on at most 7 vertices, by exhaustive labelled enumeration,
and a check of McKay's catalogue files for n = 5, 7, 8.

A 5-critical graph has minimum degree >= 4 (Lemma 1 of the paper).  On n <= 7 vertices its
complement F therefore has maximum degree <= n - 5.  We enumerate ALL labelled graphs F on
n vertices with maximum degree <= n - 5 (n = 5, 6, 7), and test G = complement(F) for
connectivity, chi(G) = 5 and edge-criticality.  Each hit on 7 vertices is then checked to be
K2 v C5, i.e. its complement is a 5-cycle plus two isolated vertices.
Usage: python3 critical.py DATA_DIR
"""
import hashlib
import os
import sys
from math import factorial

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from graphs import complement, is_connected, is_edge_critical, g6_decode, edges  # noqa: E402

PINNED = {  # SHA-256 of McKay's files, as pinned in the Erdos Problem a Day report on #87
    'crit_5_5.g6': '04003765f09de2f4e929e50b225b2fff590e4f0b9106c3eab308682abdd60944',
    'crit_7_5.g6': '564b6437001734303ba016e840b5de717ed11ce8d5d0d921d0edea9882f03fd8',
    'crit_8_5.g6': '74504d190c9f1315a1d46854b92d4817dec4b43c62f09763e716fd5de3c83a72',
}


def bounded_degree_graphs(n, cap):
    """All labelled graphs on n vertices with maximum degree <= cap."""
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    out = []
    deg = [0] * n
    adj = [0] * n

    def rec(t):
        if t == len(pairs):
            out.append(list(adj))
            return
        rec(t + 1)
        i, j = pairs[t]
        if deg[i] < cap and deg[j] < cap:
            deg[i] += 1; deg[j] += 1
            adj[i] |= 1 << j; adj[j] |= 1 << i
            rec(t + 1)
            deg[i] -= 1; deg[j] -= 1
            adj[i] &= ~(1 << j); adj[j] &= ~(1 << i)

    rec(0)
    return out


def is_C5_plus_2K1(F):
    deg = [bin(x).count('1') for x in F]
    if sorted(deg) != [0, 0, 2, 2, 2, 2, 2]:
        return False
    # the five degree-2 vertices span all edges of F; a connected 2-regular graph on 5 vertices is C5
    rim = [v for v in range(7) if deg[v] == 2]
    X = [sum(1 << rim.index(w) for w in rim if F[v] >> w & 1) for v in rim]
    return is_connected(X)


def main(data):
    print("Lemma 1 check: every 5-critical graph found has minimum degree >= 4 (by construction).")
    found = {}
    for n in (5, 6, 7):
        Fs = bounded_degree_graphs(n, n - 5)
        hits = []
        for F in Fs:
            G = complement(F)
            if is_connected(G) and is_edge_critical(G, 5):
                hits.append(G)
        print(f"n={n}: labelled complements with max degree <= {n - 5}: {len(Fs)}; "
              f"connected edge-5-critical labelled graphs: {len(hits)}")
        found[n] = hits
    assert len(found[5]) == 1 and len(found[6]) == 0
    k2c5_ok = all(is_C5_plus_2K1(complement(G)) for G in found[7])
    print(f"n=7: all {len(found[7])} hits are K2 v C5 (complement = C5 + 2K1): {k2c5_ok}; "
          f"expected number of labellings 7!/|Aut(K2 v C5)| = 7!/20 = {factorial(7) // 20}")
    assert k2c5_ok and len(found[7]) == factorial(7) // 20
    print("CONCLUSION: the connected edge-5-critical graphs on <= 7 vertices are exactly K5 and K2 v C5.")

    print("McKay catalogue (gencrit) files:")
    allok = True
    for name, h in PINNED.items():
        raw = open(os.path.join(data, name), 'rb').read()
        hh = hashlib.sha256(raw).hexdigest()
        graphs = [g6_decode(l) for l in raw.decode().split()]
        crit = all(is_connected(G) and is_edge_critical(G, 5) for G in graphs)
        print(f"  {name}: sha256 matches pinned value: {hh == h}; {len(graphs)} graphs; "
              f"edge counts {[len(edges(G)) for G in graphs]}; all connected and edge-5-critical: {crit}")
        allok &= (hh == h) and crit
    # the n=5 and n=7 entries are K5 and K2 v C5
    k5 = g6_decode(open(os.path.join(data, 'crit_5_5.g6')).read().split()[0])
    g7 = g6_decode(open(os.path.join(data, 'crit_7_5.g6')).read().split()[0])
    same5 = len(edges(k5)) == 10
    same7 = is_C5_plus_2K1(complement(g7))
    print(f"  catalogue n=5 is K5: {same5}; catalogue n=7 is K2 v C5: {same7}; "
          f"agreement with the enumeration above (n=5: 1, n=6: 0, n=7: 1 class): {same5 and same7}")
    allok &= same5 and same7
    print("ALL OK" if allok else "FAILURE")
    return 0 if allok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
