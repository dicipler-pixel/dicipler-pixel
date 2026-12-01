#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <string>
#include <vector>
#include <unistd.h>
using namespace std;
using Mask=__uint128_t;
struct Atom { array<unsigned char,16> a{}; Mask miss{},repeat{}; uint32_t idx{}; };
struct File { FILE *p=nullptr; File(){ char name[]="./gap_records_XXXXXX"; int fd=mkstemp(name); if(fd<0 || unlink(name))abort(); p=fdopen(fd,"w+b"); if(!p)abort(); } ~File(){if(p)fclose(p);} File(const File&)=delete; void swapwith(File& f){ std::swap(p,f.p); } };
void push(FILE*f,const Atom&a){if(fwrite(&a,sizeof a,1,f)!=1)abort();}
void reset(FILE*f){if(fflush(f)||fseek(f,0,SEEK_SET))abort();}
bool pop(FILE*f,Atom&a){if(fread(&a,sizeof a,1,f)==1)return true;if(ferror(f))abort();return false;}
struct Input {
 int k,D,m,H; array<int,16> x; bool pin[16][16]{}; int q[128]{},p[128]{}; vector<int> fixed,order;
 vector<pair<int,int>> events; uint32_t serial=0; vector<array<unsigned char,4>> shuffled;
 Input(int k,int D,array<int,3> t):k(k),D(D),m((k-1)/2),H(D/2){
  assert(k<=16 && H<128 && D<=255);
  x.fill(-1);x[0]=0;x[k-1]=D; for(int i=0;i<3;i++)x[m-1+i]=t[i];
  int dm=k-1;
  auto win=[&](int i,int w){return i==0 || i==dm || (i>=m-1&&i<=m+1) || i==w;};
  for(int i=0;i<k;i++)for(int j=0;j<k;j++)pin[i][j]=((i==0&&j>=2&&j<=k-3)||(j==0&&i>=2&&i<=k-3)||(i==dm&&j>=2&&j<=k-3)||(j==dm&&i>=2&&i<=k-3))||(win(i,m-2)&&win(j,m-2))||(win(i,m+2)&&win(j,m+2));
  for(int i=0;i<k;i++)(x[i]>=0?fixed:order).push_back(i);
  stable_sort(order.begin(),order.end(),[&](int i,int j){return abs(i-m)<abs(j-m);});
  events={{0,m-2},{0,m+2},{1,2},{k-3,k-2},{2,3},{k-4,k-3},{1,3},{k-4,k-2},{3,4},{k-5,k-4},{2,4},{k-5,k-3},{4,5},{k-6,k-5},{1,4},{k-5,k-2}};
 }
 bool update(int i,int j,int dir){int d=abs(x[i]-x[j]); if(d>H)return true; q[d]+=dir;p[d]+=dir*pin[i][j]; return !(p[d]>0&&q[d]>1);}
 long dfs(FILE*out,int s){
  if(s==(int)order.size()){Atom a; a.idx=serial++; for(int i=0;i<k;i++)a.a[i]=x[i]; for(int d=1;d<=H;d++){if(q[d]==0)a.miss|=Mask(1)<<d;if(q[d]>1)a.repeat|=Mask(1)<<d;}push(out,a);return 1;}
  int i=order[s],l=i-1,r=i+1;while(x[l]<0)--l;while(x[r]<0)++r;
  long n=0;for(int v=x[l]+i-l;v<=x[r]-r+i;v++){x[i]=v;bool good=true;for(int j=0;j<k;j++)if(j!=i&&x[j]>=0)good=update(i,j,1)&&good;if(good)n+=dfs(out,s+1);for(int j=0;j<k;j++)if(j!=i&&x[j]>=0)update(i,j,-1);x[i]=-1;} return n;
 }
 long generate(FILE*out){bool ok=true;for(int i:fixed)for(int j:fixed)if(i<j)ok=update(i,j,1)&&ok;return ok?dfs(out,0):0;}
 bool close(File&src,int e,long& n,const vector<int>&control){
  vector<array<Mask,256>> sup(e);
  while(n!=0){
   for(auto &s:sup)s.fill(0);
   reset(src.p);Atom a;
   auto key=[&](int ix){if(ix>=2&&!shuffled.empty())return int(shuffled[a.idx][ix-2]); auto [i,j]=events[ix];return a.a[j]-a.a[i];};
   while(pop(src.p,a))for(int z=0;z<e;z++)sup[z][key(z)]|=a.miss;
   File dst; reset(src.p); long next=0;bool hit=control.empty();
   while(pop(src.p,a)){bool ok=true;for(int z=0;z<e;z++)if(a.repeat&~sup[z][key(z)]){ok=false;break;}
    if(ok){push(dst.p,a);next++;if(!hit&&equal(control.begin(),control.end(),a.a.begin()))hit=true;}}
   if(!hit)return false;
   if(next==n)break;
   n=next;src.swapwith(dst);
  }
  return control.empty()||n>0;
 }
};
int main(int argc,char**argv){
 if(argc<6||argc>8)return 2;
 int k=atoi(argv[1]),D=atoi(argv[2]);array<int,3> t{atoi(argv[3]),atoi(argv[4]),atoi(argv[5])};Input c(k,D,t);File f;auto n=c.generate(f.p);cout<<n<<flush;
 if(argc==8){
   string mode=argv[6];FILE *keys=fopen(argv[7],mode=="dump"?"wb":"rb"); if(!keys)return 4;
   if(mode=="dump"){reset(f.p);Atom a;while(pop(f.p,a)){array<unsigned char,4> g{};for(int i=0;i<4;i++){auto [u,v]=c.events[2+i];g[i]=a.a[v]-a.a[u];}if(fwrite(&g,sizeof g,1,keys)!=1)return 4;}}
   else if(mode=="shuffle"){c.shuffled.resize(n);if(fread(c.shuffled.data(),4,n,keys)!=(size_t)n||fgetc(keys)!=EOF)return 4;if(!c.close(f,6,n,{}))return 3;cout<<","<<n;}
   else return 2;
   if(fclose(keys))return 4;
   cout<<"\n"; return 0;
 }
 vector<int> ctl;if(argc==7){
  if(string(argv[6])=="sample"){if(n==0||n>3000000){cout<<"\n";return 0;}}
  else if(k==14&&D==127)ctl={0,4,6,20,35,52,59,77,78,86,89,99,122,127};
  else if(k==15&&D==151)ctl={0,4,20,30,57,59,62,76,100,111,123,136,144,145,151};
  else return 2;
 }
 for(int e=2;e<=16;e++){if(!c.close(f,e,n,ctl))return 3;cout<<","<<n<<flush;}
 cout<<"\n";
}
