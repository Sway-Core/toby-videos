import re, math, random, subprocess, sys, os, hashlib, ctypes
import numpy as np, soundfile as sf, cairocffi as cairo
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W,H,FPS,SR=1080,1920,30,24000
lib=ctypes.CDLL('./r.so')
def rgb(*a): return np.array(a,np.float32)/255

# ---- rounded box mesh ----
_cache={}
def rbox(w,h,d,r,seg=3):
    key=(w,h,d,r,seg)
    if key in _cache: return _cache[key]
    half=np.array([w/2,h/2,d/2]); r=min(r,min(half)*.99); inner=half-r
    tris=[]
    for axis in range(3):
        for sign in (-1,1):
            a,b=[i for i in range(3) if i!=axis]
            def coords(i):
                ins=half[i]-r
                left=[-ins-r*math.tan(math.pi/4*(1-k/seg)) for k in range(seg)]
                return left+[-ins,ins]+[-v for v in reversed(left)]
            A,B=coords(a),coords(b)
            def pt(u,v):
                p=np.zeros(3); p[axis]=sign*half[axis]; p[a]=u; p[b]=v
                c=np.clip(p,-inner,inner); n=p-c; n/=np.linalg.norm(n)
                return np.concatenate([c+n*r,n])
            for i in range(len(A)-1):
                for j in range(len(B)-1):
                    q=[pt(A[i],B[j]),pt(A[i+1],B[j]),pt(A[i+1],B[j+1]),pt(A[i],B[j+1])]
                    tris+= [q[0],q[1],q[2],q[0],q[2],q[3]]
    m=np.array(tris,np.float32); _cache[key]=m; return m

def rx(a): c,s=math.cos(a),math.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]],np.float32)
def ry(a): c,s=math.cos(a),math.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]],np.float32)
def rz(a): c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]],np.float32)
I3=np.eye(3,dtype=np.float32)

class Mesh:
    def __init__(s): s.chunks=[]
    def box(s,T,size,pos,col,r=.04,rot=I3,emis=0):
        m=rbox(*size,r,3 if r>.05 else 2); M,o=T
        R=M@rot; p=m[:,:3]@R.T + (M@np.array(pos,np.float32)+o)
        sc=np.linalg.norm(M[:,0]); n=(m[:,3:]@R.T)/sc
        a=np.empty((len(m),10),np.float32); a[:,:3]=p; a[:,3:6]=n; a[:,6:9]=col; a[:,9]=emis; s.chunks.append(a)
    def data(s): return np.concatenate(s.chunks) if s.chunks else np.zeros((3,10),np.float32)

def xf(M,o,pos,rot=I3,s=1.0): return (M@rot*s, M@np.array(pos,np.float32)+o)

SKIN=rgb(242,194,150); DARK=rgb(30,22,28); WHITE=rgb(250,250,252); RED=rgb(214,36,52); STEEL=rgb(200,215,230)
CAST={
 'juno':dict(coat=rgb(238,140,40),trim=rgb(255,206,120),legs=rgb(46,58,96),hair=rgb(92,45,24),s=1.0,pony=True),
 'pip': dict(coat=rgb(36,170,140),trim=rgb(160,235,215),legs=rgb(62,52,80),hair=rgb(220,165,70),s=.74,beanie=rgb(228,66,82)),
 'vale':dict(coat=rgb(70,46,112),trim=rgb(214,170,70),legs=rgb(28,26,36),hair=rgb(232,232,238),s=1.12,tophat=True,beard=True),
 'a':   dict(coat=rgb(56,106,190),trim=rgb(180,205,245),legs=rgb(40,42,56),hair=rgb(36,24,18),s=.96),
 'b':   dict(coat=rgb(176,56,72),trim=rgb(240,180,180),legs=rgb(50,48,56),hair=rgb(150,86,36),s=.9,beanie=rgb(240,200,60)),
 'c':   dict(coat=rgb(110,140,80),trim=rgb(210,225,160),legs=rgb(52,46,40),hair=rgb(60,40,30),s=1.04),
}

