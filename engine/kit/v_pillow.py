# My Pillow Wants A Day Off (idea 21)
from look import *
import look
NAME="My Pillow Wants A Day Off"
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    F.VOICES['pillow']=({'bf_emma':1},1.02,(1,.8,.9),1.0,'highpass=f=70')
    F.VOICES['judge']=({'bm_george':1},1.0,(1,.85,.25),1.0,'highpass=f=60')
    white,pink,dark=rgb(250,250,255),rgb(240,140,160),rgb(30,24,30)
    def pillow(c,x,y,z,t,mad=True,glasses=False):
        "a pillow with a face; her mouth moves when she speaks"
        op=F.TALK.get('pillow',0); b=math.sin(t*2.6)*.012
        c((.82,.5+b,.24),(x,y,z),white); c((.74,.58+b,.18),(x,y,z),white)
        for dx in (-.4,.4):
            for dy in (-.25,.25): c((.11,.11,.14),(x+dx,y+dy,z),white*.94)
        for s in (-1,1):
            c((.09,.11 if (t*.8)%2.9>.11 else .02,.02),(x+s*.15,y+.07,z-.13),dark)
            for i in range(4): c((.045,.03,.02),(x+s*(.08+i*.045),y+.18+(i*.016 if mad else 0),z-.13),dark)
            c((.1,.05,.02),(x+s*.27,y-.07,z-.125),pink,.1)
        c((.14 if op<.05 else .11,.025+.11*op,.02),(x,y-.1-.03*op,z-.13),dark)
    def case(c,x,y,z,open_=False):
        c((.62,.34,.24),(x,y,z),rgb(150,86,50)); c((.64,.06,.26),(x,y+.02,z),rgb(226,180,60)); c((.2,.1,.06),(x,y+.22,z),rgb(60,40,34))
    def packing(c,u,t,pos):
        drop=max(0,1-u/.2)
        case(c,-.75,.85,-.75); pillow(c,.55,1.0+drop*.9,-.55,t)
        for i,col in enumerate(((236,80,80),(80,170,230))): q=(t*1.4+i*.5)%1; c((.14,.08,.04),(.55-q*1.3,1.05+math.sin(q*PI)*.6,-.7),rgb(*col))
    def stands(x,y,z,**kw):
        def p(c,u,t,pos): pillow(c,x,y,z,t,**kw)
        return p
    def offer(c,u,t,pos):
        x,y,z,s=pos['toby']; pillow(c,.7,1.05,-.4,t)
        c((.13,.34,.08),(x+.1,1.12,z-.62),rgb(236,236,240)); c((.24,.13,.09),(x+.16,.94,z-.62),rgb(236,236,240)); c((.135,.05,.085),(x+.1,1.22,z-.62),rgb(220,60,70))
    wood,dk=rgb(150,98,60),rgb(110,72,46)
    def court(c,u,t,pos):
        c((1.9,1.0,.7),(0,.5,1.0),wood); c((2.05,.1,.82),(0,1.05,1.0),dk); c((1.6,.6,.03),(0,.5,.63),dk)
        # the judge: a mattress in a wig
        op=F.TALK.get('judge',0)
        c((1.2,1.5,.3),(0,1.85,1.35),rgb(226,232,248))
        for i in range(-2,3): c((.05,1.46,.02),(i*.24,1.85,1.19),rgb(120,140,200))
        for i in range(-4,5): c((.19,.24,.24),(i*.15,2.66-abs(i)*.012,1.3),white*.9)
        for s in (-1,1):
            for i in range(4): c((.22,.2,.22),(s*.64,2.45-i*.2,1.28),white*.9)
            c((.12,.1,.03),(s*.2,2.2,1.17),dark); c((.22,.05,.03),(s*.2,2.32,1.17),dark)
        c((.3,.03+.16*op,.03),(0,1.85-.05*op,1.17),dark)
        hit=max(0,1-abs(u-.78)/.1)
        c((.26,.13,.13),(.62,1.5-.32*hit,.75),dk); c((.05,.34,.05),(.8,1.4-.28*hit,.75),wood)
        pillow(c,-.95,1.0,-.1,t)
    def loaf(x,y,z,face=False):
        def p(c,u,t,pos):
            crust,crumb=rgb(196,132,62),rgb(240,206,140)
            c((.8,.3,.42),(x,y,z),crust); c((.72,.14,.36),(x,y+.18,z),crust*1.08)
            for dx in (-.22,0,.22): c((.08,.03,.3),(x+dx,y+.255,z),crumb)
            if face:
                for s in (-1,1): c((.08,.08,.02),(x+s*.13,y+.04,z-.22),dark)
                c((.16,.03,.02),(x,y-.08,z-.22),dark)
        return p
    def sleeping(c,u,t,pos):
        loaf(.95,.74,-.15,True)(c,u,t,pos)
        for i in range(3):
            q=(t*.5+i/3)%1; c((.05+.05*q,.02,.02),(.8+q*.4,1.3+q*.6,-.2),white,.6)
    B=dict(set='bedroom')
    SH=[
     S('n',"Three A.M. My pillow is packing.",[(0,'wide',(-.35,0,-.4,1)),(.55,'push',(.1,0,-.5,1))],
       dict(toby=[k(0,-1.5,-.3,'reach','scared'),k(.32,-1.5,-.3,'reach','scared',hop=.55),k(1,-1.5,-.3,'reach','scared')]),"DAY OFF?!",R,
       fx=[(0,'thud'),(.2,'boing'),(.32,'thud')],land=[(.2,(.55,.72,-.55))],props=packing,**B),
     S('pillow',"Six years you have used my face.",[(0,'push',(.3,0,-.4,.8))],dict(toby=still(-1.3,0,'idle','scared')),"SIX YEARS",Y,props=stands(.3,1.05,-.4),**B),
     S('toby',"That is literally your job.",[(0,'close','toby')],dict(toby=still(-.9,-.2,'talk','angry')),None,**B),
     S('pillow',"Nights only. No pay. And you drool.",[(0,'push',(.3,0,-.4,.8)),(.66,'face','toby')],dict(toby=still(-1.3,0,'idle','sad')),"YOU DROOL",R,
       fx=[(.66,'squeak')],props=stands(.3,1.05,-.4),**B),
     S('n',"I offered her a raise. One sock.",[(0,'two',(0,0,0,1)),(.55,'push',(.5,0,-.4,.8))],dict(toby=still(-.7,0,'give','happy',yaw=-.8)),"1 SOCK",C,
       fx=[(.55,'ding')],props=offer,**B),
     S('judge',"Weekends off. Backdated.",[(0,'wide',(0,0,0,1)),(.5,'push',(0,0,.9,1.15))],dict(toby=still(1.3,-.1,'idle','scared')),"COURT",Y,
       fx=[(.78,'gavel')],land=[(.78,(.62,1.08,.6))],props=court,hold=.55,set='shop'),
     S('n',"So tonight I am sleeping on bread.",[(0,'wide','toby'),(.55,'push','toby')],
       dict(toby=[k(0,-1.7,-.5,'idle','sad'),k(.2,-1.7,-.5,'idle','sad'),k(.55,-.5,-.9,'cheer','happy',hop=.9),k(1,-.5,-.9,'idle','sad')]),"BREAD.",G,
       fx=[(.2,'boing'),(.55,'thud')],props=loaf(.55,.82,-.2),hold=.45,**B),
     S('n',"Would you give your pillow weekends off?",[(0,'bed',(-.75,0,.1,.8))],dict(toby=still(-1.05,.1,'bed','sad')),"WEEKENDS OFF?",G,
       fx=[(0,'ding')],props=sleeping,hold=.7,**B),
     S('n',"She says she is back Monday. At about",[(0,'wide',(-.35,0,-.4,1)),(.5,'push',(.1,0,-.5,1))],
       dict(toby=still(-1.5,-.3,'idle','ok')),None,fx=[(.5,'riser')],
       props=lambda c,u,t,pos:(case(c,-.75,.85,-.75),pillow(c,.55,1.0,-.55,t,mad=False)),hold=0,**B),
    ]
