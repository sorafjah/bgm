import subprocess, numpy as np
s=open('songs.py').read().replace("if t>=32: S.add('4line'","if t>=LINE0: S.add('4line'")
ns={'__name__':'x','LINE0':0}; exec(s,ns); SR=44100; P=1.0
def loopwrap(S,st):
    n=S.n
    for k,y in st.items():
        z=y[:,:n].copy(); t=y[:,n:]; z[:,:t.shape[1]]+=t; st[k]=z
    return st
def enc(x,name,ch):
    p=int(P*SR); x=np.concatenate([x[:,-p:],x,x[:,:p]],1)
    if ch==1: x=x.mean(0,keepdims=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac',str(len(x)),'-i','-','-b:a','96k' if ch==1 else '128k',name],input=x.T.astype('f4').tobytes(),check=True)
def build(f,key,groups,target=-18):
    S,_=f(); st=loopwrap(S,ns['level'](S.render(),S,ns['LV'][key]))
    g={o:sum(st[k] for k in ks) for o,ks in groups.items()}; mix=sum(g.values()); k=10**(target/20)/np.sqrt((mix**2).mean())
    print(key,'loop sec',S.n/SR,'peak',round(float(abs(mix*k).max()),2)); return S,{o:v*k for o,v in g.items()}
import os,sys
out=(sys.argv[1] if len(sys.argv)>1 else 'out')+'/'; os.makedirs(out,exist_ok=True)
S,g=build(ns['songA'],'A',{'mel':['1mel'],'bass':['2bass'],'chord':['3chord'],'rhythm':['4rhythm'],'extra':['4line','5kira']})
for o,v in g.items(): enc(v,out+o+'.mp3',1)
print('A L',S.n/SR)
S,g=build(ns['songC'],'C',{'fest':['1mel','2uke','3bass','4rhythm','5pan','5acc']})
enc(g['fest'],out+'fest.mp3',2); print('C L',S.n/SR,'start',96*S.b)