TALK={}
SQUASH={}; STARE={}   # landing squash and deadpan stare per character, set each frame by kit.py
BROW={}   # eyebrow lift per character (0..1), set by kit.py on stressed words
GAZE={}   # extra head turn per character, set by kit.py so heads face the speaker
def character(m,who,x,z,t,pose='skate',mood='ok',yaw=0,y=0,ph=0,scarf=True,pack=0,lean=0):
    c=CAST[who]; s=c['s']
    w=t*4.2+ph; sw=math.sin(w)
    legL=legR=(0,0); armL=armR=(0,0.12); torso=0; bob=0; head=0
    if pose in('walk','run'):
        v=1.5 if pose=='run' else 1; w=t*6.5*v+ph; sw=math.sin(w)
        legL=(sw*.55*v,0); legR=(-sw*.55*v,0); armL=(-sw*.5*v,.12); armR=(sw*.5*v,.12); bob=abs(math.cos(w))*.05; torso=.05*v
    elif pose=='tug': armL=(-1.25,-.18); armR=(-1.25,-.18); torso=-.38+math.sin(t*9+ph)*.04; legL=(-.55,0); legR=(.12,0)
    elif pose=='carry': w=t*6.5; sw=math.sin(w); legL=(sw*.5,0); legR=(-sw*.5,0); armL=(-1.2,.05); armR=(-1.2,.05); bob=abs(math.cos(w))*.05
    elif pose=='flex': armL=(0,1.75+math.sin(t*6)*.15); armR=(0,1.75+math.sin(t*6)*.15)
    elif pose=='lie': torso=1.45; bob=-.62; legL=(-1.4,0); legR=(-1.4,0); armL=(-2.6,.3); armR=(-2.6,.3)
    elif pose=='skate':
        legL=(.10+max(0,sw)*.45, -max(0,sw)*.28); legR=(.10+max(0,-sw)*.45, max(0,-sw)*.28)
        armL=(-sw*.6,.22); armR=(sw*.6,.22); torso=.17; bob=abs(math.cos(w))*.05; head=-.1
    elif pose=='idle': bob=math.sin(t*2+ph)*.012; armL=(math.sin(t+ph)*.05,.12)
    elif pose=='talk': armR=(-.9+math.sin(t*5)*.25,.25); head=math.sin(t*6)*.05
    elif pose=='point': armR=(-1.5,.05); torso=.08
    elif pose=='panic': armL=(-.3,2.5+math.sin(t*13)*.3); armR=(-.3,2.5-math.sin(t*13)*.3); bob=abs(math.sin(t*9))*.04
    elif pose=='pull': armL=(-1.35,.0); armR=(-1.35,.0); torso=-.28; legL=(-.35,0); legR=(.3,0)
    elif pose=='reach': armL=(-1.5,.1); armR=(-1.5,.1); torso=.3
    elif pose=='sit': legL=(1.5,0); legR=(1.5,0); armL=(-1.45,.15); armR=(-1.45,.15); bob=-.5
    elif pose=='kneel': legL=(1.35,0); legR=(1.35,0); armL=(-.7,.35); armR=(-.7,.35); torso=.3; bob=-.5
    elif pose=='cheer': armL=(0,2.7); armR=(0,2.7); bob=abs(math.sin(t*7+ph))*.12
    elif pose=='swim': torso=1.3; head=-.9; armL=(t*7+ph,.15); armR=(t*7+ph+3.14,.15); legL=(-1.35+math.sin(t*14)*.3,0); legR=(-1.35-math.sin(t*14)*.3,0)
    elif pose=='wave': armR=(0,2.5+math.sin(t*9)*.45); armL=(0,.12)
    Mb=ry(yaw)*s; T=(Mb.astype(np.float32),np.array((x,y+bob*s,z),np.float32))
    for side,(a,b) in ((-1,legL),(1,legR)):
        L=xf(*T,(side*.15,.86,0),rz(b*-1 if side<0 else -b)@rx(a))
        m.box(L,(.27,.72,.29),(0,-.36,0),c['legs'],.07)
        m.box(L,(.30,.2,.40),(0,-.72,-.04),DARK,.08)
        if c.get('shoes'): m.box(L,(.32,.07,.42),(0,-.81,-.04),WHITE,.03); continue
        m.box(L,(.035,.07,.56),(0,-.855,-.05),STEEL,.012)
        m.box(L,(.04,.06,.06),(0,-.80,-.2),STEEL,.01); m.box(L,(.04,.06,.06),(0,-.80,.1),STEEL,.01)
    B=xf(*T,(0,.86,0),rx(-torso+lean))
    m.box(B,(.62,.74,.38),(0,.37,0),c['coat'],.13)
    m.box(B,(.64,.11,.40),(0,.07,0),c['trim'],.05)
    m.box(B,(.05,.56,.02),(0,.40,-.195),c['trim'],.008)
    for side,(a,b) in ((-1,armL),(1,armR)):
        A=xf(*B,(side*.42,.66,0),rz(side*b)@rx(-a))
        m.box(A,(.23,.6,.25),(0,-.24,0),c['coat'],.1)
        m.box(A,(.25,.09,.27),(0,-.52,0),c['trim'],.04)
        m.box(A,(.19,.19,.2),(0,-.65,0),DARK,.08)
    if pack:
        m.box(B,(.46,.5,.24),(0,.36,.31),rgb(128,84,46),.1); m.box(B,(.36,.18,.07),(0,.25,.45),rgb(100,64,34),.03)
    if scarf:
        m.box(B,(.66,.13,.44),(0,.73,0),RED,.06)
        px,py,pz=.24,.74,.2
        for i in range(6):
            fl=math.sin(t*7+ph+i*.9)*.045*(i+1)/3
            move=1 if pose=='skate' else .25
            py-=.01+.085*(1-move); pz+=.15*move+.02; px+=fl*.4
            m.box(B,(.17,.1,.19),(px,py+fl,pz),RED,.04)
    Hd=xf(*B,(0,.77,0),ry(GAZE.get(who,0))@rx(torso*.8-lean*.5+head))
    m.box(Hd,(.56,.54,.52),(0,.29,0),SKIN,.17)
    f=-.262
    eh=.13 if mood=='scared' else (.035 if mood=='happy' else .095)
    if mood!='happy' and (t*.9+ph*.37)%2.7<.12: eh=.016   # blink
    for side in (-1,1):
        ex=side*.115
        m.box(Hd,(.11,eh,.02),(ex,.33,f),WHITE,.008,emis=0)
        m.box(Hd,(.062,min(eh,.085),.02),(ex+.008*side,.325,f-.008),DARK,.008)
        m.box(Hd,(.018,.018,.01),(ex+.022,.345,f-.02),WHITE,.004,emis=1)
        brow={'angry':.35,'scared':-.35,'sad':-.3,'smug':.2*side}.get(mood,0)
        m.box(Hd,(.14,.028,.02),(ex,.43+(.025 if mood=='scared' else 0),f),c['hair']*.6,.008,rz(side*brow))
    if mood=='scared': m.box(Hd,(.1,.11,.02),(0,.165,f),DARK,.008)
    elif mood=='happy': m.box(Hd,(.19,.075,.02),(0,.17,f),DARK,.008); m.box(Hd,(.15,.025,.02),(0,.19,f-.006),WHITE,.004)
    elif mood=='smug': m.box(Hd,(.16,.028,.02),(.02,.17,f),DARK,.008,rz(.2))
    elif mood=='sad':
        for side in (-1,1): m.box(Hd,(.09,.026,.02),(side*.04,.16,f),DARK,.008,rz(-side*.4))
    else: m.box(Hd,(.13,.028,.02),(0,.17,f),DARK,.008)
    if TALK.get(who,0)>.04: m.box(Hd,(.15,.03+.12*TALK[who],.035),(0,.165,f-.018),DARK,.012)
    for side in (-1,1): m.box(Hd,(.07,.035,.015),(side*.19,.23,f+.012),rgb(240,140,130),.006)
    hr=c['hair']
    m.box(Hd,(.62,.17,.58),(0,.56,.02),hr,.08); m.box(Hd,(.62,.42,.14),(0,.37,.24),hr,.06)
    for side in (-1,1): m.box(Hd,(.08,.3,.4),(side*.29,.42,.06),hr,.035)
    m.box(Hd,(.3,.09,.07),(-.11,.51,f-.01),hr,.03,rz(-.15))
    if c.get('band') is not None: m.box(Hd,(.65,.09,.6),(0,.5,.01),c['band'],.03)
    if c.get('cap') is not None: m.box(Hd,(.63,.2,.59),(0,.6,.02),c['cap'],.09); m.box(Hd,(.42,.05,.24),(0,.53,-.37),c['cap'],.02)
    if c.get('glasses'):
        for side in (-1,1):
            ex=side*.115
            for dx,dy,ww,hh in ((0,.085,.19,.022),(0,-.085,.19,.022),(-.085,0,.022,.19),(.085,0,.022,.19)): m.box(Hd,(ww,hh,.02),(ex+dx,.33+dy,f-.03),DARK,.008)
        m.box(Hd,(.06,.022,.02),(0,.36,f-.03),DARK,.008)
    if c.get('pony'): m.box(Hd,(.19,.46,.19),(0,.25,.39),hr,.09,rx(-.45+sw*.12))
    if c.get('beanie') is not None:
        m.box(Hd,(.64,.24,.6),(0,.61,.02),c['beanie'],.11); m.box(Hd,(.66,.09,.62),(0,.52,.02),c['beanie']*.75,.035); m.box(Hd,(.17,.17,.17),(0,.79,.02),WHITE,.084)
    if c.get('tophat'):
        m.box(Hd,(.84,.07,.8),(0,.58,.01),DARK,.03); m.box(Hd,(.52,.44,.5),(0,.82,.01),DARK,.07); m.box(Hd,(.545,.1,.525),(0,.66,.01),c['trim'],.03)
    if c.get('beard'):
        m.box(Hd,(.42,.22,.14),(0,.045,f+.03),WHITE*.93,.07); m.box(Hd,(.24,.05,.05),(0,.14,f-.02),WHITE,.022)

