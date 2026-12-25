import numpy as np, soundfile as sf, sys, subprocess, json
from scipy.signal import resample_poly, butter, sosfilt
from eng import S,D
import earth, shorts, moon
LONG={'earth':earth,'moon':moon}
import importlib,os
for _v in sys.argv[1:]:
    if os.path.exists(f'ep_{_v}.py'): importlib.import_module('ep_'+_v)
SR=48000; rng=np.random.default_rng(1)
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def tone(f,dur,d=.25,h=((1,1),(4,.25),(9.2,.06)),a=.003):
    n=int(dur*SR); t=np.arange(n)/SR; x=sum(k*np.sin(2*np.pi*f*m*t)*np.exp(-t*(m-1)*4) for m,k in h); y=x*env(n,a,d); y[-300:]*=np.linspace(1,0,300); return y
def sweep(f0,f1,dur,curve=1): n=int(dur*SR); k=(np.arange(n)/n)**curve; f=f0*(f1/f0)**k; return np.sin(2*np.pi*np.cumsum(f)/SR)
def noise(dur,lo,hi): n=int(dur*SR); return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rng.standard_normal(n))
def hump(n,p=.5): t=np.arange(n)/n; return np.where(t<p,(t/p)**2,((1-t)/(1-p))**1.5)
def fx(n):
    if n=='pop': x=sweep(380,900,.09)*np.hanning(int(.09*SR))*.5
    elif n=='whoosh': x=noise(.55,500,3500); x*=hump(len(x))*.5
    elif n=='boing': m=int(.4*SR); t=np.arange(m)/SR; x=np.sin(2*np.pi*(230*t+160*t*t)+3*np.sin(2*np.pi*13*t))*np.exp(-t*7)*.4
    elif n=='fallw': x=sweep(1300,260,1.0)*hump(SR,.1)*.16
    elif n=='ding': x=tone(1318,1.0,.3)*.2; y=tone(1976,1.0,.35)*.2; z=np.zeros(int(1.1*SR)); z[:len(x)]+=x; z[4000:4000+len(y)]+=y; x=z
    elif n=='drill': x=noise(3.4,150,900)*(.6+.4*np.sign(np.sin(2*np.pi*28*np.arange(int(3.4*SR))/SR)))*hump(int(3.4*SR),.15)*.16
    elif n=='sizzle': x=noise(1.3,4000,9000)*hump(int(1.3*SR),.2)*.16
    elif n=='magic': x=np.zeros(int(1.4*SR)); 
    elif n=='thud': x=sweep(140,45,.3)*env(int(.3*SR),.002,.09)*.9
    elif n=='bonk': x=tone(210,.4,.1,((1,1),(2.7,.5),(5.1,.2)))*.6; b=sweep(140,50,.3)*env(int(.3*SR),.002,.08); x[:len(b)]+=b*.7
    elif n=='suck': x=noise(1.3,400,5000)*(np.arange(int(1.3*SR))/(1.3*SR))**2*.35; x[-500:]*=np.linspace(1,0,500)
    elif n=='riser': x=(noise(3.2,600,4000)*.25+sweep(160,640,3.2)*.1)*(np.arange(int(3.2*SR))/(3.2*SR))**2; x[-2000:]*=np.linspace(1,0,2000)
    elif n=='tick': x=np.zeros(int(3.6*SR)); [x.__iadd__(np.pad(tone(1800 if i%2 else 1400,.05,.012)*.13,(int(i*.3*SR),len(x)-int(i*.3*SR)-int(.05*SR)))) for i in range(12)]
    elif n=='womp': x=np.concatenate([tone(196,.28,.2,((1,1),(2,.5),(3,.25)))*.35,tone(147,.6,.3,((1,1),(2,.5),(3,.25)))*.35])
    elif n=='splash': x=noise(.6,700,5000)*env(int(.6*SR),.01,.14)*.4
    elif n=='stamp': x=sweep(180,55,.22)*env(int(.22*SR),.001,.06)*1.0; q=noise(.05,1000,6000)*env(int(.05*SR),.001,.012)*.5; x[:len(q)]+=q
    elif n=='slice': x=noise(.3,3000,10000); x*=hump(len(x),.7)*.4
    elif n=='step': x=np.zeros(int(6*SR)); q=tone(120,.07,.02)*.4; [x.__setitem__(slice(int(i*.314*SR),int(i*.314*SR)+len(q)),q) for i in range(19)]
    if n=='magic':
        for i,f in enumerate((1047,1319,1568,2093,2637)): y=tone(f,.7,.25)*.13; p=int(i*.09*SR); x[p:p+len(y)]+=y[:len(x)-p]
    return x
