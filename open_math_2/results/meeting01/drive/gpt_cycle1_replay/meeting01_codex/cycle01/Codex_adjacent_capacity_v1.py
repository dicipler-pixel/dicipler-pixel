# SCRIPT: Codex_adjacent_capacity_v1
# Kill a proposed adjacent-rank diameter charge if an ordered nine-mark object
# with endpoints 0 and 48 passes it with endpoint score above 32.
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
SOURCE = r"""
// # SCRIPT: Codex_adjacent_capacity_v1
// Kill the rank-window implication for L at most 32 upon any admissible L>32.
// Exhaustive passing: list every 7-subset of 1..47 anchored by 0 and 48.
#include <cstdio>
#include <cstdint>
#include <algorithm>
using namespace std;
int a[9]={0},best[8],ex[8][9]; long long passing[8],high[8],total;
int short_H[8],short_ex[8][9];
void scan(){
 ++total;
 uint64_t mask[9]={};
 int n=7;
 for(int h=1;h<9;++h){
  for(int i=0;i+h<9;++i){
   uint64_t b=1ULL<<(a[i+h]-a[i]);
   if((mask[h]&b)!=0)return;
   mask[h]|=b;
  }
  for(int j=1;j<h && j<=n;++j)if(mask[h]&mask[h-j]){n=j-1;break;}
 }
 int L=2*(a[1]+48-a[7])+a[2]-a[1]+a[7]-a[6];
 if(L>32){
  uint64_t shared=0;
  for(int b=0;b<8;++b){
   if(b)for(int h=1+b;h<9;++h)shared|=mask[h]&mask[h-b];
   int first= shared ? __builtin_ctzll(shared):49;
   if(first>short_H[b]) {short_H[b]=first;copy(a,a+9,short_ex[b]);}
  }
 }
 for(int j=0;j<=n;++j){
  passing[j]++;high[j]+=(L>32);
  if(L>best[j]){best[j]=L;copy(a,a+9,ex[j]);}
 }
}
void dfs(int t){
 if(t==8){scan();return;}
 for(int v=a[t-1]+1;v<=48-(8-t);++v){a[t]=v;dfs(t+1);}
}
int main(){a[8]=48;dfs(1);printf("total %lld\n",total);for(int j=0;j<8;++j){printf("separation %d feasible %lld above32 %lld max %d object",j,passing[j],high[j],best[j]);for(int v:ex[j])printf(" %d",v);puts("");}for(int b=0;b<8;++b){printf("short_budget b %d threshold_or_49 %d witness",b,short_H[b]);for(int x:short_ex[b])printf(" %d",x);puts("");}}

"""
if __name__=="__main__":
    with TemporaryDirectory() as tmp:
        src=Path(tmp)/"census.cpp"
        binary=Path(tmp)/"census"
        src.write_text(SOURCE)
        subprocess.run(["c++","-O3","-std=c++17",str(src),"-o",str(binary)],check=True)
        subprocess.run([str(binary)],check=True)
