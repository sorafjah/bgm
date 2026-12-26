# ロックの楽器：synth.py に足して使う
from synth import *
import synth
def gtr(seed):
    def f(m,d):  # ひずませる前のエレキ。dが短いとミュート気味
        rng_=synth.rng; synth.rng=np.random.default_rng(seed*1000+m)
        L=max(.12,min(d+.05,2.5)); y=ks(hz(m),L,.75,.997 if d>.3 else .97); synth.rng=rng_
        return y*env(len(y),.001,.04)
    return f
def mando(m,d):
    y=ks(hz(m),.5,.92,.985)+ks(hz(m)*1.004,.5,.92,.985); return .6*filt(y,'highpass',250)*env(len(y),.001,.15)
def twang(m,d):
    y=ks(hz(m),min(d,1.2)+.35,.9,.994); t=np.arange(len(y))/SR
    y=np.tanh(2.2*y)*.6; return filt(filt(y,'highpass',160),'lowpass',5200)*(1-.12+.12*np.sin(2*np.pi*6.5*t))*env(len(y),.001,.2)
def solo(m,d):
    n=int((d+.12)*SR); t=np.arange(n)/SR; f=hz(m); v=.22*np.clip((t-.15)/.25,0,1)*np.sin(2*np.pi*5.6*t)-.7*np.exp(-t/.025)
    y=0
    for c in(-.04,.05):
        ph=np.cumsum(f*2**((v+c)/12))/SR; y=y+2*(ph%1)-1
    y=filt(y,'highpass',250); y=np.tanh(2.5*filt(y,'lowpass',2600)); return .4*filt(y,'lowpass',3600)*env(n,.008,.1)
def rbass(m,d):
    n=int((d+.04)*SR); t=np.arange(n)/SR; f=hz(m); ph=2*np.pi*f*t
    y=sum(np.sin(k*ph)/k**1.15*np.exp(-t*(.8+.9*k)) for k in range(1,12)); y[:200]+=.0
    return .42*(np.tanh(1.6*y)*.75+.6*filt(np.tanh(4*y),'bandpass',[350,2200]))*env(n,.003,.03)
def reed(m,d):  # 明るいアコーディオン（少しずらした3枚のリード）
    n=int((d*.92+.05)*SR); t=np.arange(n)/SR; y=0
    for c,a in((-.10,.7),(0,1),(.11,.7),(-12,.45)):
        f=hz(m+c); y=y+a*sum(np.sin(2*np.pi*f*k*t+k)*k**-.95 for k in range(1,16) if f*k<12000)
    return .18*filt(y,'lowpass',6500)*env(n,.012,.05)*(1+.25*np.exp(-t/.06))
def bd(m,d): n=int(.32*SR); t=np.arange(n)/SR; y=np.sin(2*np.pi*(50*t+3.2*(1-np.exp(-t/.018))))*np.exp(-t/.075); y[:300]+=.5*synth.rng.normal(size=300)*np.linspace(1,0,300)**2; return np.tanh(1.8*y)*.6
def sn(m,d):
    n=int(.28*SR); t=np.arange(n)/SR; x=synth.rng.normal(size=n)
    return 1.05*np.tanh(1.5*(filt(x,'bandpass',[1200,9000])*np.exp(-t/.065)+.9*np.sin(2*np.pi*(190*t+.6*(1-np.exp(-t/.01))))*np.exp(-t/.05)+.35*filt(x,'lowpass',1500)*np.exp(-t/.03)))
def metal(n): t=np.arange(n)/SR; return sum(np.sign(np.sin(2*np.pi*f*t)) for f in(3170,4210,5430,6790,8230,9310))/6+.6*synth.rng.normal(size=n)
def hh(m,d): n=int((.05 if m==0 else .3)*SR); return .62*filt(metal(n),'highpass',7000)*np.exp(-np.arange(n)/((.013 if m==0 else .08)*SR))
def cr(m,d): n=int(1.8*SR); return .7*filt(metal(n),'highpass',4200)*np.exp(-np.arange(n)/(.42*SR))*env(n,.001,.3)
def tom(m,d): n=int(.35*SR); t=np.arange(n)/SR; f=hz(m); return .8*np.tanh(1.5*np.sin(2*np.pi*(f*t+1.2*(1-np.exp(-t/.03))))*np.exp(-t/.11))
def tamb(m,d): n=int(.12*SR); return .35*filt(metal(n),'highpass',8000)*np.exp(-np.arange(n)/(.03*SR))
I.update(gL=gtr(1),gR=gtr(2),mando=mando,twang=twang,solo=solo,rbass=rbass,reed=reed,bd=bd,sn=sn,hh=hh,cr=cr,tom=tom,tamb=tamb)
_note=synth.note
def note(i,m,d): return I[i](m,d) if i in('bd','sn','hh','cr','tamb') else _note(i,m,d)
synth.note=note
def amp(S,k,gain):  # 左右2本のギターを、和音ごとまとめてひずませてアンプの箱に通す
    A=S.st[k]; o=np.zeros_like(A)
    for ch,p in((0,-.75),(1,.75)):
        x=filt(A[ch],'highpass',90); x=np.tanh(gain*x); x=filt(filt(x,'highpass',75),'lowpass',4300); x=filt(x,'lowpass',6000)+.35*filt(x,'bandpass',[1800,3200])
        o[0]+=x*np.cos((p+1)*np.pi/4); o[1]+=x*np.sin((p+1)*np.pi/4); o[2]+=x*.07
    S.st[k]=o
def power(S,k,t,r,d,v=1,third=None):
    ns=[r,r+7,r+12]+([r+12+third] if third else [])
    for j,m in enumerate(ns): S.add(k,'gL',t+.0,m,d,v*.5,-1,0,.004); S.add(k,'gR',t+.0,m,d,v*.5,1,0,.010)
