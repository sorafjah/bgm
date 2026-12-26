# ポヨーン！ふうせん（3つのゲーム）の曲
#   python3 poyon.py 出力先   → 試聴用MP3と、ゲーム用のくり返しファイルを書き出す
from rock import *
import sys, os
import synth, montra
from montra import enc
def boing(m,d):  # ポヨンとはずむ低音
    n=int((min(d,1)+.18)*SR); t=np.arange(n)/SR; f=hz(m); b=f*(1+.55*np.exp(-t/.035)+.05*np.exp(-t/.16)*np.sin(2*np.pi*11*t)); ph=2*np.pi*np.cumsum(b)/SR
    return .7*(np.sin(ph)+.38*np.sin(2*ph)+.22*np.sin(3*ph)*np.exp(-t/.15)+.1*np.sin(5*ph)*np.exp(-t/.06))*np.exp(-t/.3)*env(n,.005,.12)
def toy(m,d): f=hz(m); return .7*modal(f,[(1,1,.4),(2.02,.45,.28),(3.9,.3,.12),(6.8,.18,.05)],int(1.3*SR),.2)
def kalimba(m,d): f=hz(m); return .8*modal(f,[(1,1,.38),(2,.1,.2),(5.4,.22,.05),(8.6,.08,.03)],int(1.2*SR),.25)
tuba=lambda m,d:.5*wind(m,d*.85,[1,.85,.55,.38,.22,.14,.08],0,.025,.07,.01,.6)
horn=lambda m,d:.28*wind(m,d*.8,[1,.75,.6,.42,.3,.2,.13,.08],.05,.02,.06,.01,.4)
def snap(m,d): n=int(.12*SR); t=np.arange(n)/SR; return .8*filt(synth.rng.normal(size=n),'bandpass',[1500,3800])*np.exp(-t/.016)
I.update(boing=boing,toy=toy,kalimba=kalimba,tuba=tuba,horn=horn,snap=snap)
D={}
D['fuku']=dict(ti='ふくらむポヨーン',bpm=132,sw=.13,lead=('toy','pizz'),
 A="C|Am|F|G7|C|E7|F|G7",A2="C|Am|F|G7|C|A7|Dm G7|C",B="F|C|G7|C|F|Fm|C A7|D7 G7",
 a="C5:.5 C6:.5 r:1 G5:.5 E5:.5 r:1|A4:.5 A5:.5 r:1 E5:.5 C5:.5 r:1|F5:.5 A5:.5 C6:1 A5:.5 G5:.5 F5:1|G5:.5 B5:.5 D6:1 B5:1 r:1|C5:.5 C6:.5 r:1 G5:.5 E5:.5 r:1|E5:.5 G#5:.5 B5:1 G#5:.5 E5:.5 r:1|A5:.5 C6:.5 A5:.5 F5:.5 C5:1 F5:1|G5:1 F5:.5 D5:.5 B4:1 r:1",
 a2="E5:.5 G5:.5 C6:1 E6:1 C6:1|C#6:.5 A5:.5 G5:.5 E5:.5 C#5:1 A5:1|D5:.5 F5:.5 A5:1 G5:.5 F5:.5 D5:1|C5:1 G5:1 C6:1 r:1",
 b="A5:1.5 C6:.5 A5:1 F5:1|G5:1.5 C6:.5 G5:1 E5:1|F5:1 D5:.5 F5:.5 B5:1 G5:1|E5:.5 G5:.5 C6:1 G5:2|A5:1.5 C6:.5 F6:1 C6:1|G#5:1.5 C6:.5 F5:1 G#5:1|G5:1 E5:1 C#5:.5 E5:.5 A5:1|F#5:.5 A5:.5 D6:1 B5:.5 G5:.5 D5:1")
