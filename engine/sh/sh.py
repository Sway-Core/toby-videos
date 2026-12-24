# night town
LOOK['day']=dict(sun=(.35,.62,-.7),sc=(.62,.74,1.08),top=(.02,.02,.10),low=(.30,.14,.50),amb=(.36,.36,.60),fog=(.14,.09,.28),aur=.35,stars=1)
def _town():
    o=[];r=random.Random(5)
    x=-34.0
    while x<34:
        w=r.uniform(2.6,4.2);h=r.uniform(2.4,6.5);z=r.uniform(15,18)
        col=r.choice([rgb(70,60,110),rgb(55,70,120),rgb(95,60,100),rgb(60,80,95)])
        cube(o,(w,h,2),(x+w/2,h/2,z),col); cube(o,(w+.3,.35,2.3),(x+w/2,h+.17,z),col*.55)
        for wy in np.arange(1.0,h-.5,1.3):
            for wx in np.arange(.6,w-.4,1.0):
                if r.random()<.62: cube(o,(.45,.6,.05),(x+wx,wy,z-1.02),rgb(255,205,95),1)
        x+=w+r.uniform(.2,.9)
    cube(o,(2.6,11,2.4),(-4.2,5.5,13.5),rgb(105,90,135)); cube(o,(3.1,.5,2.9),(-4.2,11.2,13.5),rgb(60,45,90)); cube(o,(1.7,1.4,1.6),(-4.2,12,13.5),rgb(60,45,90))
    cube(o,(1.9,1.9,.1),(-4.2,9,12.25),rgb(255,245,200),1); cube(o,(.1,.8,.06),(-4.2,9.35,12.17),DARK); cube(o,(.07,.6,.06),(-4.2,9.25,12.16),DARK)
    for lx in (-3.4,3.4):
        cube(o,(.14,3.0,.14),(lx,1.5,3.2),rgb(40,38,60)); cube(o,(.42,.4,.42),(lx,3.1,3.2),rgb(255,215,120),1); cube(o,(.55,.1,.55),(lx,3.36,3.2),rgb(40,38,60))
    for gx in (-2.6,2.6): cube(o,(.14,2.4,.14),(gx,1.2,10),rgb(220,220,235))
    cube(o,(5.34,.14,.14),(0,2.4,10),rgb(220,220,235))
    for i in range(-20,21): cube(o,(.12,.9,.1),(i*.8,.45,12),rgb(120,100,110))
    cube(o,(33,.1,.08),(0,.7,12),rgb(120,100,110))
    return np.concatenate(o)
STADIUM=_town()
CAST['pip']=K((250,185,35),(70,40,110),(60,60,90),(235,110,40),.84,cap=rgb(150,70,200))
CAST['tiny']=K((0,0,0),(0,0,0),(0,0,0),(0,0,0),.42)
CAST['shade']=K((0,0,0),(0,0,0),(0,0,0),(0,0,0),.8,glasses=True)
CAST['bshade']=K((0,0,0),(0,0,0),(0,0,0),(0,0,0),1.2)
CAST['dragon']=K((0,0,0),(0,0,0),(0,0,0),(0,0,0),1.6)
SHADE=rgb(62,26,112); GLOW=rgb(120,245,255)
_P2=_P
VOICES.update(toby=({'am_puck':1.0},1.2,(.55,1,.45),1.1,_P), n=({'am_puck':1.0},1.2,(1,1,1),1.07,_P),
 brock=({'am_fenrir':1.0},1.12,(1,.45,.4),.92,_P+',bass=g=5:f=150'), pip=({'am_liam':1.0},1.24,(1,.86,.2),1.22,_P),
 finch=({'bf_emma':1.0},1.05,(1,.55,.95),.95,_P), shade=({'am_onyx':1.0},.9,(.5,.95,1),.78,_P+',aecho=0.8:0.8:90|170:0.45|0.3'))

def shadow_body(m,name,x,z,yaw,y,s,pose,t):
    tm=Mesh(); old=CAST[name]['s']; CAST[name]['s']=s
    character(tm,name,x,z,t,pose,'ok',yaw,y,1.3,False,0); CAST[name]['s']=old
    for a in tm.chunks: a[:,6:9]=SHADE; a[:,9]=0
    m.chunks+=tm.chunks
    T=((ry(yaw)*s).astype(np.float32),np.array((x,y,z),np.float32))
    for sx in (-.12,.12):
        m.box(T,(.11,.075,.03),(sx,1.97,-.285),GLOW,.015,emis=1)
        if CAST[name].get('glasses'):
            for dx,dy,ww,hh in ((0,.09,.2,.022),(0,-.09,.2,.022),(-.09,0,.022,.2),(.09,0,.022,.2)): m.box(T,(ww,hh,.02),(sx+dx,1.97+dy,-.30),GLOW,.008,emis=1)

