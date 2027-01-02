import sys, os, math, random, subprocess, numpy as np, soundfile as sf, cairocffi as cairo
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../sh'); import film as F
import importlib
VID=sys.argv[1]; os.makedirs(HERE+'/'+VID,exist_ok=True); os.chdir(HERE+'/'+VID)
SR,FPS,W,H=24000,30,1080,1920
rgb=F.rgb; PI=math.pi
P_='highpass=f=75,acompressor=threshold=0.15:ratio=2:attack=10:release=150:makeup=1.4'
def V(b,sp,col,pi,fx=''): return (b,sp,col,pi,P_+fx)
F.VOICES.update(n=V({'am_puck':.5,'am_michael':.5},1.12,(1,1,1),1.0),toby=V({'am_puck':1},1.1,(.55,1,.45),1.1),
 mum=V({'af_heart':1},1.02,(1,.6,.85),1.04),dad=V({'am_fenrir':1},1.0,(.55,.8,1),.94),man=V({'am_eric':1},1.15,(1,.85,.2),1.1),finch=V({'bf_emma':1},1.0,(1,.55,.95),.95))
K=F.K
F.CAST['mum']=K((235,110,160),(255,225,235),(90,60,110),(120,55,30),1.02,pony=True)
F.CAST['dad']=K((60,110,200),(235,240,250),(55,55,65),(60,40,25),1.15,cap=rgb(200,60,50))
F.CAST['man']=K((240,170,40),(90,60,30),(80,70,50),(30,20,14),1.0,tophat=True)
F.CAST['finch']=K((150,60,130),(240,225,245),(60,50,70),(120,90,80),1.05,glasses=True)
def S(who,line,cuts,act,pop=None,col=(1,.85,.15),set='home',fx=(),hold=.22,**k): return dict(who=who,line=line,cuts=cuts,act=act,pop=pop,col=col,set=set,fx=fx,hold=hold,**k)
def k(u,x,z,pose='idle',mood='ok',**kw): return dict(u=u,x=x,z=z,pose=pose,mood=mood,**kw)
def still(x,z,pose='sit',mood='ok',**kw): return [k(0,x,z,pose,mood,**kw),k(1,x,z,pose,mood,**kw)]
R_,G_,C_=(1,.16,.18),(.35,1,.4),(.4,.95,1)
SEAT=.2
on=lambda x,z,mood='happy',pose='sit',who=None: [k(0,x,z,pose,mood,y=SEAT,yaw=0),k(1,x,z,pose,mood,y=SEAT,yaw=0)]

F.CAST['gran']=K((150,110,190),(250,235,245),(90,80,100),(225,225,232),1.12,glasses=True,pony=True)
F.VOICES.update(gran=V({'bf_emma':1},.92,(.85,.7,1),.9),volc=V({'am_fenrir':1},.95,(1,.45,.15),.72,',aecho=0.8:0.7:60:0.35'),
 pip=V({'af_heart':1},1.15,(.6,.9,1),1.22),brock=V({'am_eric':1},1.05,(1,.6,.3),.82))
