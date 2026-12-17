// Та же временная модель, что в src/model.py. Проверяется тестом на совпадение.
const PM=new Set(['kin','edu','marriage','cohort']);const EV=new Set(['deal','priv','aid','procure']),WIN=3;
function act(e,y,m){if(e.x||e.s>y)return false;if(m==='cumulative')return true;if(e.pa)return m==='possible'&&y<=e.s;if(m==='attested')return PM.has(e.l)?y<=e.c:e.ob.includes(y);if(m==='possible')return e.e==null||y<=e.e;
 let ok=y<=e.c;if(m==='window'&&EV.has(e.l))ok=ok||y<e.s+WIN;return ok}
function stat(e,y){return e.s>y?'future':e.e!=null&&y>e.e?'ended':y<=e.c?'confirmed':'unknown'}
function comps(N,E){const p=N.map((_,i)=>i),f=x=>{while(p[x]!==x)x=p[x]=p[p[x]];return x};E.forEach(e=>{p[f(e.a)]=f(e.b)});
 const g={};N.forEach((n,i)=>{const r=f(i);(g[r]??={w:0,n:0,m:[]}).m.push(i);if(n.w){g[r].w+=n.w;g[r].n++}});return Object.values(g).filter(c=>c.n).sort((a,b)=>b.w-a.w)}
function adj(N,E){const A=N.map(()=>new Map());E.forEach(e=>{A[e.a].set(e.b,1);A[e.b].set(e.a,1)});return A.map(m=>[...m.keys()])}
function bridges(N,E){const A=adj(N,E),d=N.map(()=>0),lo=N.map(()=>0),out=new Set();let t=0;
 const go=(v,p)=>{d[v]=lo[v]=++t;for(const u of A[v]){if(u===p)continue;if(d[u])lo[v]=Math.min(lo[v],d[u]);else{go(u,v);lo[v]=Math.min(lo[v],lo[u]);if(lo[u]>d[v])out.add(Math.min(u,v)+'-'+Math.max(u,v))}}};
 N.forEach((_,i)=>{if(!d[i]&&A[i].length)go(i,-1)});return out}
function between(N,E){const A=adj(N,E),B=N.map(()=>0);N.forEach((_,s)=>{if(!A[s].length)return;const S=[],P={},g={[s]:1},d={[s]:0},Q=[s];
 for(let h=0;h<Q.length;h++){const v=Q[h];S.push(v);for(const u of A[v]){if(d[u]===undefined){d[u]=d[v]+1;Q.push(u)}if(d[u]===d[v]+1){g[u]=(g[u]||0)+g[v];(P[u]??=[]).push(v)}}}
 const z={};while(S.length){const u=S.pop();for(const v of P[u]||[])z[v]=(z[v]||0)+g[v]/g[u]*(1+(z[u]||0));if(u!==s)B[u]+=z[u]||0}});return B.map(x=>x/2)}
// Самый ранний путь: годы вдоль пути не убывают. Через умершего путь не проходит (e.h — предел интервала).
const last=(e,m)=>Math.max(e.s,Math.min(m==='possible'?e.e??2026:e.c,e.h??9999));
const pass=(e,y,m)=>e.pa&&m!=='possible'?false:e.s<=y&&y<=last(e,m)&&(m!=='attested'||PM.has(e.l)||e.ob.includes(y));
function earliest(N,E,src,dst,m){const r={[src]:[1991,-1,-1]};for(let y=1991;y<=2026;y++){const A=E.filter(e=>pass(e,y,m));let ch=true;while(ch){ch=false;for(const e of A)for(const [u,v] of [[e.a,e.b],[e.b,e.a]])if(r[u]&&!r[v]){r[v]=[y,u,e.i];ch=true}}if(dst!=null&&r[dst])break}
 if(dst==null)return r;if(!r[dst])return null;const o=[];for(let v=dst;v!==-1;v=r[v][1])o.unshift([v,r[v][0],r[v][2]]);return o}
