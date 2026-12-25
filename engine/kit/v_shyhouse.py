# My House Got Shy (idea 24)
from look import *
import look
NAME="My House Got Shy"
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    F.VOICES['house']=({'bf_emma':1},.95,(1,.75,.55),1.0,'highpass=f=60')
    st=look.life(rgb)
    sm=lambda u:max(0,min(1,u))**2*(3-2*max(0,min(1,u)))
    wall,roof,frame,dark=rgb(236,196,120),rgb(170,70,64),rgb(250,248,240),rgb(30,24,30)
    def house(c,x,z,t,s=1.0,shy=True,door=True,back=False):
        "Toby's house: window eyes that look away, blushing, mouth moves when it speaks"
        op=F.TALK.get('house',0); b=abs(math.sin(t*2.4))*.03 if op>.05 else 0
        def B(w,h,d,dx,dy,dz,col,e=0): c((w*s,h*s,d*s),(x+dx*s,(dy+b)*s,z+dz*s),col,e)
        B(2.4,2.0,1.2,0,1.0,0,wall)
        for k_ in range(7): B(2.8*(1-k_/7.6),.17,1.4,0,2.08+k_*.16,0,roof*(1.05 if k_%2 else .9))
        B(.26,.6,.26,.75,2.75,0,rgb(130,80,70))
        if back:
            for dx in (-.6,.6): B(.45,.4,.04,dx,1.2,-.62,frame*.85)
            return
        look_=math.sin(t*1.7)*.07 if not shy else -.09
        for dx in (-.6,.6):
            B(.66,.62,.04,dx,1.4,-.62,frame); B(.54,.5,.04,dx,1.4,-.645,rgb(190,225,255),.35)
            if (t*.7)%3.1>.12: B(.2,.22,.03,dx+look_,1.34 if shy else 1.4,-.675,dark); B(.06,.06,.02,dx+look_+.04,1.39 if shy else 1.45,-.7,frame,1)
            if shy: B(.56,.14,.05,dx,1.6,-.68,roof)
            B(.26,.1,.02,dx*1.45,.95,-.615,rgb(255,120,130),.2)
        if door:
            h=.14+.34*op if op>.05 else .12
            B(.6,.82,.04,0,.41,-.62,rgb(128,76,44)); B(.34,h,.03,0,.62,-.65,rgb(70,24,30)); B(.07,.07,.04,.2,.38,-.66,rgb(255,205,70),.4)
    def tree(c,x,z):
        c((.36,1.3,.3),(x,.65,z),rgb(120,82,52))
        for dx,dy,w in ((0,1.55,.85),(-.28,1.9,.55),(.28,1.85,.55),(0,2.15,.45)): c((w,w*.66,w*.7),(x+dx,dy,z),rgb(56,140,64)*(1+.1*dx))
    def empty(c,u,t,pos):
        "bare plot where the house was"
        st(c,u,t,pos)
        c((3.0,.04,2.2),(.2,.03,2.9),rgb(150,112,74))
        c((1.3,.45,.7),(.35,.28,2.7),rgb(230,80,80)); c((1.3,.65,.2),(.35,.75,3.0),rgb(230,80,80))   # sofa, outdoors
        c((.07,1.7,.07),(1.25,.85,2.6),rgb(90,80,80)); c((.45,.34,.45),(1.25,1.8,2.6),rgb(255,225,160),.7)
        for dx in (-1.25,1.25): c((.12,.34,.12),(dx,.17,2.75),rgb(120,120,126))
        c((.5,.02,.3),(-.2,.06,2.6),rgb(190,70,90))   # the welcome mat stayed
    def hiding(c,u,t,pos):
        st(c,u,t,pos)
        peek=.28*sm(math.sin(min(1,u*1.6)*PI))
        house(c,1.05+peek*0,3.9,t,.72); tree(c,.45-peek,2.9)
    def close_house(shy=True):
        def p(c,u,t,pos): st(c,u,t,pos); house(c,0,2.2,t,1.0,shy)
        return p
    def behind(c,u,t,pos):
        st(c,u,t,pos); house(c,1.1,3.2,t,.8)
    def midnight(c,u,t,pos):
        drop=max(0,1-u/.35)**2
        house(c,0,3.0+0*t,t,.95,back=True) if not drop else house(c,0,3.0,t+9,.95,back=True)
        c((.6,1.0,.06),(2.0,.5,3.4),rgb(128,76,44)); c((.07,.07,.05),(1.82,.5,3.36),rgb(255,205,70),.5)
    SH=[
     S('n',"We got home for dinner. Home had left.",[(0,'crane',(0,0,1.0,1)),(.55,'push',(0,0,.4,1))],
       dict(toby=[k(0,-.9,-.3,'reach','scared'),k(.3,-.9,-.3,'reach','scared',hop=.5),k(1,-.9,-.3,'reach','scared')],mum=still(-1.75,.2,'idle','scared'),dad=still(1.65,0,'idle','scared')),
       "HOUSE?!",R,fx=[(0,'boom'),(.3,'thud')],props=empty,set='yard'),
     S('dad',"I have a mortgage on that.",[(0,'close','dad')],dict(dad=still(0,0,'talk','angry')),None,props=st,set='yard'),
     S('n',"We found it behind a tree, acting like a shed.",[(0,'wide',(.2,0,1.2,1)),(.55,'push',(.7,0,1.9,1))],
       dict(toby=still(-1.5,-.2,'point','happy')),"FOUND IT",G,fx=[(.3,'squeak')],props=hiding,set='yard'),
     S('house',"People keep looking inside me.",[(0,'push',(0,0,.9,1.05))],{},"SHY",Y,props=close_house(),set='yard',hold=.45),
     S('mum',"You have windows. That is the whole job.",[(0,'two',(.5,0,0,1)),(.55,'face','toby')],
       dict(mum=still(0,0,'talk','angry'),toby=still(1.15,.1,'idle','ok')),None,props=behind,set='yard',stare=('toby',.55),hold=.7),
     S('n',"So Dad did what works on shy people. He ignored it.",[(0,'wide',(0,0,.3,1)),(.6,'close','dad')],
       dict(dad=still(-.5,-.1,'read','smug'),toby=still(1.0,.2,'idle','ok')),None,fx=[(.6,'thud')],props=behind,set='yard'),
     S('house',"Is nobody going to ask if I am okay?",[(0,'push',(0,0,.9,1.05))],{},"OH NO",C,fx=[(0,'boing')],props=close_house(False),set='yard'),
     S('n',"It came home at midnight. Facing the wrong way.",[(0,'wide',(.3,0,1.2,1)),(.55,'face','toby')],
       dict(toby=still(-1.6,-.1,'idle','ok')),"MIDNIGHT",R,fx=[(.35,'thud')],land=[(.35,(0,.05,2.4))],props=midnight,set='night',stare=('toby',.55),hold=.8),
     S('n',"Would you knock? We did. Next day,",[(0,'wide',(0,0,.6,1)),(.55,'push',(0,0,.4,1))],
       dict(toby=still(-.2,0,'wave','happy'),mum=still(-1.3,.5,'idle','ok'),dad=still(1.2,.4,'idle','ok')),"WOULD YOU KNOCK?",G,
       fx=[(.1,'ding')],props=close_house(False),hold=0,set='yard'),
    ]
