"""Subgraph containment tests (NOT necessarily induced), Python standard library only.

contains(H, P):   generic backtracking search for an injective map f: V(P) -> V(H) with
                  f(u)f(v) in E(H) for every uv in E(P).
contains_K2C5(H): second, independent method for P = K2 v C5 = K7 - C5:
                  H contains K2 v C5  iff  some edge uv of H has a 5-cycle (not necessarily
                  induced) inside N(u) & N(v).
contains_apex(H, X): second method for P = K1 v X:
                  H contains K1 v X  iff  some vertex v has X as a subgraph of H[N(v)].
has_clique(H, k): clique search.
"""


def _order(P):
    """Pattern vertex order: start with max degree, then most already-placed neighbours."""
    m = len(P)
    deg = [bin(x).count('1') for x in P]
    placed, order = 0, []
    for _ in range(m):
        best = max((v for v in range(m) if not placed >> v & 1),
                   key=lambda v: (bin(P[v] & placed).count('1'), deg[v]))
        order.append(best)
        placed |= 1 << best
    return order


def contains(H, P, within=None):
    """Is P a (not necessarily induced) subgraph of H?  'within' restricts the host vertices."""
    n, m = len(H), len(P)
    allv = (1 << n) - 1 if within is None else within
    if m == 0:
        return True
    order = _order(P)
    pos = {v: t for t, v in enumerate(order)}
    hdeg = [bin(H[x] & allv).count('1') for x in range(n)]
    pdeg = [bin(x).count('1') for x in P]
    # for each step t: the earlier pattern vertices adjacent to order[t]
    back = [[order[s] for s in range(t) if P[order[t]] >> order[s] & 1] for t in range(m)]
    f = [0] * m

    def rec(t, used):
        if t == m:
            return True
        v = order[t]
        cand = allv & ~used
        for w in back[t]:
            cand &= H[f[w]]
        while cand:
            h = (cand & -cand).bit_length() - 1
            cand &= cand - 1
            if hdeg[h] < pdeg[v]:
                continue
            f[v] = h
            if rec(t + 1, used | (1 << h)):
                return True
        return False

    return rec(0, 0)


def _has_5cycle(H, S):
    """Is there a 5-cycle (not necessarily induced) using only vertices of the set S?"""
    verts = [v for v in range(len(H)) if S >> v & 1]
    for a in verts:                      # a = smallest vertex of the cycle
        higher = S & ~((1 << (a + 1)) - 1)
        nb = H[a] & higher
        x = nb
        while x:
            b = (x & -x).bit_length() - 1
            x &= x - 1
            y = H[b] & higher & ~(1 << b)
            while y:
                c = (y & -y).bit_length() - 1
                y &= y - 1
                z = H[c] & higher & ~(1 << b) & ~(1 << c)
                while z:
                    d = (z & -z).bit_length() - 1
                    z &= z - 1
                    # need e with e ~ d, e ~ a, e in higher, e not in {b, c, d}
                    if H[d] & nb & ~((1 << b) | (1 << c) | (1 << d)):
                        return True
    return False


def contains_K2C5(H):
    n = len(H)
    for u in range(n):
        x = H[u] & ~((1 << (u + 1)) - 1)
        while x:
            v = (x & -x).bit_length() - 1
            x &= x - 1
            common = H[u] & H[v]
            if bin(common).count('1') >= 5 and _has_5cycle(H, common):
                return True
    return False


def contains_apex(H, X, vertices=None):
    vs = range(len(H)) if vertices is None else vertices
    return any(contains(H, X, within=H[v]) for v in vs)


def has_clique(H, k, within=None):
    allv = (1 << len(H)) - 1 if within is None else within
    if k == 0:
        return True
    x = allv
    while x:
        v = (x & -x).bit_length() - 1
        x &= x - 1
        # extend with v, then only later vertices
        if has_clique(H, k - 1, within=H[v] & x):
            return True
    return False