D['shoot']=dict(ti='ちいさくシュート',bpm=138,sw=0,lead=('marimba','kalimba'),
 A="G|D7|Em|C|G|D7|C D7|G",A2="G|D7|Em|C|G|D7|C D7|G",B="Em|B7|Em|A7|C|G|Am|D7",
 a="G5:.5 F#5:.5 G5:.5 B5:.5 D6:1 B5:1|A5:.5 G5:.5 F#5:.5 A5:.5 D5:2|E5:.5 F#5:.5 G5:.5 B5:.5 E6:1 B5:1|C6:1 G5:1 E5:1 r:1|D5:.5 G5:.5 B5:.5 G5:.5 D6:1 B5:1|C6:.5 A5:.5 F#5:.5 A5:.5 D5:1 F#5:1|E5:.5 G5:.5 C6:1 A5:.5 F#5:.5 D5:1|G5:1 B5:.5 D6:.5 G6:1 r:1",a2=None,
 b="E5:1.5 G5:.5 B5:1 G5:1|F#5:1.5 A5:.5 B5:1 D#5:1|E5:1 B5:1 G5:.5 F#5:.5 E5:1|C#5:.5 E5:.5 A5:1 G5:1 E5:1|C6:1.5 B5:.5 G5:1 E5:1|D6:1.5 C6:.5 B5:1 G5:1|A5:1 C6:1 E6:1 C6:1|D6:.5 C6:.5 A5:.5 F#5:.5 D5:1 r:1")
D['wara']=dict(ti='わらわらカーニバル',bpm=150,sw=0,lead=('pan','whistle'),
 A="F|Dm|Gm|C7|F|Dm|Gm C7|F",A2="F|Dm|Gm|C7|F|Dm|Gm C7|F",B="Bb|F|C7|F|Bb|G7|C7|C7",
 a="F5:.5 r:.5 A5:.5 C6:.5 r:.5 A5:.5 F5:1|D5:.5 r:.5 F5:.5 A5:.5 r:.5 F5:.5 D5:1|G5:.5 A5:.5 Bb5:.5 D6:1 Bb5:.5 G5:1|E5:.5 G5:.5 Bb5:.5 C6:1 G5:.5 E5:1|A5:.5 r:.5 C6:.5 F6:.5 r:.5 C6:.5 A5:1|F5:.5 r:.5 A5:.5 D6:.5 r:.5 A5:.5 F5:1|Bb5:.5 A5:.5 G5:1 E5:.5 G5:.5 C6:1|F5:.5 F5:.5 A5:.5 C6:.5 F5:1 r:1",a2=None,
 b="Bb5:1.5 D6:.5 F6:1 D6:1|C6:1.5 A5:.5 F5:1 A5:1|Bb5:.5 G5:.5 E5:1 G5:1 Bb5:1|A5:1 C6:1 F5:2|D6:1.5 F6:.5 D6:1 Bb5:1|B5:1.5 D6:.5 G5:1 B5:1|C6:.5 Bb5:.5 G5:.5 E5:.5 C5:1 E5:1|G5:.5 G5:.5 Bb5:.5 Bb5:.5 C6:1 r:1")
def make(k):
    d=D[k]; sp=lambda x:x.split('|'); a=sp(d['a']); a2=a[:4]+sp(d['a2']) if d['a2'] else a; b=sp(d['b'])
    M=mel(a+a2+b+a2,4); P=prog(sp(d['A'])+sp(d['A2'])+sp(d['B'])+sp(d['A2']),4,57,74); S=Song(d['bpm'],32,4,d['sw']); l1,l2=d['lead']; W=k=='wara'; F=k=='fuku'
    for t,m,L in M:
        B=64<=t<96
        S.add('mel',l1,t,m,L,.6,-.1,.2)
        S.add('mel',l2,t,m-(12 if l2=='pizz' else 0),L,.26,.25,.2)
        S.add('kira','glock' if k!='shoot' else 'box',t,m+(12 if m<84 else 0),L,.22,.35,.4)
        if B: S.add('kira','whistle' if not W else 'flute',t,m,L,.34,-.3,.3)
        if t>=96: S.add('brass','horn',t,m-12,L,.42,.3,.2)
    for t,L,r,p,v in P:
        lo=low(r,31); fi=low(p[-1] if len(p)>3 else p[2],31); B=64<=t<96
        if W:
            for q,m,w in((0,lo,.6),(1.5,lo,.4),(2,fi,.6),(3.5,fi,.4)):
                if q<L: S.add('boing','boing',t+q,m+12,.45,w,0,.06)
        else:
            for q in range(int(L)):
                m=[lo,None,fi,None][q%4] if F else [lo,fi+12,lo+12,fi][q%4]
                if m: S.add('boing','boing',t+q,m+(12 if F else 0),.7,.62,0,.06)
                if F and q%2: S.add('boing','boing',t+q+.5,lo+24,.3,.26,.1,.1)
        # ブンチャ、ブンチャ
        for q in range(int(L)):
            if q%2==0: S.add('brass','tuba',t+q,(lo if q%4==0 else fi)+(0 if lo>=36 else 12),.8,.55,-.2,.12)
            for m in v:
                if W: S.add('brass','horn',t+q+.5,m,.35,.24,.35,.15)
                elif q%2: S.add('brass','horn',t+q,m,.45,.27,.35,.15)
            for j,m in enumerate(v): S.add('kira','uke',t+q+.5+j*.012,m,.4,.14,-.4,.15)
        if B: S.add('brass','horn',t,v[2],L*.95,.22,-.3,.25)
    for b_ in range(32):
        t=b_*4; last=b_%8==7
        for q in range(4):
            if W: S.add('beat','bd',t+q,0,1,.7 if q%2==0 else .5,0,.02); 
            elif q%2==0: S.add('beat','bd',t+q,0,1,.7,0,.02)
            if q%2: S.add('beat','snap' if not W else 'clap',t+q,0,1,.6 if not W else .4,.15,.2)
            S.add('beat','shaker',t+q,0,1,.2,-.4,.06); S.add('beat','shaker',t+q+.5,0,1,.32,-.4,.06)
            if W: S.add('beat','tamb',t+q+.5,0,1,.24,.5,.08)
        for q,h in ((1.5,79),(3.5,84)) if not W else ((0,84),(1.5,84),(2,79),(3,84),(3.5,79)): S.add('beat','block',t+q,h,.2,.24,.55,.2)
        if last:
            for q in range(4): S.add('beat','tom',t+2+q/2,[62,57,53,48][q],.5,.42,.3-.2*q,.15)
        S.add('beat','cr',t,0,1,.16,.4,.2) if b_%8==0 else None
    return S
