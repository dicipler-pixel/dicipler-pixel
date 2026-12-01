#define main gap08_original_main
#include "gap_disk_audit.cpp"
#undef main
using Edge=pair<int,int>;
const vector<Edge> endspans={{0,1},{0,2},{0,3},{1,2},{1,3},{2,3},{11,12},{11,13},{11,14},{12,13},{12,14},{13,14}};
const vector<Edge> fixed4={{1,3},{11,13},{3,4},{10,11}};
int gap(const Atom& a,Edge p){return a.a[p.second]-a.a[p.first];}
bool clockhit(const Atom&a,int H){
 int early[2][128]{},late[2][128]{};
 for(int i=0;i<15;i++)for(int j=i+1;j<15;j++){
  int d=a.a[j]-a.a[i];if(d>H)continue;
  (j<=3?early[0]:late[0])[d]++;(i>=11?early[1]:late[1])[d]++;
 }
 for(int d=1;d<=H;d++)for(int side=0;side<2;side++)if(early[side][d]&&late[side][d])return true;
 return false;
}
long condition(Input &c,File &f,long n,int mode,const vector<Edge>& x,const vector<int>& opt) {
 auto key=[&](const Atom&a,int j){if(j<6)return gap(a,c.events[j]);auto [u,v]=x[j-6];return mode?a.a[u]+a.a[v]:a.a[v]-a.a[u];};
 auto nrows=6+x.size();
 while(n){
  vector<array<Mask,512>> sup(nrows);
  Atom a; reset(f.p);while(pop(f.p,a))for(size_t j=0;j<nrows;j++)sup[j][key(a,j)]|=a.miss;
  File o; reset(f.p);long m=0;bool hit=opt.empty();
  while(pop(f.p,a)){bool keep=true;for(size_t j=0;j<nrows;j++)if(a.repeat&~sup[j][key(a,j)]){keep=false;break;}
   if(keep){push(o.p,a);m++;if(!hit&&equal(opt.begin(),opt.end(),a.a.begin()))hit=true;}}
  assert(hit);
  if(m==n)return n;
  n=m;f.swapwith(o);
 }
 return 0;
}
int main(int argc,char**argv){
 assert(argc==5);
 int D=atoi(argv[1]);array<int,3> t{atoi(argv[2]),atoi(argv[3]),atoi(argv[4])};
 Input c(15,D,t);File f;long n=c.generate(f.p),raw=n;
 vector<int> opt;if(D==151)opt={0,4,20,30,57,59,62,76,100,111,123,136,144,145,151};
 assert(c.close(f,2,n,opt));const long window=n;
 for(int e=3;e<=6;e++)assert(c.close(f,e,n,opt));
 File mid1,mid2,gap2,ends;
 long cc=0,gg=0,co=0,go=0; Atom a; reset(f.p);
 while(pop(f.p,a)){
  bool u=clockhit(a,c.H),v=false;
  for(auto p:fixed4){int d=gap(a,p);if(d<=c.H&&((a.repeat>>d)&1))v=true;}
  cc+=u;gg+=v;co+=u&&!v;go+=v&&!u;
  if(!opt.empty()&&equal(opt.begin(),opt.end(),a.a.begin()))assert(!u&&!v);
  for(File*dst:{&mid1,&mid2,&gap2,&ends})push(dst->p,a);
 }
 const vector<Edge> next2={{1,3},{11,13}};
 long m1=condition(c,mid1,n,1,{{1,3}},opt);
 long m2=condition(c,mid2,n,1,next2,opt);
 long g2=condition(c,gap2,n,0,next2,opt);
 long e2=condition(c,ends,n,0,{{0,1},{13,14}},opt);
 cout<<D<<","<<t[0]<<"-"<<t[1]<<"-"<<t[2]<<","<<raw<<","<<window<<","<<n<<","<<cc<<","<<gg<<","<<co<<","<<go<<","<<m1<<","<<m2<<","<<g2<<","<<e2<<"\n";
}