def rock(m,x,y,z,s=1.0,a=0):
    T=((ry(a)*s).astype(np.float32),np.array((x,y,z),np.float32))
    m.box(T,(.22,.17,.2),(0,0,0),rgb(108,112,124),.05,rz(.3)); m.box(T,(.13,.12,.14),(.07,.05,-.02),rgb(140,146,158),.035,rz(-.5))

# ---- scenery ----
rnd=random.Random(7)
MOUNTS=[(rnd.uniform(-60,60),rnd.uniform(42,75),rnd.uniform(5,13)) for _ in range(34)]
def mountains(m):
    for x,z,h in MOUNTS:
        base=h*.95; top=np.array((x,h,z),np.float32)
        pts=[np.array((x+math.cos(a)*base,0,z+math.sin(a)*base*.6),np.float32) for a in np.linspace(0,2*math.pi,8)]
        out=[]
        for i in range(7):
            a,b=pts[i],pts[i+1]; n=np.cross(top-a,b-a); n/=np.linalg.norm(n)
            if n[1]<0: n=-n
            sa,sb=a+(top-a)*.62, b+(top-b)*.62
            for tri,col in (((a,b,sb),rgb(62,84,128)),((a,sb,sa),rgb(62,84,128)),((sa,sb,top),rgb(214,228,248))):
                for p in tri: out.append(np.concatenate([p,n,col,[0]]))
        m.chunks.append(np.array(out,np.float32))
SHARDS=[(rnd.choice([-1,1])*rnd.uniform(5,14),rnd.uniform(0,60),rnd.uniform(.4,1.8),rnd.uniform(-.4,.4)) for _ in range(34)]
def shards(m,scroll):
    for x,z,h,a in SHARDS:
        zz=(z-scroll)%60-8
        m.box((I3,np.array((x,0,zz),np.float32)),(h*.45,h,h*.4),(0,h*.3,0),rgb(170,215,238),.05,rz(a)@ry(x))

LOOK={'day':dict(sun=(-.5,.75,-.45),sc=(.95,.9,.78),top=(.16,.42,.82),low=(.72,.86,.97),amb=(.48,.56,.70),fog=(.70,.82,.94),aur=0,stars=0),
      'dusk':dict(sun=(-.75,.38,-.3),sc=(1.05,.62,.36),top=(.17,.13,.40),low=(1.0,.56,.40),amb=(.46,.38,.56),fog=(.78,.52,.54),aur=0,stars=.25),
      'night':dict(sun=(-.4,.7,-.5),sc=(.50,.66,.95),top=(.008,.018,.07),low=(.07,.17,.32),amb=(.27,.34,.52),fog=(.07,.15,.29),aur=1,stars=1),
      'danger':dict(sun=(-.4,.6,-.55),sc=(.62,.68,.9),top=(.02,.01,.06),low=(.24,.11,.22),amb=(.30,.27,.44),fog=(.17,.09,.19),aur=.45,stars=.8)}

def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def lerp(a,b,k): return a+(b-a)*k

def camera(kind,tx,tz,s,u,t):
    k=ease(u)
    if kind=='face': return (tx+.55-.25*k,1.9*s,tz-3.5+.6*k),(tx,1.55*s,tz),2000
    if kind=='tight': return (tx-.3+.2*k,1.75*s,tz-2.5+.25*k),(tx,1.62*s,tz),2000
    if kind=='med': return (tx-1.6+1.0*k,2.0,tz-5.4+.5*k),(tx,1.15*s,tz),1900
    if kind=='low': return (tx+1.3-.7*k,.45,tz-4.6+.5*k),(tx,1.35*s,tz),1800
    if kind=='wide': return (tx-3+2*k,3.4,tz-11+1.2*k),(tx,1.2,tz+1),1900
    if kind=='drone': return (tx-6+3*k,9-2.5*k,tz-10),(tx,.5,tz+2),1800
    if kind=='side': return (tx+6,1.7,tz-2.5+2*k),(tx,1.15,tz),1800
    if kind=='behind': return (tx+.9,2.7,tz+5.5-.6*k),(tx-.2,1.0,tz-3),1700
    if kind=='top': return (tx+.4,5.2-1.2*k,tz-3.2),(tx,.4,tz),1800
    if kind=='duo': return (tx-.8+1.6*k,1.85,tz-6+.6*k),(tx,1.1,tz),1800

