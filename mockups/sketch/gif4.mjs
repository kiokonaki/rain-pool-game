// gif3.mjs <out.gif>: today beside the sketch, the ones to start with, several takes each, two thirds of real speed
import{spawn}from"node:child_process";import{play,SC}from"./run.mjs";const D=import.meta.dirname;
const cells=[[16,"16 Turn and wall slap"],[20,"20 Jaws"],[23,"23 School"],[24,"24 Eel light"],[29,"29 Crash"],[33,"33 Old record"],[36,"36 Skeleton"],[38,"38 Light on water"],[40,"40 Title rain"]],C=3,P=216,G=6,GG=26,T=34,B=30,N=340;
const PW=P*2+G,W=C*PW+(C-1)*GG,H=B+3*(P+T)+2*GG;
const all=await Promise.all(cells.map(([id])=>Promise.all(["old","a"].map(async s=>{const f=[];for(let k=0;f.length<N;k++){const g=await play(s,id,SC[id].t?SC[id].t[k]:k,{size:P});f.push(...(id===39?g.filter((_,i)=>i%2===0):g))}return f}))));
const tx=(t,x,y,c="0xdddddd",z=17)=>`drawtext=fontfile=${D}/gm.ttf:text='${t}':fontcolor=${c}:fontsize=${z}:x=${x}:y=${y},`;
let vf="";for(let c=0;c<C;c++)vf+=tx("Today",c*(PW+GG)+2,6,"0x999999",15)+tx("Procedural",c*(PW+GG)+P+G+2,6,"0x999999",15);
cells.forEach(([,t],j)=>vf+=tx(t,j%C*(PW+GG)+2,B+Math.floor(j/C)*(P+T+GG)+P+8));
vf+="split[a][b];[a]palettegen=max_colors=10:stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle";
const ff=spawn("ffmpeg",["-y","-loglevel","error","-f","rawvideo","-pix_fmt","gray","-s",`${W}x${H}`,"-r","100/3","-i","-","-vf",vf,"-loop","0",process.argv[2]],{stdio:["pipe","inherit","inherit"]});
for(let k=0;k<N;k++){const o=Buffer.alloc(W*H);all.forEach((r,j)=>r.forEach((f,s)=>{const X=j%C*(PW+GG)+s*(P+G),Y=B+Math.floor(j/C)*(P+T+GG);for(let y=0;y<P;y++)f[k].copy(o,(Y+y)*W+X,y*P,(y+1)*P);for(let y=0;y<P;y++){o[(Y+y)*W+X]=o[(Y+y)*W+X+P-1]=42}o.fill(42,Y*W+X,Y*W+X+P);o.fill(42,(Y+P-1)*W+X,(Y+P-1)*W+X+P)}));if(!ff.stdin.write(o))await new Promise(r=>ff.stdin.once("drain",r))}
ff.stdin.end();await new Promise(r=>ff.on("close",r));