def music(L,key,bpm,pat,prog):
    b=60/bpm; N=int((L+3)*SR); m=np.zeros(N); 
    def put(x,t):
        p=int(t*SR)
        if p<N: q=min(len(x),N-p); m[p:p+q]+=x[:q]
    hz=lambda n:440*2**((n-69)/12); c={}
    bar=0
    while bar*4*b<L:
        root,ch=prog[bar%len(prog)]; t0=bar*4*b
        for i in range(8):
            v=pat[(bar%2)*8+i]
            if v is not None: n=key+12+root+ch[v%3]+12*(v//3); put(tone(hz(n),.6,.17)*.16*(1.15 if i%4==0 else .9),t0+i*b/2)
        for i,o in((0,0),(1.5,0),(2,7),(3,0)): put(tone(hz(key-12+root+o),.5,.22,((1,1),(2,.35)),.006)*.26,t0+i*b)
        for n in ch: put(tone(hz(key+root+n),4*b,1.6,((1,1),(2,.15)),.25)*.035,t0)
        if bar>=2:
            for i in range(8): put(noise(.04,6000,11000)*env(int(.04*SR),.001,.012)*(.10 if i%2 else .045),t0+i*b/2)
            for i in(1,3): put(noise(.09,1200,4000)*env(int(.09*SR),.001,.03)*.10,t0+i*b)
        bar+=1
    m=m[:int(L*SR)]; m[-int(1.2*SR):]*=np.linspace(1,0,int(1.2*SR)); return m
M,m7=(0,4,7),(0,3,7)
CFG={'moon':(58,92,[0,None,2,3,None,4,3,None,5,None,4,3,None,2,3,None],[(0,M),(-3,m7),(5,M),(2,m7)]),'earth':(60,104,[0,2,3,2,4,None,3,1, 0,2,3,5,4,3,None,2],[(0,M),(-3,m7),(5,M),(7,M)]),
'octopus':(57,98,[0,None,2,3,None,2,4,None,3,None,2,1,None,2,0,None],[(0,m7),(-4,M),(3,M),(-2,M)]),
'venus':(62,108,[0,3,2,3,4,3,2,1,0,3,2,3,5,4,3,2],[(0,m7),(5,M),(-2,M),(0,m7)]),
'berry':(65,116,[0,None,1,2,None,3,2,None,4,None,3,2,None,1,2,None],[(0,M),(5,M),(-3,m7),(7,M)])}
def srt(t): h=int(t//3600); return f'{h:02d}:{int(t//60)%60:02d}:{int(t%60):02d},{int(t*1000)%1000:03d}'
DEF=[CFG['octopus'],CFG['venus'],CFG['berry'],CFG['moon']]
for v in sys.argv[1:]:
    CFG.setdefault(v,DEF[sum(map(ord,v))%4])
    mod=LONG.get(v,shorts); scs=[(n if v not in LONG else v+'_'+n,T,cu,mod.SFX[n]) for n,f,T,cu in mod.SC if v in LONG or n.startswith(v)]
    fr=[round(T*30) for _,T,_,_ in scs]; L=sum(fr)/30; vo=np.zeros(int(L*SR)+SR); se=vo.copy(); st=0; subs=[]; chap=[]
    for (n,T,cu,sf_),f in zip(scs,fr):
        chap.append((n,round(st,1)))
        for i,c in enumerate(cu):
            a,sr=sf.read(f'voice/{n}_{i}.wav'); a=resample_poly(a,2,1); p=int((st+c)*SR); vo[p:p+len(a)]+=a; subs.append((st+c,st+c+len(a)/SR,dict(S[v])[n.split('_')[1]][i]))
        for name,t in sf_:
            x=fx(name); p=max(0,int((st+t)*SR)); q=min(len(x),len(se)-p); se[p:p+q]+=x[:q]
        st+=f/30
    vo=vo[:int(L*SR)]; se=se[:int(L*SR)]; mu=music(L,*CFG[v]); mu=np.pad(mu,(0,max(0,len(vo)-len(mu))))[:len(vo)]
    e=sosfilt(butter(1,3,fs=SR,output='sos'),np.abs(vo)); duck=1-.5*np.clip(e/.03,0,1)
    vo*=.9/np.abs(vo).max(); mix=vo+se*.42+mu*.55*duck
    d=int(.011*SR); R=vo+se*.42+np.roll(mu,d)*.55*duck; st2=np.stack([mix,R],1); st2/=np.abs(st2).max()*1.02
    sf.write(f'out/{v}.wav',st2,SR)
    open(f'out/{v}.srt','w').write('\n'.join(f'{i+1}\n{srt(a)} --> {srt(b)}\n{x}\n' for i,(a,b,x) in enumerate(subs)))
    open(f'out/{v}.txt','w').write('\n'.join(f"file '../scenes/{n}.mp4'" for n,*_ in scs)); json.dump(chap,open(f'out/{v}.chap.json','w')); print(v,round(L,2),chap)