# ---- story ----
def K(coat,trim,legs,hair,s=1.0,**k): return dict(coat=rgb(*coat),trim=rgb(*trim),legs=rgb(*legs),hair=rgb(*hair),s=s,shoes=True,**k)
CAST.clear(); CAST.update(
 toby=K((112,200,60),(245,250,235),(50,70,120),(70,40,22),.78,glasses=True),
 brock=K((220,40,45),(255,255,255),(30,32,44),(245,205,80),1.2,band=rgb(255,255,255)),
 coach=K((40,90,180),(255,220,60),(45,45,55),(150,150,155),1.08,cap=rgb(30,40,70)),
 count=K((245,150,40),(255,255,255),(70,70,80),(40,25,18),.92,cap=rgb(245,245,245)),
 r1=K((220,40,45),(255,255,255),(30,32,44),(60,35,20),1.0), r2=K((220,40,45),(255,255,255),(30,32,44),(20,14,10),.95),
 b1=K((60,45,70),(255,190,30),(25,25,32),(20,14,10),1.18,band=rgb(255,190,30)), b2=K((60,45,70),(255,190,30),(25,25,32),(120,70,30),1.22), b3=K((60,45,70),(255,190,30),(25,25,32),(30,20,14),1.15))
def A(x,z,pose='idle',mood='ok',**k): return dict(at=(x,z),pose=pose,mood=mood,**k)
def S(who,line,actors,cam,**k): return dict(who=who,line=line,actors=actors,cam=cam,look='day',speed=0,**k)
L,R=1.5708,-1.5708   # facing -x / +x
def teams(dx=0,pose='tug',red='scared',bear='happy',**k):
    d=dict(brock=A(-1.4+dx,0,pose,red,yaw=R,x2=-1.4+dx+k.get('slide',0)),r1=A(-2.8+dx,0,pose,red,yaw=R,x2=-2.8+dx+k.get('slide',0)),r2=A(-4.1+dx,0,pose,red,yaw=R,x2=-4.1+dx+k.get('slide',0)),
           b1=A(1.4+dx,0,pose,bear,yaw=L,x2=1.4+dx+k.get('slide',0)),b2=A(2.8+dx,0,pose,bear,yaw=L,x2=2.8+dx+k.get('slide',0)),b3=A(4.1+dx,0,pose,bear,yaw=L,x2=4.1+dx+k.get('slide',0)))
    return d
ROPE=[('r2','b3')]
def tow(**k):   # toby strolling, everyone dragged behind him
    d=dict(toby=A(-3.6,0,'carry','happy',yaw=1.5708,x2=-5.2),r2=A(-1.6,0,'lie','scared',yaw=R,x2=-3.2),brock=A(.2,0,'lie','scared',yaw=R,x2=-1.4),b1=A(2.2,0,'lie','scared',yaw=R,x2=.6),b3=A(4.0,0,'lie','scared',yaw=R,x2=2.4))
    return d
