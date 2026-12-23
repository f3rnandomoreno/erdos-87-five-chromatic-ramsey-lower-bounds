/* paley_w6.c -- for every prime q = 1 (mod 4) with 17 <= q <= LIMIT, find a 5-cycle among the
   quadratic residues mod q (the neighbourhood of 0 in the Paley graph P_q), i.e. a copy of
   W6 = K1 v C5 in P_q.  The 5-cycle found is re-checked edge by edge.  By vertex-transitivity
   on N(0) (multiplication by residues) the search may start at the residue 1.
   Usage: paley_w6 LIMIT                                                                         */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned char *sq;
static int q;
static int isq(long x) { x %= q; if (x < 0) x += q; return sq[x]; }
int main(int argc, char **argv) {
  int lim = atoi(argv[1]); long count = 0, fail = 0;
  sq = malloc(lim + 1);
  for (q = 17; q <= lim; q += 4) {
    int prime = 1; for (int d = 2; (long)d * d <= q; d++) if (q % d == 0) { prime = 0; break; }
    if (!prime) continue;
    memset(sq, 0, q); for (long x = 1; x < q; x++) sq[x * x % q] = 1;
    int a = 1, found = 0, B = 0, C = 0, D = 0, E = 0;
    for (int b = 2; b < q && !found; b++) { if (!sq[b] || !isq(b - a)) continue;
      for (int c = 2; c < q && !found; c++) { if (c == b || !sq[c] || !isq(c - b)) continue;
        for (int d = 2; d < q && !found; d++) { if (d == b || d == c || !sq[d] || !isq(d - c)) continue;
          for (int e = 2; e < q && !found; e++) { if (e == b || e == c || e == d || !sq[e] || !isq(e - d) || !isq(e - a)) continue;
            found = 1; B = b; C = c; D = d; E = e; } } } }
    /* independent re-check of the cycle 1-B-C-D-E-1 inside the residues */
    int v[5] = {a, B, C, D, E}, ok = found;
    for (int i = 0; i < 5 && ok; i++) { if (!sq[v[i]]) ok = 0; if (!isq(v[(i + 1) % 5] - v[i])) ok = 0;
      for (int j = 0; j < i; j++) if (v[i] == v[j]) ok = 0; }
    count++; if (!ok) { fail++; printf("q=%d: NO W6 found\n", q); }
  }
  printf("primes q = 1 mod 4, 17 <= q <= %d: %ld; P_q contains W6 for all but %ld of them\n", lim, count, fail);
  return 0;
}
