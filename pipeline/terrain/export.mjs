// Kulkuverkon vienti binääriksi (walk.c). Käyttää Twinmapin moduuleja (https://github.com/catubba/twinmap-forever, GPL-3.0),
// jotka ladataan ajossa eikä kopioida tähän repoon. Kulkuverkko: Shortest Path Forever (cjber, GPL-3.0-or-later).
// SPDX-License-Identifier: GPL-3.0-or-later (vain tämä tiedosto)
// node --experimental-strip-types export.mjs KARTTA TWINMAP_KOPIO ULOS   (kopio: setup.sh avaa walk.ts:n sisäiset funktiot)
import {registerHooks} from 'node:module'; import {existsSync,readFileSync,writeFileSync} from 'node:fs'; import {fileURLToPath} from 'node:url'
registerHooks({resolve(s,c,n){ if(s.startsWith('.')&&!/\.\w+$/.test(s)){const u=new URL(s+'.ts',c.parentURL); if(existsSync(fileURLToPath(u))) return n(u.href,c)} return n(s,c)}})
const [,,,TW,OUT]=process.argv
// Twinmap 1.17.0:sta alkaen myös pudotus maksaa maastokertoimen (walk.ts); vanhemmassa verkossa ei. Kaava valitaan version mukaan.
const DROPROAD=/const walks = drop > 0/.test(readFileSync(TW+'/app/src/main/walk.ts','utf8'))
const {walker}=await import(TW+'/app/src/main/walk.ts'), {navFrom}=await import(TW+'/app/src/shared/nav-data.ts'), {hostileGround,chunkAt}=await import(TW+'/app/src/shared/towns.ts')
const m=+process.argv[2], t0=Date.now(), nav=navFrom(readFileSync(`${TW}/app/resources/nav/nav${m}.json`,'utf8')), W=walker(nav), {steps,at,placeOf,standing,overGround,middle,cluster,KEY,GX,GY,cell,nk,C}=W.X
const off=new Float64Array(nk+1); let n=0; for(let k=0;k<nk;k++){ off[k]=n; const c=cluster(k); n+=c?c.val.length:0 } off[nk]=n
const id=k=>off[Math.floor(k/KEY)]+k%KEY
const start=new Uint32Array(n+1), px=new Int16Array(n), py=new Int16Array(n), ta=new Uint8Array(n), th=new Uint8Array(n); let to=new Uint32Array(n*9+1e6), co=new Float32Array(to.length), e=0
const G={A:hostileGround(m,'A'),H:hostileGround(m,'H')}, tid={A:new Map(),H:new Map()}
const town=(s,p)=>{const t=G[s].get(chunkAt(...p)); if(t===undefined) return 0; if(!tid[s].has(t)) tid[s].set(t,tid[s].size+1); return tid[s].get(t)}
for(let k=0;k<nk;k++){ const c=cluster(k); if(!c) continue
  for(let v=0;v<c.val.length;v++){ const i=off[k]+v; start[i]=e; const [gx,gy]=placeOf(k*KEY+v); px[i]=gx; py[i]=gy; if(c.val[v]===0) continue
    const p=middle(gx,gy); ta[i]=town('A',p); th[i]=town('H',p)
    steps(k*KEY+v,(nx,tx,ty,into,tg,drop)=>{ const s=drop>0?(DROPROAD?drop*(1+.5*(1-into.road[tg]/63)):drop):cell*(tx!==gx&&ty!==gy?Math.SQRT2:1)*(1+.5*(1-into.road[tg]/63))*(into.val[tg]===2?nav.swim:1)
      if(e>=to.length){ const a=new Uint32Array(to.length*1.4|0); a.set(to); to=a; const b=new Float32Array(a.length); b.set(co); co=b }
      to[e]=id(nx); co[e++]=s }) } }
start[n]=e
const cs=new Uint32Array(GX*GY+1), cn=[]; for(let gx=0;gx<GX;gx++) for(let gy=0;gy<GY;gy++){ cs[gx*GY+gy]=cn.length; let h=standing(gx,gy); if(h.length>1) h=overGround(h,middle(gx,gy)); for(const x of h) cn.push(id(x)) } cs[GX*GY]=cn.length
const {LINES,PORTALS}=await import(TW+'/app/src/shared/transit.ts'), ex=[], sd={A:1,H:2}
for(const L of LINES) for(const a of L.stops) for(const b of L.stops) if(a!==b&&a.at[0]===m&&b.at[0]===m){ const ride=((b.arrive-a.depart)%L.period+L.period)%L.period, s=(L.period/2+ride)/1000, x=at([a.at[1],a.at[2]],a.at[3])[0], y=at([b.at[1],b.at[2]],b.at[3])[0]; if(x!==undefined&&y!==undefined&&x!==y) ex.push([id(x),id(y),s*7,sd[L.side]??0,L.kind+' '+(a.name??a.at.slice(1,3).map(Math.round))+'>'+(b.name??b.at.slice(1,3).map(Math.round))]) }
for(const P of PORTALS) if(P.from[0]===m&&P.to[0]===m){ const x=at([P.from[1],P.from[2]],P.from[3])[0], y=at([P.to[1],P.to[2]],P.to[3])[0]; if(x!==undefined&&y!==undefined) ex.push([id(x),id(y),70,sd[P.side]??0,P.name]) }
for(const x of ex) if(!/lift/.test(x[4])) console.log(m,x[4],x[2]|0,x[3])
const w=(f,a)=>writeFileSync(`${OUT}/${m}.${f}`,Buffer.from(a.buffer,a.byteOffset,a.byteLength))
w('start',start);w('to',to.subarray(0,e));w('cost',co.subarray(0,e));w('px',px);w('py',py);w('tA',ta);w('tH',th);w('cs',cs);w('cn',Uint32Array.from(cn));w('ex',Float64Array.from(ex.flatMap(x=>x.slice(0,4))))
writeFileSync(`${OUT}/${m}.json`,JSON.stringify({n,e,GX,GY,cell,x0:nav.cx0*1600/3,y0:nav.cy0*1600/3,nex:ex.length}))
console.log('kartta',m,'paikkoja',n,'kaaria',e,'lisäkaaria',ex.length,((Date.now()-t0)/1000|0)+' s')
