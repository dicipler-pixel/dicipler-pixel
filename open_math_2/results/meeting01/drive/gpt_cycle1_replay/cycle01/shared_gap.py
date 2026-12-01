# SCRIPT: shared_gap
# Kill the strict-overlap-only diameter exclusion if any weak Sidon configuration realizes the tested integer diameter.
from pathlib import Path
import tempfile,subprocess,sys
cpp=r"""
#include <bits/stdc++.h>
using namespace std;
int k,D,a[16],hi;unsigned long long nodes;long long countw;bool pointwise;bool seen[300],firstOnly;array<int,16>w;
void dfs(int n){
 ++nodes;
 if(n==k-1){if(pointwise){
 vector<int> lens; for(int i=0;i<k;i++)for(int j=i+1;j<k;j++)lens.push_back(a[j]-a[i]);
 sort(lens.begin(),lens.end());int lo=0,up=0,m=lens.size();
 for(int t=1;t<=m;t++){lo+=lens[t-1];up+=D+1-lens[m-t];if(2*lo<t*(t+1)||2*up<t*(t+1))return;}
 }int L=a[1]+a[2]+2*D-a[k-2]-a[k-3];countw++;if(L>hi){hi=L;copy(a,a+k,w.begin());}return;}
 for(int x=a[n-1]+1;x<=D-(k-1-n);x++){
  bool ok=!seen[x+D];for(int i=0;i<n&&ok;i++)ok=!seen[x+a[i]];
  if(!ok)continue;
  for(int i=0;i<n;i++)seen[x+a[i]]=true;
  seen[x+D]=true;a[n]=x;dfs(n+1);
  for(int i=0;i<n;i++)seen[x+a[i]]=false;
  seen[x+D]=false;
  if(firstOnly&&countw)return;
 }
}
int main(int argc,char**argv){int ks[]={8,9,10,11,12,9},ds[]={32,43,54,67,82,48};
 for(int mode=0;mode<=1;mode++)for(int z=0;z<6;z++){if(argc>1&&(mode!=1||z!=0))continue;pointwise=mode;k=argc>1?atoi(argv[1]):ks[z];D=argc>1?atoi(argv[2]):ds[z];a[0]=0;a[k-1]=D;fill(seen,seen+300,false);seen[D]=true;
 hi=-1;nodes=0;countw=0;firstOnly=z<5;dfs(1);
 cout<<mode<<" "<<k<<" "<<D<<" "<<(firstOnly?"feasibility":"exhaustive")<<" "<<countw<<" "<<hi<<" ";
 if(countw)for(int j=0;j<k;j++)cout<<w[j]<<" ";cout<<endl;
 }}
"""
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'weak.cpp';p.write_text(cpp);b=p.with_suffix('')
    subprocess.run(['g++','-O3','-std=c++17',str(p),'-o',str(b)],check=True)
    subprocess.run([str(b),*sys.argv[1:]],check=True)