def yard():
    o=[];c=lambda size,pos,col,e=0:F.cube(o,size,pos,col,e); r=random.Random(9)
    for i in range(-14,15):
        for j in range(-6,9): c((1.5,.2,1.5),(i*1.5,-.1,j*1.5),rgb(95,175,85)*r.uniform(.88,1.08))
    for i in range(-12,13): c((.28,1.0,.18),(i*.62,.5,5.2),rgb(240,235,225))
    c((15.6,.16,.12),(0,.7,5.15),rgb(240,235,225))
    for x,col in ((-6,(225,120,100)),(-2.4,(240,200,110)),(6.2,(120,160,220))):
        c((2.6,2.4,1),(x,1.2,9),rgb(*col)); c((3.0,.5,1.3),(x,2.65,9),rgb(150,70,60)); c((2.0,.5,1),(x,3.1,9),rgb(150,70,60)); c((.6,.7,.1),(x,1.4,8.45),rgb(150,220,255),.5)
    q=random.Random(31)
    for i in range(150):   # grass tufts and flowers
        x=q.uniform(-11,11); z=q.uniform(-5,4.6)
        if i%5:
            for d in (-.05,.04): c((.035,q.uniform(.07,.15),.035),(x+d,.05,z+d),rgb(70,150,55)*q.uniform(.9,1.2))
        else:
            c((.03,.14,.03),(x,.07,z),rgb(60,130,50)); c((.11,.05,.11),(x,.16,z),rgb(*q.choice([(255,90,130),(255,225,70),(250,250,250),(170,120,255)])),.15); c((.05,.06,.05),(x,.17,z),rgb(255,190,40),.2)
    for x,z in ((-8.6,6.6),(-4.3,7.2),(.6,8.0),(4.0,6.8),(9.0,7.0)):   # trees
        c((.4,1.6,.4),(x,.8,z),rgb(120,85,55))
        for dx,dy,w in ((0,1.9,1.7),(-.4,2.5,1.1),(.45,2.35,1.0),(0,3.0,.8)): c((w,w*.62,w*.8),(x+dx,dy,z),rgb(60,140,65)*q.uniform(.9,1.2))
    for x in (-6.8,-3.0,2.6,5.4,7.6): c((.9,.42,.5),(x,.2,4.7),rgb(55,135,60)); c((.5,.3,.4),(x+.25,.46,4.7),rgb(80,160,70))
    for x in (-6,-2.4,6.2):   # house doors, frames, chimneys
        c((.55,1.0,.08),(x+.75,.5,8.46),rgb(110,70,45)); c((.07,.07,.05),(x+.6,.5,8.4),rgb(255,205,70),.4)
        c((.72,.08,.14),(x,1.04,8.42),rgb(250,250,250)); c((.72,.06,.12),(x,1.4,8.4),rgb(250,250,250)); c((.3,.7,.3),(x-.8,3.3,9),rgb(120,60,55))
    return np.concatenate(o)
YARD=yard()
script=importlib.import_module('v_'+VID); script.setup(globals()) if hasattr(script,'setup') else None
SH=script.SH
if not hasattr(script,'HANDMADE'):   # apply the house style and natural voices
    import style
    for n_ in ('HANDMADE','FRAMERATE','VIG','FOCUS','grade','captions','mix'): setattr(script,n_,getattr(style,n_))
    NAT=dict(n=({'am_puck':.5,'am_michael':.5},1.1),toby=('am_michael',1.08),mum=('af_bella',1.05),dad=('am_puck',1.08),man=('bm_george',1.05),finch=('bf_emma',1.02),
             gran=('bf_emma',.94),vend=('bf_isabella',1.0),moon=('am_onyx',.95),volc=('am_fenrir',.95),pip=('af_sarah',1.1),brock=('am_eric',1.05))
    for who_,(voice_,speed_) in NAT.items():
        if who_ in F.VOICES: F.VOICES[who_]=(voice_ if isinstance(voice_,dict) else {voice_:1},speed_,F.VOICES[who_][2],1.0,'highpass=f=70')
