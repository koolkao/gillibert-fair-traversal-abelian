/* run18/anneal3.c: anneal2 + units (type 2: U(e,t)={v(e,t),v(-1-e,t+1)}, type 3: mirror {v(-1-e,t),v(e,t+1)}; env UP = % units on insert).
   from anneal2.c: anneal.c + horizontal dominoes h(i,j)={x(i,j),x(i+1,j)} (D entries i,j,type). */
/* gen3/anneal.c — search for a "row + vertical dominoes" crossing set with two ends for GP(m,k), m=a^2+b^2,
   k=-a/b mod m, torus coords x(i,j)=i+j*k.  R = row [m-a,m) + dominoes v(i,j)={x(i,j),x(i,j+1)}; ends x(e1), x(e2).
   Cost of a configuration on one instance a: 0 if the sigma/tau structure is one Hamiltonian path, else (#components-1)
   (or BIG if invalid).  Annealing minimises the summed cost over instances a, a+2b, ... (same torus coords).
   usage: anneal b a0 ninst seed iters [W]   prints the first zero-cost configuration (D and ends). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef struct { long a,b,m,k; char *R; int *sg,*ta,*vis; } Inst;
static long md(long x,long m){x%=m; return x<0?x+m:x;}
static long inv(long x,long mm){long t=0,nt=1,r=mm,nr=md(x,mm);while(nr){long q=r/nr,tmp=t-q*nt;t=nt;nt=tmp;tmp=r-q*nr;r=nr;nr=tmp;}return md(t,mm);}
static void init(Inst*I,long a,long b){I->a=a;I->b=b;I->m=a*a+b*b;I->k=md(-a*inv(b,I->m),I->m);
  I->R=malloc(I->m);I->sg=malloc(sizeof(int)*I->m);I->ta=malloc(sizeof(int)*I->m);I->vis=malloc(sizeof(int)*I->m);}
static long cell(Inst*I,int i,int j){return md(i+(long)j*I->k,I->m);}
/* pairing along cycle step st; skip cells with e[] (ends, only outer); returns 0 if invalid */
static int pairing(Inst*I,long st,int*pr,long p,long q){
  long m=I->m; char*R=I->R; long x0=-1;
  for(long x=0;x<m;x++) if(R[x]&&!R[md(x-st,m)]){x0=x;break;}
  if(x0<0) return 0;
  for(long x=0;x<m;x++) pr[x]=-2;
  long x=x0,steps=0;
  while(steps<m){
    long prevS=md(x-st,m);
    while(R[x]){x=(x+st)%m;steps++;}
    long nextS=x;
    if(prevS==nextS||pr[prevS]!=-2||pr[nextS]!=-2) return 0;
    if(prevS==p||prevS==q||nextS==p||nextS==q) return 0;
    pr[prevS]=nextS;pr[nextS]=prevS;
    long y=(x+st)%m; steps++;
    /* free cells from y until the cell before the next R-chain's prevS */
    long z=y; int pend=-1;
    while(!R[z]){ long nz=(z+st)%m; if(R[nz]) break; /* z is prevS of next chain */
      if(z==p||z==q){ if(pend>=0) return 0; pr[z]=-1; }
      else if(pend<0) pend=(int)z; else { pr[pend]=(int)z; pr[z]=pend; pend=-1; }
      z=nz; steps++; }
    if(pend>=0) return 0;
    if(R[z]) return 0; /* chain neighbours shared */
    x=(z+st)%m; steps++;
  }
  return 1;
}
/* cost: components-1, BIG if invalid */
#define BIG 1000000
static long eval(Inst*I,int nd,int(*D)[3],int e[2][2]){
  long m=I->m; memset(I->R,0,m);
  for(long j=1;j<=I->a;j++) I->R[m-j]=1;
  long nR=I->a;
  for(int t=0;t<nd;t++){ int ty=D[t][2],i=D[t][0],j=D[t][1]; int ci[4],cj[4],nc=2;
    if(ty==0){ci[0]=i;cj[0]=j;ci[1]=i;cj[1]=j+1;} else if(ty==1){ci[0]=i;cj[0]=j;ci[1]=i+1;cj[1]=j;}
    else { int e=i, f=-1-i; if(ty==3){e=-1-i;f=i;} ci[0]=e;cj[0]=j;ci[1]=e;cj[1]=j+1;ci[2]=f;cj[2]=j+1;ci[3]=f;cj[3]=j+2;nc=4; }
    for(int h=0;h<nc;h++){ long c=cell(I,ci[h],cj[h]); if(I->R[c]) return BIG; I->R[c]=1; nR++; } }
  if(3*(m-nR)<2*m-1) return BIG;
  long p=cell(I,e[0][0],e[0][1]), q=cell(I,e[1][0],e[1][1]);
  if(p==q||I->R[p]||I->R[q]) return BIG;
  if(!pairing(I,I->k,I->sg,-1,-1)) return BIG;
  if(!pairing(I,1,I->ta,p,q)) return BIG;
  for(long x=0;x<m;x++) I->vis[x]=0;
  long comps=0, cov=0;
  /* path from p */
  { long x=p; I->vis[x]=1; cov++; while(1){ long y=I->sg[x]; if(I->vis[y]) return BIG; I->vis[y]=1; cov++; if(I->ta[y]<0) break; x=I->ta[y]; if(I->vis[x]) return BIG; I->vis[x]=1; cov++; } comps=1; }
  for(long x=0;x<m;x++) if(!I->R[x]&&!I->vis[x]){ comps++; long z=x; do{ I->vis[z]=1; long y=I->sg[z]; I->vis[y]=1; z=I->ta[y]; }while(z!=x && !I->vis[z]); }
  return comps-1;
}
static double urand(){return rand()/(RAND_MAX+1.0);}
int main(int argc,char**argv){
  int b=atoi(argv[1]),a0=atoi(argv[2]),ni=atoi(argv[3]),seed=atoi(argv[4]); long iters=atol(argv[5]);
  int W=argc>6?atoi(argv[6]):3; int maxd=argc>7?atoi(argv[7]):b; srand(seed);
  Inst In[64]; for(int t=0;t<ni;t++) init(&In[t],a0+2L*b*t,b);
  /* anneal2: elements (i,j,type), type 1 = horizontal domino; env HP = %% horizontal on insert, JW = j window */
  int D[64][3],nd=0,e[2][2]={{0,1},{1,2}};
  int JW=getenv("JW")?atoi(getenv("JW")):b+4; int HP=getenv("HP")?atoi(getenv("HP")):30; int UP=getenv("UP")?atoi(getenv("UP")):0; int UE=getenv("UE")?atoi(getenv("UE")):3;
  #define RI() (rand()%(2*W+1)-W)
  #define RJ() (rand()%(2*JW+1)-JW)
  if(getenv("EVAL")){ char*ds=getenv("D"),*es=getenv("E"); nd=0; if(ds&&*ds){char*t=strtok(ds,";");while(t){D[nd][2]=0;sscanf(t,"%d,%d,%d",&D[nd][0],&D[nd][1],&D[nd][2]);nd++;t=strtok(0,";");}}
    sscanf(es,"%d,%d;%d,%d",&e[0][0],&e[0][1],&e[1][0],&e[1][1]);
    for(int t=0;t<ni;t++) printf("a=%ld cost=%ld\n",In[t].a,eval(&In[t],nd,D,e)); return 0; }
  double cost=0; for(int t=0;t<ni;t++) cost+=eval(&In[t],nd,D,e); cost+=0.05*nd;
  double T=2.0;
  for(long it=0;it<iters;it++){
    int D2[64][3],nd2,e2[2][2]; double c2=BIG;
    for(int tries=0;tries<40&&c2>=BIG;tries++){
    nd2=nd; memcpy(D2,D,sizeof D); memcpy(e2,e,sizeof e);
    int mv=rand()%5;
    if(mv==0&&nd2<maxd){D2[nd2][0]=RI();D2[nd2][1]=RJ();D2[nd2][2]=(rand()%100)<HP; if((rand()%100)<UP){D2[nd2][2]=2+rand()%2;D2[nd2][0]=rand()%UE;} nd2++;}
    else if(mv==1&&nd2>0){int r=rand()%nd2;D2[r][0]=D2[nd2-1][0];D2[r][1]=D2[nd2-1][1];D2[r][2]=D2[nd2-1][2];nd2--;}
    else if(mv==2&&nd2>0){int r=rand()%nd2; if(rand()%2){D2[r][0]+=rand()%3-1;D2[r][1]+=rand()%5-2;}else{D2[r][0]=RI();D2[r][1]=RJ();if(D2[r][2]>=2){D2[r][0]=rand()%UE;} else if(rand()%4==0)D2[r][2]=(rand()%100)<HP;}}
    else {int r=rand()%2; if(rand()%2){e2[r][0]+=rand()%3-1;e2[r][1]+=rand()%3-1;}else{e2[r][0]=RI();e2[r][1]=RJ();}}
    if(mv<3){ /* re-pick ends to a valid pair */ for(int u=0;u<60;u++){ c2=eval(&In[0],nd2,D2,e2); if(c2<BIG) break; int r=rand()%2; e2[r][0]=RI(); e2[r][1]=RJ(); } }
    c2=0; for(int t=0;t<ni&&c2<BIG;t++) c2+=eval(&In[t],nd2,D2,e2); }
    c2+=0.05*nd2;
    if(c2<=cost||urand()<exp((cost-c2)/T)){cost=c2;nd=nd2;memcpy(D,D2,sizeof D);memcpy(e,e2,sizeof e);}
    if(cost<1){ printf("FOUND b=%d a0=%d ninst=%d it=%ld D=",b,a0,ni,it); for(int t=0;t<nd;t++) printf("%s%d,%d,%d",t?";":"",D[t][0],D[t][1],D[t][2]);
      printf(" E=%d,%d;%d,%d\n",e[0][0],e[0][1],e[1][0],e[1][1]); return 0; }
    T=2.0*(1-(double)it/iters)+0.05;
    if(it%200000==0){fprintf(stderr,"it %ld cost %.2f nd %d\n",it,cost,nd);}
  }
  printf("NONE b=%d a0=%d cost=%.2f\n",b,a0,cost); return 1;
}
