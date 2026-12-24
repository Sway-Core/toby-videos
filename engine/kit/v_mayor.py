import math, random, subprocess, numpy as np, soundfile as sf, cairocffi as cairo
from common import both,face
HANDMADE=True
_rng=np.random.default_rng(11)
_GRAIN=[np.repeat(np.repeat(_rng.normal(0,7,(640,360)).astype(np.int16),3,0),3,1)[:,:,None] for _ in range(6)]
_yy,_xx=np.mgrid[0:1920,0:1080]
_VIG=(256-np.clip((((_xx-540)/760)**2+((_yy-960)/1250)**2-.35)*110,0,90)).astype(np.uint16)[:,:,None]
def grade(buf,n):
    a=(buf[:,:,:3].astype(np.uint16)*_VIG)>>8
    a=a.astype(np.int16); a+=(a-a.mean(axis=2,keepdims=True).astype(np.int16))//6   # punchier colour
    buf[:,:,:3]=np.clip(a,0,255).astype(np.uint8)
NAMES=dict(toby='Mayor Toby',mum='Mum',dad='Dad',man='Clerk',finch='Ms Finch',gran='Gran')
def _box(c,x,y,w,h,r):
    c.new_sub_path()
    for cx,cy,a in ((x+w-r,y+r,-1.571),(x+w-r,y+h-r,0),(x+r,y+h-r,1.571),(x+r,y+r,3.1416)): c.arc(cx,cy,r,a,a+1.571)
    c.close_path()
def _project(cam,p):
    E=cam['eye']; F_=cam['at']-E; F_/=np.linalg.norm(F_); R=np.cross((0,1,0),F_); R/=np.linalg.norm(R); U=np.cross(F_,R)
    d=np.array(p)-E; z=d@F_
    return None if z<.5 else (540+cam['foc']*(d@R)/z, 1920*.46-cam['foc']*(d@U)/z)
def hud(surf,cam,i,sh,sec,dur):
    "game-style overlay: name tags over heads, quest banners, white flash on big hits"
    c=cairo.Context(surf)
    for name,(x,y,z,s) in cam['pos'].items():
        q=_project(cam,(x,y+2.45*s,z))
        if not q or not(90<q[0]<990 and 370<q[1]<1300): continue
        c.select_font_face("Poppins",0,1); c.set_font_size(34); txt=NAMES.get(name,name); e=c.text_extents(txt)
        _box(c,q[0]-e[2]/2-16,q[1]-42,e[2]+32,48,12); c.set_source_rgba(0,0,0,.5); c.fill()
        c.move_to(q[0]-e[2]/2-e[0],q[1]-7); c.set_source_rgb(1,1,1); c.show_text(txt)
    quest={0:('ACHIEVEMENT','Became Mayor'),3:('NEW LAW','Mondays are banned'),5:('NEW QUEST','Find Monday'),8:('QUEST UPDATE','Monday found'),10:('QUEST COMPLETE','Monday is back (Tuesdays)')}.get(i)
    if quest and sec>.55:
        k_=min(1,(sec-.55)/.22); x=1080-k_*(2-k_)*700
        _box(c,x,1250,720,132,22); c.set_source_rgba(.07,.08,.12,.88); c.fill()
        _box(c,x+18,1268,96,96,18); c.set_source_rgb(1,.8,.15); c.fill()
        c.move_to(x+40,1317); c.line_to(x+60,1339); c.line_to(x+94,1293); c.set_source_rgb(.07,.08,.12); c.set_line_width(14); c.stroke()
        c.select_font_face("Poppins",0,1); c.set_font_size(30); c.set_source_rgb(1,.8,.15); c.move_to(x+138,1302); c.show_text(quest[0])
        c.set_font_size(38); c.set_source_rgb(1,1,1); c.move_to(x+138,1354); c.show_text(quest[1])
    for a0,kd in sh['fx']:
        d=sec-a0*dur
        if kd in('boom','gavel') and 0<=d<.16: c.set_source_rgba(1,1,1,.8*(1-d/.16)); c.paint()
    surf.flush()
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
    col={'n':(1,1,1),'toby':(.55,1,.45),'mum':(1,.65,.85),'dad':(.6,.82,1),'man':(1,.85,.25),'finch':(1,.65,.95),'monday':(.65,.82,1)}[sh['who']]
    _words(c,' '.join(pick).upper(),1500,col,112*pop,"Luckiest Guy",.012*(-1)**len(groups),900)
    if sh['pop']:
        k_=1+.5*max(0,1-sec/.14)
        _words(c,sh['pop'],250,sh['col'],138*k_,"Bangers",-.05,960)
