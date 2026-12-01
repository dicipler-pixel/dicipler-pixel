// Independent unpruned prefix append. Tests ONLY completed candidate arrays
// for global subset tails; rank distinctness uses a per-value integer mask.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <algorithm>
long long leaves,nodes;
int K,D,b,x[20],mask[160];
bool visit(int n){
 ++nodes;
 if(n==K){
  ++leaves;int q[100],s=0;
  for(int j=1;j<K;j++)for(int i=0;i<j;i++)q[s++]=x[j]-x[i];
  std::sort(q,q+s);
  int lo=0,hi=0;for(int i=0;i<s;i++){
   lo+=q[i];hi+=D+1-q[s-i-1];if(std::min(lo,hi)<(i+1)*(i+2)/2)return false;
  }return true;
 }
 const int last=D-(K-n-1);
 for(int v=n==K-1?D:x[n-1]+1;v<=last;v++){
  bool ok=true;
  for(int i=0;i<n;i++){
   int r=n-i,d=v-x[i];
   for(int h=std::max(1,r-b);h<=r+b;h++)if(mask[d]&(1<<h))ok=false;
   if(!ok)break;
  }
  if(!ok)continue;
  x[n]=v;
  for(int i=0;i<n;i++)mask[v-x[i]]|=1<<(n-i);
  if(visit(n+1))return true;
  for(int i=0;i<n;i++)mask[v-x[i]]^=1<<(n-i);
 }
 return false;
}
int main(int argc,char**argv){ K=atoi(argv[1]);b=atoi(argv[2]);
 for(D=atoi(argv[3]);D<=atoi(argv[4]);D++){
 std::memset(mask,0,sizeof mask);nodes=leaves=0;
 bool good=visit(1);printf("%d %d %d %s %lld %lld\n",K,b,D,good?"FEASIBLE":"UNSAT",nodes,leaves);fflush(stdout);}
}
