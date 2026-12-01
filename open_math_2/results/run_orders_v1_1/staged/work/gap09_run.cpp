// gap09_run.cpp — Open Math new file for GAP_09 (the frozen 16-mark pre-declaration).
// Same exact global two-scan disk closure; adds the D=177 control assertion (k==16).
// Credit: the gap-conditioned rows and the moving-cut idea are Jeromie Beasley's.
#define main gap08_original_main
#include "gap_disk_audit.cpp"
#undef main
static const int OPT16[16]={0,1,4,11,26,32,56,68,76,115,117,134,150,163,168,177};
int main(int argc,char**argv){
 if(argc<6||argc>7)return 2;
 int k=atoi(argv[1]),D=atoi(argv[2]);
 array<int,3> t{atoi(argv[3]),atoi(argv[4]),atoi(argv[5])};
 Input c(k,D,t); File f; auto n=c.generate(f.p); cout<<n<<flush;
 bool ctrl=(argc==7 && string(argv[6])=="control");
 vector<int> ctl;
 if(ctrl){
  if(!(k==16&&D==177))return 2;
  ctl.assign(OPT16,OPT16+16);
 }
 for(int e=2;e<=16;e++){ if(!c.close(f,e,n,ctrl?ctl:vector<int>{}))return 3; cout<<","<<n<<flush; }
 cout<<"\n"; return 0;
}
