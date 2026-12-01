// gap08_skipped_draws.cpp — Open Math new file (house rule: post new files only).
// Closes the nine seed-2026 draws the 3,000,000-candidate sample rule skipped, with the SAME
// exact global two-scan disk closure (engine included unmodified). No split, no upper-bound labels.
// Build: g++ -O3 -std=c++17 gap08_skipped_draws.cpp -o gap08_skipped_draws   (engine side by side)
// Run:   ./gap08_skipped_draws k D x6 x7 x8      (prints candidates,window,after1..after14)
// Credit: the gap-conditioned ("where the marks sit") rows and the moving-cut idea are Jeromie Beasley's.
#define main gap08_original_main
#include "gap_disk_audit.cpp"
#undef main
int main(int argc,char**argv){
 if(argc!=6)return 2;
 int k=atoi(argv[1]),D=atoi(argv[2]);
 array<int,3> t{atoi(argv[3]),atoi(argv[4]),atoi(argv[5])};
 Input c(k,D,t); File f; auto n=c.generate(f.p); cout<<n<<flush;
 if(n==0){cout<<"\n";return 0;}
 for(int e=2;e<=16;e++){ if(!c.close(f,e,n,{}))return 3; cout<<","<<n<<flush; }
 cout<<"\n"; return 0;
}
