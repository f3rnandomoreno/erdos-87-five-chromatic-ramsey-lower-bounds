/* Exhaustive search over the circulant 2-colourings of K_N, N0 <= N <= N1: red = Cay(Z_N, +-S)
   for every S in {1..floor(N/2)}; counts the colourings with PATTERN in neither colour, using the
   generic monomorphism test of sub.c on the red graph and on its complement.
   Usage: circ PATTERN_g6 N0 N1
   Output words: "evita" = avoids, "circulantes" = number of circulant colourings,
   "evitan_en_ambos_colores" = number avoiding the pattern in both colours. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static int dec(const char*s,u64*A){ int n=s[0]-63; s++; memset(A,0,sizeof(u64)*64); int bit=0; 
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ int byte=bit/6, off=5-bit%6; int b=((s[byte]-63)>>off)&1; if(b){A[i]|=1ULL<<j;A[j]|=1ULL<<i;} bit++; }
  return n; }
static int pn,hn; static u64 P[64],H[64]; static int ord[64], img[64]; static u64 prevmask[64]; static long long nodes;
static int search(int i,u64 used){
  nodes++;
  if(i==pn) return 1;
  int x=ord[i]; u64 cand=((hn==64)?~0ULL:((1ULL<<hn)-1)) & ~used;
  for(int j=0;j<i;j++) if((P[x]>>ord[j])&1) cand&=H[img[ord[j]]];
  int dx=__builtin_popcountll(P[x]);
  while(cand){ int h=__builtin_ctzll(cand); cand&=cand-1;
    if(__builtin_popcountll(H[h])<dx) continue;
    img[x]=h; if(search(i+1,used|(1ULL<<h))) return 1; }
  return 0; }
static void order(void){ int in[64]={0}; 
  /* first a vertex of maximum degree; then the one with most neighbours already ordered (ties: larger degree) */
  for(int i=0;i<pn;i++){ int best=-1,bs=-1,bd=-1; for(int v=0;v<pn;v++) if(!in[v]){ int s=0; for(int j=0;j<i;j++) if((P[v]>>ord[j])&1) s++; int d=__builtin_popcountll(P[v]); if(s>bs||(s==bs&&d>bd)){best=v;bs=s;bd=d;} } ord[i]=best; in[best]=1; } }
static int contains(void){ nodes=0; order(); return search(0,0); }

int main(int argc,char**argv){
  pn=dec(argv[1],P); int N0=atoi(argv[2]), N1=atoi(argv[3]);
  for(int N=N0;N<=N1;N++){ hn=N; int D=N/2; long cnt=0; long tot=1L<<D;
    for(long mask=0;mask<tot;mask++){
      u64 R[64]; for(int i=0;i<N;i++){R[i]=0; for(int d=1;d<=D;d++) if((mask>>(d-1))&1){ R[i]|=1ULL<<((i+d)%N); R[i]|=1ULL<<((i-d+N)%N);} }
      memcpy(H,R,sizeof(R)); if(contains()) continue;
      u64 full=(1ULL<<N)-1; for(int i=0;i<N;i++) H[i]=full&~R[i]&~(1ULL<<i);
      if(contains()) continue;
      cnt++; if(cnt<=4){ printf("  N=%d evita: S={",N); for(int d=1;d<=D;d++) if((mask>>(d-1))&1) printf("%d,",d); printf("}\n"); }
    }
    printf("N=%d circulantes=%ld evitan_en_ambos_colores=%ld\n",N,tot,cnt); fflush(stdout); }
}
