// events.mjs <wasm> <out.json>: every sound of a 75 s run, as the page would hear it
import fs from"node:fs";const e=(await WebAssembly.instantiate(fs.readFileSync(process.argv[2]),{})).instance.exports;e.__wasm_call_ctors();
const st=e.blood_alloc(e.state_bytes(),16),px=e.blood_alloc(e.width()*e.height()*4,16);e.set_env(st,0,0,0,1,0x414141,0);const out=[];let t=0,start=null;
for(let i=0;;i++){const x=112+70*Math.sin(t*.9)+22*Math.sin(t*2.3),y=150+90*Math.cos(t*.7)+25*Math.sin(t*1.9);e.tick(st,px,17,i===5?16:32,x|0,y|0);if(e.read_info(st,0)===2&&start===null)start=t;for(let k=0;k<e.read_info(st,7);k++)out.push([+t.toFixed(3),e.read_sfx(st,k,0),+e.read_sfx(st,k,1).toFixed(3),+e.read_sfx(st,k,2).toFixed(3)]);t+=.017;if(start!==null&&t-start>75)break}
fs.writeFileSync(process.argv[3],JSON.stringify({start,ev:out}));const n={};for(const o of out)n[o[1]]=(n[o[1]]||0)+1;console.log("start",start,"counts by id",n,"last 15 s:",out.filter(o=>o[0]>start+60&&o[1]<3).length,"rain sounds")
