"""mix.py: plays the events of a run through the page's own chain (takes, gain, rate, pan, reverb, master)."""
import json,subprocess,numpy as np
from scipy.signal import fftconvolve
SR=48000
def sheet(d):
    x=np.frombuffer(subprocess.run(f'ffmpeg -v error -i {d}/sfx.mp3 -f f32le -ac 1 -ar 48000 -'.split(),capture_output=True).stdout,'<f4')
    rows=json.load(open(f'{d}/sfx.json'));t0=int(np.nonzero(np.abs(x)>.3)[0][0])-int(.03*SR);out={}
    for i,(g,s,*ln) in enumerate(rows,1):
        at=s;ts=[]
        for l in ln: ts.append(x[t0+at*48:t0+(at+l)*48].astype(float));at+=l+20
        out[i]=(g,ts)
    return out
def put(buf,take,t,g,pan,rate):
    n=int(len(take)/rate);y=np.interp(np.arange(n)*rate,np.arange(len(take)),take)*g
    a=(np.clip(pan,-1,1)+1)/2*np.pi/2;i=int(t*SR);m=min(n,buf.shape[1]-i)
    if m<=0:return
    buf[0,i:i+m]+=y[:m]*np.cos(a);buf[1,i:i+m]+=y[:m]*np.sin(a)
def finish(buf,path):
    r=np.random.default_rng(1);n=int(SR*.45);ir=(r.random((2,n))*2-1)*np.exp(-np.arange(n)/n*7)*.5
    ir*=.00125*44100/SR/np.sqrt((ir**2).mean());b=buf*.32;L=b.shape[1]
    y=b+np.stack([fftconvolve(b[c],ir[c])[:L] for c in(0,1)])*.22
    p=np.abs(y).max();print(path,'peak',round(float(p),3))
    subprocess.run(f'ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i - -b:a 192k {path}'.split(),input=y.T.astype('<f4').tobytes())
    return y
def play(sh,ev,start,a,b,seed=3,hook=None):
    r=np.random.default_rng(seed);buf=np.zeros((2,int((b-a+1.5)*SR)));last={}
    for t,i,amp,pan in ev:
        t=t-start
        if not a<=t<b: continue
        g,ts=sh[int(i)];k=int(r.integers(len(ts)-1))
        if k>=last.get(i,99):k+=1
        last[i]=k
        put(buf,ts[k],t-a,g*amp,pan,.96+r.random()*.08)
    return buf
