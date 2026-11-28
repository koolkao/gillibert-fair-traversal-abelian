/* unif/ends.c — for a fixed domino set D (env D="i,j;i,j..."), list end pairs (window |i|<=W, |j|<=b+4) that make
   the row+domino scheme one Hamiltonian path for EVERY a in the argument list.  usage: ends b W a1 a2 ...  */
#define main anneal_main
#include "../anneal.c"
#undef main
int main(int argc,char**argv){
  int b=atoi(argv[1]),W=atoi(argv[2]),na=argc-3; Inst In[64];
  for(int t=0;t<na;t++) init(&In[t],atol(argv[3+t]),b);
  int D[64][2],nd=0; char*ds=getenv("D"); if(ds&&*ds){char*t=strtok(ds,";");while(t){sscanf(t,"%d,%d",&D[nd][0],&D[nd][1]);nd++;t=strtok(0,";");}}
  int JW=b+4,cnt=0,e[2][2];
  for(int i1=-W;i1<=W;i1++)for(int j1=-JW;j1<=JW;j1++)for(int i2=-W;i2<=W;i2++)for(int j2=-JW;j2<=JW;j2++){
    if(i2*1000+j2<=i1*1000+j1) continue; e[0][0]=i1;e[0][1]=j1;e[1][0]=i2;e[1][1]=j2; int ok=1;
    for(int t=0;t<na&&ok;t++) if(eval(&In[t],nd,D,e)!=0) ok=0;
    if(ok){ printf("E=%d,%d;%d,%d\n",i1,j1,i2,j2); if(++cnt>=(getenv("FIRST")?1:20)) return 0; } }
  printf("total %d\n",cnt); return cnt?0:1; }
