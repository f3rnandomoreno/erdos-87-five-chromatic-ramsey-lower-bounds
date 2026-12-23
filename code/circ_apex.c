/* circ_apex.c -- exhaustive search over circulant 2-colourings of K_N.
   Red graph = Cayley(Z_N, S) with S = -S, blue = complement (= Cayley(Z_N, Z_N \ (S u {0}))).
   For a pattern P = K1 v X (a vertex joined to all of X):
       a vertex-transitive graph G contains P  iff  X is a subgraph (not nec. induced) of G[N(0)].
   So each colour is tested by searching X inside the neighbourhood of 0.
   Usage:  circ_apex X.g6-string N [N2 ...]
   Prints, for each N, the number of symmetric S (out of 2^floor(N/2)) for which neither colour
   contains K1 v X, and the first such S.                                                      */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
static int pn; static u64 P[16]; static int ord[16]; static int back[16][16], nback[16];
static int hn; static u64 Hm[64]; static int f[16];

static void g6(const char *s) {
  pn = s[0] - 63; const char *p = s + 1; int bit = 0, x = 0;
  for (int i = 0; i < pn; i++) P[i] = 0;
  for (int j = 1; j < pn; j++) for (int i = 0; i < j; i++) {
    if (bit == 0) { x = *p++ - 63; bit = 6; } bit--;
    if (x >> bit & 1) { P[i] |= 1ULL << j; P[j] |= 1ULL << i; } }
}
static void mkorder(void) { /* max degree first, then most placed neighbours */
  u64 placed = 0;
  for (int t = 0; t < pn; t++) {
    int best = -1, bs = -1, bd = -1;
    for (int v = 0; v < pn; v++) if (!(placed >> v & 1)) {
      int s = __builtin_popcountll(P[v] & placed), d = __builtin_popcountll(P[v]);
      if (s > bs || (s == bs && d > bd)) { best = v; bs = s; bd = d; } }
    ord[t] = best; placed |= 1ULL << best; nback[t] = 0;
    for (int s2 = 0; s2 < t; s2++) if (P[best] >> ord[s2] & 1) back[t][nback[t]++] = ord[s2];
  }
}
static int rec(int t, u64 used, u64 within) {
  if (t == pn) return 1;
  int v = ord[t]; u64 cand = within & ~used;
  for (int i = 0; i < nback[t]; i++) cand &= Hm[f[back[t][i]]];
  while (cand) { int h = __builtin_ctzll(cand); cand &= cand - 1;
    f[v] = h; if (rec(t + 1, used | (1ULL << h), within)) return 1; }
  return 0;
}
int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: circ_apex X.g6 N...\n"); return 1; }
  g6(argv[1]); mkorder();
  for (int a = 2; a < argc; a++) {
    int N = atoi(argv[a]), h = N / 2; long long good = 0; u64 first = 0;
    hn = N;
    for (u64 mask = 0; mask < (1ULL << h); mask++) {
      int inS[64] = {0};
      for (int i = 0; i < h; i++) if (mask >> i & 1) { inS[i + 1] = 1; inS[N - 1 - i] = 1; }
      int bad = 0;
      for (int col = 0; col < 2 && !bad; col++) {
        for (int x = 0; x < N; x++) { Hm[x] = 0;
          for (int y = 0; y < N; y++) if (y != x && (inS[(y - x + N) % N] ^ col)) Hm[x] |= 1ULL << y; }
        if (rec(0, 0, Hm[0])) bad = 1;
      }
      if (!bad) { if (!good) first = mask; good++; }
    }
    printf("N=%d: %lld of %llu circulant colourings avoid K1 v X in both colours", N, good, 1ULL << h);
    if (good) { printf("; first S ="); for (int i = 0; i < h; i++) if (first >> i & 1) printf(" +-%d", i + 1); }
    printf("\n"); fflush(stdout);
  }
  return 0;
}