def doodle(kind,x,y,r,label=None,at=.4):
    "marker scribble that draws itself on, and jitters like a hand drawing"
    def over(surf,sec,u):
        if sec<at: return
        c=cairo.Context(surf); g=min(1,(sec-at)/.35); q=random.Random(int(sec*8))
        c.set_source_rgb(1,.93,.2); c.set_line_width(13); c.set_line_cap(1); c.set_line_join(1)
        if kind=='circle':
            pts=[(x+math.cos(a)*r*(1+.04*q.random()),y+math.sin(a)*r*.8*(1+.05*q.random())) for a in [-2+i*.22 for i in range(int(32*g)+2)]]
        else:
            pts=[(x-r*(1-i/10)+q.uniform(-4,4),y-r*.7*(1-i/10)**1.6+q.uniform(-4,4)) for i in range(int(10*g)+1)]
        c.move_to(*pts[0])
        for p_ in pts[1:]: c.line_to(*p_)
        c.stroke()
        if kind=='arrow' and g>=1:
            c.move_to(x-58,y-8); c.line_to(x,y); c.line_to(x-16,y-60); c.stroke()
        if label and g>=1:
            c.select_font_face("Permanent Marker",0,0); c.set_font_size(66); e=c.text_extents(label)
            lx=min(max(x-r-e[2]/2,30),1050-e[2]); ly=y-r*.7-24
            c.move_to(lx,ly); c.text_path(label); c.set_source_rgb(0,0,0); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(1,.93,.2); c.fill()
    return over