SH=[
 S('n',"The strongest kid in my school said I was too weak for the tug of war team.",dict(brock=A(.75,0,'point','smug',yaw=.4),toby=A(-.7,0,'idle','sad',yaw=-.4)),('duo',(0,0)),fx='whoosh'),
 S('n',"So he put me in charge of the drinks.",dict(toby=A(0,0,'carry','sad')),('face','toby'),cups=True),
 S('n',"By the end of the match, he was begging me to let go.",dict(brock=A(0,0,'lie','scared',yaw=R)),('top','brock'),fx='boom',shake=True,rope=[((-3,.55),(3,.3))]),
 S('n',"This is Brock. Bro has a protein sponsor, a theme song,",dict(brock=A(0,0,'flex','smug'),r1=A(-2.4,2,'cheer','happy'),r2=A(2.4,2,'cheer','happy')),('low','brock'),fx='ding'),
 S('n',"and a guy whose entire job is counting his muscles.",dict(brock=A(.7,0,'flex','smug'),count=A(-.9,0,'point','happy',yaw=-.7)),('duo',(0,0))),
 S('count',"Seventeen. Eighteen. Yep, still eighteen.",dict(count=A(0,0,'talk','happy')),('face','count')),
 S('n',"We were one puller short for the final, so I asked if I could try.",dict(brock=A(.8,0,'idle','ok',yaw=.5),toby=A(-.7,0,'talk','happy',yaw=-.7)),('duo',(0,0))),
 S('brock',"You? You lost an arm wrestle to a juice box.",dict(brock=A(0,0,'talk','smug')),('low','brock')),
 S('toby',"It was a really big juice box!",dict(toby=A(0,0,'talk','angry')),('tight','toby'),fx='ding'),
 S('n',"And that's how I became drinks guy.",dict(toby=A(0,0,'carry','sad')),('med','toby'),cups=True),
 S('n',"Coach hands me twelve smoothies and goes,",dict(coach=A(.8,0,'reach','ok',yaw=.9),toby=A(-.7,0,'carry','scared',yaw=-.9)),('duo',(0,0)),cups=True),
 S('coach',"Whatever happens, do not spill Brock's.",dict(coach=A(0,0,'talk','angry')),('tight','coach')),
 S('n',"Final match. Us against the Iron Bears. Those kids eat bricks for breakfast.",dict(b1=A(0,0,'flex','angry'),b2=A(-1.7,.9,'flex','angry'),b3=A(1.7,.9,'flex','angry')),('low','b1'),fx='boom'),
 S('brock',"Hey, Tiny. Try not to pull a muscle.",dict(brock=A(0,0,'talk','smug')),('face','brock')),
 S('n',"Whistle blows. And we are getting destroyed.",teams(slide=1.0),('wide',(0,0)),rope=ROPE,fx='whistle'),
 S('n',"Brock's sliding. His shoes are smoking.",teams(slide=.8),('med','brock'),rope=ROPE,dust=True),
 S('n',"The muscle counter is crying.",dict(count=A(0,0,'panic','sad')),('face','count')),
 S('n',"Meanwhile, the end of the rope snags on my backpack.",dict(toby=A(0,0,'carry','happy',yaw=1.5708,pack=1)),('side','toby'),cups=True,rope=[('toby',(5,.35))],fx='ding'),
 S('n',"I don't notice. I've got smoothies.",dict(toby=A(0,0,'carry','happy',pack=1)),('tight','toby'),cups=True),
 S('n',"Brock's is getting warm, so I go to find some ice.",dict(toby=A(0,0,'carry','happy',yaw=1.5708,pack=1,x2=-2.5)),('med','toby'),cups=True,rope=[('toby',(5,.35))]),
 S('n',"Suddenly, the Iron Bears start screaming.",teams(slide=-1.4,red='scared',bear='scared'),('med','b1'),rope=ROPE,dust=True,shake=True,fx='whoosh'),
 S('n',"All of them go flying across the line. The crowd loses it.",dict(b1=A(2.5,0,'lie','scared',yaw=L,x2=-.5),b2=A(4,.4,'lie','scared',yaw=L,x2=1),b3=A(5.5,-.3,'lie','scared',yaw=L,x2=2.5)),('wide',(0,0)),fx='cheer',shake=True,confetti=True),
 S('n',"Brock's flexing. He's kissing his own arm. He's signing a baby.",dict(brock=A(0,0,'flex','happy'),r1=A(-2.3,1.2,'cheer','happy'),r2=A(2.3,1.4,'cheer','happy')),('low','brock'),confetti=True),
 S('n',"Except Coach is watching the replay.",dict(coach=A(0,0,'idle','scared')),('face','coach')),
 S('coach',"If Brock is lying face down in the mud... who on earth is pulling?",dict(brock=A(0,0,'lie','scared',yaw=R),b1=A(2.4,.6,'lie','scared',yaw=R)),('med','brock'),replay=True,rope=[((-6,.4),(4,.3))]),
 S('n',"Zoom out a little more.",tow(),('med','brock'),replay=True,rope=[('toby','b3')],fx='whoosh'),
 S('n',"There's me. Walking to the snack bar.",tow(),('med','toby'),replay=True,rope=[('toby','b3')],cups=True,fx='boom'),
 S('n',"Twelve smoothies. Not one drop spilled. Towing two whole teams.",tow(),('wide',(-1.5,0)),replay=True,rope=[('toby','b3')],cups=True,dust=True),
 S('n',"Yeah. Our team too.",tow(),('top','brock'),replay=True,rope=[('toby','b3')]),
 S('brock',"Tiny. Please. Let go of the rope.",dict(brock=A(0,0,'lie','sad',yaw=0)),('top','brock'),rope=[((-6,.4),(4,.3))]),
 S('n',"Coach made me captain. I only had one condition.",dict(coach=A(-.9,0,'point','happy',yaw=-.5),toby=A(.8,0,'cheer','happy')),('duo',(0,0)),confetti=True,fx='cheer'),
 S('toby',"Hey Brock. Don't spill my smoothie.",dict(toby=A(-.7,0,'point','smug',yaw=-.6),brock=A(.9,0,'carry','sad',yaw=.6)),('duo',(0,0)),cups='brock',fx='ding',hold=1.4),
]
# name: (voice blend, speed, caption colour, pitch, effects)
_P='highpass=f=80,acompressor=threshold=0.1:ratio=3:attack=5:release=120:makeup=2.2'
VOICES={'n':({'am_puck':.6,'am_michael':.4},1.17,(1,1,1),1.02,_P),
 'toby':({'am_puck':1.0},1.15,(1,1,1),1.12,_P),
 'brock':({'am_fenrir':1.0},1.05,(1,1,1),.92,_P+',bass=g=5:f=150'),
 'coach':({'am_onyx':1.0},1.04,(1,1,1),.96,_P),
 'count':({'am_eric':1.0},1.12,(1,1,1),1.07,_P)}
SLOW=('If Brock',); FAST=()

# ---- stadium (built once) ----
def _cube():
    out=[]
    for ax in range(3):
        for sg in (-1,1):
            a,b=[i for i in range(3) if i!=ax]
            q=[]
            for u,v in ((-1,-1),(1,-1),(1,1),(-1,1)):
                p=[0,0,0];n=[0,0,0];p[ax]=sg*.5;p[a]=u*.5;p[b]=v*.5;n[ax]=sg;q.append(p+n)
            out+=[q[0],q[1],q[2],q[0],q[2],q[3]]
    return np.array(out,np.float32)
CUBE=_cube()
def cube(lst,size,pos,col,emis=0):
    a=np.empty((36,10),np.float32);a[:,:3]=CUBE[:,:3]*size+pos;a[:,3:6]=CUBE[:,3:];a[:,6:9]=col;a[:,9]=emis;lst.append(a)
def _stadium():
    o=[];r=random.Random(11)
    cols=[rgb(230,70,60),rgb(60,120,220),rgb(250,200,50),rgb(90,190,90),rgb(240,240,240),rgb(170,90,200),rgb(250,140,40)]
    for row in range(8):
        z=11+row*1.25;y=.7+row*.75
        cube(o,(70,y,1.25),(0,y/2,z),rgb(190,196,210) if row%2 else rgb(170,176,192))
        x=-30.0
        while x<30:
            c=r.choice(cols);h=r.uniform(-.08,.12)
            cube(o,(.46,.62,.3),(x,y+.31+h,z-.2),c);cube(o,(.36,.34,.32),(x,y+.8+h,z-.2),rgb(242,194,150));cube(o,(.4,.12,.36),(x,y+1.0+h,z-.2),r.choice(cols)*.5)
            x+=r.uniform(.65,.95)
    cube(o,(70,1.0,.2),(0,.5,9.6),rgb(30,60,140))
    for i in range(-6,7): cube(o,(3.2,.5,.05),(i*4.6,.55,9.47),cols[i%7],1)
    for x in (-13,13):
        cube(o,(.35,13,.35),(x,6.5,21),rgb(120,126,140));cube(o,(3.4,1.6,.4),(x,13.4,21),rgb(255,250,220),1)
    cube(o,(9,4,.4),(0,10,22),rgb(25,30,50));cube(o,(8.2,3.2,.1),(0,10,21.7),rgb(255,200,40),1)
    return np.concatenate(o)
