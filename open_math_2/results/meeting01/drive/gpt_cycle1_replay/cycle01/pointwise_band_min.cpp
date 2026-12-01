// Exact anchored search for the least diameter with rank-band distinctness
// and every lower and upper subset inequality on sample lengths.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using U=unsigned __int128;
int K,D,b,a[20],fr[130]; U rows[24]; long long calls;
int T(int x){return x*(x+1)/2;}

bool tails(){
 int lo=0,n=0;
 for(int t=1;t<=D;t++)if(fr[t]){
  n+=fr[t];lo+=t*fr[t];if(lo<T(n))return false;
 }
 lo=0;n=0;
 for(int t=D;t>=1;t--)if(fr[t]){
  n+=fr[t];lo+=(D+1-t)*fr[t];if(lo<T(n))return false;
 }return true;
}
bool rec(int n){
 ++calls;
 bool done=n==K-1;
 if(done)return tails();
 U forbidden[20]={};
 for(int r=1;r<K;r++)for(int s=max(1,r-b);s<=min(K-1,r+b);s++)forbidden[r]|=rows[s];
 int gapmin=0,num=0,remain=K-n-1;
 for(int t=1;num<remain && t<=D;t++)if(!(forbidden[1]>>t&1)){gapmin+=t;num++;}
 int hi=D-gapmin;
 if(n>=2)hi=min(hi,D-a[1]);
 else hi=min(hi,(D-1)/2);
 for(int x=a[n-1]+1;x<=hi;x++){
  int d=D-x,rr=K-1-n;
  U z=U(1)<<d, add[20]={};
  if(z&forbidden[rr])continue;
  bool ok=true;
  for(int i=0;i<n;i++){
   int r=n-i,v=x-a[i];U mask=U(1)<<v;
   if((mask&forbidden[r]) || (v==d && abs(r-rr)<=b)){ok=false;break;}
   add[r]=mask;
  }
  if(!ok)continue;
  a[n]=x;add[rr]|=z;
  for(int r=1;r<K;r++)rows[r]|=add[r];
  fr[d]++;for(int i=0;i<n;i++)fr[x-a[i]]++;
  if((n<3 || tails()) && rec(n+1))return true;
  for(int r=1;r<K;r++)rows[r]^=add[r];
  fr[d]--;for(int i=0;i<n;i++)fr[x-a[i]]--;
 }
 return false;
}
int initial_lower(){
 // Largest binary cover certificate (a rank prefix lower bound also suffices).
 // A balanced p-block dual; its optimum count uses consecutive-ones integrality.
 // Use the simpler explicit rank-prefix selection so this search can stand alone.
 int lo=T(K-1);
 for(int t=1;t<K;t++){int m=t*K-T(t),c=0;
 for(int r=1;r<=t;r++)c+=min(r,K-r);
 lo=max(lo,(T(m)+c-1)/c);}
 return lo;
}
int main(int argc,char**argv){
 if(argc!=3)return 1;
 K=atoi(argv[1]);b=atoi(argv[2]);if(K<3 || K>12 || b<1)return 1;
 const int lower=initial_lower();
 for(D=lower;D<=125;D++){
  fill(rows,rows+24,0);fill(fr,fr+130,0);a[0]=0;fr[D]=1;rows[K-1]=U(1)<<D;calls=0;
  bool yes=rec(1);
  printf("%d %d %d %s %lld",K,b,D,yes?"FEASIBLE":"UNSAT",calls);
  if(yes){printf(" marks");for(int i=0;i<K-1;i++)printf(" %d",a[i]);printf(" %d",D);}
  puts("");fflush(stdout);if(yes)return 0;
 }return 2;
}