def dragon(m,x,z,y,s,t):
    T=((I3*s).astype(np.float32),np.array((x,y,z),np.float32))
    b=lambda size,pos,rot=I3,col=SHADE,r=.18,e=0: m.box(T,size,pos,col,r,rot,emis=e)
    b((1.2,1.0,1.5),(0,.95,.1))
    for sx in (-.45,.45):
        for sz in (-.4,.6): b((.34,.75,.36),(sx,.37,sz)); b((.4,.14,.5),(sx,.07,sz-.08))
    b((.5,.7,.5),(0,1.55,-.55),rx(-.5)); b((.42,.6,.42),(0,2.0,-.8),rx(-.3))
    b((.85,.62,.8),(0,2.4,-1.05)); b((.6,.3,.6),(0,2.28,-1.55))
    for sx in (-.26,.26):
        b((.13,.5,.13),(sx,2.85,-.85),rx(.5)@rz(-sx),rgb(190,150,255),.05)
        b((.16,.1,.05),(sx*.85,2.5,-1.47),I3,rgb(255,215,60),.02,1)
    for i in range(5): b((.09,.05,.09),(-.2+i*.1,2.13,-1.84),I3,WHITE,.02)
    fl=math.sin(t*5)*.35
    for side in (-1,1):
        R=rz(side*(.45+fl))
        for i,(w,d,off) in enumerate(((.8,1.0,.9),(.75,.75,1.6),(.6,.45,2.2))):
            p=R@np.array((side*off,0,0),np.float32)
            b((w,.08,d),(float(p[0]),1.35+float(p[1]),.2+i*.08),R,rgb(100,45,165),.03)
    for i in range(7): b((.5-i*.06,.45-i*.05,.42),(math.sin(t*2.5+i*.6)*.09*i,.9-i*.09,1.0+i*.34),I3)

_cam=camera
def camera(kind,tx,tz,s,u,t):
    k=ease(u)
    if kind=='big': return (tx+1.8-1.0*k,1.0,tz-9+.8*k),(tx,2.3,tz),1800
    if kind=='small': return (tx+.5-.3*k,1.1,tz-2.9+.4*k),(tx,.42,tz),1900
    if kind=='clock': return (-2.5+.8*k,2.0,-4+2.5*k),(-4.2,7.6,13),1800+500*k
    if kind=='giant': return (tx+1.2-.6*k,.7,tz-13+1.5*k),(tx,3.4,tz),1800
    if kind=='town': return (-3+2*k,5.5-1.2*k,-13+2*k),(0,2.6,6),1700
    return _cam(kind,tx,tz,s,u,t)

def prop(m,kind,T,t):
    if kind=='clippers': m.box(T,(.14,.32,.14),(.42,.95,-.5),rgb(205,215,235),.05); m.box(T,(.17,.07,.12),(.42,1.14,-.5),WHITE,.02); m.box(T,(.04,.05,.02),(.42,1.0,-.58),rgb(80,255,120),.01,emis=1)
    if kind=='shovel': m.box(T,(.07,1.3,.07),(.5,.75,-.45),rgb(150,100,60),.02,rz(.15)); m.box(T,(.34,.4,.07),(.6,.12,-.45),STEEL,.04,rz(.15))
    if kind=='keys':
        for dy in (0,-.12): m.box(T,(.2,.09,.05),(.55,.9+dy,-.45),rgb(255,215,60),.03,rz(dy*4),emis=1)

