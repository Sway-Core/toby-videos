# The Dentist Found A Village (idea 26)
from look import *
import look
NAME="The Dentist Found A Village"
MUSIC='sneaky'
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    M=rgb
    F.CAST['dent']=dict(F.CAST['dad'],coat=M(246,248,250),legs=M(70,150,160),hair=M(70,60,66),s=1.08,pattern=None,glasses=True,shoe=M(235,235,240))
    F.CAST['mayor']=dict(F.CAST['rich'],coat=M(120,60,140),s=.82,hat=True)
    F.CAST['vil1']=dict(F.CAST['mum'],coat=M(250,190,60),s=.7)
    F.CAST['vil2']=dict(F.CAST['dad'],coat=M(70,150,230),s=.72,hair=M(40,28,20))
    F.VOICES['dent']=({'bf_emma':1},1.04,(.5,.95,1),1.0,'highpass=f=60')
    F.VOICES['mayor']=({'bm_george':1},1.04,(1,.75,.3),1.0,'highpass=f=60')
    def mouth():
        "inside a mouth: tongue floor, giant teeth, a village on top"
        o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(26)
        for i in range(-14,15):
            for j in range(-14,6): c((.62,.2,.62),(i*.6,-.1-.0,j*.6),M(214,88,104)*r.uniform(.93,1.06))
        for _ in range(260): c((.09,.05,.09),(r.uniform(-6,6),.01,r.uniform(-4,2.4)),M(236,118,132))
        c((18,12,.3),(0,4,6.2),M(96,22,40))
        for i,x in enumerate((-4.8,-2.9,-1.0,.9,2.8,4.7)):   # giant molars at the back
            h=1.7+.18*(i%2); white=M(244,240,226)
            c((1.75,h,1.3),(x,h/2,3.9),white); 
            for q in (-.45,.45): c((.6,.24,1.0),(x+q,h+.08,3.9),white*.97)
            c((1.78,.14,1.33),(x,.08,3.9),M(232,130,140))
            hx=x+(.1 if i%2 else -.1); col=M(*((250,210,120),(150,200,240),(200,240,170),(250,170,160))[i%4])   # a house on every tooth
            c((.8,.62,.6),(hx,h+.5,3.7),col); c((.96,.2,.74),(hx,h+.9,3.7),M(160,70,60)); c((.6,.18,.6),(hx,h+1.08,3.7),M(160,70,60))
            c((.2,.34,.05),(hx,h+.36,3.38),M(100,62,40)); c((.16,.16,.04),(hx-.25,h+.58,3.38),M(255,240,160),.9); c((.16,.16,.04),(hx+.25,h+.58,3.38),M(255,240,160),.9)
        for i in range(-6,7):   # upper teeth hanging in
            x=i*1.15; h=1.0+.35*(i%2)
            c((1.0,h,.8),(x,6.1-h/2,4.6),M(240,236,222))
        for s_ in (-1,1):
            for k_ in range(3): c((1.2,1.5-.2*k_,1.3),(s_*(5.4-.2*k_),.7,2.2-k_*1.7),M(240,236,222))
        for i in range(40):   # bunting
            x=-4.6+i*.235; y=3.55-.35*math.sin((i%20)/20*math.pi)
            c((.02,.02,.02),(x,y+.12,3.0),M(250,250,250)); c((.14,.2,.03),(x,y,3.0),M(*((250,80,90),(250,215,60),(90,200,255),(120,230,120))[i%4]),.25)
        return np.concatenate(o)
    def clinic():
        o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(3)
        for i in range(-12,13):
            for j in range(-12,8): c((.6,.2,.6),(i*.6,-.095,j*.6),M(220,232,232) if (i+j)%2 else M(170,206,206))
        c((15,8,.3),(0,4,3.8),M(150,214,206))
        for x in (-4.2,4.2): c((2.0,1.0,.7),(x,.5,3.3),M(240,244,246)); c((2.1,.08,.8),(x,1.04,3.3),M(90,150,170))
        c((1.6,1.3,.08),(-2.2,2.9,3.6),M(250,250,246)); c((.46,.66,.05),(-2.2,2.95,3.54),M(250,250,250),.3); c((.16,.3,.05),(-2.36,2.6,3.54),M(250,250,250),.3); c((.16,.3,.05),(-2.04,2.6,3.54),M(250,250,250),.3); c((1.4,1.1,.04),(-2.2,2.85,3.58),M(70,110,170))
        c((3.0,.3,.9),(.1,.56,0),M(70,150,190)); c((.9,.24,.92),(1.45,.74,0),M(90,170,205)); c((.5,.46,.6),(.1,.23,0),M(200,206,214)); c((1.6,.08,.9),(.1,.04,0),M(160,166,176))
        c((.08,2.2,.08),(2.3,1.1,.8),M(200,206,214)); c((1.0,.08,.08),(1.85,2.2,.8),M(200,206,214)); c((.5,.18,.5),(1.35,2.1,.6),M(250,250,250)); c((.4,.04,.4),(1.35,1.99,.6),M(255,244,200),1)
        c((.8,.05,.55),(-1.9,1.05,.3),M(210,214,222)); c((.08,1.0,.08),(-1.9,.52,.3),M(180,186,196))
        for k_ in range(4): c((.05,.04,.36),(-2.15+k_*.16,1.1,.3),M(130,138,150))
        return np.concatenate(o)
    lk=dict(sun=(-.4,.75,-.55),sc=(.95,.85,.8),top=(.4,.1,.15),low=(.6,.2,.25),amb=(.62,.52,.54),fog=(.45,.1,.18),aur=0,stars=0)
    g['script'].SETS['mouth']=(mouth(),lk)
    g['script'].SETS['clinic']=(clinic(),dict(sun=(-.4,.75,-.55),sc=(.8,.78,.74),top=(.3,.55,.9),low=(.8,.9,1),amb=(.55,.58,.62),fog=(.75,.85,.88),aur=0,stars=0))
    def party(c,u,t,pos):   # confetti
        for i in range(40):
            p=(t*.35+i*.137)%1; c((.07,.07,.02),(math.sin(i*2.7)*2.4,3.4-p*3.3,-.3+math.cos(i*1.3)*1.2),M(*((250,80,120),(90,200,255),(250,215,60),(120,230,120))[i%4]),.45)
    def floss(c,u,t,pos):
        "a rope of floss swinging through the village"
        party(c,u,t,pos) if u<.35 else None
        x=4.5-9.0*g['sm']((u-.3)/.55)
        for i in range(34): c((.09,.2,.09),(x+math.sin(i*.3+t*6)*.08,i*.18,.5),M(250,250,255),.6)
    def crisp(c,u,t,pos):
        party(c,u,t,pos)
        y=3.4-2.5*g['sm'](min(1,max(0,(u-.55)*3)))
        c((.9,.12,.7),(1.4,y,-.2),M(255,214,70),.3); c((.6,.14,.5),(1.45,y+.02,-.2),M(255,226,100),.3)
    def mum_(c,u,t,pos):
        x=pos['mum'][0]; c((1.2,.09,.7),(x+.15,.86,.35),M(168,108,66))
        for dx in (-.5,.5): c((.09,.82,.09),(x+.15+dx,.41,.35),M(122,76,46))
    bed=lambda mood,pose='bed': [k(0,-.7,0,pose,mood),k(1,-.7,0,pose,mood)]
    Mo=dict(set='mouth'); Cl=dict(set='clinic')
    SH=[
     S('n',"My dentist found a village in my mouth.",[(0,'push',(0,0,0,1.0)),(.55,'wide',(0,0,0,1.0))],
       dict(mayor=still(0,0,'cheer','happy'),vil1=still(-1.3,.5,'cheer','happy'),vil2=still(1.25,.4,'wave','happy')),"THEY PAY TAXES",R,fx=[(0,'boom'),(.3,'boing')],land=[(.02,(0,.05,0))],props=party,hold=.05,**Mo),
     S('dent',"No cavities. But you do have a mayor.",[(0,'bed','toby'),(.55,'two',(.2,0,0,1))],
       dict(toby=bed('scared'),dent=still(-1.5,.2,'talk','ok')),"A MAYOR?!",Y,fx=[(.6,'thud')],look='dent',sweat=[(.6,'dent')],hold=.05,**Cl),
     S('mayor',"We've lived on this molar for six generations.",[(0,'close','mayor'),(.6,'wide',(0,0,0,1.0))],
       dict(mayor=still(0,0,'talk','smug'),vil1=still(-1.2,.5,'idle','happy'),vil2=still(1.2,.4,'idle','happy')),"SIX GENERATIONS",C,fx=[(.6,'ding')],props=party,look='mayor',hold=.05,**Mo),
     S('n',"I flossed once. They made it a memorial day.",[(0,'wide',(0,0,0,1.0)),(.6,'push',(0,0,0,.95))],
       dict(mayor=[k(0,0,0,'idle','happy'),k(.35,0,0,'reach','scared'),k(.7,-1.0,0,'reach','scared',hop=.5),k(1,-1.0,0,'idle','sad')],vil1=[k(0,-1.2,.5,'idle','happy'),k(.45,-1.2,.5,'reach','scared'),k(1,-2.3,.5,'idle','sad')],vil2=[k(0,1.2,.4,'idle','happy'),k(.3,1.2,.4,'reach','scared'),k(.55,.5,.4,'reach','scared',hop=.6),k(1,.5,.4,'idle','sad')]),
       "THE GREAT FLOSS",R,fx=[(.3,'riser'),(.5,'scream')],props=floss,hold=.1,**Mo),
     S('mayor',"Also, you quit crisps. Unemployment is up.",[(0,'two',(.2,0,0,1.0)),(.65,'close','mayor')],
       dict(mayor=still(0,0,'point','angry'),vil1=still(-1.1,.4,'idle','sad'),vil2=still(1.15,.4,'idle','sad')),"EAT A CRISP",Y,fx=[(.6,'thud')],props=crisp,look='mayor',hold=.05,**Mo),
     S('mum',"Do they pay rent? Then they can stay.",[(0,'two',(0,0,0,1)),(.55,'close','mum')],
       dict(mum=still(-.8,0,'sip','happy'),toby=still(.9,0,'idle','sad')),"THEY CAN STAY",G,fx=[(.55,'cash')],double=[(.3,'toby')],set='kitchen',look='mum',props=mum_,hold=.15),
     S('n',"Would you floss them out? I haven't, ever since",[(0,'bed','toby'),(.55,'two',(.2,0,0,1))],
       dict(toby=bed('scared'),dent=still(-1.5,.2,'idle','smug')),"WOULD YOU FLOSS?",G,fx=[(.1,'ding'),(.6,'riser')],hold=0,**Cl),
    ]
