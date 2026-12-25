"Shared look and sound for newer videos (the Mayor style): natural voices, 60 fps, steady camera, generic mix."
import math, random, re, subprocess, numpy as np, soundfile as sf, cairocffi as cairo
from v_mayor import grade, _words
HANDMADE=True
FRAMERATE=60
VIG,FOCUS=.14,1.7
def captions(surf,sh,sec,seg):
    c=cairo.Context(surf); line,a0,a1=seg[0]
    for l,x,y in seg:
        if sec>=float(x): line,a0,a1=l,x,y
    a0,a1=float(a0),float(a1); ws=str(line).split(); groups=[]; cur=[]
    for w in ws:
        cur.append(w)
        if len(cur)==3 or w[-1] in '.?!,' or len(' '.join(cur))>12: groups.append(cur); cur=[]
    if cur: groups.append(cur)
    tot=sum(len(w)+1 for w in ws); acc=0; pick=groups[-1]; start=a0
    for g_ in groups:
        L=sum(len(w)+1 for w in g_)
        if min(1,max(0,sec-a0)/(a1-a0))*tot<=acc+L: pick=g_; start=a0+acc/tot*(a1-a0); break
        acc+=L
    pop=1+.16*max(0,1-(sec-start)/.1)
    _words(c,' '.join(pick).upper(),1500,sh['ccol'],112*pop,"Luckiest Guy",.012*(-1)**len(groups),900)
    if sh['pop']:
        k_=1+.5*max(0,1-sec/.14)
        _words(c,sh['pop'],250,sh['col'],138*k_,"Bangers",-.05,960)
def voices(F,SH):
    def nat(voice,speed,col,pit=1.0,fx=''): return ({voice:1},speed,col,pit,'highpass=f=70'+fx)
    F.VOICES.update(n=({'am_puck':.5,'am_michael':.5},1.1,(1,1,1),1.0,'highpass=f=70'),toby=nat('am_michael',1.08,(.55,1,.45)),man=nat('bm_george',1.05,(1,.85,.2)),
      mum=nat('af_bella',1.05,(1,.6,.85)),dad=nat('am_puck',1.08,(.55,.8,1)),finch=nat('bf_emma',1.02,(1,.55,.95)),
      gran=nat('bf_isabella',.98,(.85,.7,1)),shadow=nat('am_onyx',.95,(.7,.6,1),.95,',aecho=0.8:0.6:45:0.18'))
    for sh in SH: sh['ccol']=F.VOICES[sh['who']][2]
