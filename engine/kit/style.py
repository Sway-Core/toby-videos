"""Shared house style (from the Mayor video): 60 fps, natural voices, clean grade, new lettering, stereo mix.
kit.py applies it to every script that does not set its own HANDMADE flag."""
import math, re, subprocess, numpy as np, soundfile as sf, cairocffi as cairo
HANDMADE=True
FRAMERATE=60
VIG,FOCUS=.14,1.7
def grade(buf,n):
    "clean grade: gentle contrast and colour, no grain"
    a=buf[:,:,:3].astype(np.int16); a+=(a-a.mean(axis=2,keepdims=True).astype(np.int16))//8
    buf[:,:,:3]=np.clip((a.astype(np.int32)-128)*269//256+129,0,255).astype(np.uint8)
def _words(c,txt,y,col,size,font,rot=0,maxw=940,outline=.2):
    c.select_font_face(font,0,0); c.set_font_size(size); e=c.text_extents(txt)
    if e[2]>maxw: size*=maxw/e[2]; c.set_font_size(size); e=c.text_extents(txt)
    c.save(); c.translate(540,y); c.rotate(rot); c.set_line_join(1)
    for off,fill in ((10,(0,0,0)),(0,col)):
        c.new_path(); c.move_to(-e[2]/2-e[0]+off,off); c.text_path(txt)
        c.set_source_rgb(0,0,0); c.set_line_width(size*outline); c.stroke_preserve(); c.set_source_rgb(*fill); c.fill()
    c.restore()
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
    for g in groups:
        L=sum(len(w)+1 for w in g)
        if min(1,max(0,sec-a0)/(a1-a0))*tot<=acc+L: pick=g; start=a0+acc/tot*(a1-a0); break
        acc+=L
    pop=1+.16*max(0,1-(sec-start)/.1)
    col=sh['col_who']
    _words(c,' '.join(pick).upper(),1500,col,112*pop,"Luckiest Guy",.012*(-1)**len(groups),900)
    if sh['pop']:
        k_=1+.5*max(0,1-sec/.14)
        _words(c,sh['pop'],250,sh['col'],138*k_,"Bangers",-.05,960)
def score(kind,N,SR,put,mus,wide,rng):
    "other beds, picked with MUSIC='lofi' or 'sneaky' in a video script"
    def T(d): return np.arange(int(d*SR))/SR
    hz=lambda m:440*2**((m-69)/12)
    def lp(x,k): return np.convolve(x,np.ones(2*k)/(2*k),'same')
    def fade(t,d,a): return np.minimum(1,t/a)*np.minimum(1,np.maximum(0,d-t)/.12)
    def keys(m,d):   # soft electric piano
        t=T(d); f=hz(m); trem=1+.12*np.sin(2*np.pi*4.5*t)
        return (np.sin(2*np.pi*f*t+1.4*np.exp(-t*5)*np.sin(2*np.pi*f*t))+.2*np.sin(4*np.pi*f*t)*np.exp(-t*6))*np.exp(-t*1.6)*trem*fade(t,d,.012)
    def bass(m,d): t=T(d); f=hz(m); return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)*np.exp(-t*8))*np.exp(-t*3)*fade(t,d,.008)
    def kick(): t=T(.25); return np.sin(2*np.pi*(48+50*np.exp(-t*30))*t)*np.exp(-t*14)*np.minimum(1,t*300)
    def brush(): t=T(.18); x=rng.standard_normal(len(t)); return (lp(x,2)-lp(x,14))*np.minimum(1,t/.02)*np.exp(-t*20)
    def tick(): t=T(.04); x=rng.standard_normal(len(t)); return (x-lp(x,2))*np.exp(-t*120)
    def snap(): t=T(.09); x=rng.standard_normal(len(t)); return (lp(x,3)-lp(x,9))*np.exp(-t*60)
    def wood(m): t=T(.3); f=hz(m); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*3.9*f*t)*np.exp(-t*30))*np.exp(-t*16)*np.minimum(1,t*400)
    dur=N/SR
    if kind=='lofi':   # slow warm chords, 76 bpm: Fmaj7, Em7, Dm7, Cmaj7
        b=60/76; prog=((41,(57,60,64,65)),(40,(55,59,62,64)),(38,(53,57,60,62)),(36,(55,59,60,64)))
        for bar in range(int(dur/(4*b))+1):
            root,ch=prog[bar%4]; at=bar*4*b
            for j,m in enumerate(ch):
                put(wide[j%2],at+j*.022,keys(m,3.4*b),.034); put(wide[(j+1)%2],at+2.5*b+j*.015,keys(m,1.5*b),.016)
            put(mus,at,bass(root,2*b),.11); put(mus,at+2.5*b,bass(root+7,1.4*b),.07)
            for i in range(4):
                put(mus,at+i*b,kick() if i%2==0 else brush(),.09 if i%2==0 else .05)
                put(wide[i%2],at+(i+.5)*b+.03,tick(),.012)
            if bar%2: 
                for u,m in ((1,ch[-1]+12),(1.75,ch[-2]+12),(3,ch[1]+12)): put(wide[int(u>2)],at+u*b,keys(m,1.2*b),.018)
    elif kind=='sunny':   # bright marimba and plucks, 96 bpm, F major
        b=60/96; prog=((46,(58,62,65,69)),(48,(60,64,67,72)),(45,(57,60,64,67)),(50,(57,62,65,69)))
        def mar(m,d=.5): t=T(d); f=hz(m); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*3.98*f*t)*np.exp(-t*28))*np.exp(-t*8)*fade(t,d,.004)
        def clap(): t=T(.12); x=rng.standard_normal(len(t)); return (lp(x,2)-lp(x,10))*np.exp(-t*34)*np.minimum(1,t/.004)
        riff=((0,2,1,3,2,None,1,None),(3,None,2,1,None,2,0,None))
        for bar in range(int(dur/(4*b))+1):
            root,ch=prog[bar%4]; at=bar*4*b
            for i,n in enumerate(riff[(bar//2)%2]):
                if n is not None: put(wide[i%2],at+i*b/2,mar(ch[n]+12),.040)
            for u,m in ((0,root),(1.5,root+12),(2,root+7),(3.5,root+12)): put(mus,at+u*b,bass(m,.8*b),.10)
            for u in (.5,1.5,2.5,3.5):
                for j,m in enumerate(ch[:3]): put(wide[j%2],at+u*b+j*.008,keys(m,.45*b),.016)
            for i in range(4):
                put(mus,at+i*b,kick() if i%2==0 else clap(),.10 if i%2==0 else .06)
                for q in (0,.5): put(wide[i%2],at+(i+q)*b,tick(),.009)
    else:   # 'sneaky': walking bass, finger snaps and woodblock answers, 108 bpm, A minor
        b=60/108; walk=(45,48,50,51, 52,51,50,48, 41,45,48,50, 40,44,47,44)
        lick=(None,None,None,(76,0),None,(72,0),(74,.5),None)
        for i in range(int(dur/b)+1):
            at=i*b
            put(mus,at,bass(walk[i%16],b*.9),.15)
            if i%2: put(mus,at,snap(),.11)
            put(wide[0],at+b*.66,tick(),.012)
            n=lick[i%8]
            if n: put(wide[i%2],at+n[1]*b,wood(n[0]),.05)
            if i%16==14: put(wide[1],at,wood(69),.04); put(wide[0],at+b*.66,wood(68),.04)

def mix(g):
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
    def pluck(m,d=.5):   # plucked string (Karplus-Strong)
        n=int(SR/hz(m)); b=rng.uniform(-1,1,n); o=np.empty(int(d*SR))
        for i in range(len(o)):
            j=i%n; o[i]=b[j]; b[j]=.496*(b[j]+b[(j+1)%n])
        return o*np.minimum(1,(d-T(d)[:len(o)])*20)
    def brass(m,d):
        t=T(d); f=hz(m)*(1+.006*np.sin(2*np.pi*5.5*t))
        ph=2*np.pi*np.cumsum(f)/SR
        return sum(np.sin(ph*h)/h**1.1 for h in range(1,7))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08)
    def kick(): t=T(.3); return np.sin(2*np.pi*(45+80*np.exp(-t*30))*t)*np.exp(-t*12)
    def snare(): t=T(.2); return band(rng.standard_normal(len(t)),2,20)*np.exp(-t*22)
    def shaker(): t=T(.08); x=rng.standard_normal(len(t)); return (x-lp(x,4))*env(t,.01,60)
    def span(i,j): return START[i],START[j]
    def groove(i,j,roots,melody,bpm,drums=True,amp=1.0):
        a,b=span(i,j); e=30/bpm; n=0
        while a+n*e<b-.05:
            r=roots[(n//8)%len(roots)]; at=a+n*e
            if n%2==0: put(mus,at,pluck(r-12 if n%4==0 else r-5,.45),.20*amp)
            else:
                for iv in (0,4,7): put(mus,at,pluck(r+12+iv,.22),.055*amp)
            m=melody[n%len(melody)]
            if m: put(mus,at,pluck(m,.4),.13*amp)
            if drums:
                if n%4==0: put(mus,at,kick(),.22*amp)
                if n%4==2: put(mus,at,snare(),.12*amp)
                put(mus,at,shaker(),.035*amp)
            n+=1
    # the channel's usual bouncy tune (same notes as kit.py), fuller: bass, chords, bells and soft drums
    beat=.25; y=T(.3); mel=[72,0,76,79,0,76,74,0,71,0,74,77,0,74,72,0]; bass=[48,55,48,55,43,50,43,50]
    wide=np.zeros((2,N))
    def mallet(m,d=.45): t=T(d); f=hz(m); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*9)+.18*np.sin(2*np.pi*3.99*f*t)*np.exp(-t*25))*env(t,.004,9)*np.minimum(1,(d-t)*30)
    def warm(m,d): t=T(d); f=hz(m); return sum(np.sin(2*np.pi*f*r*t+p)/(1+3*(r>1.5)) for r,p in ((1,0),(1.004,1),(2,0)))*np.minimum(1,t/.08)*np.minimum(1,(d-t)/.2)
    def kick(): t=T(.22); return np.sin(2*np.pi*(50+70*np.exp(-t*35))*t)*np.exp(-t*16)*np.minimum(1,t*500)
    def hat(): t=T(.05); x=rng.standard_normal(len(t)); return (x-lp(x,2))*env(t,.003,90)
    def clk(): t=T(.14); x=rng.standard_normal(len(t)); return (lp(x,1)-lp(x,8))*env(t,.002,35)
    style_=getattr(g['script'],'MUSIC',None) or ('lofi','sneaky')[sum(map(ord,g['script'].NAME))%2]   # never the old tune
    if style_: score(style_,N,SR,put,mus,wide,rng)
    else:
        for q in range(int(N/SR/beat)):
            at_=q*beat
            if mel[q%16]:
                m=mallet(mel[q%16]); put(wide[0],at_,m,.075); put(wide[1],at_+.008,m,.055); put(wide[1],at_,mallet(mel[q%16]+12,.3),.014)
            if q%2==0: put(mus,at_,mallet(bass[(q//2)%8]-0,.5),.12); put(mus,at_,warm(bass[(q//2)%8]-12,.45),.035)
            if q%8==0:
                ch=(60,64,67) if (q//8)%4<2 else (59,62,67)
                for j,m in enumerate(ch): put(wide[j%2],at_,warm(m,2.0),.010)
            if q%4==0: put(mus,at_,kick(),.13)
            if q%4==2: put(mus,at_,clk(),.06)
            put(wide[q%2],at_+.125,hat(),.022)
    for d_,g_ in ((.093,.22),(.151,.15),(.227,.09)):   # small room echo
        k_=int(d_*SR); wide[0][k_:]+=wide[1][:-k_].copy()*g_; wide[1][k_:]+=wide[0][:-k_].copy()*g_
    # sound effects
    def thud(): t=T(.5); return np.sin(2*np.pi*(50+70*np.exp(-t*18))*t)*np.exp(-t*9)+lp(rng.standard_normal(len(t)),12)*np.exp(-t*30)
    def paper(): t=T(.35); x=rng.standard_normal(len(t)); return (x-lp(x,3))*lp((rng.random(len(t))>.985).astype(float),60)*8*np.sin(np.pi*t/.35)
    def whoosh(): t=T(.32); return band(rng.standard_normal(len(t)),6,40)*np.sin(np.pi*t/.32)**3
    def boing(): t=T(.5); return np.sin(2*np.pi*np.cumsum(180+90*np.exp(-t*6)*np.sin(2*np.pi*13*t))/SR)*env(t,.005,6)
    def ding(): t=T(1.2); return (np.sin(2*np.pi*1568*t)+.5*np.sin(2*np.pi*2349*t))*env(t,.003,4.5)
    def scratch(): t=T(.4); f=900+700*np.sin(2*np.pi*5*t); return band(rng.standard_normal(len(t))+np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),3,30)*np.sin(np.pi*t/.4)
    def cheer(d):
        t=T(d); o=band(rng.standard_normal(len(t)),5,28)*.6
        for k_ in range(14):   # whoops
            st=rng.uniform(0,d-.5); u=T(.4); f=rng.uniform(380,800)*(1+.5*np.sin(np.pi*u/.8))
            s0=int(st*SR); o[s0:s0+len(u)]+=np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u/.4)**2*.18
        return o*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.6)
    def clap(): t=T(.06); return band(rng.standard_normal(len(t)),2,12)*np.exp(-t*80)
    def womp():
        o=[]
        for m,d in ((55,.28),(54,.28),(53,.28),(52,.8)):
            x=brass(m,d); t=T(d); o.append(x*(1+.5*np.sin(2*np.pi*6*t) if d>.5 else 1))
        return np.concatenate(o)
    def cricket(): t=T(.28); return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>0)*np.sin(np.pi*t/.28)
    def step(): t=T(.09); return lp(rng.standard_normal(len(t)),18)*np.exp(-t*55)
    def squeak(): t=T(.35); return np.sin(2*np.pi*(700*t+900*t**2+12*np.sin(t*90)))*np.sin(np.pi*t/.35)
    def cash(): t=T(1.0); return (np.sin(2*np.pi*2093*t)+np.sin(2*np.pi*2637*t))*env(t,.003,7)*(1+(t>.09))
    def scream(): t=T(1.2); return np.sin(2*np.pi*(900*t-200*t**2)+8*np.sin(2*np.pi*11*t))*np.minimum(1,t*30)*np.exp(-t*2.6)
    def riser(): t=T(1.4); return (np.sin(2*np.pi*(180*t+170*t**2))*.5+lp(rng.standard_normal(len(t)),5))*(t/1.4)**2.5*np.minimum(1,(1.4-t)*30)
    def cough():   # two dry coughs: a sharp burst of air with a short voiced tail
        o=np.zeros(int(.75*SR))
        for at,a in ((0,1.0),(.3,.75)):
            t=T(.24); x=band(rng.standard_normal(len(t)),3,26)*np.minimum(1,t/.006)*np.exp(-t*17)
            x+=.22*np.sin(2*np.pi*np.cumsum(190-260*t)/SR)*np.minimum(1,t/.02)*np.exp(-t*16)
            i0=int(at*SR); o[i0:i0+len(x)]+=x*a
        return o
    fx=dict(cough=(cough,.5),boom=(thud,.55),thud=(thud,.4),gavel=(thud,.5),boing=(boing,.16),squeak=(squeak,.09),ding=(ding,.13),cash=(cash,.07),scream=(scream,.07),riser=(riser,.11))
    for i,sh in enumerate(SH):
        if i: put(sfx,START[i]-.16,whoosh(),.22)
        for u0,_,_ in sh['cuts'][1:]: put(sfx,START[i]+u0*FR[i]/FPS-.14,whoosh(),.13)
        for u0,kind in sh['fx']: f,amp=fx[kind]; put(sfx,START[i]+u0*FR[i]/FPS,f(),amp)
    for i,(a_,seg) in enumerate(AU):   # upsample each voice line to 48k without imaging
        n=len(a_); put(voice,START[i],np.fft.irfft(np.fft.rfft(a_),2*n)*2)
    e=lp(np.abs(voice),2400); duck=1-.66*np.clip(e*16,0,1)
    mus*=duck; wide*=duck; sfx*=1-.3*np.clip(e*16,0,1)
    bed=np.stack([mus+wide[0]+sfx*.9, mus+wide[1]+np.roll(sfx,480)*.85],1)*.8
    sf.write('voice.wav',voice,SR); sf.write('bed.wav',bed,SR)
    open('list.txt','w').write('\n'.join(f"file 'shots/{i:02}.mp4'" for i in range(len(SH))))
    sf.write('mix.wav',(voice[:,None]+bed).astype(np.float32),SR,subtype='FLOAT')
    m_=subprocess.run(['ffmpeg','-hide_banner','-i','mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    gain=-14-float(re.findall(r'I:\s+(-?[\d.]+) LUFS',m_)[-1])   # one fixed gain, no pumping
    hd_=getattr(g['script'],'HD',False)
    fc=f"[1:a]volume={gain:.2f}dB,alimiter=limit=0.84:level=false:attack=4:release=80[a];[0:v]unsharp=5:5:0.35:5:5:0.0[vv]"
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','list.txt','-i','mix.wav','-filter_complex',fc,
      '-map','[vv]','-map','[a]','-c:v','libx264','-preset','slow','-crf','19','-maxrate','14M' if hd_ else '8M','-bufsize','28M' if hd_ else '16M','-profile:v','high','-level','5.2' if hd_ else '4.2','-pix_fmt','yuv420p',
      '-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest','/home/claude/out/'+g['script'].NAME+'.mp4'],check=True)
    print('seconds',START[-1])
FONT=dict(M="1000111011101011000110001",A="010101111101101",Y="101101010010010",O="111101101101111",R="110101110101101",
 N="1000111001101011001110001",I="111010010010111",S="111100111001111",G="111100101101111",D="110101101101110",U="101101101101111",E="111100110100111")