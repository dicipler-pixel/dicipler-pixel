# SCRIPT: width2
# Kill the universal finite benchmark extension if any budget-2 + samplewise subset ruler exceeds the true L maximum.
import subprocess,tempfile,sys
from pathlib import Path
cpp=r"""
#include <bits/stdc++.h>
using namespace std; using U=__uint128_t;
bool emit=false;int k,D,a[17],cnt[145],cap[3];long long records[3],nvisit;
U rows[17];string status;
int opt[]={0,0,1,3,6,11,17,25,34,44,55,72,85};
void visit(int n){
 if(++nvisit>80000000){status="UNKNOWN";return;}
 if(n==k-1){
  int L=a[1]+a[2]+2*D-a[k-2]-a[k-3];
  bool actual=true,lower=true,upper=true;
  int s=0,m=0;
  for(int d=1;d<=D;d++){
   if(cnt[d]>1)actual=false;
   s+=d*cnt[d];m+=cnt[d];if(2*s<m*(m+1))lower=false;
  }
  s=m=0;for(int d=D;d;d--){
   s+=(D+1-d)*cnt[d];m+=cnt[d];if(2*s<m*(m+1))upper=false;
  }
  for(int h=0;h<3;h++)if(!h||(h==1?lower&&upper:actual)){
    records[h]++;cap[h]=max(cap[h],L);
  }
  if(emit&&lower&&upper){cout<<"atom";for(int i=0;i<k;i++)cout<<" "<<a[i];cout<<"\n";}
  if(k==9&&D==50 && L>=40 && lower&&upper && !actual){
    static bool printed=false; if(!printed){printed=true; cout<<"pointwise40";for(int i=0;i<k;i++)cout<<" "<<a[i];cout<<endl;}
  }
  if(k==9&&D==48&&L>32){
   cout<<"exception";
   for(int i=0;i<k;i++)cout<<" "<<a[i];
   s=m=0;for(int d=1;d<=D;d++){s+=d*cnt[d];m+=cnt[d];if(2*s<m*(m+1)){cout<<" lower("<<m<<","<<s<<")";break;}}
   cout<<"\n";
  } return;
 }
 for(int x=a[n-1]+1;x<=D-(k-1-n);x++){
  U add[17]={}; bool ok=true;
  auto put=[&](int h,int d){U bit=U(1)<<d;for(int j=max(1,h-2);j<=min(k-1,h+2);j++)if((rows[j]|add[j])&bit)return false;add[h]|=bit;return true;};
  for(int i=0;i<n&&ok;i++)ok=put(n-i,x-a[i]);
  if(!ok||!put(k-1-n,D-x))continue;
  a[n]=x;
  for(int i=1;i<k;i++)rows[i]|=add[i];
  for(int i=0;i<n;i++)cnt[x-a[i]]++;cnt[D-x]++;
  visit(n+1);
  for(int i=0;i<n;i++)cnt[x-a[i]]--;cnt[D-x]--;
  for(int i=1;i<k;i++)rows[i]^=add[i];
  if(status=="UNKNOWN")return;
 }
}
int main(int argc,char**argv){emit=argc>3;cout<<"k D status nodes band2_count max pointwise_count max true_count max\n";
 for(k=6;k<=11;k++)for(D=opt[k];D<=opt[k]+(k<=10?10:2);D++){
  if(argc>1 && (k!=atoi(argv[1])||D!=atoi(argv[2])))continue;
  fill(rows,rows+17,0);fill(cnt,cnt+145,0);fill(cap,cap+3,-1);fill(records,records+3,0);a[k-1]=D;rows[k-1]=U(1)<<D;cnt[D]=1;
  nvisit=0;status="COMPLETE";visit(1);cout<<k<<" "<<D<<" "<<status<<" "<<nvisit;for(int j=0;j<3;j++)cout<<" "<<records[j]<<" "<<cap[j];cout<<endl;
 }}
"""
with tempfile.TemporaryDirectory() as td:
    f=Path(td)/'check.cpp';f.write_text(cpp);b=f.with_suffix('')
    subprocess.run(['g++','-O3','-std=c++17',str(f),'-o',str(b)],check=True)
    subprocess.run([str(b),*sys.argv[1:]],check=True)
