import subprocess,sys
from synth import *
def songA():  # 木琴のさんぽ
    A="C|Am7|Dm7|G7|C|E7|Am|F G".split('|'); B="FM7|Em7|Dm7 G7|C C7|F|Fm6|Em7 A7|Dm7 G7".split('|'); A2=A[:6]+["F Fm","G C"]
    a="G4:.5 C5:.5 E5:1 D5:.5 C5:.5 E5:1|A4:.5 C5:.5 E5:1 C5:.5 A4:.5 r:1|A4:.5 D5:.5 F5:1 E5:.5 D5:.5 F5:1|E5:.5 D5:.5 B4:1 G4:1 r:1|G4:.5 C5:.5 E5:1 D5:.5 E5:.5 G5:1|G#5:1 E5:.5 D5:.5 B4:1 E5:1|A5:1 E5:.5 C5:.5 E5:1 D5:.5 C5:.5|A4:.5 C5:.5 F5:1 D5:1 B4:1".split('|')
    b="A5:1.5 G5:.5 F5:.5 E5:.5 C5:1|G5:1.5 E5:.5 D5:.5 B4:.5 G4:1|F5:1 D5:.5 F5:.5 E5:.5 D5:.5 B4:1|C5:1 E5:.5 G5:.5 Bb5:1 G5:1|A5:1 C6:1 A5:.5 G5:.5 F5:1|G#5:1 C6:1 G#5:.5 G5:.5 F5:1|G5:1 B5:.5 G5:.5 E5:1 C#5:1|D5:.5 F5:.5 A5:1 G5:1 r:1".split('|')
    a2=a[:6]+["A5:1 C6:1 G#5:1 F5:1","E5:.5 D5:.5 B4:1 C5:2"]
    S=Song(108,32,4,.12); M=mel(a+a+b+a2,4); P=prog(A+A+B+A2,4,55,72)
    for t,m,d in M:
        S.add('1mel','marimba',t,m,d,.62,-.12,.22)
        if t>=64: S.add('5kira','glock',t,m+12,d,.13,.35,.4)
        if 64<=t<96: S.add('5kira','flute',t,m,d,.22,.2,.35)
    for t,L,r,p,v in P:
        S.add('2bass','pizz',t,low(r,36),1,.62,0,.1)
        if L==4: S.add('2bass','pizz',t+2,low(p[2] if len(p)==3 else p[3],33),1,.5,0,.1); S.add('2bass','pizz',t+3.5,low(r,36),.5,.3,0,.1)
        for k in np.arange(1,L+.1,2):
            for j,m in enumerate(v): S.add('3chord','piano',t+k,m,.35,.2,.3-.1*j,.2); S.add('3chord','uke',t+k+.01*j,m,.4,.16,-.4,.2)
        if t>=32: S.add('4line','clar',t,v[1] if t<64 or t>=96 else v[2],L*.95,.24,-.3,.35)
    for b in range(32*4):
        S.add('4rhythm','shaker',b,0,1,.12,.45,.08); S.add('4rhythm','shaker',b+.5,0,1,.2,.45,.08)
        if b%2: S.add('4rhythm','brush',b,0,1,.17,-.1,.15)
        else: S.add('4rhythm','kick',b,0,1,.34,0,.03)
        if b%16 in(14,15): S.add('4rhythm','block',b+.5,84+(b%2)*5,.2,.2,-.5,.25)
    return S,{'1mel':0,'2bass':4,'3chord':8,'4rhythm':8,'4line':8,'5kira':0}
