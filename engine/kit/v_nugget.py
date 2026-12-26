# I Ordered One Chicken Nugget (idea 22)
from look import *
import look
NAME="I Ordered One Chicken Nugget"
MUSIC="sneaky"
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    F.VOICES['nugget']=({'am_eric':1},1.02,(1,.72,.25),1.0,'highpass=f=80')
    M=rgb
    gold,dk=M(222,150,56),M(188,112,36)
    def nugget(c,x,y,z,t,s=1.0,girl=False):
        "a blocky nugget with a face; its mouth moves when it speaks"
        op=0 if girl else F.TALK.get('nugget',0)
        b=abs(math.sin(t*(7 if op>.05 else 2.2)+girl))*(.045 if op>.05 else .012)
        def B(w,h,d,dx,dy,dz,col,e=0): c((w*s,h*s,d*s),(x+dx*s,y+(dy+b)*s,z+dz*s),col,e)
        col=M(214,62,54) if girl else gold
        B(.62,.46,.34,0,.3,0,col)
        for dx,dy,w in ((-.3,.22,.2),(.3,.36,.22),(-.16,.52,.3),(.18,.54,.22),(.24,.14,.24),(-.22,.1,.2)): B(w,w*.8,.3,dx,dy,.01,col*(.92 if dx<0 else 1.07))
        for q,(dx,dy) in enumerate(((-.2,.16),(.22,.2),(.02,.52),(-.3,.38),(.28,.5))): B(.06,.05,.02,dx,dy,-.175,dk if not girl else M(250,250,240))
        for dx in (-.11,.11):
            B(.1,.11,.02,dx,.4,-.18,M(250,250,250),.3)
            if (t*.8)%2.9>.12: B(.05,.06,.02,dx,.39,-.195,M(20,16,20))
            if not girl: B(.13,.035,.02,dx,.485,-.2,M(90,50,20))
            else: B(.11,.02,.02,dx,.47,-.2,M(40,20,30))
        B(.17,.035+.13*op,.02,0,.25-.04*op,-.185,M(90,24,30))
        for q in (-.14,.14): B(.09,.06,.12,q,.03,-.06,dk if not girl else M(120,30,30))
    def case(c,x,y,z,s=1.0):
        c((.4*s,.3*s,.18*s),(x,y+.15*s,z),M(70,120,200)); c((.16*s,.08*s,.06*s),(x,y+.33*s,z),M(40,40,50)); c((.42*s,.05*s,.2*s),(x,y+.15*s,z),M(240,200,60))
    BED=.67
    def inbed(c,u,t,pos):
        nugget(c,-.1,BED,-.1,t,1.15); case(c,.62,BED,-.1)
    def withdip(c,u,t,pos):
        nugget(c,-.45,BED,-.1,t,1.0); nugget(c,.45,BED,-.1,t+1,.85,girl=True)
        for i in range(5):
            p=(t*.5+i/5)%1; c((.06,.06,.03),(math.sin(i*2+t)*.3,1.35+p*.7,-.3),M(255,90,130),.6)
    def table(c,x=0,z=-.6):
        wood,d2=M(168,108,66),M(122,76,46)
        c((1.3,.1,.7),(x,.86,z),wood); c((1.34,.03,.74),(x,.92,z),M(244,236,224))
        for dx in (-.55,.55): c((.11,.84,.11),(x+dx,.42,z),d2)
    def ontable(c,u,t,pos):
        table(c); nugget(c,0,.94,-.6,t,.95)
    def rented(c,u,t,pos):
        ontable(c,u,t,pos)
        for i in range(12):
            p=min(1,max(0,u*2.4-.7-i*.05)); a=i*2.4
            if p>0: c((.06,.04,.05),(.25+(i%5)*.07,1.45-.5*p*p,-.85+(i%3)*.08),M(230,170,80))
    def fridge(c,u,t,pos):
        white,ice=M(236,240,244),M(190,228,250)
        c((1.5,2.6,.1),(0,1.3,.55),ice,.25)
        for dx in (-.8,.8): c((.12,2.7,1.0),(dx,1.35,.1),white)
        c((1.72,.14,1.0),(0,2.72,.1),white); c((1.72,.1,1.0),(0,.0,.1),white)
        c((.12,2.6,.9),(1.28,1.3,-.66),white); c((.07,.6,.07),(1.2,1.4,-1.14),M(150,156,164))
        for y_ in (.75,1.95): c((1.45,.05,.4),(0,y_,.35),M(150,190,220))
        for x_,y_,col in ((-.5,2.1,(236,70,60)),(-.15,2.14,(250,250,240)),(.45,2.08,(110,200,90)),(-.52,.9,(250,200,60)),(.5,.93,(250,140,40))): c((.22,.3,.18),(x_,y_,.35),M(*col))
        c((.5,.08,.1),(0,2.55,-.2),M(255,255,220),1)
        for i in range(12):
            p=(t*.4+i/12)%1; c((.035,.035,.03),(math.sin(i*1.9+t)*.7,2.5-p*2.3,-.55),M(235,245,255),.8)
    def doorway(c,u,t,pos):
        nugget(c,-.1,BED,-.1,t,1.15); case(c,.62,BED,-.1)
        nugget(c,1.05,BED,-.3,t+2,.7); case(c,1.5,BED,-.3,.7)
    B_,K_=dict(set='bedroom'),dict(set='kitchen')
    bed=lambda y=0.0,s=.66,x=-.05:(x,y,-.1,s)
    SH=[
     S('nugget',"This bedroom will do nicely.",[(0,'face',bed(.0,.68)),(.6,'wide',bed(-.1,.8))],
       dict(toby=still(-.9,1.15,'reach','scared'),dad=still(1.15,1.15,'idle','scared')),"IT ARRIVED ALIVE",R,fx=[(0,'boom'),(.6,'boing')],flinch=[(.6,'toby'),(.62,'dad')],props=inbed,**B_),
     S('toby',"You're a chicken nugget. I ordered you.",[(0,'close','toby')],
       dict(toby=still(-.9,1.15,'talk','angry')),None,props=inbed,**B_),
     S('nugget',"Yes. And you ordered dip. We're very happy.",[(0,'push',bed(-.1,.72,0))],
       dict(toby=still(-1.05,1.15,'idle','scared')),"SHE MOVED IN",C,fx=[(0,'ding'),(.6,'squeak')],flinch=[(.55,'toby')],props=withdip,**B_),
     S('dad',"Right. Does he pay rent?",[(0,'close','dad')],dict(dad=still(-1.15,0,'talk','angry')),"RENT?",Y,props=ontable,**K_),
     S('nugget',"In crumbs.",[(0,'push',(0,.1,-.6,.75))],dict(dad=still(-1.2,.2,'idle','scared'),mum=still(1.2,.2,'sip','happy')),
       "CRUMBS",G,fx=[(.3,'cash')],props=rented,hold=.35,**K_),
     S('mum',"That's more than you pay, sweetheart.",[(0,'push','mum'),(.62,'face','toby')],
       dict(mum=still(1.05,.2,'sip','happy'),toby=still(-1.15,.2,'idle','ok')),None,fx=[(.62,'thud')],stare=('toby',.62),props=ontable,hold=.65,**K_),
     S('n',"So now he has my room, and I have the fridge.",[(0,'wide',(0,0,0,1)),(.55,'close','toby')],
       dict(toby=still(0,0,'hug','sad')),"THE FRIDGE",C,fx=[(0,'thud')],props=fridge,**K_),
     S('n',"Evict him, or eat him? I was deciding when another one knocked and said,",[(0,'wide',bed(-.1,.8,.3)),(.55,'push',bed(-.1,.75,.6))],
       dict(toby=still(-.95,1.15,'idle','scared')),"EVICT OR EAT?",G,fx=[(.55,'gavel'),(.7,'gavel'),(.72,'riser')],flinch=[(.56,'toby')],props=doorway,hold=0,**B_),
    ]