STADIUM=_stadium()
def mountains(m): m.chunks.append(STADIUM)
def shards(m,scroll): pass
LOOK={'day':dict(sun=(-.45,.8,-.42),sc=(1.0,.94,.82),top=(.10,.45,.95),low=(.70,.88,1.0),amb=(.55,.60,.70),fog=(.72,.85,.98),aur=0,stars=0)}

def rope(m,a,b,t):
    a=np.array(a,float);b=np.array(b,float)
    for i in range(30):
        k0,k1=i/30,(i+1)/30
        p=a+(b-a)*(k0+k1)/2; p[1]-=math.sin((k0+k1)/2*math.pi)*.12
        d=b-a; ln=float(np.linalg.norm(d))
        m.box((I3,p.astype(np.float32)),(ln/30+.03,.11,.11),(0,0,0),rgb(214,170,96) if i%2 else rgb(186,142,76),.04,ry(-math.atan2(d[2],d[0]))@rz(math.asin(d[1]/ln)))

def smoothies(m,x,z,yaw,s,t):
    T=(ry(yaw).astype(np.float32),np.array((x,0,z),np.float32))
    y0=1.22*s
    m.box(T,(1.0,.06,.5),(0,y0,-.62*s),rgb(150,100,60),.02)
    cols=[rgb(255,90,140),rgb(255,190,40),rgb(120,220,80),rgb(150,110,255)]
    for r_ in range(3):
        for i in range(4):
            if r_==2 and i>1: continue
            px=-.36+i*.24+(r_%2)*.04; py=y0+.14+r_*.24; wob=math.sin(t*7+i+r_)*.012*r_
            m.box(T,(.16,.2,.16),(px+wob,py,-.62*s),cols[(i+r_)%4],.05); m.box(T,(.18,.04,.18),(px+wob,py+.11,-.62*s),WHITE,.015); m.box(T,(.022,.14,.022),(px+wob+.03,py+.18,-.62*s),RED,.008)

def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def lerp(a,b,k): return a+(b-a)*k

def camera(kind,tx,tz,s,u,t):
    k=ease(u); snap=1-.14*(1-ease(u*9))
    if kind=='face': e,a,f=(tx+.5-.2*k,1.85*s,tz-3.5+.4*k),(tx,1.55*s,tz),2000
    elif kind=='tight': e,a,f=(tx-.25,1.7*s,tz-2.7+.3*k),(tx,1.6*s,tz),2000
    elif kind=='med': e,a,f=(tx-1.3+.8*k,2.1,tz-6+.5*k),(tx,1.1*s,tz),1900
    elif kind=='low': e,a,f=(tx+1.1-.6*k,.5,tz-4.8+.5*k),(tx,1.35*s,tz),1800
    elif kind=='wide': e,a,f=(tx-2+1.6*k,4.2,tz-13.5+1.2*k),(tx,.9,tz+1),1800
    elif kind=='side': e,a,f=(tx+.6-1.2*k,1.8,tz-5.6),(tx,1.1,tz),1800
    elif kind=='top': e,a,f=(tx+.6,5.4-1.0*k,tz-4.2),(tx,.35,tz),1800
    else: e,a,f=(tx-.6+1.2*k,1.9,tz-6.4+.5*k),(tx,1.15,tz),1800
    return e,a,f*(1.08-.08*ease(u*8))

def build(sh,u,t,dur):
    m=Mesh(); pos={}; parts=[]
    for name,a in sh['actors'].items():
        x,z=a['at']; k=ease(u)
        if 'x2' in a: x=lerp(x,a['x2'],u)
        pose=a['pose']; yaw=a.get('yaw',0)
        pos[name]=(x,z)
        character(m,name,x,z,t,pose,a['mood'],yaw,0,len(name)*1.9,False,a.get('pack',0))
        if sh.get('cups') and (name=='toby' and sh['cups'] is True or name==sh['cups']): smoothies(m,x,z,yaw,CAST[name]['s'],t)
        if sh.get('dust') and pose in('tug','lie','carry'):
            for i in range(14):
                r=random.Random(i+len(name)*31+ord(name[0])); q=(t*1.6+r.random())%1
                parts.append((x+r.uniform(-.5,.7),.05+q*.5,z+r.uniform(-.4,.4),.03+.08*q,.72,.6,.42,.55*(1-q)))
    mountains(m)
    def end(e,other):
        if isinstance(e,str):
            x,z=pos[e]; a=sh['actors'][e]
            if a['pose']=='lie': return (x,.3,z)
            if e=='toby': return (x+(.35 if a.get('yaw',0)>0 else 0),.95,z+.02)
            return (x,.93*CAST[e]['s'],z-.02)
        return (e[0],e[1],0)
    for e0,e1 in sh.get('rope',[]): rope(m,end(e0,e1),end(e1,e0),t)
    if sh.get('confetti'):
        cols=[(1,.3,.3),(.3,.6,1),(1,.85,.2),(.4,1,.4),(1,.5,.9)]
        for i in range(260):
            r=random.Random(i); c=cols[i%5]
            parts.append((r.uniform(-6,6)+math.sin(t*3+i)*.2,(r.uniform(0,7)-t*r.uniform(1,2))%7,r.uniform(-3,7),.035,*c,1))
    return m,pos,parts,0.0