def mix(g):
    AU,FR,SH,START,SR,FPS=(g[n] for n in ('AU','FR','SH','START','SR','FPS'))
    N=len(np.concatenate([a[0] for a in AU])); voice=np.zeros(N); mus=np.zeros(N); sfx=np.zeros(N); rng=np.random.default_rng(3)
    def put(bus,at,sig,amp=1.0):
        a0=max(0,int(at*SR)); n=min(len(sig),N-a0)
        if n>0: bus[a0:a0+n]+=sig[:n]*amp
    def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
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
    # the channel's usual bouncy tune (same notes as kit.py), all the way through
    beat=.25; y=T(.3); mel=[72,0,76,79,0,76,74,0,71,0,74,77,0,74,72,0]; bass=[48,55,48,55,43,50,43,50]
    for q in range(int(N/SR/beat)):
        if mel[q%16]: put(mus,q*beat,(np.sin(2*np.pi*hz(mel[q%16])*y)+.3*np.sin(6*np.pi*hz(mel[q%16])*y))*np.exp(-y*14)*np.minimum(1,y*300),.055)
        if q%2==0: put(mus,q*beat,np.sin(2*np.pi*hz(bass[(q//2)%8])*y)*np.exp(-y*9)*np.minimum(1,y*200),.11)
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
    at=lambda i,u: START[i]+u*FR[i]/FPS
    for i,sh in enumerate(SH):
        if i: put(sfx,START[i]-.16,whoosh(),.22)
        for u0,_,_ in sh['cuts'][1:]: put(sfx,at(i,u0)-.14,whoosh(),.13)
    put(sfx,at(0,0),ding(),.16); put(sfx,at(0,.55),thud(),.45); put(sfx,at(0,.55),cheer(1.6),.20)
    for u in (0,.35,.7): put(sfx,at(1,u)+.05,paper(),.14); put(sfx,at(1,u)+.3,thud(),.28)
    put(sfx,at(2,0),scratch(),.22); put(sfx,at(3,.45),thud(),.55); put(sfx,at(3,.47),thud(),.3)
    put(sfx,at(4,0),cheer(3.6),.26)
    for k_ in range(60): put(sfx,at(4,0)+k_*.055+rng.uniform(0,.05),clap(),.09)
    put(sfx,at(5,.5)-.05,scratch(),.2); put(sfx,at(5,.5)+.25,thud(),.45)
    put(sfx,at(6,.55),paper(),.2); put(sfx,at(6,.55)+.1,thud(),.25)
    put(sfx,at(7,.55),boing(),.14)
    for k_ in range(int((START[10]-START[8])/.8)): put(sfx,START[8]+k_*.8+rng.uniform(0,.2),cricket(),.035)
    for k_ in range(7): put(sfx,at(8,0)+k_*.24,step(),.5)
    put(sfx,at(10,0)-.02,ding(),.12); put(sfx,at(10,.55),boing(),.2)
    put(sfx,at(9,1)-1.0,womp(),.07)
    put(sfx,at(11,.02),ding(),.14)
    for i,(a_,seg) in enumerate(AU): put(voice,START[i],a_)
    e=lp(np.abs(voice),2400); duck=1-.45*np.clip(e*16,0,1)
    mus*=duck; sfx*=1-.3*np.clip(e*16,0,1)
    sf.write('voice.wav',voice,SR); sf.write('bed.wav',np.stack([mus*.8+sfx*.9],1),SR)
    open('list.txt','w').write('\n'.join(f"file 'shots/{i:02}.mp4'" for i in range(len(SH))))
    fc=("[1:a]highpass=f=90,equalizer=f=220:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=4,highshelf=f=7500:g=2,"
        "acompressor=threshold=0.1:ratio=3:attack=6:release=120:makeup=1.8,aresample=48000,pan=stereo|c0=c0|c1=c0[v];"
        "[2:a]aresample=48000,asplit[l][r0];[r0]adelay=13[r];[l][r]join=inputs=2:channel_layout=stereo[b];"
        "[v][b]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]")
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','list.txt','-i','voice.wav','-i','bed.wav','-filter_complex',fc,
      '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest','/home/claude/out/'+NAME+'.mp4'],check=True)
    print('seconds',START[-1])
FONT=dict(M="1000111011101011000110001",A="010101111101101",Y="101101010010010",O="111101101101111",R="110101110101101",
 N="1000111001101011001110001",I="111010010010111",S="111100111001111",G="111100101101111",D="110101101101110",U="101101101101111",E="111100110100111")
def setup(g):
    globals().update(g)
    global SH
    R,G,C=R_,G_,C_
    def studs(base,x0,x1,z0,z1,y,col):
        o=[]; q=random.Random(2)
        for ix in range(int((x1-x0)/.5)+1):
            for iz in range(int((z1-z0)/.5)+1):
                F.cube(o,(.24,.06,.24),(x0+ix*.5,y,z0+iz*.5),rgb(*col)*q.uniform(.94,1.06))
        return np.concatenate([base]+o)
    g['YARD']=studs(g['YARD'],-6,6,-4,4.5,.02,(108,192,86))
    F.VOICES.update(n=V({'am_puck':.5,'am_michael':.5},1.1,(1,1,1),1.0),toby=V({'am_puck':1},1.1,(.55,1,.45),1.07),
      man=V({'bm_george':1},1.08,(1,.85,.2),1.0),monday=V({'am_onyx':1},.86,(.55,.75,1),.95,',aecho=0.8:0.6:45:0.18'),
      mum=V({'af_heart':1},1.04,(1,.6,.85),1.0),dad=V({'am_fenrir':1},1.08,(.55,.8,1),.96),finch=V({'bf_emma':1},1.0,(1,.55,.95),1.0))
    def word(c,txt,x,y,z,s,col,e=.3):
        ws=[len(FONT[ch])//5 for ch in txt]; cx=x-(sum(ws)+len(ws)-1)*s/2
        for ch,n in zip(txt,ws):
            for i,bit in enumerate(FONT[ch]):
                if bit=='1': c((s*1.02,s*1.02,.05),(cx+(i%n)*s+s/2,y-(i//n)*s,z),rgb(*col),e)
            cx+=(n+1)*s
    def confetti(c,u,t,pos):
        q=random.Random(5)
        for i in range(70):
            x=q.uniform(-4,4); z=q.uniform(-1.5,3); p=(t*q.uniform(.25,.5)+q.random())%1
            c((.09,.13,.03),(x+math.sin(t*3+i)*.12,4.6-p*4.5,z),rgb(*[(255,80,100),(255,215,60),(80,200,255),(120,230,120),(200,130,255)][i%5]),.5)
    def sash(who='toby'):
        def p(c,u,t,pos):
            x,y,z,s=pos[who]
            for i in range(7): c((.13,.1,.04),(x-.27*s+i*.09*s,y+(1.14-i*.08)*s,z-.27*s),rgb(225,45,55),.35)
            c((.17,.17,.05),(x,y+.74*s,z-.33*s),rgb(255,215,60),.7)
            for i in range(7): c((.05,.05,.04),(x+(i-3)*.075*s,y+(.83+abs(i-3)*.055)*s,z-.3*s),rgb(255,215,60),.6)
        return p
    def office(c,u,t,pos):
        c((18,8,.1),(0,4,3.9),rgb(122,82,58))
        for i in range(-9,10): c((.06,8,.06),(i*.95,4,3.83),rgb(95,62,44))
        c((18,.14,.12),(0,1.25,3.8),rgb(225,185,90),.2)
        for x in (-3.0,3.0):   # columns
            c((.45,5,.3),(x,2.5,3.6),rgb(238,232,218))
            for y in (.15,3.9): c((.65,.22,.45),(x,y,3.6),rgb(225,185,90),.2)
        c((1.5,1.7,.06),(0,3.0,3.78),rgb(225,185,90),.2); c((1.28,1.48,.05),(0,3.0,3.73),rgb(60,90,140))
        face(c,rgb,0,3.0,3.68,t,'happy',False,1.1); c((.7,.22,.04),(0,3.68,3.66),rgb(255,215,60),.6)
        for x,col in ((-2.0,(225,60,60)),(2.0,(60,110,220))):   # flags
            c((.08,3.2,.08),(x,1.6,3.3),rgb(225,185,90),.2); c((.14,.14,.14),(x,3.28,3.3),rgb(255,215,60),.6)
            for i in range(6): c((.14,.85,.05),(x+(i+1)*.13*(1 if x<0 else -1),2.7+math.sin(t*3+i)*.04,3.3),rgb(*col))
        c((2.6,.14,.9),(0,.95,1.5),rgb(150,95,55)); c((2.4,.85,.7),(0,.45,1.55),rgb(115,70,42))
        for x,h in ((-.95,.34),(-.6,.2),(.9,.28)): c((.3,h,.4),(x,1.02+h/2,1.5),rgb(248,246,235),.15)
        c((.24,.12,.16),(.45,1.08,1.35),rgb(190,40,50),.2); c((.07,.2,.07),(.45,1.22,1.35),rgb(70,45,30))
    def calendar(x=1.3,y=2.3,z=1.8,crossed=False,gone=False,s=1.0):
        def p(c,u,t,pos):
            c((1.5*s,1.5*s,.1),(x,y,z),rgb(250,250,245),.25); c((1.5*s,.36*s,.12),(x,y+.6*s,z-.02),rgb(225,55,60),.3)
            for sx in (-.45,.45): c((.08*s,.24*s,.14),(x+sx*s,y+.82*s,z-.04),rgb(120,120,135))
            if gone:
                c((1.1*s,.8*s,.03),(x,y-.1*s,z-.08),rgb(25,20,30))
            else: word(c,"MON",x,y+.12*s,z-.09,.105*s,(30,30,45))
            if crossed and u>.3:
                for i in range(15):
                    for d in (1,-1): c((.11*s,.11*s,.04),(x+(i-7)*.085*s,y-.08*s+d*(i-7)*.055*s,z-.14),rgb(235,30,40),.7)
        return p
    def square(c,u,t,pos):
        for i in range(-16,17):   # bunting
            y=3.55+(i/16)**2*.7
            c((.24,.24,.04),(i*.28,y-.14,3.0),rgb(*[(255,80,100),(255,215,60),(80,200,255),(120,230,120)][i%4]),.35); c((.29,.025,.025),(i*.28,y,3.0),rgb(90,70,50))
        c((2.9,.9,.1),(0,2.45,3.4),rgb(60,90,170),.2); word(c,"MAYOR",0,2.63,3.33,.12,(255,225,70),.6)
        for x in (-1.6,1.6): c((.09,2.4,.09),(x,1.2,3.45),rgb(140,100,60))
        for i in range(14):   # balloons
            x=-3.6+i*.55+math.sin(t*1.5+i)*.08; y=1.6+(i%3)*.35+math.sin(t*2+i*2)*.07
            if abs(x)>1.7:
                c((.34,.42,.3),(x,y,3.6),rgb(*[(255,90,110),(90,180,255),(255,210,70)][i%3]),.3); c((.02,y-.2,.02),(x,(y-.2)/2,3.6),rgb(230,230,230))
    def roast(c,u,t,pos):
        c((2.4,.12,.9),(0,.82,-.55),rgb(160,100,60))
        for x in (-1.05,1.05): c((.12,.8,.12),(x,.4,-.55),rgb(120,75,45))
        c((.9,.06,.6),(0,.91,-.55),rgb(245,245,245),.2); c((.55,.3,.38),(0,1.08,-.55),rgb(175,100,45),.15)
        for sx in (-.36,.36): c((.2,.12,.12),(sx,1.06,-.6),rgb(215,150,90))
        for i in range(9): c((.1,.1,.1),(-.8+i*.2 if i<4 else -.0+i*.12,.95,-.75),rgb(90,170,70) if i%2 else rgb(245,140,40),.2)
        for i in range(8):
            q=(t*.6+i/8)%1; c((.07,.1,.03),(math.sin(i*2.1)*.25,1.3+q*.8,-.55),rgb(245,245,245),.5*(1-q))
    def bins(c,u,t,pos):
        for x,col in ((-1.9,(70,130,90)),(1.7,(80,90,120)),(2.55,(70,130,90))):
            c((.75,1.15,.7),(x,.58,.9),rgb(*col)); c((.85,.12,.8),(x,1.2,.9),rgb(*col)*.75); c((.3,.3,.04),(x,.7,.52),rgb(235,235,235),.2)
        for i in range(10):
            r=random.Random(i); c((.22,.03,.28),(r.uniform(-2.5,2.5),.03,r.uniform(-1.2,.2)),rgb(240,238,225),.15)
        c((.1,3,.1),(-3.0,1.5,1.5),rgb(60,60,70)); c((.4,.3,.4),(-3.0,3.1,1.5),rgb(255,225,150),.95)
    def monday(x=.5,z=0,mood='sad',talk=False,y=.95,walk=False):
        def p(c,u,t,pos):
            yy=y+abs(math.sin(t*(7 if walk else 2)))*(.14 if walk else .04)
            c((1.3,1.35,.35),(x,yy,z),rgb(115,150,230),.12); c((1.32,.34,.38),(x,yy+.58,z),rgb(60,85,170),.12)
            word(c,"MON",x,yy+.66,z-.22,.05,(255,255,255),.6)
            face(c,rgb,x,yy-.1,z-.19,t,mood,talk,1.05)
            for sx in (-.35,.35): c((.17,.3,.17),(x+sx,yy-.8,z),rgb(40,50,100))
            for sx in (-.78,.78): c((.15,.55,.15),(x+sx,yy-.2,z),rgb(115,150,230))
            if mood=='sad':
                for sx in (-.32,.32):
                    for k_ in range(2):
                        q=(t*1.7+k_*.5+sx)%1; c((.08,.13,.04),(x+sx,yy-.05-q*.8,z-.24),rgb(120,215,255),.8)
        return p
    def missing(c,u,t,pos):
        c((1.6,1.7,.08),(1.2,2.2,1.6),rgb(250,245,225),.25); word(c,"MISSING",1.2,2.9,1.54,.05,(200,30,40),.4)
        c((.85,.8,.03),(1.2,2.1,1.54),rgb(115,150,230),.3); face(c,rgb,1.2,2.08,1.51,t,'happy',False,.7)
        word(c,"MON",1.2,1.62,1.54,.07,(30,30,45))
    def bulbs(c,u,t,pos):
        for i in range(5):
            q=(t*2.3+i*.37)%1
            if q<.18: c((.3,.3,.05),(-2.4+i*1.2,1.2+(i%2)*.7,-.9+(i%3)*.2),rgb(255,255,255),1)
    Y=dict(set='yard'); N=dict(set='night')
    SH=[
 S('n',"You blink. Once. And now... you're the mayor.",[(0,'crash','toby'),(.55,'wide',(0,0,0,1.0))],
   dict(toby=[k(0,0,0,'idle','ok'),k(.5,0,0,'idle','ok'),k(.65,0,0,'panic','scared',hop=.6),k(1,0,0,'panic','scared')],man=still(-1.7,.5,'cheer','happy'),mum=still(1.7,.5,'cheer','happy')),"YOU'RE MAYOR",G,fx=[(0,'ding'),(.55,'boom')],props=both(square,sash(),confetti,bulbs),**Y),
 S('man',"Lovely. Sign here, here, and here, your honour.",[(0,'wide',(0,0,0,1.0)),(.5,'close','man')],
   dict(man=still(-1.3,.2,'reach','happy',yaw=-.6),toby=still(.6,0,'idle','scared',yaw=.6)),"SIGN HERE",C,fx=[(0,'thud'),(.35,'thud'),(.7,'thud')],props=both(office,sash()),rate=1.08),
 S('toby',"Wait, wait, wait. What did I just sign?!",[(0,'crash','toby'),(.55,'low','toby')],
   dict(toby=still(0,0,'point','scared'),man=still(-1.8,.6,'idle','happy')),"WHAT DID I SIGN?",R,fx=[(0,'squeak')],props=both(office,sash()),rate=1.12,pit=1.04,over=doodle('arrow',420,760,230,'oh no',.5)),
 S('n',"Your very first law? Mondays are now illegal.",[(0,'wide',(0,.2,1,1.0)),(.55,'push',(.6,.3,1.2,1.0))],
   dict(toby=still(-1.0,0,'cheer','happy')),"NO MONDAYS",R,fx=[(.45,'gavel')],props=both(office,sash(),calendar(crossed=True)),hold=.5,over=doodle('circle',700,700,250,at=1.6)),
 S('n',"The town goes wild! Your mum names a sandwich after you.",[(0,'crane',(0,0,0,1.0)),(.5,'crash','mum')],
   dict(toby=still(-.2,.6,'wave','happy'),mum=still(-1.5,-.1,'cheer','happy'),dad=still(1.5,0,'cheer','happy'),gran=still(2.7,.5,'cheer','happy')),"HERO",G,fx=[(0,'cash'),(.5,'ding')],
   props=both(square,sash(),confetti,lambda c,u,t,pos:[c((.5,h,.26),(-1.5,y,-.55),rgb(*col),.15) for h,y,col in ((.09,1.0,(225,170,95)),(.05,1.07,(110,190,80)),(.05,1.12,(235,90,90)),(.09,1.19,(225,170,95)))]),**Y),
 S('n',"Then Monday goes missing. Like... actually missing.",[(0,'push',(.6,.3,1.2,1.0)),(.5,'crash',(.9,.45,1.4,1.0))],
   dict(toby=still(-1.2,0,'idle','scared',yaw=-.6)),"MONDAY IS GONE",R,fx=[(0,'riser'),(.5,'boom')],props=both(office,sash(),calendar(gone=True)),hold=.5,rate=.95,over=doodle('arrow',330,640,220,'gone.',1.2)),
 S('finch',"Sir... Monday didn't come home last night.",[(0,'side','finch'),(.55,'wide',(0,0,0,1.0))],
   dict(finch=still(-.4,0,'talk','sad'),toby=still(-1.9,.5,'idle','scared',yaw=-.6)),"MISSING",C,fx=[(.55,'thud')],props=both(office,sash(),missing)),
 S('dad',"It has been Sunday for NINE days. I cannot cook another roast!",[(0,'wide',(0,0,0,1.0)),(.55,'crash','dad')],
   dict(dad=still(-.4,.2,'panic','angry'),mum=still(1.5,.3,'idle','sad',yaw=.5),toby=still(-1.9,.3,'idle','scared',yaw=-.6)),"SUNDAY #9",R,fx=[(.55,'scream')],props=both(roast,sash()),rate=1.1),
 S('n',"You find Monday, crying behind the bins.",[(0,'wide',(0,0,0,1.0)),(.55,'push',(.5,0,0,1.0))],
   dict(toby=[k(0,-3.2,-.2,'walk','ok'),k(.6,-1.0,-.1,'idle','scared',yaw=-1),k(1,-1.0,-.1,'idle','scared',yaw=-1)]),"FOUND HIM",C,fx=[(.55,'squeak')],props=both(bins,sash(),monday()),**N,over=doodle('arrow',360,720,230,'him',1.4)),
 S('monday',"Nobody... has ever... been happy to see me.",[(0,'crash',(.5,-.1,0,1.0)),(.55,'push',(.5,-.1,0,1.0))],
   dict(toby=still(-1.3,-.1,'idle','sad',yaw=-1)),"POOR MONDAY",C,props=both(bins,sash(),monday(talk=True)),hold=.7,**N,rate=.92),
 S('toby',"Okay, okay. You can come back. But only on Tuesdays.",[(0,'side','toby'),(.55,'wide',(0,0,0,1.0))],
   dict(toby=still(-.9,0,'point','happy',yaw=-.5)),"DEAL",G,fx=[(.55,'boing')],props=both(bins,sash(),monday(x=.8,mood='happy',walk=True),confetti),hold=.5,**N),
 S('n',"Send this to someone who hates Mondays.",[(0,'wide',(0,0,0,1.0)),(.5,'push',(0,0,0,1.0))],
   dict(toby=still(-.9,0,'wave','happy'),mum=still(-2.3,.6,'cheer','happy'),dad=still(2.2,.6,'cheer','happy')),None,props=both(square,sash(),monday(x=.6,mood='happy',walk=True),confetti),hold=1.2,nxt="FOLLOW FOR MORE",**Y),
    ]
NAME="I Blinked And Became Mayor"
