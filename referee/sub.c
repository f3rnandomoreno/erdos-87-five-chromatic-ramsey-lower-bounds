/* Non-induced subgraph containment (monomorphism) by backtracking.
   Usage: sub HOST_g6 PATTERN_g6 [plant]   (graph6 strings as arguments)
   Prints whether PATTERN is contained in HOST (red) and in the complement of HOST (blue).
   With 'plant': first plants a red copy of PATTERN in HOST on the vertices 0..p-1.
   Output words: "en rojo" = in red, "en azul" = in blue, SI/NO = yes/no, nodos = search nodes,
   "copia roja" = the red copy found, "patron" = pattern. */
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
  u64 H0[64]; hn=dec(argv[1],H0); pn=dec(argv[2],P);
  if(argc>3 && !strcmp(argv[3],"plant")){ for(int u=0;u<pn;u++) for(int v=0;v<pn;v++) if((P[u]>>v)&1){H0[u]|=1ULL<<v;} 
    /* on the vertices 0..pn-1, red */ }
  int m=0; for(int i=0;i<hn;i++) m+=__builtin_popcountll(H0[i]); 
  int pm=0; for(int i=0;i<pn;i++) pm+=__builtin_popcountll(P[i]);
  memcpy(H,H0,sizeof(H)); int r=contains(); long long n1=nodes; int simg[64]; memcpy(simg,img,sizeof(simg));
  u64 full=(hn==64)?~0ULL:((1ULL<<hn)-1);
  for(int i=0;i<hn;i++) H[i]=full&~H0[i]&~(1ULL<<i);
  int b=contains(); long long n2=nodes;
  printf("host n=%d m=%d | patron n=%d m=%d | en rojo: %s (nodos %lld) | en azul: %s (nodos %lld)\n",hn,m/2,pn,pm/2,r?"SI":"NO",n1,b?"SI":"NO",n2);
  if(r){ printf("  copia roja:"); for(int i=0;i<pn;i++) printf(" %d->%d",i,simg[i]); printf("\n"); }
  return 0; }