def frame_render(sh,u,t,dur,buf):
    m,pos,parts,scroll=build(sh,u,t,dur)
    kind,tg=sh['cam']
    if isinstance(tg,str): tx,tz=pos[tg]; s=CAST[tg]['s']; 
    else: (tx,tz),s=tg,1
    if isinstance(tg,str) and sh['actors'][tg]['pose']=='lie': s=.4; tx-=.5 if sh['actors'][tg].get('yaw',0)<0 else 0
    eye,at,foc=camera(kind,tx,tz,s,u,t)
    lk=LOOK['day']; r=random.Random(int(t*FPS))
    shk=.09*max(0,1-u*1.8) if sh.get('shake') else 0
    eye=(eye[0]+r.uniform(-shk,shk),max(.3,eye[1]+r.uniform(-shk,shk)),eye[2])
    P=np.array([*eye,*at,foc,*lk['sun'],*lk['sc'],*lk['top'],*lk['low'],*lk['amb'],*lk['fog'],0,t,0,0,0,0,0,0,lk['aur'],lk['stars'],.22,math.dist(eye,at),0,0,3],np.float32)
    v=m.data(); pa=np.array(parts if parts else [(0,-9,0,.01,0,0,0,0)],np.float32)
    fp=lambda a:a.ctypes.data_as(ctypes.c_void_p)
    P=np.concatenate([P[:40],np.zeros(2,np.float32)]).astype(np.float32); lib.render(fp(P),fp(v),len(v)//3,fp(pa),len(pa),fp(buf))

def captions(surf,sh,k,seg):
    now=k/FPS; line,a0,a1=seg[0]
    for l,x,y in seg:
        if now>=float(x): line,a0,a1=l,x,y
    a0,a1=float(a0),float(a1); words=str(line).split(); chunks=[];cur=[]
    for w in words:
        cur.append(w)
        if len(cur)==2 or w[-1] in '.?!,' or len(w)>6: chunks.append(cur);cur=[]
    if cur: chunks.append(cur)
    tot=sum(len(w)+2 for w in words); acc=0; pick=chunks[-1]; start=a0
    for ch in chunks:
        L=sum(len(w)+2 for w in ch)
        if min(1,max(0,now-a0)/(a1-a0))*tot<=acc+L: pick=ch; start=a0+acc/tot*(a1-a0); break
        acc+=L
    c=cairo.Context(surf); txt=' '.join(pick).upper()
    pop=1+.18*(1-ease((now-start)/.12))
    c.select_font_face("Poppins",0,1); size=108; c.set_font_size(size); e=c.text_extents(txt)
    if e[2]>860: size*=860/e[2]
    c.set_font_size(size*pop); e=c.text_extents(txt)
    c.set_line_join(1); c.move_to(W/2-e[2]/2-e[0],1520); c.text_path(txt); c.set_source_rgb(0,0,0); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(*VOICES[sh['who']][2]); c.fill()
    if sh.get('replay'):
        c.set_source_rgb(1,.12,.12)
        if int(now*2.5)%2==0: c.arc(90,150,22,0,7); c.fill()
        c.set_source_rgb(1,1,1); c.set_font_size(52); c.move_to(130,170); c.show_text("REPLAY")
        c.set_line_width(8)
        for x,y,dx,dy in ((50,90,1,1),(1030,90,-1,1),(50,1830,1,-1),(1030,1830,-1,-1)):
            c.move_to(x+dx*90,y); c.line_to(x,y); c.line_to(x,y+dy*90); c.stroke()
    for key,yy,col in (('sign',330,(1,.2,.2)),('next',420,(1,.85,.2))):
        if sh.get(key):
            c.set_font_size(92); e=c.text_extents(sh[key]); c.move_to(W/2-e[2]/2-e[0],yy); c.text_path(sh[key]); c.set_source_rgb(0,0,0); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
    surf.flush()

CAST['finch']=K((150,60,130),(240,225,245),(60,50,70),(120,90,80),1.1,glasses=True)
VOICES['finch']=({'bf_emma':1.0},1.0,(1,1,1),.96,_P)
SH+=[
 S('n',"Then our principal walks onto the field with a sign.",dict(finch=A(.6,0,'walk','smug',x2=0)),('low','finch'),fx='boom',sign="FIELD FOR SALE"),
 S('finch',"Enjoy it. On Friday, this becomes a car park.",dict(finch=A(0,0,'talk','smug')),('face','finch'),sign="FIELD FOR SALE"),
 S('n',"Unless we win the Golden Games.",dict(toby=A(-.7,0,'idle','scared',yaw=-.3),brock=A(.8,0,'idle','scared',yaw=.3)),('duo',(0,0)),fx='whistle',next="PART 2 TOMORROW",hold=1.6),
]
exec(open('sh.py').read())
def say(tts,sh):
    blend,sp,_,pitch,fx=VOICES[sh['who']]; line=sh['line']
    slow=line.startswith(SLOW); fast=line.startswith(FAST)
    sp*=.87 if slow else 1.14 if fast else 1
    key='tts/'+hashlib.md5(f"{blend}{sp}{pitch}{fx}{line}".encode()).hexdigest()+'.npz'
    if os.path.exists(key): z=np.load(key); return z['a'],z['seg']
    tts=tts[0]
    style=sum(tts.get_voice_style(n)*w for n,w in blend.items())
    out=[];seg=[];t=0
    for part in re.split(r'(?<=[.!?])\s+',line):
        a,_=tts.create(part,voice=style,speed=sp/pitch,lang='en-gb' if 'bm_george' in blend else 'en-us')
        raw=subprocess.run(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'asetrate={int(SR*pitch)},aresample={SR},{fx}','-f','f32le','-'],
              input=a.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
        a=np.frombuffer(raw,np.float32).copy()
        seg.append((part,t,t+len(a)/SR))
        gap=np.zeros(int(SR*(.55 if slow else .1 if fast else .26)),np.float32)
        out+=[a,gap]; t+=(len(a)+len(gap))/SR
    a=np.concatenate(out[:-1]); seg=np.array([(x,str(y),str(z)) for x,y,z in seg])
    np.savez(key,a=a,seg=seg); return a,seg

def main(mode):
    from kokoro_onnx import Kokoro
    class Lazy:
        def __getitem__(s,i):
            if not hasattr(s,'k'): s.k=Kokoro('../kokoro-v1.0.onnx','../voices-v1.0.bin')
            return s.k
    tts=Lazy(); audio=[]; frames=[]; os.makedirs('tts',exist_ok=True)
    for sh in SH:
        a,seg=say(tts,sh)
        slow=sh['line'].startswith(SLOW)
        n=math.ceil((len(a)/SR+sh.get('hold',.55 if slow else .25))*FPS); frames.append(n); audio.append((seg,np.pad(a,(0,n*SR//FPS-len(a)))))
    starts=np.cumsum([0]+frames)/FPS
    pass
    print('seconds',starts[-1],flush=True)
    buf=np.zeros((H,W,4),np.uint8)
    surf=cairo.ImageSurface.create_for_data(memoryview(buf.reshape(-1)),cairo.FORMAT_ARGB32,W,H)
    def fr(i,k):
        frame_render(SH[i],k/max(1,frames[i]-1),starts[i]+k/FPS,frames[i]/FPS,buf); surf.mark_dirty(); captions(surf,SH[i],k,audio[i][0])
    if mode[0]=='still':
        for i in map(int,mode[1:]): fr(i,int(frames[i]*.65)); surf.write_to_png(f's{i:02}.png')
        return
    if mode[0]=='shot':
        os.makedirs('shots',exist_ok=True); i=int(mode[1]); out=f'shots/{i:02}.mp4'
        if os.path.exists(out): return
        q=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','1',f'shots/tmp{i:02}.mp4'],stdin=subprocess.PIPE)
        for k in range(frames[i]): fr(i,k); q.stdin.write(buf.tobytes())
        q.stdin.close(); assert q.wait()==0; os.replace(f'shots/tmp{i:02}.mp4',out); return
    if mode[0]=='count': print(len(SH)); return
    # audio
    voice=np.concatenate([a[1] for a in audio]).astype(np.float32); N=len(voice); mix=np.zeros(N,np.float32); rng=np.random.default_rng(3); tt=np.arange(N)/SR
    wind=np.convolve(rng.standard_normal(N),np.ones(25)/25,'same'); mix+=(wind*.02).astype(np.float32)
    bar=int(1.875*SR); roots=[65.4,87.3,98,65.4]
    for b in range(N//bar+1):
        a0=b*bar; n=min(bar,N-a0)
        if n<=0: break
        x=np.arange(n)/SR; env=np.minimum(1,np.minimum(x*2.5,(n/SR-x)*2.5)); r=roots[b%4]
        bt=x%.46875; off=(x+.234)%.46875
        bass=np.sign(np.sin(2*np.pi*r*x))*np.exp(-bt*7)
        stab=sum(np.sin(2*np.pi*r*q*x) for q in (4,5.04,5.99))*np.exp(-off*14)
        lead=np.sin(2*np.pi*r*8*np.array([1,1.26,1.5,2])[(x/.234).astype(int)%4]*x)*np.exp(-(x%.234)*16)
        kick=np.sin(2*np.pi*(55+90*np.exp(-bt*40))*bt)*np.exp(-bt*14)
        hat=rng.standard_normal(n)*np.exp(-off*60)
        mix[a0:a0+n]+=((bass*.022+stab*.012+lead*.016+kick*.09+hat*.012)*env).astype(np.float32)
    def put(at,sig,amp):
        a0=int(at*SR); n=min(len(sig),N-a0)
        if n>0: mix[a0:a0+n]+=(sig[:n]*amp).astype(np.float32)
    x=np.arange(int(1.1*SR))/SR
    crackle=rng.standard_normal(len(x))*(rng.random(len(x))<.08)*np.exp(-x*5)*2.5
    boom=crackle+rng.standard_normal(len(x))*np.exp(-x*22)*.5+np.sin(2*np.pi*(60-18*x)*x)*np.exp(-x*3.5)
    ding=(np.sin(2*np.pi*1318*x)+np.sin(2*np.pi*1976*x))*np.exp(-x*5)*.4
    woosh=np.convolve(rng.standard_normal(len(x)),np.ones(10)/10,'same')*np.clip(np.sin(np.pi*x/1.1),0,1)**3*2
    y=np.arange(int(.9*SR))/SR
    whistle=np.sin(2*np.pi*2600*y+3*np.sin(2*np.pi*28*y))*np.minimum(1,y*40)*np.exp(-y*2.5)*.5
    z=np.arange(int(2.6*SR))/SR
    crowd=np.convolve(rng.standard_normal(len(z)),np.ones(9)/9,'same')*np.minimum(1,z*4)*np.exp(-z*1.1)*(1+.4*np.sin(z*23))*2
    squeak=np.sin(2*np.pi*(900+2500*y[:int(.14*SR)])*y[:int(.14*SR)])*np.sin(np.pi*y[:int(.14*SR)]/.14)
    for i,sh in enumerate(SH):
        f=sh.get('fx')
        v=np.arange(int(2.0*SR))/SR
        if f=='bell':
            for d in (0,.45,.9): put(starts[i]+d,sum(np.sin(2*np.pi*q*v) for q in (523,1311,1762))*np.exp(-v*3),.07)
        if f=='rumble': put(starts[i],np.convolve(rng.standard_normal(len(v)),np.ones(60)/60,'same')*np.sin(np.pi*v/2)*5+np.sin(2*np.pi*38*v)*np.exp(-v),.2)
        if f=='buzz': put(starts[i],np.sign(np.sin(2*np.pi*120*v))*(1+np.sin(2*np.pi*31*v))*np.exp(-v*1.2),.05)
        if f=='boom': put(starts[i],boom,.3)
        if f=='ding': put(starts[i],ding,.2)
        if f=='whoosh': put(starts[i],woosh,.35)
        if f=='whistle': put(starts[i],whistle,.3)
        if f=='cheer' or sh.get('confetti'): put(starts[i],crowd,.22)
        put(starts[i],woosh[::4],.06)
        if sh.get('dust'):
            for j in np.arange(.1,frames[i]/FPS-.2,.33): put(starts[i]+j,squeak,.05)
    env=np.convolve(np.abs(voice),np.ones(2400)/2400,'same'); duck=1-.45*np.clip(env*14,0,1)
    mix=(voice*1.05+mix*duck).astype(np.float32)
    mix=np.tanh(mix*1.1)*.92; sf.write('audio.wav',mix,SR)

if __name__=='__main__': main(sys.argv[1:])
