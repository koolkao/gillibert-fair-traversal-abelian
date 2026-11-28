/* General crossing-set scheme for GP(m,kk), m=a^2+b^2: crossing cells R (union of rim runs); all other cells are
   turn (spoke) cells.  sigma: inner cycle x->x+kk, maximal inner R-chains join their two spoke neighbours, other spoke
   cells paired consecutively (gaps must be even, >0).  tau: outer rim likewise, ends p,q free.
   Single Hamiltonian path <=> alternating sigma/tau walk from p covers all spoke cells and ends at q.
   mode 2: two runs [m-r1,m) and [s2,s2+r2) with r1+r2 = T (all splits, all s2); prints solutions. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static long m,kk; static char *R; static int *sig,*tau,*blk;
long inv(long x,long mm){long t=0,nt=1,r=mm,nr=((x%mm)+mm)%mm;while(nr){long q=r/nr,tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}return (t%mm+mm)%mm;}
/* build pairing along cycle with step st; returns 0 if invalid; free[] marks cells left unpaired (only for outer) */
static int pairing(long st,int *pr,int outer,long *bl,long *bh,int *nb){
  long x0=-1; for(long x=0;x<m;x++) if(R[x] && !R[((x-st)%m+m)%m]){x0=x;break;}
  if(x0<0) return 0;
  for(long x=0;x<m;x++) pr[x]=-2;
  /* walk from x0 (start of an R-chain) */
  long x=x0; long steps=0; *nb=0;
  while(steps<m){
    /* R-chain */
    long prevS=((x-st)%m+m)%m; /* spoke cell before chain */
    while(R[x]){x=(x+st)%m;steps++;}
    long nextS=x; /* spoke cell after chain */
    if(pr[prevS]!=-2||pr[nextS]!=-2) return 0;
    if(prevS==nextS) return 0;
    pr[prevS]=nextS; pr[nextS]=prevS;
    /* spoke segment from x (already used as nextS) to before next R */
    long y=(x+st)%m; steps++;
    long segstart=y, len=0;
    while(!R[y]){ len++; y=(y+st)%m; steps++; }
    /* segment cells: segstart .. (y-st), last one is prevS of next chain */
    len--; /* exclude last (chain neighbour) */
    if(len<0) return 0; /* cell between two chains: shared neighbour */
    if(!outer){ if(len%2) return 0; long z=segstart; for(long t=0;t<len;t+=2){ long z2=(z+st)%m; pr[z]=z2; pr[z2]=z; z=(z2+st)%m; } }
    else { if(len>0){ bl[*nb]=segstart; bh[*nb]=len; (*nb)++; } }
    x=y; steps--; /* y is R; loop continues from R chain */
    steps++;
  }
  return 1;
}
static long N;
static int walk(long p,long q){ long x=p,steps=1; while(1){ long y=sig[x]; steps++; if(tau[y]<0){ return (y==q && steps==N);} x=tau[y]; steps++; if(steps>N+2) return 0; } }
static long bl[4096],bh[4096]; static int nb;
static void setblock(long l,long len,long e1,long e2){ /* pair cells in block l..l+len-1 skipping offsets e1,e2 (-1 none) */
  long t=0; while(t<len){ if(t==e1||t==e2){ tau[(l+t)%m]=-1; t++; continue;} long u=(l+t)%m,v=(l+t+1)%m; tau[u]=v;tau[v]=u; t+=2; } }
static long solve(int verbose){ /* enumerate ends */
  long cnt=0; int odd[2],no=0;
  for(int i=0;i<nb;i++) if(bh[i]%2){ if(no==2) return 0; odd[no++]=i; }
  if(no==1) return 0;
  for(int i=0;i<nb;i++) if(bh[i]%2==0) setblock(bl[i],bh[i],-1,-1); /* odd blocks are set per end choice below */
  if(no==2){
    for(long e1=0;e1<bh[odd[0]];e1+=2) for(long e2=0;e2<bh[odd[1]];e2+=2){
      setblock(bl[odd[0]],bh[odd[0]],e1,-1); setblock(bl[odd[1]],bh[odd[1]],e2,-1);
      long p=(bl[odd[0]]+e1)%m,q=(bl[odd[1]]+e2)%m;
      if(walk(p,q)){cnt++; if(verbose) printf("  ends %ld %ld\n",p,q);} }
  } else {
    for(int i=0;i<nb;i++){ for(long e1=0;e1<bh[i];e1+=2) for(long e2=e1+1;e2<bh[i];e2+=2){
        setblock(bl[i],bh[i],e1,e2); long p=(bl[i]+e1)%m,q=(bl[i]+e2)%m;
        if(walk(p,q)){cnt++; if(verbose) printf("  ends %ld %ld\n",p,q);} }
      setblock(bl[i],bh[i],-1,-1); }
  }
  return cnt;
}
int main(int argc,char**argv){
  long a=atol(argv[1]),b=atol(argv[2]),T=atol(argv[3]); int verbose=argc>4;
  m=a*a+b*b; long k0=((-a*inv(b,m))%m+m)%m;
  R=malloc(m); sig=malloc(sizeof(int)*m); tau=malloc(sizeof(int)*m);
  long total=0;
  for(int sg=0;sg<2;sg++){ kk= sg? m-k0:k0;
   for(long r1=1;r1<T;r1++){ long r2=T-r1; if(r1>r2 && 0) continue;
    for(long s2=2;s2+r2<=m-r1-2;s2++){
      memset(R,0,m); for(long x=m-r1;x<m;x++)R[x]=1; for(long x=s2;x<s2+r2;x++)R[x]=1;
      N=m-T;
      if(!pairing(kk,sig,0,0,0,&nb)) continue;
      long dum1[1],dum2[1]; (void)dum1;(void)dum2;
      if(!pairing(1,tau,1,bl,bh,&nb)) continue;
      long c=solve(verbose);
      if(c){ total+=c; printf("a=%ld b=%ld m=%ld kk=%ld runs (%ld,%ld) (%ld,%ld) sols=%ld\n",a,b,m,kk,m-r1,r1,s2,r2,c); fflush(stdout);} }
   }}
  printf("DONE a=%ld b=%ld T=%ld total=%ld\n",a,b,T,total);
  return 0;}
