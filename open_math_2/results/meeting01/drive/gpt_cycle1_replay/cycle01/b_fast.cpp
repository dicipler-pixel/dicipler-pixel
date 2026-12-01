#if 0
# SCRIPT: b_fast.cpp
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
int first(U x){return first128(x);}
int first(Wide x){return x.lo?first128(x.lo):128+first128(x.hi);}
U drop(U x){return x&(x-1);}
Wide drop(Wide x){return x.lo?Wide(drop(x.lo),x.hi):Wide(0,drop(x.hi));}
int k,D,a[18],lower[]={0,0,1,3,6,11,17,25,34,44,55,72,85,106,127};
long long cap,nodes=0,nr=0;bool stopped=false;
template<class T>struct Solver{
 T b[256],low[256],mid[256];
 Solver(){low[0]=T(0);for(int j=0;j<=D;j++){b[j]=T(1)<<j;low[j+1]=low[j]|b[j];}for(int j=0;j<=D;j++){mid[j]=((j+D)%2)?T(0):b[(D+j)/2];}}
 void dfs(int n,T occ,T rev,T marks,T reflected,T half){
  if(++nodes>cap){stopped=true;return;}
  if(n==k-1){nr++;for(int j=0;j<n;j++)printf("%d ",a[j]);printf("%d\n",D);return;}
  int q=k-n,end=D-lower[q];if(n>=2)end=min(end,D-a[1]-1);
  if(end<=a[n-1])return;
  // Every suffix gap is distinct and unused unless the suffix has only its endpoints.
  if(q>1){T free=~(occ|b[0]);int need=0;for(int h=0;h<q;h++){need+=first(free);free=drop(free);}if(need>D-a[n-1])return;}
  T bad=half|rev;for(int j=0;j<n;j++)bad=bad|(occ<<a[j]);
  T cand=low[end+1]&~(low[a[n-1]+1]|bad);
  while(cand){int x=first(cand);cand=drop(cand);
   if(q==2 && n>=2 && x+a[1]>=D)continue;
   T added=(reflected>>(D-x))|b[D-x];T mirrored=(marks<<(D-x))|b[x];
   a[n]=x;dfs(n+1,occ|added,rev|mirrored,marks|b[x],reflected|b[D-x],half|mid[x]);
   if(stopped)return;
  }
 }
 void run(){dfs(1,b[D],b[0],b[0],b[D],mid[0]);}
};
int main(int argc,char**argv){
 k=atoi(argv[1]);D=atoi(argv[2]);cap=atoll(argv[3]);
 if(D<128){Solver<U>s;s.run();}else{Solver<Wide>s;s.run();}
 fprintf(stderr,"%s k=%d D=%d visited=%lld recorded=%lld\n",stopped?"UNKNOWN":"COMPLETE",k,D,nodes,nr);
}
