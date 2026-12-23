/* crit_enum.c -- independent enumeration of the connected edge-k-critical graphs on n <= NMAX
   vertices.  Such a graph has minimum degree >= k-1, so its complement F has maximum degree
   <= n-k.  The program enumerates every labelled F on n vertices with maximum degree <= n-k,
   and tests whether G = complement(F) is connected, not (k-1)-colourable, and (k-1)-colourable
   after deleting any one edge.  For every graph6 code given after NMAX (graphs on NMAX
   vertices) it builds the orbit of labelled copies under S_n and checks that every labelled
   critical graph found on NMAX vertices lies in one of these orbits.
   Usage: crit_enum K NMAX [g6 ...]                                                           */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n, K, d, ne, eu[64], ev[64], deg[16];
static unsigned adj[16];
static long long nF, nCrit, byEdges[64];
static unsigned char *orbit[8];
static long long inOrbit[8], orbitSize[8];
static int npat;
static int col[16];
static int colour_rec(unsigned *A, int v, int c) {   /* c = number of colours */
  if (v == n) return 1;
  int used = 0;
  for (int u = 0; u < v; u++) if (A[v] >> u & 1) used |= 1 << col[u];
  int maxc = 0; for (int u = 0; u < v; u++) if (col[u] + 1 > maxc) maxc = col[u] + 1;
  for (int x = 0; x < c && x <= maxc; x++) if (!(used >> x & 1)) { col[v] = x; if (colour_rec(A, v + 1, c)) return 1; }
  return 0;
}
static int colourable(unsigned *A, int c) { return colour_rec(A, 0, c); }
static int connected(unsigned *A) {
  unsigned seen = 1, fr = 1;
  while (fr) { unsigned nx = 0; for (int v = 0; v < n; v++) if (fr >> v & 1) nx |= A[v]; fr = nx & ~seen; seen |= nx; }
  return seen == (1u << n) - 1;
}
static unsigned code_of(unsigned *A) {           /* bit index of pair (i<j) in lexicographic order */
  unsigned c = 0; int b = 0;
  for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++, b++) if (A[i] >> j & 1) c |= 1u << b;
  return c;
}
static void test_graph(void) {
  unsigned G[16];
  for (int v = 0; v < n; v++) G[v] = ((1u << n) - 1) & ~(1u << v) & ~adj[v];
  nF++;
  if (!connected(G) || colourable(G, K - 1)) return;
  int m = 0;
  for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (G[i] >> j & 1) {
    m++; G[i] ^= 1u << j; G[j] ^= 1u << i;
    int ok = colourable(G, K - 1);
    G[i] ^= 1u << j; G[j] ^= 1u << i;
    if (!ok) return;
  }
  nCrit++; byEdges[m]++;
  if (npat) {
    unsigned c = code_of(G); int hit = -1;
    for (int p = 0; p < npat; p++) if (orbit[p][c >> 3] >> (c & 7) & 1) { hit = p; break; }
    if (hit < 0) { printf("  critical graph outside the given orbits, code %u\n", c); } else inOrbit[hit]++;
  }
}
static void rec(int e) {
  if (e == ne) { test_graph(); return; }
  rec(e + 1);
  int u = eu[e], v = ev[e];
  if (deg[u] < d && deg[v] < d) {
    deg[u]++; deg[v]++; adj[u] |= 1u << v; adj[v] |= 1u << u;
    rec(e + 1);
    deg[u]--; deg[v]--; adj[u] &= ~(1u << v); adj[v] &= ~(1u << u);
  }
}
static int perm[16], usedp[16];
static unsigned PA[16];
static void orbit_rec(int i, int p) {
  if (i == n) {
    unsigned B[16]; memset(B, 0, sizeof B);
    for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) if (PA[a] >> b & 1) B[perm[a]] |= 1u << perm[b];
    unsigned c = code_of(B);
    if (!(orbit[p][c >> 3] >> (c & 7) & 1)) { orbit[p][c >> 3] |= 1 << (c & 7); orbitSize[p]++; }
    return;
  }
  for (int x = 0; x < n; x++) if (!usedp[x]) { usedp[x] = 1; perm[i] = x; orbit_rec(i + 1, p); usedp[x] = 0; }
}
static void g6_decode(const char *s, unsigned *A) {
  int nn = s[0] - 63, b = 0; memset(A, 0, 16 * sizeof(unsigned));
  if (nn != n) { fprintf(stderr, "pattern %s has %d vertices, expected %d\n", s, nn, n); exit(1); }
  for (int j = 1; j < n; j++) for (int i = 0; i < j; i++, b++) {
    int ch = s[1 + b / 6] - 63; if (ch >> (5 - b % 6) & 1) { A[i] |= 1u << j; A[j] |= 1u << i; }
  }
}
int main(int argc, char **argv) {
  K = atoi(argv[1]); int nmax = atoi(argv[2]);
  for (n = K; n <= nmax; n++) {
    d = n - K; ne = 0; nF = nCrit = 0; memset(byEdges, 0, sizeof byEdges);
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) { eu[ne] = i; ev[ne] = j; ne++; }
    npat = 0;
    if (n == nmax) for (int a = 3; a < argc; a++) {
      size_t bytes = ((size_t)1 << ne) / 8 + 1; orbit[npat] = calloc(bytes, 1);
      g6_decode(argv[a], PA); orbitSize[npat] = 0; inOrbit[npat] = 0; orbit_rec(0, npat); npat++;
    }
    memset(adj, 0, sizeof adj); memset(deg, 0, sizeof deg);
    rec(0);
    printf("k=%d n=%d: %lld labelled complements with max degree <= %d; %lld labelled connected %d-critical graphs",
           K, n, nF, d, nCrit, K);
    for (int m = 0; m < 64; m++) if (byEdges[m]) printf("; %lld with %d edges", byEdges[m], m);
    printf("\n");
    for (int p = 0; p < npat; p++)
      printf("  orbit of %s: %lld labelled copies, %lld of them found\n", argv[3 + p], orbitSize[p], inOrbit[p]);
  }
  return 0;
}