def mix(g,NAME):
    AU,FR,SH,START,SR0,FPS=(g[n] for n in ('AU','FR','SH','START','SR','FPS'))
    SR=48000
    N=len(np.concatenate([a[0] for a in AU]))*SR//SR0; voice=np.zeros(N); mus=np.zeros(N); sfx=np.zeros(N); rng=np.random.default_rng(3)
    def put(bus,at,sig,amp=1.0):
        a0=max(0,int(at*SR)); n=min(len(sig),N-a0)
        if n>0: bus[a0:a0+n]+=sig[:n]*amp
    def lp(x,k): return np.convolve(x,np.ones(2*k)/(2*k),'same')
    def band(x,a,b): return lp(x,a)-lp(x,b)
    def T(d): return np.arange(int(d*SR))/SR
    def env(t,att,dec): return np.minimum(1,t/att)*np.exp(-t*dec)
    hz=lambda m:440*2**((m-69)/12)
    noise=lambda t:rng.standard_normal(len(t))
    def brass(m,d):
        t=T(d); ph=2*np.pi*np.cumsum(hz(m)*(1+.006*np.sin(2*np.pi*5.5*t)))/SR
        return sum(np.sin(ph*h)/h**1.1 for h in range(1,7))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08)
    beat=.25; mel=[72,0,76,79,0,76,74,0,71,0,74,77,0,74,72,0]; bass=[48,55,48,55,43,50,43,50]
    wide=np.zeros((2,N))
    def mallet(m,d=.45): t=T(d); f=hz(m); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*9)+.18*np.sin(2*np.pi*3.99*f*t)*np.exp(-t*25))*env(t,.004,9)*np.minimum(1,(d-t)*30)
    def warm(m,d): t=T(d); f=hz(m); return sum(np.sin(2*np.pi*f*r*t+p)/(1+3*(r>1.5)) for r,p in ((1,0),(1.004,1),(2,0)))*np.minimum(1,t/.08)*np.minimum(1,(d-t)/.2)
    def kick(): t=T(.22); return np.sin(2*np.pi*(50+70*np.exp(-t*35))*t)*np.exp(-t*16)*np.minimum(1,t*500)
    def hat(): t=T(.05); x=noise(t); return (x-lp(x,2))*env(t,.003,90)
    def clk(): t=T(.14); x=noise(t); return (lp(x,1)-lp(x,8))*env(t,.002,35)
    for q in range(int(N/SR/beat)):
        at_=q*beat
        if mel[q%16]:
            m=mallet(mel[q%16]); put(wide[0],at_,m,.075); put(wide[1],at_+.008,m,.055); put(wide[1],at_,mallet(mel[q%16]+12,.3),.014)
        if q%2==0: put(mus,at_,mallet(bass[(q//2)%8],.5),.12); put(mus,at_,warm(bass[(q//2)%8]-12,.45),.035)
        if q%8==0:
            ch=(60,64,67) if (q//8)%4<2 else (59,62,67)
            for j,m in enumerate(ch): put(wide[j%2],at_,warm(m,2.0),.010)
        if q%4==0: put(mus,at_,kick(),.13)
        if q%4==2: put(mus,at_,clk(),.06)
        put(wide[q%2],at_+.125,hat(),.022)
    for d_,g_ in ((.093,.22),(.151,.15),(.227,.09)):
        k_=int(d_*SR); wide[0][k_:]+=wide[1][:-k_].copy()*g_; wide[1][k_:]+=wide[0][:-k_].copy()*g_
    def thud(): t=T(.5); return np.sin(2*np.pi*(50+70*np.exp(-t*18))*t)*np.exp(-t*9)+lp(noise(t),12)*np.exp(-t*30)
    def whoosh(): t=T(.32); return band(noise(t),6,40)*np.sin(np.pi*t/.32)**3
    def boing(): t=T(.5); return np.sin(2*np.pi*np.cumsum(180+90*np.exp(-t*6)*np.sin(2*np.pi*13*t))/SR)*env(t,.005,6)
    def ding(): t=T(1.2); return (np.sin(2*np.pi*1568*t)+.5*np.sin(2*np.pi*2349*t))*env(t,.003,4.5)
    def scratch(): t=T(.4); f=900+700*np.sin(2*np.pi*5*t); return band(noise(t)+np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),3,30)*np.sin(np.pi*t/.4)
    def squeak(): t=T(.3); return np.sin(2*np.pi*(700*t+900*t**2+12*np.sin(t*90)))*np.sin(np.pi*t/.3)
    def cheer(d=2.2):
        t=T(d); o=band(noise(t),5,28)*.6
        for k_ in range(14):
            st=rng.uniform(0,d-.5); u=T(.4); f=rng.uniform(380,800)*(1+.5*np.sin(np.pi*u/.8))
            s0=int(st*SR); o[s0:s0+len(u)]+=np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u/.4)**2*.18
        return o*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.6)
    def rain(d=2.6): t=T(d); x=noise(t); return (lp(x,2)-lp(x,14))*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.4)
    def thunder(): t=T(1.6); return lp(noise(t),60)*5*env(t,.02,2.6)+np.sin(2*np.pi*45*t)*env(t,.01,4)
    def womp():
        o=[]
        for m,d in ((55,.28),(54,.28),(53,.28),(52,.8)):
            x=brass(m,d); t=T(d); o.append(x*(1+.5*np.sin(2*np.pi*6*t) if d>.5 else 1))
        return np.concatenate(o)
    def steps():
        t=T(.09); o=np.zeros(int(1.6*SR))
        for k_ in range(6): s=lp(noise(t),18)*np.exp(-t*55); a0=int(k_*.25*SR); o[a0:a0+len(s)]+=s
        return o
    def cricket():
        t=T(.28); s=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>0)*np.sin(np.pi*t/.28); o=np.zeros(int(1.8*SR))
        for k_ in range(3): a0=int(k_*.7*SR); o[a0:a0+len(s)]+=s
        return o
    bank=dict(thud=(thud,.45),boom=(thud,.6),boing=(boing,.18),ding=(ding,.14),scratch=(scratch,.2),squeak=(squeak,.08),cheer=(cheer,.22),
      rain=(rain,.16),thunder=(thunder,.3),womp=(womp,.07),steps=(steps,.45),cricket=(cricket,.04))
    for i,sh in enumerate(SH):
        if i: put(sfx,START[i]-.16,whoosh(),.22)
        for u0,_,_ in sh['cuts'][1:]: put(sfx,START[i]+u0*FR[i]/FPS-.14,whoosh(),.13)
        for u0,kd in sh['fx']:
            f,amp=bank[kd]; put(sfx,START[i]+u0*FR[i]/FPS,f(),amp)
    for i,(a_,seg) in enumerate(AU):
        n=len(a_); put(voice,START[i],np.fft.irfft(np.fft.rfft(a_),2*n)*2)
    e=lp(np.abs(voice),2400); duck=1-.66*np.clip(e*16,0,1)
    mus*=duck; wide*=duck; sfx*=1-.3*np.clip(e*16,0,1)
    bed=np.stack([mus+wide[0]+sfx*.9, mus+wide[1]+np.roll(sfx,480)*.85],1)*.8
    open('list.txt','w').write('\n'.join(f"file 'shots/{i:02}.mp4'" for i in range(len(SH))))
    sf.write('mix.wav',(voice[:,None]+bed).astype(np.float32),SR,subtype='FLOAT')
    m_=subprocess.run(['ffmpeg','-hide_banner','-i','mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    gain=-14-float(re.findall(r'I:\s+(-?[\d.]+) LUFS',m_)[-1])
    fc=f"[1:a]volume={gain:.2f}dB,alimiter=limit=0.84:level=false:attack=4:release=80[a];[0:v]unsharp=5:5:0.35:5:5:0.0[vv]"
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','list.txt','-i','mix.wav','-filter_complex',fc,
      '-map','[vv]','-map','[a]','-c:v','libx264','-preset','slow','-crf','19','-maxrate','7M','-bufsize','14M','-profile:v','high','-level','4.2','-pix_fmt','yuv420p',
      '-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest','/home/claude/out/'+NAME+'.mp4'],check=True)
    print('seconds',START[-1])

# ---- shared props ----
def wall(c,rgb,col,floor=None,stripe=None):
    c((18,8,.1),(0,4,3.9),rgb(*col))
    if stripe:
        for i in range(-9,10): c((.07,8,.06),(i*.95,4,3.83),rgb(*stripe))
    if floor:
        for i in range(-7,8):
            for j in range(-4,5): c((.92,.02,.92),(i*.92,.045,j*.92),rgb(*floor)*(1 if (i+j)%2 else .86))
def drops(c,rgb,t,x0,x1,y,z0,z1,n,seed,col=(110,200,255),size=(.045,.2,.045),speed=1.6,floor=0):
    q=random.Random(seed)
    for i in range(n):
        x=q.uniform(x0,x1); z=q.uniform(z0,z1); p=(t*speed*q.uniform(.8,1.2)+q.random())%1
        c(size,(x,y-p*(y-floor),z),rgb(*col),.6)
