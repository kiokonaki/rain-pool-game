import fs from "node:fs";import{execFileSync,spawn}from"node:child_process";
const D=import.meta.dirname;export const SC=new Function(fs.readFileSync(D+"/scenes.js","utf8")+";return SC")();
const mods={};
export async function play(side,id,n,{size=240,secs}={}){const m=mods[side]??=await WebAssembly.compile(fs.readFileSync(`${D}/${side}.wasm`));const e=(await WebAssembly.instantiate(m,{})).exports;e.__wasm_call_ctors();
 const st=e.blood_alloc(e.state_bytes(),16),px=e.blood_alloc(180*240*4,16),big=e.blood_alloc(540*720*4,16),wa=e.blood_alloc(400000,16);new Uint8Array(e.memory.buffer,wa,400000).fill(0);
 e.set_env(st,0,0,0,0,0x414141,0);e.stage(st,id,n);const{s,c,p}=SC[id],k=id>38?4:3,out=[];let ms=0,N=Math.round((secs??s)*50);
 for(let i=0;i<N;i++){const to=p?.(i/50,n);const a=performance.now();e.tick(st,px,20,to?32:0,to?Math.max(0,to[0])|0:0,to?Math.max(0,to[1])|0:0);e.compose(st,px,big,wa);ms+=performance.now()-a;
  const b=new Uint8Array(e.memory.buffer,big,540*720*4),o=Buffer.alloc(size*size);for(let y=0;y<size;y++)for(let x=0;x<size;x++)o[y*size+x]=b[((((c[1]+(y+.5)/size*c[2])*k)|0)*540+(((c[0]+(x+.5)/size*c[2])*k)|0))*4];out.push(o)}
 out.ms=ms/N;return out}
// sheet <out.png> <id> [takes] : rows old,new per take
if(process.argv[2]==="sheet"){const[,,,out,ids,T="0,1,2",from="0",to="1"]=process.argv;const id=+ids,Z=200,C=11,rows=[];for(const n of T.split(","))for(const s of["old","a"])rows.push(await play(s,id,+n,{size:Z}));
 const W=C*(Z+3),H=rows.length*(Z+3),o=Buffer.alloc(W*H,70);rows.forEach((f,r)=>{for(let k=0;k<C;k++){const g=f[Math.min(f.length-1,Math.round((+from+(+to-+from)*(k+.5)/C)*f.length))];for(let y=0;y<Z;y++)for(let x=0;x<Z;x++){const v=g[y*Z+x];o[(r*(Z+3)+y)*W+k*(Z+3)+x]=v===68?45:v===40?110:v}}});
 console.log(id,"ms old/new",rows.map(r=>r.ms.toFixed(2)).join(" "));
 execFileSync("ffmpeg",["-y","-loglevel","error","-f","rawvideo","-pix_fmt","gray","-s",`${W}x${H}`,"-i","-",out],{input:o})}
if(process.argv[2]==="live"){const b=async(side)=>{const m=await WebAssembly.compile(fs.readFileSync(`${D}/${side}.wasm`));for(const id of process.argv.slice(3).map(Number)){const ok=[];for(let n=0;n<14;n++){const e=(await WebAssembly.instantiate(m,{})).exports;e.__wasm_call_ctors();const st=e.blood_alloc(e.state_bytes(),16),px=e.blood_alloc(180*240*4,16);e.set_env(st,0,0,0,0,0x414141,0);e.stage(st,id,n);const{s,p}=SC[id];let last=-1,dead=false;const pos=[];for(let i=0;i<s*50;i++){const to=p?.(i/50,n);e.tick(st,px,20,to?32:0,to?Math.max(0,to[0])|0:0,to?Math.max(0,to[1])|0:0);const r=e.read_info(st,14);if(r===last)dead=true;last=r;if(id===37&&n<3&&(i===68||i===69||i===70))pos.push([e.read_info(st,9),e.read_info(st,10)])}if(!dead)ok.push(n);if(pos.length)console.log(side,37,n,JSON.stringify(pos))}console.log(side,id,ok.join(","))}};await b("old");await b("a")}