def songB():  # オルゴールのワルツ
    A="G|D/F#|Em|Bm|C|G/B|Am7|D7|G|D/F#|Em|Bm|C|D7|G|G".split('|'); B="Em|Bm|C|G|Am|E7|Am|D7".split('|')
    a="B4:1 D5:1 G5:1|F#5:2 D5:1|E5:1 G5:1 B5:1|A5:1 F#5:2|E5:1 G5:1 C6:1|B5:2 G5:1|A5:1 G5:.5 E5:.5 C5:1|D5:3|B4:1 D5:1 G5:1|F#5:2 D5:1|E5:1 G5:1 B5:1|A5:1 B5:1 D6:1|C6:1 B5:1 G5:1|A5:1.5 G5:.5 F#5:1|G5:3|r:3".split('|')
    b="G5:1.5 F#5:.5 E5:1|F#5:2 D5:1|E5:1.5 D5:.5 C5:1|D5:2 B4:1|C5:1 E5:1 A5:1|G#5:2 B5:1|A5:1 C6:1 E6:1|D6:2 C6:1".split('|')
    S=Song(126,40,3); M=mel(a+b+a,3); P=prog(A+B+A,3,55,72)
    for t,m,d in M:
        S.add('1mel','box',t,m,d,.5,.1,.4,.01)
        if 48<=t<72: S.add('5line','flute',t,m,d,.3,-.25,.4)
        if t>=72: S.add('5line','strings',t,m,d,.42,-.2,.4); S.add('1mel','box',t,m+12,d,.13,.4,.5,.01)
    for t,L,r,p,v in P:
        S.add('2piano','piano',t,low(r,38),2.4,.5,-.1,.25,.012)
        for k in(1,2):
            for m in v: S.add('2piano','piano',t+k,m,.8,.19,.1,.25,.012)
        if t>=24:
            for j,m in enumerate(v): S.add('3str','strings',t,m,L,.2,(j-1)*.5,.4,.01)
            S.add('3str','strings',t,low(r,38),L,.25,.2,.3)
        if t>=72:
            for k in range(6): S.add('4harp','uke',t+k*.5,v[[0,1,2,1,2,1][k]]+12,.5,.15,.5,.4)
    for i in range(8,40):
        S.add('4rhythm','brush',i*3+1,0,1,.06,.2,.2); S.add('4rhythm','brush',i*3+2,0,1,.08,.2,.2)
    for k,m in enumerate(['D5','G5','B5','D6','G6']): S.add('1mel','box',45+k*.5,midi(m),1,.2,.3,.5)
    return S,{'1mel':0,'2piano':8,'3str':0,'4harp':0,'4rhythm':16,'5line':0}
