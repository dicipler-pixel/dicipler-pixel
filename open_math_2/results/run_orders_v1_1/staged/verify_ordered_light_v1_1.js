const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict');
const elements={};
const make=(type='element')=>({type,value:'',style:{},children:[],replaceChildren(){this.children=[]},append(...a){this.children.push(...a)},setAttribute(){},scrollIntoView(){},remove(){},get text(){return [this.textContent??'',...this.children.map(x=>x.text)].join(' ')}});
const el=s=>elements[s]??=make();
const LR=s=>el('lr-'+s);
for(const [id,v] of Object.entries({marks:'0,1,4',side:'left',end:'17'}))LR(id).value=v;
const doc={getElementById:el,createElement:make};
let moved=false;
const ctx=vm.createContext({document:doc,clearTimeout,setTimeout,apply(){moved=true}});
const html=fs.readFileSync('Face_Lab_Ordered_Light_v1_1.html','utf8');
const s=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].at(-1)[1];
vm.runInContext(s,ctx);
const run=(id,event='onclick')=>LR(id)[event]();
assert.match(LR('rows').text,/10 → 12, 15/);
run('shift');
assert.match(LR('rows').text,/110 → 112, 115/);
assert.match(LR('rows').text,/115: 106 \+ 115 = 117 \+ 104/);
assert.match(LR('rows').text,/109: 109 − 106 = 104 − 101 = 3/);
LN();
function LN(){
 LR('marks').value='100,100';run('read');
 assert.equal(LR('step').disabled,true);assert.equal(LR('play').disabled,true);
 run('step');run('play');assert.equal(LR('clock').text.trim(),'');
 run('shift');assert.equal(LR('step').disabled,false);
 LR('end').value='88';run('read');assert.equal(LR('step').disabled,false);
}
assert.match(LR('memory-result').text,/36 matching entries.*clock 8 for A, 9 for B/);
run('ma');for(let i=0;i<4;i++)run('step');assert.match(LR('first').text,/clock 8/);
run('mb');for(let i=0;i<4;i++)run('step');assert.match(LR('first').text,/clock 9/);
LR('side').value='right';run('side','onchange');assert.match(LR('clock').text,/mark 21/);
run('bad');run('face');assert(moved);assert.equal(el('marks').value,'0, 2, 3, 5, 8');
const E=ctx.OrderedLight;
function ok(T){let s=new Set;for(let i=0;i<T.length;i++)for(let j=i;j<T.length;j++){const t=T[i]+T[j];if(s.has(t))return false;s.add(t)}return true}
let n=0,rCount=0,triples=0;
for(let D=6;D<=20;D++)for(let i=1;i<D;i++)for(let j=i+1;j<D;j++){
 const a=[0,i,j,D];if(!ok(a))continue;
 for(let z=D+4;z<=D+14;z++){
  const h=E.horizon(a,z), actual=new Set(h.rows.flatMap(({x,survivors})=>survivors.map(y=>x+':'+y)));
  const ref=new Set;
  for(let x=D+1;x<z;x++)for(let y=x+1;y<z;y++){triples++;if(ok([...a,x,y,z]))ref.add(x+':'+y)}
  assert.deepEqual([...actual],[...ref]);n++;
  for(const r of h.rows)for(const v of r.rejected)for(const off of [0,19,100,496]){
   const str=E.reason(v.witness,off), m=str.match(/^(\d+) ([+−]) (\d+) = (\d+) ([+−]) (\d+)(?: = (\d+))?$/);
   assert(m);const calc=(a,op,b)=>op==='+'?Number(a)+Number(b):Number(a)-Number(b);
   assert.equal(calc(m[1],m[2],m[3]),calc(m[4],m[5],m[6]));
   if(m[7]!==undefined)assert.equal(calc(m[1],m[2],m[3]),Number(m[7]));
   const labels=[...a,r.x,v.y,z].map(x=>x+off);
   for(const j of [1,3,4,6])assert(labels.includes(Number(m[j])));
   rCount++;
  }
 }
}
console.log({horizons:n,oracleTrialTriples:triples,translatedWitnessChecks:rCount,DOMHarness:'passed'});
