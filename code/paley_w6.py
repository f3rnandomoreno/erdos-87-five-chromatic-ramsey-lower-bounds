"""Which Paley graphs P_q contain the wheel W6 = K1 v C5 (not necessarily induced)?

For every prime power q = p^m, q = 1 (mod 4), q <= LIMIT (default 6400 = 5^2 * 2^8), the program
builds GF(q) = GF(p)[x]/(f) with f primitive (x has multiplicative order q-1, which also proves
that f is irreducible), and searches for a 5-cycle among the nonzero squares, i.e. inside the
neighbourhood of 0.  P_q is vertex-transitive, so P_q contains W6 iff N(0) contains a 5-cycle.
Multiplication by a nonzero square is an automorphism of P_q fixing 0, transitive on N(0), so a
5-cycle in N(0) exists iff one exists through the vertex 1; for the W6-free cases the search is
nevertheless run from every start vertex.
Beyond 6400 nothing needs computing: for q > n^2 2^(2n-2) the Paley graph is n-e.c.
(Bollobas-Thomason), and a 5-e.c. graph contains every 6-vertex graph.
The prime powers given after LIMIT (e.g. 78125 = 5^7) are checked in the same way.
Usage: python3 paley_w6.py [LIMIT [EXTRA_Q ...]]
"""
import sys


def prime_powers(limit):
    out = []
    for q in range(5, limit + 1, 4):            # q = 1 mod 4
        p = next(d for d in range(2, q + 1) if q % d == 0)
        m, r = 0, q
        while r % p == 0:
            r //= p
            m += 1
        if r == 1:
            out.append((q, p, m))
    return out


class GF:
    """GF(p^m); elements are integers 0..q-1 encoding coefficient vectors in base p."""

    def __init__(self, p, m):
        self.p, self.m, self.q = p, m, p ** m
        for f in self._monic(m):                 # f = x^m + f[m-1] x^(m-1) + ... + f[0]
            if self._is_primitive(f):
                self.f = f
                break
        else:
            raise ValueError("no primitive polynomial found")
        # log table: powers of x
        self.is_sq = bytearray(self.q)
        e = self._one()
        for k in range(self.q - 1):
            if k % 2 == 0:
                self.is_sq[self.enc(e)] = 1
            e = self._mulx(e)

    def _monic(self, m):
        p = self.p
        for code in range(p ** m):
            f, c = [], code
            for _ in range(m):
                f.append(c % p)
                c //= p
            yield f

    def _one(self):
        return [1] + [0] * (self.m - 1)

    def _mulx(self, v):
        p, m, f = self.p, self.m, self.f
        top = v[m - 1]
        w = [0] + v[:m - 1]
        return [(w[i] - top * f[i]) % p for i in range(m)]

    def _is_primitive(self, f):
        if self.m == 1 and f[0] == 0:
            return False
        self.f = f
        e = self._one()
        one = self._one()
        for k in range(1, self.q - 1):
            e = self._mulx(e)
            if e == one:
                return False                     # order of x is k < q-1
        return self._mulx(e) == one

    def enc(self, v):
        c = 0
        for i in reversed(range(self.m)):
            c = c * self.p + v[i]
        return c

    def sub(self, a, b):
        p, c, mult = self.p, 0, 1
        for _ in range(self.m):
            c += ((a % p - b % p) % p) * mult
            a //= p
            b //= p
            mult *= p
        return c


def poly(F):
    co = lambda c: "" if c == 1 else str(c)      # noqa: E731
    terms = [f"x^{F.m}" if F.m > 1 else "x"] + [(f"{c}" if i == 0 else f"{co(c)}x" if i == 1 else f"{co(c)}x^{i}")
                            for i, c in reversed(list(enumerate(F.f))) if c]
    return " + ".join(terms)


def verify_cycle(F, cyc):
    """Independent re-check: five distinct nonzero squares, consecutive differences squares."""
    assert len(set(cyc)) == 5 and all(F.is_sq[x] for x in cyc)
    assert all(F.is_sq[F.sub(cyc[i], cyc[(i + 1) % 5])] for i in range(5))
    return True


def five_cycle_in_squares(F, starts):
    sq = [x for x in range(F.q) if F.is_sq[x]]
    S = F.is_sq
    adj = lambda a, b: S[F.sub(a, b)]            # noqa: E731
    for a in starts:
        nb = [b for b in sq if b != a and adj(a, b)]
        for b in nb:
            for c in sq:
                if c in (a, b) or not adj(b, c):
                    continue
                for d in sq:
                    if d in (a, b, c) or not adj(c, d):
                        continue
                    for e in nb:
                        if e not in (b, c, d) and adj(d, e):
                            return (a, b, c, d, e)
    return None


def main(limit):
    free = []
    for q, p, m in prime_powers(limit):
        F = GF(p, m)
        assert sum(F.is_sq) == (q - 1) // 2
        cyc = five_cycle_in_squares(F, [F.enc(F._one())])
        if cyc is None:
            cyc = five_cycle_in_squares(F, [x for x in range(q) if F.is_sq[x]])
        if cyc is None:
            free.append(q)
        else:
            verify_cycle(F, cyc)
        if m > 1 or cyc is None:
            print(f"q={q}=p^{m}, GF({p})[x]/({poly(F)}): W6 {'NOT contained' if cyc is None else 'contained'}")
    print(f"prime powers q = 1 mod 4 with 5 <= q <= {limit}: {len(prime_powers(limit))}; "
          f"W6-free Paley graphs: {free}")
    print(f"threshold n^2 2^(2n-2) for n = 5: {25 * 2 ** 8}")
    # cross-check with the generic subgraph search for the primes q <= 61
    import os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from graphs import paley, join, complete, cycle
    from subgraph import contains
    W6 = join(complete(1), cycle(5))
    gen = [q for q, p, m in prime_powers(min(limit, 61)) if m == 1 and not contains(paley(q), W6)]
    print(f"generic search, primes q = 1 mod 4 up to 61: W6-free = {gen}")
    assert gen == [q for q in free if q <= 61 and q in (5, 13, 17, 29, 37, 41, 53, 61)]
    return free


def extra(qs):
    for q in qs:
        p = next(d for d in range(2, q + 1) if q % d == 0)
        m, r = 0, q
        while r % p == 0:
            r //= p
            m += 1
        assert r == 1 and q % 4 == 1, q
        F = GF(p, m)
        cyc = five_cycle_in_squares(F, [F.enc(F._one())])
        assert cyc is not None and verify_cycle(F, cyc)
        print(f"q={q}=p^{m}: GF(q) = GF({p})[x]/({poly(F)}), x primitive; W6 contained, "
              f"5-cycle in N(0) (base-{p} codes): {cyc}")


if __name__ == '__main__':
    lim = int(sys.argv[1]) if len(sys.argv) > 1 else 6400
    main(lim)
    extra([int(a) for a in sys.argv[2:]])