def songC():  # 口笛のおまつり
    A="F|F|Bb|F|Gm7|C7|F Dm|Gm C7".split('|'); B="Bb|C7|Am|Dm|Gm|C7|F|F7".split('|'); A2=A[:7]+["C7 F"]
    a="C5:.5 F5:.5 A5:.5 F5:.5 C6:1 A5:1|C5:.5 F5:.5 A5:.5 G5:.5 F5:1 r:1|D5:.5 F5:.5 Bb5:.5 F5:.5 D6:1 Bb5:1|C6:.5 A5:.5 F5:.5 G5:.5 A5:1 r:1|Bb5:.5 A5:.5 G5:.5 A5:.5 Bb5:1 G5:1|C6:.5 Bb5:.5 G5:.5 E5:.5 C5:1 E5:1|F5:.75 A5:.25 C6:1 D6:.5 C6:.5 A5:1|Bb5:.5 A5:.5 G5:1 E5:.5 G5:.5 C5:1".split('|')
    b="D6:1.5 C6:.5 Bb5:1 D6:1|C6:1.5 Bb5:.5 G5:1 r:1|C6:1 A5:.5 G5:.5 E5:1 C6:1|A5:2 F5:1 r:1|Bb5:.5 D6:.5 Bb5:.5 G5:.5 D5:1 G5:1|E5:.5 G5:.5 Bb5:.5 C6:.5 Bb5:1 G5:1|A5:1 F5:.5 G5:.5 A5:1 C6:1|Eb6:1 C6:.5 A5:.5 F5:1 r:1".split('|')
    a2=a[:7]+["Bb5:.5 G5:.5 E5:1 F5:2"]
    S=Song(124,32,4); M=mel(a+a+b+a2,4); P=prog(A+A+B+A2,4,57,74)
    for t,m,d in M:
        S.add('1mel','whistle',t,m,d,.42 if t<96 else .34,.05,.3)
        if t>=64: S.add('5pan','pan',t,m if t>=96 else m-12,d,.34,-.35,.25)
        if t>=96: S.add('5pan','glock',t,m+12,d,.09,.4,.4)
    for t,L,r,p,v in P:
        for k in np.arange(0,L,1):
            for o,vel in((0,.3 if k%2 else .24),(.5,.17)):
                vv=v if o==0 else v[::-1]
                for j,m in enumerate(vv+[v[0]+12] if o==0 else vv): S.add('2uke','uke',t+k+o+j*.018,m,.4,vel,.3,.15,.003)
        S.add('3bass','bass',t,low(r,33),.9,.5,0,.05)
        if L==4: S.add('3bass','bass',t+1.5,low(r,33),.4,.3,0,.05); S.add('3bass','bass',t+2,low(p[-1] if len(p)>3 else p[2],33),.9,.44,0,.05); S.add('3bass','bass',t+3.5,low(p[1],33),.4,.28,0,.05)
        else: S.add('3bass','bass',t+1,low(p[-1] if len(p)>3 else p[2],33),.9,.42,0,.05)
        if t>=64:
            for m in v:
                for k in np.arange(.5,L,1): S.add('5acc','accord',t+k,m,.3,.24,-.45,.2)
    for b in range(128):
        S.add('4rhythm','kick',b,0,1,.42 if b%2==0 else .22,0,.03)
        if b%2: S.add('4rhythm','clap',b,0,1,.3,.15,.22)
        for k in range(4): S.add('4rhythm','shaker',b+k/4,0,1,[.12,.08,.2,.08][k],-.4,.06,.003)
        for q,h in((0,79),(1.5,79),(3,84)):
            if b%4==0: S.add('4rhythm','block',b+q,h,.2,.16,.55,.2)
    return S,{'1mel':0,'2uke':4,'3bass':8,'4rhythm':8,'5pan':0,'5acc':0}
LV={'A':{'1mel':0,'2bass':-3,'3chord':-4,'4rhythm':-10,'4line':-8,'5kira':-9},
 'B':{'1mel':0,'2piano':-2,'3str':-6,'4harp':-11,'4rhythm':-22,'5line':-5},
 'C':{'1mel':0,'2uke':-4,'3bass':-2,'4rhythm':-6,'5pan':-5,'5acc':-10}}
def level(st,S,lv):  # 鳴っている所の音量をそろえてから、役割ごとの差をつける
    for k,y in st.items():
        p=(y**2).mean(0)[:S.n]; w=p[:len(p)//4410*4410].reshape(-1,4410).mean(1); w=w[w>w.max()*1e-3]; y*=10**(lv[k]/20)/np.sqrt(w.mean())
    return st
def out(name,S,entry,title):
    st=level(S.render(),S,LV[title[0]]); T=next(iter(st.values())).shape[1]; mix=np.zeros((2,T)); bar=S.beats*S.b
    for k,y in st.items():
        s=int(max(0,entry[k]*bar-.03)*SR); g=np.ones(T); g[:s]=0; f=int(.03*SR); g[s:s+f]=np.linspace(0,1,f) if s else 1
        y=y*g; mix+=y; print('  ',k,'rms',round(20*np.log10(np.sqrt((y[:,s:S.n]**2).mean())+1e-9),1))
    mix=mix/np.sqrt((mix[:,:S.n]**2).mean())*10**(-18/20); mix=np.tanh(mix*1.05)*.93
    mix[:,-SR:]*=np.linspace(1,0,SR)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-b:a','192k','-metadata','title='+title,name],input=mix.T.astype('f4').tobytes(),check=True)
    print(name,round(T/SR,1),'s peak',round(abs(mix).max(),2))
if __name__=='__main__':
    out('town-A-mokkin.mp3',*songA(),'A 木琴のさんぽ'); out('town-B-orgel.mp3',*songB(),'B オルゴールのワルツ'); out('town-C-kuchibue.mp3',*songC(),'C 口笛のおまつり')
