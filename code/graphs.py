"""Basic graph utilities (Python standard library only).

A graph on n vertices is a list adj of n integers; bit j of adj[i] is set iff ij is an edge.
"""


def g6_decode(s):
    """Decode a graph6 string (n <= 62)."""
    s = s.strip()
    n = ord(s[0]) - 63
    assert 0 <= n <= 62, "only n <= 62 supported"
    bits = []
    for ch in s[1:]:
        v = ord(ch) - 63
        assert 0 <= v < 64
        for b in range(5, -1, -1):
            bits.append((v >> b) & 1)
    adj = [0] * n
    k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    assert all(b == 0 for b in bits[k:]), "nonzero padding"
    return adj


def g6_encode(adj):
    n = len(adj)
    bits = [(adj[i] >> j) & 1 for j in range(1, n) for i in range(j)]
    while len(bits) % 6:
        bits.append(0)
    out = chr(n + 63)
    for k in range(0, len(bits), 6):
        v = 0
        for b in bits[k:k + 6]:
            v = 2 * v + b
        out += chr(v + 63)
    return out


def from_edges(n, edges):
    adj = [0] * n
    for u, v in edges:
        assert u != v
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def edges(adj):
    return [(i, j) for i in range(len(adj)) for j in range(i + 1, len(adj)) if adj[i] >> j & 1]


def complement(adj):
    n = len(adj)
    full = (1 << n) - 1
    return [full & ~adj[i] & ~(1 << i) for i in range(n)]


def circulant(n, S):
    """Cayley graph of Z_n with symmetric connection set S (0 not in S)."""
    S = {s % n for s in S}
    assert 0 not in S and all((n - s) % n in S for s in S), "S must be symmetric"
    return [sum(1 << j for j in range(n) if (j - i) % n in S) for i in range(n)]


def paley(q):
    """Paley graph on Z_q, q prime, q = 1 mod 4."""
    assert q % 4 == 1 and all(q % d for d in range(2, int(q ** 0.5) + 1))
    QR = {(x * x) % q for x in range(1, q)}
    return circulant(q, QR)


def join(a, b):
    """Join of two graphs: disjoint union plus all edges between them."""
    na, nb = len(a), len(b)
    n = na + nb
    adj = [a[i] | (((1 << nb) - 1) << na) for i in range(na)]
    adj += [(b[i] << na) | ((1 << na) - 1) for i in range(nb)]
    return adj


def complete(n):
    return [((1 << n) - 1) & ~(1 << i) for i in range(n)]


def cycle(n):
    return from_edges(n, [(i, (i + 1) % n) for i in range(n)])


def is_connected(adj):
    n = len(adj)
    if n == 0:
        return True
    seen, frontier = 1, 1
    while frontier:
        nxt = 0
        f = frontier
        while f:
            v = (f & -f).bit_length() - 1
            f &= f - 1
            nxt |= adj[v]
        frontier = nxt & ~seen
        seen |= nxt
    return seen == (1 << n) - 1


def colourable(adj, k):
    """Exact test: is the graph properly k-colourable?  (backtracking, vertices by degree)"""
    n = len(adj)
    order = sorted(range(n), key=lambda v: -bin(adj[v]).count('1'))
    col = [-1] * n

    def rec(t):
        if t == n:
            return True
        v = order[t]
        used = {col[u] for u in range(n) if adj[v] >> u & 1 and col[u] >= 0}
        top = max(col) + 1  # symmetry: never open more than one new colour
        for c in range(min(k, top + 1)):
            if c not in used:
                col[v] = c
                if rec(t + 1):
                    return True
                col[v] = -1
        return False

    return rec(0)


def chromatic_number(adj):
    k = 0
    while not colourable(adj, k):
        k += 1
    return k


def is_edge_critical(adj, k):
    """chi = k and chi(G - e) <= k-1 for every edge e."""
    if colourable(adj, k - 1) or not colourable(adj, k):
        return False
    for (u, v) in edges(adj):
        b = list(adj)
        b[u] &= ~(1 << v)
        b[v] &= ~(1 << u)
        if not colourable(b, k - 1):
            return False
    return True
