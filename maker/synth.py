import numpy as np
from scipy.signal import lfilter,butter,sosfilt,fftconvolve
SR=44100; rng=np.random.default_rng(7); cache={}
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def midi(s):
    k=N[s[0]]; i=1
    while s[i] in '#b': k+=1 if s[i]=='#' else -1; i+=1
    return k+12*(int(s[i:])+1)
hz=lambda m:440*2**((m-69)/12)
def filt(x,kind,f): return sosfilt(butter(2,f,kind,fs=SR,output='sos'),x)
def env(n,a,r):
    e=np.ones(n); A=min(int(a*SR),n//2); R=min(int(r*SR),n-A)
    e[:A]=np.linspace(0,1,A)**.7; e[n-R:]*=np.cos(np.linspace(0,np.pi/2,R))**2; return e
def modal(f,parts,n,click=.0):
    t=np.arange(n)/SR; y=sum(a*np.exp(-t/d)*np.sin(2*np.pi*f*r*t) for r,a,d in parts if f*r<18000)
    if click: k=int(.012*SR); y[:k]+=filt(rng.normal(size=k),'lowpass',2500)*np.linspace(1,0,k)**2*click
    y[:60]*=np.linspace(0,1,60); y[-800:]*=np.linspace(1,0,800); return y
def marimba(m,d):
    f=hz(m); s=(523/f)**.6; return modal(f,[(1,1,.32*s),(3.93,.28,.09*s),(9.4,.10,.035)],int(1.5*SR),.35)
def glock(m,d): f=hz(m); return .6*modal(f,[(1,1,.8),(2.76,.35,.3),(5.4,.15,.12)],int(2.4*SR),.05)
def box(m,d): f=hz(m); return .8*modal(f,[(1,1,.75),(2,.12,.5),(3.0,.22,.25),(6.27,.12,.08)],int(2.6*SR),.08)
def pan(m,d): f=hz(m); return .8*modal(f,[(1,1,.32),(2,.55,.22),(3.01,.25,.13),(4.02,.12,.08)],int(1.4*SR),.1)
def piano(m,d):
    f=hz(m); n=int((d+.9)*SR); B=.0004; s=(262/f)**.5
    p=[(k*np.sqrt(1+B*k*k),k**-1.35*(.5 if k==7 else 1),1.5*s/(1+.35*k)) for k in range(1,14)]
    y=modal(f,p,n,.12)+.6*modal(f*1.0007,p,n); return .42*y*env(n,.001,.8)
def ks(f,sec,bright,g):
    P=max(2,round(SR/f-.5)); real=SR/(P+.5); L=int(sec*SR*1.02)+10
    x=np.zeros(L); b=lfilter([1-bright],[1,-bright],rng.uniform(-1,1,P)); b-=b.mean(); x[:P]=b/np.abs(b).max()
    a=np.zeros(P+2); a[0]=1; a[P]=-g*.5; a[P+1]=-g*.5
    y=lfilter([1],a,x); r=f/real; n=int(sec*SR); return np.interp(np.arange(n)*r,np.arange(L),y)
def uke(m,d): y=ks(hz(m),1.0,.55,.988); return .9*filt(y,'highpass',150)*env(len(y),.001,.3)
def pizz(m,d):
    y=ks(hz(m),.8,.8,.975); t=np.arange(len(y))/SR; return (1.1*y+.5*np.sin(2*np.pi*hz(m)*t)*np.exp(-t/.16))*env(len(y),.002,.3)
def bass(m,d):
    n=int((min(d,1.4)+.12)*SR); t=np.arange(n)/SR; f=hz(m)
    y=np.sin(2*np.pi*f*t)*np.exp(-t/.7)+.45*np.sin(4*np.pi*f*t)*np.exp(-t/.3)+.18*np.sin(6*np.pi*f*t)*np.exp(-t/.15); return y*env(n,.006,.1)
def wind(m,d,H,vib,a,r,air,scoop=0):
    n=int((d+r)*SR); t=np.arange(n)/SR; f=hz(m)
    v=vib*np.clip((t-.18)/.3,0,1)*np.sin(2*np.pi*5.3*t); ph=2*np.pi*np.cumsum(f*2**((v-scoop*np.exp(-t/.03))/12))/SR
    y=sum(h*np.sin((k+1)*ph) for k,h in enumerate(H) if f*(k+1)<16000)
    if air: y=y+air*filt(rng.normal(size=n),'bandpass',[f*.9,min(f*2.2,15000)])
    return y*env(n,a,r)
clar=lambda m,d:.5*wind(m,d*.95,[1,.05,.42,.04,.18,.02,.07],.12,.035,.09,.02)
whistle=lambda m,d:.55*wind(m,d*.92,[1,.06,.02],.28,.03,.07,.07,.8)
flute=lambda m,d:.5*wind(m,d*.95,[1,.32,.10,.03],.2,.05,.1,.08)
accord=lambda m,d:.22*(wind(m,d*.9,[1/k for k in range(1,12)],.0,.03,.07,0)+wind(m+.09,d*.9,[1/k for k in range(1,12)],0,.03,.07,0))
def strings(m,d):
    n=int((d+.5)*SR); y=0
    for c in(-.09,-.03,.04,.1):
        t=np.arange(n)/SR; ph=hz(m+c)*t+rng.random()+.0009*hz(m)*np.sin(2*np.pi*(4.8+c*4)*t)/5; y=y+2*(ph%1)-1
    return .16*filt(y,'lowpass',1900)*env(n,.22,.45)
def shaker(m,d): n=int(.07*SR); e=np.minimum(np.arange(n)/(.018*SR),1)*np.exp(-np.arange(n)/(.02*SR)); return .5*filt(rng.normal(size=n),'highpass',5500)*e
def brush(m,d): n=int(.2*SR); return .45*filt(rng.normal(size=n),'bandpass',[1400,7500])*np.exp(-np.arange(n)/(.045*SR))
def kick(m,d): n=int(.28*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(52*t+ 1.7*(1-np.exp(-t/.022))))*np.exp(-t/.085)
def clap(m,d):
    n=int(.22*SR); t=np.arange(n)/SR; e=np.exp(-t/.05)*.7
    for o in(0,.011,.023): e+=np.where(t>=o,np.exp(-(t-o)/.004),0)
    return .45*filt(rng.normal(size=n),'bandpass',[900,3200])*e
def block(m,d): return .7*modal(hz(m),[(1,1,.03),(2.4,.4,.015)],int(.15*SR),.2)
I=dict(marimba=marimba,glock=glock,box=box,pan=pan,piano=piano,uke=uke,pizz=pizz,bass=bass,clar=clar,whistle=whistle,flute=flute,accord=accord,strings=strings,shaker=shaker,brush=brush,kick=kick,clap=clap,block=block)
def note(i,m,d):
    k=(i,m,round(d,2)); return cache.setdefault(k,I[i](m,d)) if i not in('shaker','brush') else I[i](m,d)
# 残響：初期反射＋だんだん暗くなる尾
def ir(sec,seed):
    r=np.random.default_rng(seed); n=int(sec*SR); t=np.arange(n)/SR; x=r.normal(size=n)
    y=filt(x,'lowpass',5500)*np.exp(-t/(sec*.09))+filt(x,'lowpass',1800)*np.exp(-t/(sec*.17)); y=filt(y,'highpass',220); y[:int(.012*SR)]=0
    return y/np.sqrt((y**2).sum())
class Song:
    def __init__(s,bpm,bars,beats,swing=0): s.b=60/bpm; s.beats=beats; s.n=int(round(bars*beats*s.b*SR)); s.swing=swing; s.st={}
    def add(s,stem,inst,beat,m,d,v=1,pan=0,wet=.2,hum=.006):
        w,q=divmod(beat,1)
        if s.swing and abs(q-.5)<.01: beat=w+.5+s.swing
        p=int((beat*s.b+rng.uniform(0,hum))*SR); y=note(inst,m,d*s.b)*v*rng.uniform(.9,1.06)
        A=s.st.setdefault(stem,np.zeros((3,s.n+SR*4))); y=y[:A.shape[1]-p]; e=slice(p,p+len(y))
        A[0,e]+=y*np.cos((pan+1)*np.pi/4)*1.414; A[1,e]+=y*np.sin((pan+1)*np.pi/4)*1.414; A[2,e]+=y*wet
    def render(s,sec=1.8):
        L,R=ir(sec,1),ir(sec,2); out={}
        for k,A in s.st.items(): out[k]=np.stack([A[0]+fftconvolve(A[2],L)[:A.shape[1]],A[1]+fftconvolve(A[2],R)[:A.shape[1]]])
        return out
def mel(bars,beats):
    o=[];
    for i,b in enumerate(bars):
        t=0
        for w in b.split():
            p,d=w.split(':'); d=float(d)
            if p!='r': o.append((i*beats+t,midi(p),d))
            t+=d
        assert abs(t-beats)<1e-6,(i,b,t)
    return o
Q={'':(0,4,7),'m':(0,3,7),'7':(0,4,10,7),'m7':(0,3,10,7),'M7':(0,4,11,7),'m6':(0,3,9,7)}
def chord(c):
    c,_,sl=c.partition('/'); r=2 if len(c)>1 and c[1] in'#b' else 1; root=midi(c[:r]+'0')%12; q=[root+x for x in Q[c[r:]]]
    return (midi(sl+'0')%12 if sl else root),[x%12 for x in q]
def voice(pcs,prev,lo,hi):  # なめらかにつながる和音の形をえらぶ
    import itertools
    best=None
    for v in itertools.product(*[[m for m in range(lo,hi) if m%12==p] for p in pcs[:3]]):
        v=sorted(v)
        if v[-1]-v[0]>14: continue
        c=sum(abs(a-b) for a,b in zip(v,prev)) if prev else abs(sum(v)/3-(lo+hi)/2)
        if best is None or c<best[0]: best=(c,v)
    return best[1]
def prog(bars,beats,lo,hi):
    o=[];pv=None
    for i,b in enumerate(bars):
        cs=b.split(); L=beats/len(cs)
        for j,c in enumerate(cs):
            r,p=chord(c); pv=voice(p,pv,lo,hi); o.append((i*beats+j*L,L,r,p,pv))
    return o
low=lambda r,base:base+(r-base)%12