def roll(k):  # もうすぐ割れる！のドラムロール（4小節）
    S=Song(D[k]['bpm'],4,4)
    for i in range(64):
        u=(i%32)/31; S.add('roll','sn',i/4,0,1,.12+.4*u**1.6,.1*(-1)**i,.12,.003); 
        if i%4==0: S.add('roll','bd',i/4,0,1,.25+.35*u,0,.02)
    for h in(0,8): S.add('roll','cr',h,0,1,.22 if h==0 else .14,.3,.2)
    return S
LV=dict(mel=0,boing=-2.5,beat=-6.5,brass=-4.5,kira=-7,roll=-7)
ENT=dict(mel=0,boing=0,beat=4,brass=8,kira=16)
def main(o):
    montra.LV=LV; os.makedirs(o,exist_ok=True)
    for k,d in D.items():
        S=make(k); st=montra.stems(S,False); mix=0; T=S.n+SR*4; bar=4*S.b
        for a,y in st.items(): g=np.ones(T); s=int(max(0,ENT[a]*bar-.02)*SR); g[:s]=0; mix=mix+y*g
        F=Song(d['bpm'],1,4); r,p=chord(d['A'].split('|')[0]); [F.add('f',i,0,m,1,w,0,.3) for i,m,w in((d['lead'][0],low(r,72),.6),('boing',low(r,43),.7),('tuba',low(r,36),.5),('glock',low(r,84),.25),('bd',0,.7),('cr',0,.2))]
        f=F.render(1.1)['f']; e=mix[:,S.n:]; e[:,:f.shape[1]]+=f[:,:e.shape[1]]*.09/np.sqrt((f[:,:SR//2]**2).mean())*np.sqrt((mix[:,:S.n]**2).mean())/.13
        mix=np.tanh(mix/np.sqrt((mix[:,:S.n]**2).mean())*10**(-17/20)*1.1)*.9; mix[:,-SR:]*=np.linspace(1,0,SR); enc(mix,f'{o}/{k}.mp3','192k',d['ti'])
        st=montra.stems(make(k),True); g=10**(-18/20)/np.sqrt((sum(st.values())**2).mean()); st.update(montra.stems(roll(k),True)); p=SR
        for a,y in st.items():
            y=y*(g if a!='roll' else 10**(-18/20)*.45/10**(LV['roll']/20)); y=np.tanh(y) if abs(y).max()>.9 else y
            n=y.shape[1]; reps=y if n>p else y; enc(np.concatenate([reps[:,-p:],reps,reps[:,:p]],1).mean(0,keepdims=True),f'{o}/{k}-{a}.mp3','80k')
            print(k,a,'rms',round(20*np.log10(np.sqrt((y**2).mean())),1),'peak',round(float(abs(y).max()),2))
        print(k,'loop',S.n/SR,flush=True)
if __name__=='__main__': main(sys.argv[1] if len(sys.argv)>1 else 'out')
