#if 0
# SCRIPT: b_stubs.cpp
#endif
// Two independent 128-bit lanes support exact diameters up to 254. D<=127
// uses one lane, selected at compile time. Bit i represents integer i.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
using namespace std;
using U=unsigned __int128;
struct Wide{
 U lo=0,hi=0;
 Wide(){} explicit Wide(int x):lo(x){} Wide(U l,U h):lo(l),hi(h){}
 explicit operator bool()const{return lo||hi;}
 Wide operator|(Wide b)const{return {lo|b.lo,hi|b.hi};}
 Wide operator&(Wide b)const{return {lo&b.lo,hi&b.hi};}
 Wide operator~()const{return {~lo,~hi};}
 Wide operator<<(int t)const{if(!t)return *this;if(t>=128)return{0,lo<<(t-128)};return{lo<<t,(hi<<t)|(lo>>(128-t))};}
 Wide operator>>(int t)const{if(!t)return *this;if(t>=128)return{hi>>(t-128),0};return{(lo>>t)|(hi<<(128-t)),hi>>t};}
};
int first128(U x){uint64_t z=(uint64_t)x;return z?__builtin_ctzll(z):64+__builtin_ctzll((uint64_t)(x>>64));}
int pop(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}
int pop(Wide x){return pop(x.lo)+pop(x.hi);}
int first(U x){return first128(x);}
int first(Wide x){return x.lo?first128(x.lo):128+first128(x.hi);}
U drop(U x){return x&(x-1);}
Wide drop(Wide x){return x.lo?Wide(drop(x.lo),x.hi):Wide(0,drop(x.hi));}
int firstgap,lastgap,k,D,a[18],lower[]={0,0,1,3,6,11,17,25,34,44,55,72,85,106,127};
long long cap,nodes=0,nr=0;bool stopped=false;
template<class T>struct Solver{
 T b[256],low[256],mid[256];
 Solver(){low[0]=T(0);for(int j=0;j<=D;j++){b[j]=T(1)<<j;low[j+1]=low[j]|b[j];}for(int j=0;j<=D;j++){mid[j]=((j+D)%2)?T(0):b[(D+j)/2];}}
 void dfs(int l,int r,T occ,T rev,T half,T L,T LR,T R,T RR){
  if(++nodes>cap){stopped=true;return;}
  if(r==l+1){nr++;for(int j=0;j<k;j++)printf("%s%d",j?" ":"",a[j]);puts("");return;}
  // Choose marks in order 1,k-2,2,k-3,... . The unknown marks all lie
  // inside [a[l],a[r]]; direct subruler bounds apply relative to every fixed mark.
  bool left=l<=k-1-r;int p=left?l+1:r-1;
  int u=a[l]+1,v=a[r]-1;
  for(int j=0;j<=l;j++)u=max(u,a[j]+lower[p-j+1]);
  for(int j=r;j<k;j++)v=min(v,a[j]-lower[j-p+1]);
  if(p==1){v=min(v,(D-lower[k-2]-1)/2);if(firstgap>0)u=v=firstgap;}
  if(p==k-2){v=min(v,D-a[1]-1);if(lastgap>0){u=max(u,D-lastgap);v=min(v,D-lastgap);}}
  if(u>v)return;
  int q=r-l;T free=~(occ|b[0]);int need=0;
  for(int h=0;h<q;h++){need+=first(free);free=drop(free);}
  if(need>a[r]-a[l])return;
  T bad=half;
  for(int j=0;j<=l;j++)bad=bad|(occ<<a[j]);
  for(int j=r;j<k;j++)bad=bad|(rev>>(D-a[j]));
  T all=low[a[r]]&~(low[a[l]+1]|bad);
  if(pop(all)<q-1)return;
  // All unplaced points must come from all. If two differ by an already
  // used lag they cannot both be taken. Disjoint conflicting pairs give a matching obstruction.
  if(pop(all)<2*(q-1)){
   T rem=all;int slots=pop(all);
   while(rem && slots>=q-1){int t=first(rem);rem=drop(rem);T conflicts=rem&(occ<<t);
    if(conflicts){int z=first(conflicts);rem=rem&~b[z];--slots;}}
   if(slots<q-1)return;
  }
  T cand=low[v+1]&~(low[u]|bad);
  while(cand){int x=first(cand);cand=drop(cand);a[p]=x;
   T added=(LR>>(D-x))|(R>>x),back=(L<<(D-x))|(RR<<x),nh=half;
   if(left){for(int j=r;j<k;j++)if(!((a[j]+x)&1))nh=nh|b[(a[j]+x)/2];
    dfs(p,r,occ|added,rev|back,nh,L|b[x],LR|b[D-x],R,RR);
   }else{for(int j=0;j<=l;j++)if(!((a[j]+x)&1))nh=nh|b[(a[j]+x)/2];
    dfs(l,p,occ|added,rev|back,nh,L,LR,R|b[x],RR|b[D-x]);}
   if(stopped)return;
  }
 }
 void run(){a[0]=0;a[k-1]=D;dfs(0,k-1,b[D],b[0],mid[0],b[0],b[D],b[D],b[0]);}
};
int main(int argc,char**argv){
 k=atoi(argv[1]);D=atoi(argv[2]);cap=atoll(argv[3]);firstgap=argc>4?atoi(argv[4]):0;lastgap=argc>5?atoi(argv[5]):0;
 if(D<128){Solver<U>s;s.run();}else{Solver<Wide>s;s.run();}
 fprintf(stderr,"%s k=%d D=%d visited=%lld recorded=%lld\n",stopped?"UNKNOWN":"COMPLETE",k,D,nodes,nr);
}