FPS=getattr(script,'FRAMERATE',FPS)
from kokoro_onnx import Kokoro
tts=[Kokoro('../../kokoro-v1.0.onnx','../../voices-v1.0.bin')]; os.makedirs('tts',exist_ok=True)
FR=[];AU=[]
for sh in SH:
    v0=F.VOICES[sh['who']]; F.VOICES[sh['who']]=(v0[0],v0[1]*sh.get('rate',1),v0[2],v0[3]*sh.get('pit',1),v0[4]+sh.get('afx',''))
    a,seg=F.say(tts,sh); F.VOICES[sh['who']]=v0; a=np.array(a,np.float32); f=int(SR*.012); a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f)
    a*=.09/max(.02,np.sqrt(np.mean(a[np.abs(a)>.01]**2)))
    n=math.ceil((len(a)/SR+sh['hold'])*FPS); FR.append(n); AU.append((np.pad(a,(0,n*SR//FPS-len(a))),seg))
START=np.cumsum([0]+FR)/FPS
def home():
    o=[];c=lambda size,pos,col,e=0:F.cube(o,size,pos,col,e); r=random.Random(4)
    for i in range(-16,17): c((.5,.04,12),(i*.52,0,0),rgb(190,135,85)*r.uniform(.85,1.08))
    c((18,8,.3),(0,4,4.4),rgb(120,185,190)); c((18,.25,.36),(0,.12,4.35),rgb(240,235,225))
    for x in (-7.5,7.5): c((.3,8,12),(x,4,0),rgb(105,165,175))
    c((2.0,1.6,.1),(-2.4,2.3,4.2),rgb(245,245,245)); c((1.8,1.4,.1),(-2.4,2.3,4.16),rgb(140,205,255),.5); c((.07,1.4,.1),(-2.4,2.3,4.1),rgb(245,245,245))
    c((1.0,.8,.06),(.4,2.7,4.22),rgb(245,200,90)); c((.82,.62,.06),(.4,2.7,4.18),rgb(235,110,160))
    c((1.9,3.2,.1),(3,1.6,4.2),rgb(150,95,60)); c((.14,.14,.1),(2.4,1.5,4.1),rgb(255,205,70))
    c((2.2,.6,1.4),(-4.8,.35,2.6),rgb(230,80,80)); c((2.2,1.2,.4),(-4.8,.9,3.2),rgb(230,80,80))
    c((.7,.7,.7),(4.8,.35,3.2),rgb(150,100,60)); c((.5,.7,.5),(4.8,1.0,3.2),rgb(80,170,90))
    q=random.Random(12)
    c((3.6,.025,2.2),(0,.03,.2),rgb(190,70,90)); c((3.2,.03,1.8),(0,.035,.2),rgb(235,200,150)); c((2.6,.035,1.3),(0,.04,.2),rgb(200,90,105))   # rug
    for x in (-3.55,-1.25):   # curtains
        for i in range(3): c((.14,2.0,.1),(x+(i-1)*.12,2.3,4.05+(i%2)*.05),rgb(235,120,90)*(1-.1*(i%2)))
    c((2.7,.1,.14),(-2.4,3.36,4.05),rgb(110,75,50))
    c((1.3,.08,.36),(-4.6,2.5,4.1),rgb(140,95,60)); c((1.3,.08,.36),(-4.6,1.8,4.1),rgb(140,95,60))   # bookshelves
    for y in (2.5,1.8):
        x=-5.15
        while x<-4.1:
            w=q.uniform(.07,.13); h=q.uniform(.28,.46); c((w,h,.24),(x,y+.04+h/2,4.1),rgb(*q.choice([(220,70,70),(70,130,210),(240,190,60),(90,170,110),(150,100,190)]))); x+=w+.015
    c((.7,.7,.06),(1.7,3.0,4.2),rgb(250,250,245),.1); c((.04,.25,.03),(1.7,3.1,4.15),rgb(30,30,40)); c((.18,.04,.03),(1.77,3.0,4.15),rgb(30,30,40))   # clock
    c((.09,1.7,.09),(5.9,.85,3.6),rgb(90,80,80)); c((.6,.45,.6),(5.9,1.85,3.6),rgb(255,225,160),.55); c((.5,.08,.5),(5.9,.06,3.6),rgb(90,80,80))   # lamp
    for dx,dy in ((-.3,1.45),(.3,1.5),(0,1.75),(-.15,1.25),(.2,1.2)): c((.34,.2,.28),(4.8+dx,dy,3.2),rgb(70,160,80)*q.uniform(.85,1.15))
    for x in (-5.3,-4.35): c((.6,.28,.5),(x,.8,2.75),rgb(250,190,80))
    return np.concatenate(o)
HOME=home()
def sm(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def state(keys,u):
    i=0
    while i+1<len(keys) and keys[i+1]['u']<=u: i+=1
    a=keys[i]; b=keys[i+1] if i+1<len(keys) else a
    w=0 if b is a else max(0,min(1,(u-a['u'])/(b['u']-a['u'])))
    def yw(j):
        for q in range(j,-1,-1):
            if 'yaw' in keys[q]: return keys[q]['yaw']
        return 0
    pose=a['pose']
    if pose in('run','walk') and abs(b['x']-a['x'])+abs(b['z']-a['z'])>.2: yaw=math.atan2(-(b['x']-a['x']),-(b['z']-a['z']))
    else: yaw=yw(i)+(yw(keys.index(b))-yw(i))*sm(w*1.3)
    e=w if pose in('run','walk') else sm(w)
    ya,yb=a.get('y',0),b.get('y',0)
    y=ya+(yb-ya)*e+(b.get('hop',0)*math.sin(math.pi*w) if b is not a else 0)
    return a['x']+(b['x']-a['x'])*e, a['z']+(b['z']-a['z'])*e, y, yaw, pose, a['mood']
def camera(kind,p,v):
    x,y,z,s=p; e=sm(v); q=1-(1-min(1,v*3.5))**3; hy=1.5*s+y; f=1800
    if kind=='crane': eye,at=(x-1.8+1.8*e,6-3.4*q,z-8+1.4*e),(x,.9,z)
    elif kind=='push': eye,at=(x+1.2-1.2*e,2.2,z-7+2.2*e),(x,hy*.8,z)
    elif kind=='wide': eye,at=(x-2.8+2.4*e,3.0,z-9+1.6*e),(x,1.1,z+.3); f=1650
    elif kind=='close': eye,at,f=(x+.9-1.6*e,hy+.2,z-4.4+.8*e),(x,hy-.1,z),1950
    elif kind=='low': eye,at=(x+1.9-3*e,.4,z-5+1.1*e),(x,hy*.85,z); f=1650
    elif kind=='side': eye,at=(x+4.6-1.6*e,1.8,z-4.2+.8*e),(x,max(.9,hy*.75),z)
    elif kind=='crash': eye,at,f=(x+.5,hy+.25,z-5.6),(x,hy-.15,z),1500+900*q+220*e
    return eye,at,f
camera=getattr(script,'camera',camera)
def render(i,kf,buf):
    sh=SH[i]; n=FR[i]; u=kf/max(1,n-1); t=float(START[i])+kf/FPS; sec=sec_=kf/FPS
    a=AU[i][0]; j=int(sec*SR); w=a[j:j+800]; F.TALK.clear()
    if sh['who']!='n': F.TALK[sh['who']]=0 if len(w)<10 else min(1,float(np.sqrt(np.mean(w**2)))*7)
    F.BROW.clear()
    if sh['who']!='n':   # eyebrows lift when the voice stresses a word
        w_=a[max(0,j-1800):j+1800]
        if len(w_)>10: F.BROW[sh['who']]=max(0,min(1,(float(np.sqrt(np.mean(w_**2)))/.09-1.0)*2.5))
    m=F.Mesh(); parts=[]; pos={}
    F.GAZE.clear(); look=sh.get('look') or (sh['who'] if sh['who']!='n' else None)
    if look in sh['act']:   # heads turn towards whoever is speaking (or sh['look'])
        tx,tz=state(sh['act'][look],u)[:2]
        for name,keys in sh['act'].items():
            x,z,_,yaw,pose,_=state(keys,u)
            if name==look or pose in('bed','run','walk','hug','read'): continue
            rel=(math.atan2(-(tx-x),-(tz-z))-(yaw-(1.05 if pose=='sit' else 0))+PI)%(2*PI)-PI
            if abs(rel)<2.4: F.GAZE[name]=max(-.75,min(.75,rel))*sm(sec_/.35)
    # landings (every hop, plus sh['land']=[(u, name or (x,y,z))]): squash, stretch and a dust puff
    F.SQUASH.clear(); F.STARE.clear()
    lands=[(kk['u'],name) for name,keys in sh['act'].items() for kk in keys[1:] if kk.get('hop')]+list(sh.get('land',()))
    for u_,who_ in lands:
        age=sec_-u_*n/FPS
        if not 0<=age<.5: continue
        if isinstance(who_,str):
            F.SQUASH[who_]=.2*math.cos(age*17)*math.exp(-age*8); lx,lz,ly=state(sh['act'][who_],u_)[:3]
        else: lx,ly,lz=who_
        for q_ in range(14):
            r=random.Random(q_+int(u_*100)); a_=q_*PI/7+r.random()*.4; d_=.2+(1-math.exp(-age*7))*(.45+r.random()*.3)
            parts.append((lx+math.cos(a_)*d_,ly+.06+age*.35*r.random(),lz+math.sin(a_)*d_*.6,.05+.07*r.random()+age*.12,.93,.9,.84,.75*(1-age/.5)))
    F.SIDE={}
    for u_,who_,d_ in sh.get('sideeye',()):   # eyes slide sideways under half lids, sh['sideeye']=[(u, name, -1 or 1)]
        age=sec_-u_*n/FPS
        if age>=0: F.SIDE[who_]=d_*min(1,age*7)
    ears={}; F.EARS=ears
    for u_,who_ in sh.get('ears',()):   # ears that grow and twitch when they hear something, sh['ears']=[(u, name)]
        age=sec_-u_*n/FPS
        if age>=0: ears[who_]=min(1,age*6)*(1+.22*math.sin(age*22)*math.exp(-age*3))
    F.GASP={}
    for u_,who_ in sh.get('gasp',()):   # jaw drops open and hangs for a second, sh['gasp']=[(u, name)]
        age=sec_-u_*n/FPS
        if 0<=age<1.2: F.GASP[who_]=min(1,age*9)
    for u_,who_ in sh.get('flinch',()):   # startle: a quick stretch and little jump, sh['flinch']=[(u, name)]
        age=sec_-u_*n/FPS
        if 0<=age<.4: F.SQUASH[who_]=-.24*math.sin(PI*age/.4)
    # anticipation: a quick crouch just before every hop takes off
    for name,keys in sh['act'].items():
        for a_,b_ in zip(keys,keys[1:]):
            if b_.get('hop'):
                lead=a_['u']*n/FPS-sec_
                if 0<lead<.22: F.SQUASH[name]=.17*math.sin(PI*(1-lead/.22)*.75)
    if sh.get('stare'):   # sh['stare']=(name, u): a flat look straight into the camera
        who_,u_=sh['stare']; w_=sm((sec_-u_*n/FPS)/.3)
        if w_>0:
            q=max(c for c in range(len(sh['cuts'])) if sh['cuts'][c][0]<=u+1e-9); u0_,kind_,tg_=sh['cuts'][q]; u1_=sh['cuts'][q+1][0] if q+1<len(sh['cuts']) else 1
            if isinstance(tg_,str):
                x_,z_,y_=state(sh['act'][tg_],u)[:3]; tg_=(x_,y_,z_,F.CAST[tg_]['s'])
            ex_,_,ez_=camera(kind_,tg_,(u-u0_)/max(.01,u1_-u0_))[0]
            x_,z_,_,yaw_,pose_,_=state(sh['act'][who_],u)
            rel=(math.atan2(-(ex_-x_),-(ez_-z_))-(yaw_-(1.05 if pose_=='sit' else 0))+PI)%(2*PI)-PI
            F.STARE[who_]=(w_,max(-1.1,min(1.1,rel)))
    for u_,who_ in sh.get('double',()):   # cartoon double-take: look away, then snap back wide, sh['double']=[(u, name)]
        age=sec_-u_*n/FPS
        if 0<=age<.3: F.GAZE[who_]=F.GAZE.get(who_,0)-.8*math.sin(PI*age/.6)
        elif .3<=age<1.0:
            d_=age-.3; F.GAZE[who_]=F.GAZE.get(who_,0)*min(1,d_/.08)-.8*(1-min(1,d_/.07))+.22*math.sin(d_*28)*math.exp(-d_*9)
            F.BROW[who_]=1; F.SQUASH[who_]=-.16*math.exp(-d_*7)
    for name,keys in sh['act'].items():
        x,z,y,yaw,pose,mood=state(keys,u); s=F.CAST[name]['s']
        if pose=='sit': yaw-=1.05
        if sh.get('lap') and name!='toby' and any(kk.get('y')==SEAT for kk in keys):
            g=min(1,max(0,y/SEAT)); x+=.4*g; z-=.23*g
        sq=0
        F.character(m,name,x+sq,z,t,pose,mood,yaw,y,len(name)*1.9,False,0); pos[name]=(x,y,z,s)
        if pose=='run':
            for q_ in range(10):
                r=random.Random(q_+len(name)*31); q=(t*2.4+r.random())%1
                parts.append((x+r.uniform(-.4,.4),.05+q*.3,z+r.uniform(-.3,.3),.02+.05*q,.9,.9,.95,.45*(1-q)))
        if name=='toby' and mood in('sad','scared'):
            q=(t*1.5)%1; parts.append((x+.3*s,(1.95-q*.5)*s+y-.45,z-.3,.035,.5,.8,1,1-q))
    for u_,who_ in sh.get('sweat',()):   # cartoon sweat drop sliding off the side of the head, sh['sweat']=[(u, name)]
        age=sec_-u_*n/FPS
        if 0<=age<1.1 and who_ in pos:
            x,y,z,s=pos[who_]; o=[]; k_=min(1,age*8); d=.2*sm(age/1.1)
            for side,late in ((1,0),(-1,.18)):
                if age<late: continue
                hx,hy,hz=x+side*(.36+.1*k_)*s,y+(1.86-d-late*.3)*s,z-.34*s
                for w_,dy in ((.04,.12),(.085,.065),(.13,0),(.1,-.055)): F.cube(o,(w_*s*k_*.75,.055*s*k_,.035),(hx,hy+dy*s*.75,hz),rgb(120,205,255),.45)
                F.cube(o,(.03*s,.045*s,.02),(hx-.025*s,hy,hz-.03),rgb(255,255,255),1)
            if o: m.chunks.append(np.concatenate(o))
    if sh.get('props'):
        o=[]; sh['props'](lambda size,p,col,e=0:F.cube(o,size,p,col,e),u,t,pos)
        if o: m.chunks.append(np.concatenate(o))
    cuts=sh['cuts']; q=max(c for c in range(len(cuts)) if cuts[c][0]<=u+1e-9); u0,kind,tg=cuts[q]; u1=cuts[q+1][0] if q+1<len(cuts) else 1
    eye,at,foc=camera(kind,pos[tg] if isinstance(tg,str) else tg,(u-u0)/max(.01,u1-u0))
    r=random.Random(int(t*FPS)); shk=.012
    for a0,kd in sh['fx']:
        if kd in('boom','thud','gavel') and 0<=sec-a0*n/FPS<.28: shk=.13
    if getattr(script,'HANDMADE',False):
        shk=.04 if shk>.05 else 0   # steady camera, small kick on impacts only
    eye=(eye[0]+r.uniform(-shk,shk),max(.3,eye[1]+r.uniform(-shk,shk)),eye[2])
    if sh['set'] in getattr(script,'SETS',{}):
        geo,lk=script.SETS[sh['set']]; m.chunks.append(geo)
    elif sh['set']=='home':
        m.chunks.append(HOME)
        lk=dict(sun=(-.4,.75,-.55),sc=(1.0,.94,.84),top=(.3,.55,.9),low=(.8,.9,1),amb=(.55,.55,.62),fog=(.75,.82,.9),aur=0,stars=0)
    elif sh['set']=='yard':
        m.chunks.append(YARD)
        lk=dict(sun=(-.4,.75,-.55),sc=(1.05,.95,.8),top=(.2,.5,.95),low=(.85,.92,1),amb=(.55,.57,.66),fog=(.72,.84,.95),aur=0,stars=0)
    elif sh['set']=='night':
        m.chunks.append(YARD)
        lk=dict(sun=(-.4,.75,-.55),sc=(.45,.5,.75),top=(.02,.03,.12),low=(.1,.14,.3),amb=(.34,.36,.55),fog=(.08,.1,.22),aur=0,stars=1)
    else:
        m.chunks.append(F.STADIUM)
        lk=dict(sun=(-.45,.75,-.5),sc=(1.05,.9,.74),top=(.2,.4,.8),low=(1,.7,.5),amb=(.55,.52,.66),fog=(.7,.55,.6),aur=0,stars=0)
    Pm=np.array([*eye,*at,foc,*lk['sun'],*lk['sc'],*lk['top'],*lk['low'],*lk['amb'],*lk['fog'],0,t,0,0,0,0,0,0,lk['aur'],lk['stars'],getattr(script,'VIG',.22),math.dist(eye,at)*getattr(script,'FOCUS',1),0,0,3,1 if getattr(script,'SOFT',False) else 0,getattr(script,'ROLL',0)],np.float32)
    vv=m.data(); pa=np.array(parts if parts else [(0,-9,0,.01,0,0,0,0)],np.float32)
    fp=lambda a:a.ctypes.data_as(F.ctypes.c_void_p)
    F.lib.render(fp(Pm),fp(vv),len(vv)//3,fp(pa),len(pa),fp(buf))
def text(surf,txt,y,col,size,sc=1,rot=-.035):
    c=cairo.Context(surf); c.select_font_face("Poppins",0,1); c.set_font_size(size); e=c.text_extents(txt)
    size*=min(1,930/e[2])*sc; c.set_font_size(size); e=c.text_extents(txt)
    c.translate(540,y); c.rotate(rot); c.move_to(-e[2]/2-e[0],-e[3]/2-e[1]); c.text_path(txt); c.set_line_join(1); c.set_source_rgb(0,0,0); c.set_line_width(size*.25); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); surf.flush()
def main():
    mode=sys.argv[2]
    global W,H
    if getattr(script,'HD',False):   # 1440x2560; overlays keep using 1080x1920 coordinates
        W,H=1440,2560; F.lib=F.ctypes.CDLL(HERE+'/../sh/r_hd.so')
    buf=np.zeros((H,W,4),np.uint8); surf=cairo.ImageSurface.create_for_data(memoryview(buf.reshape(-1)),cairo.FORMAT_ARGB32,W,H)
    surf.set_device_scale(W/1080,H/1920)
    RAW={}
    def fr(i,kf):
        hand=getattr(script,'HANDMADE',False)
        half=kf if getattr(script,'TRUE60',False) else kf-kf%2; key=(i,half)
        if hand and RAW.get('key')==key: buf[:]=RAW['buf']   # 60 fps file, 30 fps animation: draw once
        else:
            render(i,half if hand else kf,buf)
            if hand: RAW.update(key=key,buf=buf.copy())
        if hand: script.grade(buf,i*997+kf//2)
        surf.mark_dirty(); sh=SH[i]; sec=kf/FPS
        if getattr(script,'CAPTIONS_ON_TOP',False) and sh.get('over'): sh['over'](surf,sec,kf/max(1,FR[i]-1)); surf.flush()
        if hand: script.captions(surf,dict(sh,col_who=F.VOICES[sh['who']][2]),sec,AU[i][1])
        else: F.captions(surf,dict(who=sh['who']),kf,AU[i][1])
        if sh['pop'] and not hand: text(surf,sh['pop'],220,sh['col'],125,1+.55*max(0,1-sec/.14))
        if sh.get('tag'): text(surf,sh['tag'],400,(.4,1,.45),95,1+.3*max(0,1-sec/.2),.07)
        if not getattr(script,'CAPTIONS_ON_TOP',False) and sh.get('over'): sh['over'](surf,sec,kf/max(1,FR[i]-1)); surf.flush()
        if sh.get('nxt') and sec>.8: text(surf,sh['nxt'],330,(1,.85,.2),90)
    if mode=='stills':
        for a in sys.argv[3:]:
            i,u=a.split(':'); i=int(i); fr(i,int(float(u)*(FR[i]-1))); surf.write_to_png(f'st_{i:02}_{u}.png')
    elif mode=='shot':
        hand=getattr(script,'HANDMADE',False)
        i=int(sys.argv[3]); os.makedirs('shots',exist_ok=True); out=f'shots/{i:02}.mp4'
        if os.path.exists(out): return
        q=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','fast' if hand else 'veryfast','-crf','15' if hand else '23','-pix_fmt','yuv420p','-threads','1',f'shots/tmp{i:02}.mp4'],stdin=subprocess.PIPE)
        for kf in range(FR[i]): fr(i,kf); q.stdin.write(buf.tobytes())
        q.stdin.close(); assert q.wait()==0; os.replace(f'shots/tmp{i:02}.mp4',out)
    elif mode=='mix': script.mix(globals()) if hasattr(script,'mix') else mix()
    elif mode=='count': print(len(SH), round(float(START[-1]),1))
def mix():
    voice=np.concatenate([a[0] for a in AU]); N=len(voice); mus=np.zeros(N,np.float32); rng=np.random.default_rng(2)
    def put(at,sig,amp):
        a0=max(0,int(at*SR)); n=min(len(sig),N-a0)
        if n>0: mus[a0:a0+n]+=(sig[:n]*amp).astype(np.float32)
    def low(s,k): return np.convolve(s,np.ones(k)/k,'same')
    hz=lambda m:440*2**((m-69)/12)
    # silly bouncy tune
    beat=.25; y=np.arange(int(.3*SR))/SR
    mel=[72,0,76,79,0,76,74,0,71,0,74,77,0,74,72,0]; bass=[48,55,48,55,43,50,43,50]
    for q in range(int(N/SR/beat)):
        if mel[q%16]: put(q*beat,(np.sin(2*np.pi*hz(mel[q%16])*y)+.3*np.sin(6*np.pi*hz(mel[q%16])*y))*np.exp(-y*14)*np.minimum(1,y*300),.028)
        if q%2==0: put(q*beat,np.sin(2*np.pi*hz(bass[(q//2)%8])*y)*np.exp(-y*9)*np.minimum(1,y*200),.06)
    t1=np.arange(int(1.2*SR))/SR; t2=np.arange(int(.35*SR))/SR; t3=np.arange(int(1.5*SR))/SR
    impact=np.sin(2*np.pi*(38+55*np.exp(-t1*9))*t1)*np.exp(-t1*3.2)+low(rng.standard_normal(len(t1)),40)*np.exp(-t1*14)*1.5
    fx=dict(boom=(impact,.26),thud=(impact,.2),
      boing=(np.sin(2*np.pi*(150*t2+25*np.sin(2*np.pi*14*t2)))*np.exp(-t2*7),.14),
      squeak=(np.sin(2*np.pi*(700*t2+900*t2**2+12*np.sin(t2*90)))*np.sin(np.pi*t2/.35),.08),
      ding=((np.sin(2*np.pi*1175*t1)+.6*np.sin(2*np.pi*1760*t1))*np.exp(-t1*6)*np.minimum(1,t1*300),.12),
      cash=((np.sin(2*np.pi*2093*t1)+np.sin(2*np.pi*2637*t1))*np.exp(-t1*7)*np.minimum(1,t1*300)*(1+(t1>.09)),.07),
      gavel=((np.sin(2*np.pi*170*t2)+low(rng.standard_normal(len(t2)),8))*np.exp(-t2*30),.4),
      scream=(np.sin(2*np.pi*(900*t3-200*t3**2)+8*np.sin(2*np.pi*11*t3))*np.minimum(1,t3*30)*np.exp(-t3*2.2),.07),
      riser=((np.sin(2*np.pi*(180*t3+170*t3**2))*.5+low(rng.standard_normal(len(t3)),10))*(t3/1.5)**2.5*np.minimum(1,(1.5-t3)*30),.1))
    whoosh=low(rng.standard_normal(len(t2)),14)*np.sin(np.pi*t2/.35)**2
    pop=np.sin(2*np.pi*(300*t2+1400*t2**2))*np.exp(-t2*25)
    for i,sh in enumerate(SH):
        s=START[i]
        for u0,c,_ in sh['cuts'][1:]: put(s+u0*FR[i]/FPS-.15,whoosh,.09)
        put(s-.15,whoosh,.13)
        if sh['pop']: put(s,pop,.1)
        for u0,kd in sh['fx']: put(s+u0*FR[i]/FPS,*fx[kd])
    env=low(np.abs(voice),2400); duck=1-.55*np.clip(env*18,0,1)
    sf.write('audio.wav',np.tanh(voice+mus*duck*.9),SR)
    open('list.txt','w').write('\n'.join(f"file 'shots/{i:02}.mp4'" for i in range(len(SH))))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','list.txt','-i','audio.wav','-map','0:v','-map','1:a','-c:v','copy',
      '-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000','-c:a','aac','-b:a','192k','-ac','2','-movflags','+faststart','-shortest','/home/claude/out/'+script.NAME+'.mp4'],check=True)
    print('seconds',START[-1])
main()
