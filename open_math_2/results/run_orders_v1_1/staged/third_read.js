/* Run: node third_read.js [minimum D] [maximum D] */

const range=(a,b)=>Array.from({length:b-a},(_,i)=>i+a);
const comb=(a,k,f,s=[],i=0)=>{if(!k){f(s);return;}for(;i<=a.length-k;i++)comb(a,k-1,f,[...s,a[i]],i+1)};
function ok(a){let s=new Set;for(let i=0;i<a.length;i++)for(let j=i;j<a.length;j++){let t=a[i]+a[j];if(s.has(t))return false;s.add(t)}return true}
let total=0,diff=0,cells=[],base=0,step=0,oracle=0,example=null, feasibleLost=0, some=0, baseSome=0;
for(let D=+(process.argv[2]||18);D<=+(process.argv[3]||24);D++)comb(range(1,D),4,B=>{
 const A=[0,...B,D];if(!ok(A))return;total++;
 const X=range(-21,0).filter(x=>ok([...A,x])).reverse(),Y=range(D+1,D+22).filter(y=>ok([...A,y]));
 if(!X.length)return;
 const S=new Set(A.flatMap(a=>A.map(b=>a+b)));
 const E=[];comb(Y,2,([y,z])=>{if(ok([...A,y,z]))E.push([y,z])});
 const t=X.map(x=>{const Q=Y.filter(y=>!S.has(x+y)); const Qs=new Set(Q);
 let n=E.filter(([y,z])=>Qs.has(y)&&Qs.has(z)&&!A.includes(x+z-y)&&2*y!==x+z).length;
 let m=0;comb(Y,2,([y,z])=>{oracle++;if(ok([...A,x,y,z]))m++});
 if(n!==m)throw Error(JSON.stringify([A,x,n,m]));
 return [x,Q.length,n];
 });
 const b=t.reduce((u,v)=>v[1]>u[1]?v:u), c=t.reduce((u,v)=>v[2]>u[2]?v:u);
 base+=b[2];step+=c[2];diff+=c[2]>b[2];some+=c[2]>0;baseSome+=b[2]>0;feasibleLost+=c[2]>0&&b[2]===0;
 if(!example&&c[2]>0&&b[2]===0) example={A,b,c,t};
});
console.log(JSON.stringify({total,diff,base,step,oracle,example,feasibleLost,some,baseSome}));

