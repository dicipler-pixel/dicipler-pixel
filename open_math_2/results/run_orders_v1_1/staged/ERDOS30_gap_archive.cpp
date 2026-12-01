#include <array>
#include <iostream>
#include <fstream>
#include <cassert>
#include <cstdint>
#include <unordered_map>
#include <vector>
using P=std::pair<int,int>;
bool pin(int i,int j){return (i==0&&(j==12||(j>=2&&j<=10)))||(j==12&&i>=2&&i<=10)||(i>=4&&j<=7)||(i>=5&&j<=8);}
int main(int argc,char**argv){
  assert(argc==2);
  std::vector<P> U; unsigned long long frozen=0, two=0,abs=0;
  for(int i=0;i<13;i++)for(int j=i+1;j<13;j++)if(!pin(i,j)){
    auto s=1ULL<<U.size();U.push_back({i,j});
    if(P{i,j}==P{0,1}||P{i,j}==P{1,2}||P{i,j}==P{9,10})frozen|=s;
    if(P{i,j}==P{11,12}||P{i,j}==P{10,11}||P{i,j}==P{2,3})two|=s;
    if(P{i,j}==P{0,1}||P{i,j}==P{1,2}||P{i,j}==P{8,9})abs|=s;
  }
  std::cout<<"pairs";for(auto [i,j]:U)std::cout<<" "<<i<<"-"<<j;
  std::cout<<"\nmasks "<<abs<<" "<<frozen<<" "<<(frozen|two)<<"\n";
  std::ifstream f(argv[1],std::ios::binary);assert(f);
  std::array<unsigned char,13>A;
  std::vector<std::array<int,3>> cells={{27,47,56},{35,39,56},{37,45,52},{43,47,52},{28,49,52},{30,33,57}};
  std::vector<std::array<int,3>> cohort={{31,48,64},{32,39,51},{32,44,65},{32,47,72},{32,53,71},{33,51,64},{34,47,50},{35,54,71},{35,56,73},{36,42,55},{37,50,51},{37,53,54},{37,54,59},{39,53,71},{40,46,58},{41,45,61},{41,51,66},{42,57,58},{45,55,61},{46,53,63}};
  for(auto t:cohort)cells.push_back(t);
  unsigned long long count=0;
  while(f.read((char*)A.data(),13)){
    count++; std::array<int,3> F={A[5],A[6],A[7]};
    bool wanted=false;for(auto v:cells)wanted|=v==F||std::array<int,3>{105-v[2],105-v[1],105-v[0]}==F;
    if(!wanted)continue;
    assert(A[0]==0&&A[12]==105);
    int N[106]={};
    for(int i=0;i<13;i++)for(int j=i+1;j<13;j++)N[A[j]-A[i]]++;
    for(int i=0;i<13;i++)for(int j=i+1;j<13;j++)if(pin(i,j)&&A[j]-A[i]<=52)assert(N[A[j]-A[i]]==1);
    unsigned long long mask=0;
    for(unsigned u=0;u<U.size();u++){auto [i,j]=U[u];int d=A[j]-A[i];if(d<=52&&N[d]>1)mask|=1ULL<<u;}
    assert(mask);
    std::cout<<F[0]<<"-"<<F[1]<<"-"<<F[2]<<" "<<mask;
    if(!(mask&(frozen|two)))for(auto x:A)std::cout<<" "<<int(x);
    std::cout<<"\n";
  }
  std::cout<<"total "<<count<<"\n";
}
