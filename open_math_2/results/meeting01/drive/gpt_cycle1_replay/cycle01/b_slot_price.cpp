#if 0
# SCRIPT: b_slot_price.cpp
#endif
#include <algorithm>
#include <cstdio>
#include <cstdlib>
using namespace std;
int D,a[8],bestA[8];long long w[64],best=(1LL<<62),n=0;
void dfs(int q,int last,long long e){
 if(q==7){n++;if(e<best){best=e;copy(a,a+8,bestA);}return;}
 for(int x=last+1;x<=D-7+q;x++){
  long long next=e+w[D-x];for(int i=0;i<q;i++)next+=w[x-a[i]];
  a[q]=x;dfs(q+1,x,next);
 }
}
int main(int argc,char**argv){D=atoi(argv[1]);a[7]=D;for(int i=1;i<=D;i++)if(scanf("%lld",&w[i])!=1)return 2;
 dfs(1,0,w[D]);printf("%lld %lld",best,n);for(int i:bestA)printf(" %d",i);puts("");}