def build(sh,u,t,dur):
    m=Mesh(); pos={}; parts=[]
    for name,a in sh['actors'].items():
        x,z=a['at']; k=ease(u)
        if 'x2' in a: x=lerp(x,a['x2'],u)
        if 'z2' in a: z=lerp(z,a['z2'],u)
        pose=a['pose']; yaw=a.get('yaw',0); y=a.get('y',0); s=a.get('s',CAST[name]['s'])
        if 's2' in a: s=lerp(a.get('s',CAST[name]['s']),a['s2'],ease(u*1.3))
        if 'y2' in a: y=lerp(y,a['y2'],ease(u))+math.sin(math.pi*u)*a.get('hop',0)
        pos[name]=(x,z)
        if name=='dragon': dragon(m,x,z,y,s,t)
        elif name in('tiny','shade','bshade'): shadow_body(m,name,x,z,yaw,y,s,pose,t)
        else: character(m,name,x,z,t,pose,a['mood'],yaw,y,len(name)*1.9,False,0)
        if a.get('prop'): prop(m,a['prop'],((ry(yaw)*s).astype(np.float32),np.array((x,y,z),np.float32)),t)
        if name in('tiny','shade','bshade','dragon'):
            rad=(1.3 if name=='dragon' else .55)*s
            for i in range(70):
                r=random.Random(i*7+len(name)); q=(t*.45+r.random())%1; an=r.uniform(0,6.28)
                parts.append((x+math.cos(an)*rad*r.uniform(.7,1.3),y+q*2.4*s,z+math.sin(an)*rad*.6,.012+.022*(1-q),.72,.4,1,.8*(1-q)))
    mountains(m)
    if sh.get('hole'):
        hx,hz=sh['hole']; T=(I3,np.array((hx,0,hz),np.float32))
        m.box(T,(1.5,.03,1.3),(0,.015,0),rgb(10,5,18),.4)
        for i in range(12):
            an=i*.524; m.box(T,(.34,.2,.34),(math.cos(an)*.85,.08,math.sin(an)*.75),rgb(125,80,55),.12,ry(an))
        if sh.get('beam'):
            for i in range(160):
                r=random.Random(i); q=(t*.8+r.random())%1
                parts.append((hx+r.uniform(-.55,.55),q*4.5,hz+r.uniform(-.4,.4),.02+.03*(1-q),.75,.45,1,1-q))
    if sh.get('dirt'):
        for i in range(60):
            r=random.Random(i); q=(t*1.4+r.random())%1; an=r.uniform(0,6.28)
            hx,hz=sh['dirt']; parts.append((hx+math.cos(an)*q*2,math.sin(q*3.14)*r.uniform(.3,1.6),hz+math.sin(an)*q*1.4,.05,.45,.28,.18,1))
    return m,pos,parts,0.0

def Sd(x,z,pose='idle',**k): return A(x,z,pose,'ok',**k)
SH=[]
def L_(who,line,actors,cam,**k):
    k.setdefault('hold',.12); SH.append(S(who,line,actors,cam,**k))
