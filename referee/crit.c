/* Enumerates the labelled connected k-critical (edge-critical) graphs on n vertices,
   through their complements, which have maximum degree <= n-k (since delta(G) >= k-1).
   Usage: crit n k   -> prints the classes (edges, degree sequence), labelled count,
   |Aut| of a representative, and graph6.  A class is keyed by (edges, degree sequence); when
   its labelled count equals n!/|Aut(rep)| it is a single isomorphism class ("UNA_CLASE"),
   because the orbit of the representative lies inside the class and has that size.
   Output words: "complementos examinados" = complements examined, "criticos etiquetados" =
   labelled critical graphs, "clases" = classes, "grados" = degree sequence, "etiq" = labelled
   count, "VARIAS?" = possibly several classes. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n,k; int ne; int eu[64],ev[64];
unsigned adjc[16]; /* complement */
int degc[16];
static unsigned A[16];
static int col[16];
static int colorable(unsigned *adj,int nn,int q){ /* backtracking: vertices in the order 0..nn-1 */
  int v=0; col[0]=-1;
  /* iterative */
  int c[16]; for(int i=0;i<nn;i++)c[i]=-1;
  v=0;
  while(v>=0){
    if(v==nn) return 1;
    int ok=0;
    for(c[v]=c[v]+1;c[v]<q;c[v]++){
      int bad=0; for(int u=0;u<v;u++) if(((adj[v]>>u)&1) && c[u]==c[v]){bad=1;break;}
      if(!bad){ok=1;break;}
      if(v==0 && c[v]>0) break; /* symmetry: the first vertex gets colour 0 */
    }
    if(ok && !(v==0&&c[v]>0)){ v++; if(v<nn) c[v]=-1; }
    else { c[v]=-1; v--; }
  }
  return 0;
}
static int connected(unsigned *adj,int nn){ unsigned seen=1,fr=1; while(fr){unsigned nf=0; for(int v=0;v<nn;v++) if((fr>>v)&1) nf|=adj[v]; nf&=~seen; seen|=nf; fr=nf;} return seen==((1u<<nn)-1); }
typedef struct {int m; char key[32]; long cnt; unsigned rep[16];} Cls;
Cls cls[1000]; int ncls=0; long total=0, examined=0;
static void process(void){
  examined++;
  for(int v=0;v<n;v++) A[v]=((1u<<n)-1)&~(1u<<v)&~adjc[v];
  if(!connected(A,n)) return;
  if(colorable(A,n,k-1)) return;
  if(!colorable(A,n,k)) return;
  for(int u=0;u<n;u++) for(int w=u+1;w<n;w++) if((A[u]>>w)&1){
    A[u]^=1u<<w; A[w]^=1u<<u; int ok=colorable(A,n,k-1); A[u]^=1u<<w; A[w]^=1u<<u; if(!ok) return; }
  total++;
  int m=0; int d[16]; for(int v=0;v<n;v++){d[v]=__builtin_popcount(A[v]); m+=d[v];} m/=2;
  /* sort degrees */
  for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(d[j]<d[i]){int t=d[i];d[i]=d[j];d[j]=t;}
  char key[32]; for(int i=0;i<n;i++) key[i]='0'+d[i]; key[n]=0;
  for(int i=0;i<ncls;i++) if(cls[i].m==m && !strcmp(cls[i].key,key)){cls[i].cnt++; return;}
  cls[ncls].m=m; strcpy(cls[ncls].key,key); cls[ncls].cnt=1; memcpy(cls[ncls].rep,A,sizeof(A)); ncls++;
}
static void rec(int e){
  if(e==ne){ process(); return; }
  rec(e+1);
  int u=eu[e],v=ev[e];
  if(degc[u]<n-k && degc[v]<n-k){ degc[u]++;degc[v]++; adjc[u]|=1u<<v; adjc[v]|=1u<<u; rec(e+1); degc[u]--;degc[v]--; adjc[u]&=~(1u<<v); adjc[v]&=~(1u<<u);}
}
static long autcount(unsigned *G){ int p[16]; for(int i=0;i<n;i++)p[i]=i; long c=0;
  /* all permutations, by next_permutation */
  while(1){ int ok=1; for(int u=0;u<n&&ok;u++) for(int w=u+1;w<n;w++) if((((G[u]>>w)&1))!=((G[p[u]]>>p[w])&1)){ok=0;break;}
    if(ok)c++;
    int i=n-2; while(i>=0&&p[i]>p[i+1]) i--; if(i<0) break; int j=n-1; while(p[j]<p[i]) j--; int t=p[i];p[i]=p[j];p[j]=t; for(int a=i+1,b=n-1;a<b;a++,b--){t=p[a];p[a]=p[b];p[b]=t;} }
  return c; }
static void g6(unsigned *G){ char s[64]; int L=0; s[L++]=63+n; int bits=0,acc=0;
  for(int j=1;j<n;j++) for(int i=0;i<j;i++){ acc=(acc<<1)|((G[i]>>j)&1); bits++; if(bits==6){s[L++]=63+acc;acc=0;bits=0;} }
  if(bits){ acc<<=(6-bits); s[L++]=63+acc;} s[L]=0; printf("%s",s); }
int main(int argc,char**argv){ n=atoi(argv[1]); k=atoi(argv[2]);
  ne=0; for(int u=0;u<n;u++) for(int v=u+1;v<n;v++){eu[ne]=u;ev[ne]=v;ne++;}
  rec(0);
  long fact=1; for(int i=2;i<=n;i++) fact*=i;
  printf("n=%d k=%d complementos examinados=%ld criticos etiquetados=%ld clases=%d\n",n,k,examined,total,ncls);
  for(int i=0;i<ncls;i++){ long a=autcount(cls[i].rep); printf("  m=%d grados=%s etiq=%ld |Aut(rep)|=%ld n!/|Aut|=%ld %s g6=",cls[i].m,cls[i].key,cls[i].cnt,a,fact/a, (fact/a==cls[i].cnt)?"UNA_CLASE":"VARIAS?"); g6(cls[i].rep); printf("\n"); }
}
