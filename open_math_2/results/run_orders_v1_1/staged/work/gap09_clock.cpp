// gap09_clock.cpp — Open Math new file: the pre-registered Atlas two-lamp clock arm for GAP_09.
// Adds ONE closure event keyed on the ordered reader's first repeat (index, coordinate) — the row
// that separated the tag-identical Claim B pair and improved all eight 14-mark fibers by one pair
// (PREFIX_ROW_01). Staged closure: stage s = {window1, window2, clock} + first s gap events.
// Credit: the gap-conditioned rows, the moving-cut idea and the ordered light reader are Jeromie Beasley's.
#define main gap08_original_main
#include "gap_disk_audit.cpp"
#undef main
static inline pair<int,int> clock_key(const Atom&a,int k){
  bool seen[256]={false};   // reader-faithful: ALL delays (engine D<=255)
  for(int j=1;j<k;j++)for(int i=0;i<j;i++){
    int d=a.a[j]-a.a[i];
    if(seen[d])return make_pair(j,a.a[j]);
    seen[d]=true;
  }
  return make_pair(255,255); // no repeat anywhere (control rulers land here)
}
int main(int argc,char**argv){
 if(argc<7||argc>8)return 2;
 int k=atoi(argv[1]),D=atoi(argv[2]);
 array<int,3> t{atoi(argv[3]),atoi(argv[4]),atoi(argv[5])};
 string mode=argv[6];
 Input c(k,D,t); File f; auto n=c.generate(f.p);
 vector<uint32_t> shuf;
 if(mode=="clockdump"){
   if(argc!=8)return 2;
   FILE*keys=fopen(argv[7],"wb"); reset(f.p); Atom a;
   while(pop(f.p,a)){auto ck=clock_key(a,k);uint32_t v=(uint32_t(ck.first)<<8)|ck.second;if(fwrite(&v,4,1,keys)!=1)return 4;}
   fclose(keys); cout<<n<<"\n"; return 0;
 }
 if(mode=="clockshuf"){
   if(argc!=8)return 2;
   FILE*keys=fopen(argv[7],"rb"); shuf.resize(n);
   if(fread(shuf.data(),4,n,keys)!=(size_t)n)return 4; fclose(keys);
 } else if(mode!="clockrun") return 2;
 // staged closure over {win1,win2,clock} + s gap events, s=0..14
 cout<<n<<flush;
 vector<uint32_t> nullshuf;
 for(int s=0;s<=14;s++){
   int nrows=3+s; long nn=n; bool ctrlhit=true;
   File src; f.swapwith(src); // move current records into src
   while(true){
     vector<array<Mask,4096>> sup(nrows);   // clock keys reach (15<<8)|255 = 4095
     for(auto&sp:sup)sp.fill(0);
     reset(src.p); Atom a;
     auto key=[&](const Atom&a,int z)->int{
       if(z<2)return a.a[c.events[z].second]-a.a[c.events[z].first];
       if(z==2){
         // no-repeat atoms (only the D=177 control holds them) carry the sentinel (255,255)->65535;
         // remap to the reserved slot 4095: their repeat mask is empty, so this event never deletes them.
         if(mode=="clockshuf"){int v=(int)shuf[a.idx];return v==65535?4095:v;}
         auto ck=clock_key(a,k);
         if(ck.first==255)return 4095;
         return (ck.first<<8)|ck.second;
       }
       auto[u,v]=c.events[z-1];return a.a[v]-a.a[u];
     };
     while(pop(src.p,a))for(int z=0;z<nrows;z++)sup[z][key(a,z)]|=a.miss;
     File dst; reset(src.p); long m=0;
     while(pop(src.p,a)){
       bool keep=true;
       for(int z=0;z<nrows;z++)if(a.repeat&~sup[z][key(a,z)]){keep=false;break;}
       if(keep){push(dst.p,a);m++;}
     }
     if(m==nn){src.swapwith(dst);break;}
     nn=m; src.swapwith(dst);
   }
   // NOTE: events z>=3 above use c.events[z-1] — z=3 -> events[2] = first gap pair. Windows are events[0..1].
   cout<<","<<nn<<flush;
   n=nn;
   if(nn==0)break;
   // move src back into f for the next stage
   f.swapwith(src);
 }
 cout<<"\n"; return 0;
}