brock=lambda x=0,z=0,pose='talk',mood='smug',**k: A(x,z,pose,mood,**k)
toby=brock; pip=brock
L_('n',"In my town, on your thirteenth birthday, your shadow wakes up.",dict(toby=A(.5,0,'idle','scared'),shade=Sd(-.7,1.6,s=.3,s2=1.7)),('big',(0,.8)),fx='boom',next="PART 3")
L_('n',"Big shadow? You're a hero.",dict(bshade=Sd(-1.5,2,'flex',s=1.9),shade=Sd(1.7,2.4,'cheer',s=1.7)),('town',(0,0)),fx='whoosh')
L_('n',"Small shadow? You clean up after the heroes.",dict(toby=A(0,0,'reach','sad',prop='shovel')),('med','toby'))
L_('brock',"Tiny! I bet my hair my shadow's bigger than yours.",dict(brock=brock(pose='point')),('low','brock'),fx='ding')
L_('toby',"Your hair? All of it?",dict(toby=A(0,0,'talk','scared')),('tight','toby'))
L_('brock',"Every golden strand.",dict(brock=brock(pose='flex')),('face','brock'))
L_('pip',"I'll hold the clippers!",dict(pip=A(0,0,'cheer','happy',prop='clippers')),('med','pip'),fx='whoosh')
L_('toby',"Pip, why do you own clippers?",dict(toby=A(-.65,0,'talk','scared',yaw=-.5),pip=A(.65,0,'idle','happy',yaw=.5,prop='clippers')),('duo',(0,0)))
L_('pip',"Why don't you?",dict(pip=A(0,0,'talk','smug',prop='clippers')),('tight','pip'),fx='ding')
L_('n',"Then the clock strikes twelve.",{},('clock',(0,0)),fx='bell',hold=.7)
L_('n',"Brock's shadow stands up. And it keeps standing.",dict(brock=A(-1.6,-.5,'idle','happy',yaw=-.4),bshade=Sd(.5,1.8,s=.4,s2=2.6)),('big',(0,1)),fx='rumble')
L_('n',"Wings. Teeth. A full size dragon.",dict(dragon=A(0,1.5,'idle','ok')),('big','dragon'),fx='boom',shake=True)
L_('brock',"I'm a dragon guy! Everybody look at my dragon!",dict(brock=A(-1.2,-.8,'cheer','happy'),dragon=A(.9,1.8,'idle','ok')),('wide',(0,.5)),fx='cheer')
L_('pip',"Can I pet it?",dict(pip=A(0,0,'talk','happy')),('face','pip'))
L_('brock',"Do not pet it.",dict(brock=A(0,0,'talk','angry')),('tight','brock'))
L_('n',"Pip is already petting it.",dict(pip=A(-.45,-.5,'reach','happy',yaw=-2.4),dragon=A(.5,1.3,'idle','ok')),('med',(0,.2)),fx='ding')
L_('toby',"Okay. My turn.",dict(toby=A(0,0,'talk','angry')),('face','toby'))
L_('n',"I squeeze my eyes shut, try really hard, and out comes this.",dict(toby=A(.8,.3,'idle','scared'),tiny=Sd(-.3,-.2,s=.02,s2=.42)),('med',(0,0)),fx='whoosh',hold=.5)
L_('brock',"It's the size of a sandwich!",dict(brock=A(0,0,'point','happy')),('low','brock'),fx='ding')
L_('pip',"Aww, look! It's waving.",dict(tiny=Sd(0,0,'wave')),('small','tiny'))
L_('toby',"Hi?",dict(toby=A(0,0,'wave','scared')),('tight','toby'),hold=.45)
L_('n',"It waves back. Then it takes my house keys and runs.",dict(tiny=Sd(-.8,0,'run',yaw=R,x2=1.4,prop='keys'),toby=A(-2,.9,'idle','scared')),('med','tiny'),fx='whoosh')
L_('toby',"Hey! Those are my mum's!",dict(toby=A(-.5,0,'run','angry',yaw=R,x2=.7)),('med','toby'))
L_('n',"We chase it all the way to the school field.",dict(tiny=Sd(1.4,6,'run',yaw=R,x2=3.2,prop='keys'),toby=A(-.4,6,'run','angry',yaw=R,x2=1.4),brock=A(-1.9,6.3,'run','angry',yaw=R,x2=-.1),pip=A(-3,5.8,'run','happy',yaw=R,x2=-1.2)),('wide',(0,6)))
L_('pip',"Is that the principal? With a shovel?",dict(finch=A(0,6.6,'reach','smug',prop='shovel')),('low','finch'),fx='boom',hole=(-.9,6.2),dirt=(-.9,6.2))
L_('finch',"Dig faster. If they find it before Friday, we're finished.",dict(finch=A(0,6.6,'talk','angry',prop='shovel')),('face','finch'),hole=(-.9,6.2))
L_('n',"Before I can stop it, my shadow jumps straight into her hole.",dict(tiny=Sd(-2.2,5.4,'cheer',x2=-.2,z2=6,y2=-1.0,hop=1.8),finch=A(1.4,6.8,'panic','scared',yaw=.5)),('med',(0,6)),hole=(-.2,6),fx='whoosh')
L_('n',"The ground starts shaking.",dict(toby=A(-1.6,4.6,'panic','scared'),pip=A(1.6,4.8,'panic','scared')),('wide',(0,5.5)),hole=(0,6.2),beam=True,dirt=(0,6.2),shake=True,fx='rumble')
L_('brock',"Dragon! Do something!",dict(brock=A(0,4,'point','scared')),('face','brock'),shake=True)
L_('n',"The dragon takes one look, and hides behind Pip.",dict(pip=A(0,3.6,'idle','smug'),dragon=A(.3,5.6,'idle','ok',s=1.0)),('med',(0,4)),fx='ding')
L_('n',"Then something huge climbs out of the field. It's wearing my glasses.",dict(shade=Sd(0,7,s=1.2,s2=3.5,y=-1.5),toby=A(-1.8,2.6,'idle','scared',yaw=3.14)),('giant',(0,7)),hole=(0,7),beam=True,fx='boom',shake=True,hold=.5)
L_('shade',"Hello, little me. You kept me waiting.",dict(shade=Sd(0,7,s=3.5,y=-1.2)),('giant',(0,7)),hole=(0,7),beam=True,fx='rumble',hold=.6)
L_('pip',"So, Brock. About that hair.",dict(pip=A(-.6,0,'talk','happy',yaw=-.4,prop='clippers'),brock=A(.8,0,'idle','scared',yaw=.4)),('duo',(0,0)),fx='buzz',next="FOLLOW FOR PART 4",hold=1.5)
