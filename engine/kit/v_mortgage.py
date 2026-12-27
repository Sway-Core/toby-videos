# My Cat Has A Mortgage (idea 27)
from look import *
import look
NAME="My Cat Has A Mortgage"
MUSIC='lofi'
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    M=rgb
    F.VOICES['cat']=({'bf_emma':1},1.02,(1,.66,.25),1.0,'highpass=f=60')
    st=look.life(rgb)
    talk=lambda: F.TALK.get('cat',0)
    F.TALK_CAT=talk
    def sign(c,x,z,sold=True):
        c((.09,1.5,.09),(x,.75,z),M(150,110,80)); c((.95,.6,.07),(x,1.55,z),M(220,50,50) if sold else M(70,150,90))
        c((.7,.12,.02),(x,1.62,z-.05),M(252,252,246)); c((.45,.09,.02),(x,1.43,z-.05),M(252,252,246))
    def table(c,x,z,top=.86):
        c((1.5,.09,.8),(x,top,z),M(168,108,66))
        for dx in (-.65,.65): c((.09,top,.09),(x+dx,top/2,z),M(122,76,46))
    def papers(c,x,y,z,n=5):
        for i in range(n): c((.42,.03,.3),(x+math.sin(i*2.3)*.07,y+i*.032,z+math.cos(i)*.04),M(252,252,246),.15)
    def opening(c,u,t,pos):
        "the cat on a heap of paperwork, holding the keys"
        for i in range(34):
            r=random.Random(i); c((.42,.03,.3),(r.uniform(-.8,.8),.04+.012*i,r.uniform(-.45,.1)),M(252,252,246)*r.uniform(.9,1),.1)
        look.cat(c,0,.42,-.2,t,M,1.05)
        a=math.sin(t*6)*.05
        c((.2,.2,.04),(-.42+a,1.1,-.55),M(255,205,60),.6); c((.07,.07,.05),(-.42+a,1.1,-.57),M(60,50,30)); c((.05,.3,.04),(-.42+a*1.6,.86,-.55),M(255,205,60),.6); c((.12,.05,.04),(-.36+a*1.6,.76,-.55),M(255,205,60),.6)
        for i in range(16):   # loose sheets in the air
            p=(t*.45+i*.21)%1; c((.24,.3,.02),(math.sin(i*2.9)*1.9,3.2-p*3.0,1.1+math.cos(i)*.3),M(252,252,246),.2)
        sign(c,1.55,.9)
    def desk(c,u,t,pos):
        table(c,.35,.1); papers(c,-.15,.93,.0); look.cat(c,.45,.9,.1,t,M,.95,talk())
        for i in range(4): c((.14,.05+i*.04,.14),(.95+i*.0,.93+i*.02,-.2),M(255,205,60),.3) if i==0 else None
        for k_ in range(7): c((.16,.035,.16),(1.0,.92+k_*.037,-.15),M(255,205,60),.3)
    def shoebox(c,u,t,pos):
        x=.55
        c((1.0,.36,.7),(x,.18,-.3),M(216,178,126)); c((1.06,.09,.76),(x,.39,-.3),M(190,150,100)); c((.4,.22,.03),(x,.17,-.66),M(70,44,30))
        look.pigeon(c,x,-.3,t,M,.43,s=1.25)
        look.cat(c,1.75,0,-.1,t,M,.9,talk())
    def houses(c,u,t,pos):
        for i,x in enumerate((-1.7,0,1.7)):
            q=min(1,max(0,(u-.08-i*.14)*7))
            if q<=0: continue
            y=2.0*(1-q); col=M(*((250,200,110),(150,200,240),(190,240,170))[i])
            c((1.25,.9,.6),(x,.45+y,1.7),col); c((1.45,.22,.7),(x,1.0+y,1.7),M(160,70,60)); c((1.0,.22,.6),(x,1.2+y,1.7),M(160,70,60)); c((.5,.2,.5),(x,1.4+y,1.7),M(160,70,60))
            c((.3,.5,.04),(x,.25+y,1.38),M(100,62,40)); sign(c,x+.35,1.0) if q>=1 else None
        look.cat(c,.95,0,-.45,t,M,.62)
    def dadp(c,u,t,pos):
        look.cat(c,1.0,0,-.1,t,M,.95); papers(c,1.0,.02,-.7,3)
    def rent(c,u,t,pos):
        table(c,0,0); look.cat(c,0,.9,0,t,M,1.05,talk())
        c((.55,.4,.04),(-.62,1.15,-.35),M(252,252,246),.3); c((.42,.09,.02),(-.62,1.25,-.38),M(220,50,50),.3)
        for i in range(3): c((.36,.025,.02),(-.62,1.14-i*.06,-.38),M(60,60,76))
    def ladder(c,u,t,pos):
        x=.9
        for dx in (-.34,.34): c((.09,3.6,.09),(x+dx,1.8,.3),M(200,150,90))
        for i in range(10): c((.7,.07,.09),(x,.3+i*.36,.3),M(200,150,90))
        look.cat(c,x,.55+1.3*g['sm'](u*1.2),.0,t,M,.85)
        c((1.0,.09,.6),(-.8,.86,.45),M(168,108,66))
    Y_=dict(set='yard'); K_=dict(set='kitchen')
    SH=[
     S('n',"My cat has a mortgage. In my name.",[(0,'push',(0,0,-.2,.8)),(.6,'two',(-.4,0,0,1))],
       dict(toby=still(-1.15,.45,'reach','scared')),"ON MY NAME?!",R,fx=[(0,'boom'),(.3,'cash')],sweat=[(.6,'toby')],double=[(.55,'toby')],props=opening,look='toby',hold=.05,**Y_),
     S('cat',"Relax. It's an investment property.",[(0,'two',(.2,0,0,1)),(.55,'close',(.45,.45,.1,.9))],
       dict(toby=still(-1.15,.1,'idle','scared')),"INVESTMENT",Y,fx=[(.55,'ding')],props=desk,hold=.05,**K_),
     S('toby',"You sleep in a shoe box!",[(0,'close','toby'),(.55,'two',(.3,0,0,1))],
       dict(toby=still(-.9,0,'point','angry')),"A SHOE BOX",C,fx=[(.55,'squeak')],props=shoebox,hold=0,**K_),
     S('cat',"Which I now rent out. Nine hundred a month.",[(0,'two',(.7,0,0,1)),(.6,'push',(.55,0,-.3,.55))],
       dict(toby=still(-1.0,.2,'idle','scared')),"900 A MONTH",G,fx=[(.55,'cash')],double=[(.5,'toby')],props=shoebox,hold=.1,**K_),
     S('n',"She owns three houses. I rent a bunk bed.",[(0,'wide',(0,0,0,1)),(.6,'two',(0,0,0,1))],
       dict(toby=still(-.45,-.4,'idle','sad')),"THREE HOUSES",R,fx=[(.08,'thud'),(.22,'thud'),(.36,'thud')],props=houses,hold=.05,**Y_),
     S('dad',"Ask if she's looking for a dad.",[(0,'two',(.15,0,0,1)),(.6,'close','dad')],
       dict(dad=still(-.7,0,'wave','happy')),"ADOPT ME",Y,fx=[(.6,'boing')],props=dadp,look='dad',hold=.1,**Y_),
     S('cat',"Toby. Your rent is due Friday.",[(0,'close',(0,.5,0,.95)),(.6,'two',(-.5,0,0,1))],
       dict(toby=still(-1.4,.1,'idle','scared')),"RENT?!",R,fx=[(.6,'thud')],flinch=[(.6,'toby')],sweat=[(.65,'toby')],props=rent,hold=.05,**K_),
     S('mum',"Well. Somebody got on the property ladder.",[(0,'two',(0,0,0,1))],
       dict(mum=still(-.8,0,'sip','happy')),"THE LADDER",C,fx=[(.1,'boing')],props=ladder,hold=.15,**K_),
     S('n',"Would you pay your cat rent? I do, because",[(0,'push',(0,0,-.2,.8))],
       dict(toby=still(-1.15,.45,'idle','sad')),"WOULD YOU PAY?",G,fx=[(.1,'ding'),(.6,'riser')],props=opening,look='toby',hold=0,**Y_),
    ]
