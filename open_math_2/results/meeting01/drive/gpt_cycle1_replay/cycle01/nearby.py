# SCRIPT: nearby
# Kill before testing: a legal nearby-rank configuration with L>32 disproves the proposed implication.
from pathlib import Path
import subprocess,tempfile
source=r"""
#include <cstdio>
#include <cstdint>
#include <map>
#include <array>
#include <algorithm>
using U=uint64_t;
int a[9]={0}, key[9][9], cols;
U rows[9]={};
long long hist[9]={},best[9]={};
std::array<int,9> witness[9];
std::map<U,long long> conflicts;
void visit(int n){
 if(n==9){
  int L=2*(a[1]+48-a[7])+a[2]-a[1]+a[7]-a[6];
  int first=8;U mask=0;
  for(int i=1;i<9;i++)for(int j=i+2;j<9;j++)if(rows[i]&rows[j]){
   first=std::min(first,j-i);mask|=U(1)<<key[i][j];
  }
  for(int b=1;b<first;b++){hist[b]++;if(L>best[b]){best[b]=L;std::copy(a,a+9,witness[b].begin());}}
  if(L>32)conflicts[mask]++;
  return;
 }
 for(int x=(n==8?48:a[n-1]+1);x<=48-(8-n);x++){
  U add[9]={};bool ok=true;
  for(int i=0;i<n;i++){
   int h=n-i;
   add[h]=U(1)<<(x-a[i]);
   if(add[h]&(rows[h]|rows[h-1]|(h<8?rows[h+1]:0))){ok=false;break;}
  }
  if(!ok)continue;
  a[n]=x;
  for(int h=1;h<=n;h++)rows[h]|=add[h];
  visit(n+1);
  for(int h=1;h<=n;h++)rows[h]^=add[h];
 }
}
int main(){
 for(int i=1;i<9;i++)for(int j=i+2;j<9;j++)key[i][j]=cols++;
 visit(1);
 for(int b=1;b<=7;b++){
  printf("band %d count %lld maximum %lld marks",b,hist[b],best[b]);
  for(auto x:witness[b])printf(" %d",x);puts("");
 }
 U forced=0;for(auto [mask,count]:conflicts)if(mask && !(mask&(mask-1)))forced|=mask;
 for(int i=1;i<9;i++)for(int j=i+2;j<9;j++)if(forced>>key[i][j]&1)
  printf("indispensable %d %d count %lld\n",i,j,conflicts[U(1)<<key[i][j]]);
 long long remaining=0; for(auto [mask,count]:conflicts)if(!(mask&forced))remaining+=count;
 printf("violators left after indispensable pairs %lld\n",remaining);
}
"""
with tempfile.TemporaryDirectory() as d:
    f=Path(d)/'audit.cpp';f.write_text(source)
    b=Path(d)/'audit'
    subprocess.run(['g++','-O3','-std=c++17',str(f),'-o',str(b)],check=True)
    subprocess.run([str(b)],check=True)
