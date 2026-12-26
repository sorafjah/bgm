# ぶっとび！モンスタートラックの2曲
#   python3 montra.py 出力先   → 試聴用MP3と、ゲーム用のくり返しファイルを書き出す
import sys,os,subprocess
from rock import *
def trem(S,k,t,m,d,v,pan,step,wet=.2):  # マンドリンのトレモロ
    n=max(1,int(round(d/step)))
    for i in range(n): S.add(k,'mando',t+i*step,m,step,v*(1 if i%2==0 else .75)*(1 if i==0 else .85),pan,wet,.004)
def hiroba(final=False):
    A1c="G|G|C|G|Am|D7|G|Am D7".split('|');A2c="G|G|C|G|C|D7|G|G".split('|')
    B1c="Em|Em|B7|B7|B7|B7|Em|E7".split('|');B2c="Am|Em|B7|Em|Am|Em|A7|D7".split('|')
    C1c="C|D|G|Em|C|D|G|G7".split('|');C2c="C|Cm|G|E7|A7|D7|G|D7".split('|')
    a="D5:2 B4:1 G4:2 B4:1|D5:1 E5:1 D5:1 B4:3|C5:2 E5:1 G5:2 E5:1|D5:3 B4:3".split('|')
    a1=a+"C5:1 D5:1 E5:1 C5:2 A4:1|F#5:2 E5:1 D5:2 C5:1|B4:1 C5:1 D5:1 G5:2 F#5:1|E5:2 C5:1 A4:1 B4:1 C5:1".split('|')
    a2=a+"C5:1 D5:1 E5:1 G5:2 E5:1|D5:1 E5:1 F#5:1 A5:2 F#5:1|G5:2 D5:1 B4:2 D5:1|G5:3 r:3".split('|')
    b1="E5:1 F#5:1 G5:1 B5:2 G5:1|F#5:1 G5:1 F#5:1 E5:3|D#5:1 E5:1 F#5:1 A5:2 F#5:1|B5:3 A5:3|A5:2 F#5:1 D#5:2 F#5:1|G5:1 F#5:1 E5:1 D#5:2 B4:1|E5:2 G5:1 B5:2 G5:1|E5:3 G#5:3".split('|')
    b2="A5:2 B5:1 C6:2 A5:1|G5:2 A5:1 B5:3|F#5:2 G5:1 A5:2 F#5:1|G5:1 F#5:1 E5:1 G5:2 B5:1|C6:2 B5:1 A5:2 C6:1|B5:2 G5:1 E5:3|C#5:1 E5:1 G5:1 A5:2 G5:1|F#5:1 E5:1 D5:1 C5:1 B4:1 A4:1".split('|')
    c1="E5:3 G5:3|F#5:3 A5:3|G5:3 B5:2 A5:1|G5:6|E5:3 G5:3|A5:3 F#5:2 D5:1|G5:6|F5:3 D5:3".split('|')
    c2="E5:3 C6:3|Eb5:3 C6:3|B5:3 G5:3|G#5:3 B5:3|A5:2 G5:1 E5:2 C#5:1|D5:1 E5:1 F#5:1 A5:2 C6:1|B5:3 G5:3|A5:1 A5:1 A5:1 D5:1 E5:1 F#5:1".split('|')
    M=mel(a1+a2+b1+b2+a1+a2+c1+c2,6); CH=A1c+A2c+B1c+B2c+A1c+A2c+C1c+C2c; P=prog(CH,6,57,74); S=Song(138*3,64,6); bar=lambda t:int(t//6)
    for t,m,d in M:
        b=bar(t); C=b>=48
        if not C: S.add('lead','reed',t,m,d,.55,.08,.16,.004)
        if C: S.add('lead','solo',t,m,d,.62,-.05,.3,.004)
        if 16<=b<32 or 40<=b<48: trem(S,'hot',t,m+(0 if b<32 else 12 if m<72 else 0),d,.3,.45,.5,.25)
        elif not C: S.add('hot','mando',t,m,d,.42,.45,.2)
        else: S.add('hot','reed',t,m-12,d,.3,.4,.2)
    for t,L,r,p,v in P:
        b=bar(t); half=b>=48; g=low(r,40); th=(p[1]-r)%12; lo=low(r,28); fi=low(r+7,28)
        # ベース：ズン・タ・ズン・タ
        for q,m in ((0,lo),(3,fi)) if L==6 else ((0,lo),):
            S.add('base','rbass',t+q,m,1.7,.62,0,0,.003)
            if not half: S.add('base','rbass',t+q+2,lo+12 if q==0 else fi,.8,.42,0,0,.003)
        # ギター：表でジャーン、裏を刻む。さびは伸ばす
        if half: power(S,'gtr',t,g,L*.95,.9)
        else:
            for q in range(0,int(L),3): power(S,'gtr',t+q,g,.75,.85); power(S,'gtr',t+q+2,g,.6,.6)
        for q in range(0,int(L),3):
            for m in v: S.add('hot','reed',t+q+(1 if not half else 0),m,.6 if not half else 2.6,.16 if not half else .1,-.45,.15,.004); 
            if not half:
                for m in v: S.add('hot','reed',t+q+2,m,.6,.13,-.45,.15,.004)
    for b in range(64):
        t=b*6; half=48<=b; last=b%8==7
        if b%16==0 or b in(8,24,40,56): S.add('base','cr',t,0,1,.34 if b%16==0 else .2,.35,.15)
        if not last:
            for q in ((0,) if half else (0,2,3)): S.add('base','bd',t+q,0,1,.95 if q!=2 else .5,0,.02,.003)
            if half and b%2: S.add('base','bd',t+5,0,1,.6,0,.02)
            S.add('base','sn',t+3,0,1,.72,.03,.16,.003)
            if not half and b%2: S.add('base','sn',t+5,0,1,.22,.03,.12,.003)
        else:  # 8小節ごとのおかず
            S.add('base','bd',t,0,1,.95,0,.02)
            for q,(i,m) in enumerate([('sn',0),('sn',0),('tom',57),('tom',53),('tom',48),('tom',43)]): S.add('base',i,t+q,m,1,.5+.07*q,.3-.12*q,.15,.003)
        for q in range(6): S.add('base','hh',t+q,1 if (half and q%3==0) else 0,1,[.34,.13,.24][q%3],-.35,.04,.003)
        for q in (1.5,4.5) if half else (0,2,3,5): S.add('hot','tamb',t+q,0,1,.3 if q in(0,3) else .2,.6,.1,.003)
        if half: S.add('hot','clap',t+3,0,1,.4,-.2,.25)
    amp(S,'gtr',5)
    if final:
        t=64*6; power(S2:=S,'fin',t,43,4,.9); amp(S,'fin',5); S.st['gtr']+=S.st.pop('fin'); S.add('base','cr',t,0,1,.4,.2,.15); S.add('base','bd',t,0,1,.95); S.add('base','rbass',t,31,4,.6); S.add('lead','reed',t,79,3,.5,.08,.2)
    return S
def race(final=False):
    A1c="Am|Am|F|E7|Am|G|F|E7".split('|');A2c="Am|Am|F|E7|Dm|Am|E7|Am".split('|');B1c="C|G|Am|Em|F|C|Dm|E7".split('|');B2c="C|G|Am|Em|F|G|Am|E7".split('|');Cc="Am|Am|F|F|Dm|Dm|E7|E7".split('|')
    a="A4:.5 C5:.5 E5:.5 A5:1 G5:.5 E5:1|D5:.5 E5:.5 D5:.5 C5:1 B4:.5 A4:1|A4:.5 C5:.5 F5:.5 A5:1 G5:.5 F5:1|E5:.5 F5:.5 E5:.5 D5:1 B4:.5 G#4:1".split('|')
    a1=a+"A4:.5 C5:.5 E5:.5 A5:1 B5:.5 C6:1|B5:.5 A5:.5 G5:.5 D5:1 G5:.5 B5:1|A5:.5 G5:.5 F5:.5 C5:1 F5:.5 A5:1|G#5:1 B5:1 E5:2".split('|')
    a2=a+"D5:.5 F5:.5 A5:.5 D6:1 C6:.5 A5:1|C6:.5 B5:.5 A5:.5 E5:1 A5:.5 C6:1|B5:.5 A5:.5 G#5:.5 E5:1 G#5:.5 B5:1|A5:1 E5:1 A4:1 r:1".split('|')
    b1="G5:1.5 E5:.5 C5:1 E5:1|D5:1.5 B4:.5 G4:1 B4:1|C5:1.5 D5:.5 E5:1 A5:1|G5:2 E5:1 G5:1|A5:1.5 G5:.5 F5:1 C5:1|E5:1.5 F5:.5 G5:2|F5:1 A5:1 D6:1 A5:1|B5:1 G#5:1 E5:1 r:1".split('|')
    b2="G5:1.5 E5:.5 C5:1 G5:1|D6:1.5 B5:.5 G5:1 B5:1|C6:1.5 B5:.5 A5:1 E5:1|G5:1 B5:1 E5:2|A5:1.5 C6:.5 F5:1 A5:1|B5:1.5 D6:.5 G5:1 B5:1|C6:1 B5:1 A5:1 E5:1|G#5:.5 G#5:.5 B5:1 E5:.5 F#5:.5 G#5:1".split('|')
    c="A3:.5 A3:.5 C4:.5 A3:.5 D4:.5 A3:.5 E4:.5 D4:.5|C4:.5 A3:.5 G3:.5 A3:1.5 r:1|F3:.5 F3:.5 A3:.5 F3:.5 C4:.5 F3:.5 D4:.5 C4:.5|A3:.5 F3:.5 E3:.5 F3:1.5 r:1|D4:.5 D4:.5 F4:.5 D4:.5 A4:.5 D4:.5 G4:.5 F4:.5|E4:.5 D4:.5 C4:.5 D4:1.5 r:1|E4:.5 E4:.5 G#4:.5 E4:.5 B4:.5 E4:.5 D5:.5 B4:.5|G#4:.5 B4:.5 D5:.5 E5:.5 G#5:.5 B5:.5 D6:1".split('|')
    M=mel(a1+a2+b1+b2+c+a2,4); P=prog(A1c+A2c+B1c+B2c+Cc+A2c,4,57,74); S=Song(168,48,4)
    for t,m,d in M:
        b=int(t//4); B=16<=b<32; C=32<=b<40
        if B: S.add('lead','reed',t,m,d,.5,.08,.18,.004); S.add('lead','twang',t,m-12,d,.3,-.15,.3,.004)
        else: S.add('lead','twang',t,m,d,.7,-.05,.38,.004)
        if B: trem(S,'hot',t,m,d,.34,.45,.25)
        elif C: S.add('hot','mando',t,m+12,d,.42,.45,.25)
        else: S.add('hot','reed',t,m-(0 if b>=40 else 12),d,.32,.4,.18,.004)
    for t,L,r,p,v in P:
        b=int(t//4); C=32<=b<40; B=16<=b<32; g=low(r,40); lo=low(r,28)
        for k in range(8): S.add('base','rbass',t+k/2,lo if k not in(3,7) else lo+(12 if k==3 else 7),.42,.6 if k%2==0 else .46,0,0,.003)
        if C: power(S,'gtr',t,g,.4,.9); power(S,'gtr',t+1.5,g,.4,.7)
        elif B: power(S,'gtr',t,g,1.4,.9); power(S,'gtr',t+1.5,g,2.3,.9)
        else:
            for k in range(8): power(S,'gtr',t+k/2,g,.42 if k in(0,3,6) else .2,.95 if k in(0,3,6) else .6)
        for k in (.5,1.5,2.5,3.5):  # 裏打ちのアコーディオン
            for m in v: S.add('hot','reed',t+k,m,.25,.13,-.45,.12,.004)
    for b in range(48):
        t=b*4; C=32<=b<40; last=b%8==7
        if b%8==0: S.add('base','cr',t,0,1,.34 if b%16==0 else .24,.35,.15)
        if last:
            S.add('base','bd',t,0,1,.95,0,.02); S.add('base','sn',t+1,0,1,.7,.03,.16)
            for q in range(8): S.add('base','sn' if q<2 else 'tom',t+2+q/4,[0,0,57,57,52,52,45,45][q],1,.45+.06*q,.35-.1*q,.15,.003)
        elif C:
            for q in range(8): S.add('base','tom',t+q/2,[45,45,52,45,45,52,45,52][q],1,.75 if q in(0,3,6) else .4,.25 if q%2 else -.25,.15,.003)
            for q in range(4): S.add('base','bd',t+q,0,1,.7,0,.02,.003)
        else:
            for q in (0,2,2.5) if b%2==0 else (0,.5,2,2.5): S.add('base','bd',t+q,0,1,.95,0,.02,.003)
            for q in (1,3): S.add('base','sn',t+q,0,1,.72,.03,.16,.003)
            if 16<=b<32: S.add('base','sn',t+1.5,0,1,.4,.03,.16,.003)
        for q in range(8): S.add('base','hh',t+q/2,1 if (16<=b<32 and q%2==0) else 0,1,.3 if q%2==0 else .18,-.35,.04,.003)
        for q in range(8): S.add('hot','tamb',t+q/2,0,1,.16 if q%2==0 else .3,.6,.1,.003)
        if 16<=b<32: S.add('hot','clap',t+1,0,1,.35,-.2,.25); S.add('hot','clap',t+3,0,1,.35,-.2,.25)
    amp(S,'gtr',6)
    if final:
        t=192; power(S,'fin',t,45,4,.9); amp(S,'fin',6); S.st['gtr']+=S.st.pop('fin'); S.add('base','cr',t,0,1,.4,.2,.15); S.add('base','bd',t,0,1,.95); S.add('base','rbass',t,33,4,.6); S.add('lead','twang',t,69,3,.6,0,.4)
    return S
LV=dict(base=-1,gtr=-4.5,lead=-2.5,hot=-6)
def stems(S,wrap):
    st=S.render(1.1)
    for k,y in st.items():
        p=(y**2).mean(0)[:S.n]; w=p[:len(p)//4410*4410].reshape(-1,4410).mean(1); w=w[w>w.max()*1e-3]; y*=10**(LV[k]/20)/np.sqrt(w.mean())
        if wrap: z=y[:,:S.n].copy(); q=y[:,S.n:S.n*2]; z[:,:q.shape[1]]+=q; st[k]=z
    return st
def enc(x,f,br,ti=''): subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac',str(len(x)),'-i','-','-b:a',br,'-metadata','title='+ti,f],input=x.T.astype('f4').tobytes(),check=True)
if __name__=='__main__':
    o=sys.argv[1] if len(sys.argv)>1 else 'out'; os.makedirs(o,exist_ok=True)
    for f,n,ti in((hiroba,'hiroba','ひろばのタランテラ'),(race,'race','ぶっちぎりサーフ')):
        st=stems(f(True),False); mix=sum(st.values()); mix=np.tanh(mix/np.sqrt((mix**2).mean())*10**(-17/20)*1.1)*.9; mix[:,-SR:]*=np.linspace(1,0,SR); enc(mix,f'{o}/{n}.mp3','192k',ti)
        S=f(); st=stems(S,True); k=10**(-18/20)/np.sqrt((sum(st.values())**2).mean()); p=SR
        for a,y in st.items():
            y=y*k; pk=abs(y).max(); y=np.tanh(y) if pk>.9 else y; enc(np.concatenate([y[:,-p:],y,y[:,:p]],1).mean(0,keepdims=True),f'{o}/{n}-{a}.mp3','96k')
            print(n,a,'rms',round(20*np.log10(np.sqrt((y**2).mean())),1),'peak',round(float(pk),2))
        print(n,'loop',S.n/SR,flush=True)
