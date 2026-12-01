#if 0
# SCRIPT: b_census.cpp
#endif
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
using namespace std;
int k,D,a[20];int lower[]={0,0,1,3,6,11,17,25,34,44,55,72,85,106,127};
bool used[160],stop=false;long long nodes=0,cap,results=0;
void visit(int n){
 if(++nodes>cap){stop=true;return;}
 if(n==k-1){results++;for(int j=0;j<n;j++)printf("%d ",a[j]);printf("%d\n",D);return;}
 int end=D-lower[k-n]; if(n>=2)end=min(end,D-a[1]-1);
 for(int x=a[n-1]+1;x<=end;x++){
  if(x-a[n-1]<1||used[x]||used[D-x]||x==D-x)continue;
  bool good=true;
  for(int i=1;i<n;i++)if(used[x-a[i]]||x-a[i]==D-x){good=false;break;}
  if(!good)continue;
  for(int i=0;i<n;i++)used[x-a[i]]=true;
  used[D-x]=true;a[n]=x;
  int q=k-1-n,acc=0,num=0;
  if(q>1)for(int t=1;num<q && acc<=D-x;t++)if(!used[t]){acc+=t;num++;}
  if(acc<=D-x && (q!=1 || x+a[1]<D))visit(n+1);
  for(int i=0;i<n;i++)used[x-a[i]]=false;
  used[D-x]=false;
  if(stop)return;
 }
}
int main(int argc,char**argv){k=atoi(argv[1]);D=atoi(argv[2]);cap=atoll(argv[3]);used[D]=true;visit(1);
fprintf(stderr,"%s k=%d D=%d visited=%lld recorded=%lld\n",stop?"UNKNOWN":"COMPLETE",k,D,nodes,results);}
