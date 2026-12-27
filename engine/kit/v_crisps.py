# My Mum Can Hear Crisps (idea 30)
from look import *
import look
NAME="My Mum Can Hear Crisps"
MUSIC='sneaky'
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    M=rgb
    def bag(c,x,y,z,t,s=1.0):
        wob=math.sin(t*14)*.015
        c((.42*s,.52*s,.14*s),(x+wob,y,z),M(60,130,230),.15); c((.44*s,.07*s,.16*s),(x+wob,y+.28*s,z),M(225,230,240),.3)
        c((.26*s,.16*s,.02),(x+wob,y,z-.08*s),M(255,215,60),.4)
        for i in range(5):
            p=(t*1.2+i*.21)%1; c((.09,.07,.03),(x+math.sin(i*2.4)*.45*p,y+.32*s+.6*p-.9*p*p,z-.1),M(250,200,80),.2)
    def held(c,u,t,pos):
        x,y,z,s=pos['toby']; bag(c,x,.98*s,z-.62,t)
    def desk(c,u,t,pos):
        "Mum at work, a long way off"
        c((2.0,.1,.8),(0,.86,-.5),M(168,108,66)); c((.8,.55,.07),(.55,1.2,-.4),M(60,64,76)); c((.3,.06,.2),(-.5,.94,-.5),M(245,245,240))
    def cupboard(c,u,t,pos):
        "Toby inside a cupboard with the doors ajar"
        wood=M(150,100,62)
        for dx in (-.85,.85): c((.55,2.7,.12),(dx,1.35,-.55),wood); c((.07,.2,.05),(dx*.72,1.3,-.63),M(255,205,70),.4)
        c((2.3,.14,.9),(0,2.76,-.15),wood*.85)
        held(c,u,t,pos)
    def bar(c,u,t,pos):
        x,y,z,s=pos['dad']; c((.5,.2,.08),(x,.98*s,z-.55),M(120,60,160),.15); c((.16,.18,.07),(x+.32,.98*s,z-.55),M(110,70,45))
    def heap(c,u,t,pos):
        held(c,u,t,pos)
        for i in range(9):
            r=random.Random(i); c((.3,.1,.22),(r.uniform(-1.6,1.6),.06,r.uniform(-.9,-.3)),M(*r.choice([(236,80,80),(80,170,230),(120,200,100),(240,190,60)])),.15)
    B_=dict(set='bedroom'); K_=dict(set='kitchen')
    SH=[
     S('n',"My mum can hear a crisp packet. From forty miles.",[(0,'close',(0,-.25,0,.9)),(.55,'two',(-.2,0,0,1))],
       dict(toby=still(0,0,'hold','scared'),mum=[k(0,-3.2,.5,'run','angry'),k(.55,-3.2,.5,'run','angry'),k(1,-1.15,.3,'point','angry')]),
       "SHE HEARD IT",R,fx=[(0,'boom'),(.55,'riser')],props=held,ears=[(.55,'mum')],sweat=[(.3,'toby')],hold=.05,**B_),
     S('mum',"Toby. Is that salt and vinegar?",[(0,'close','mum'),(.6,'face','mum')],
       dict(mum=still(0,0,'talk','smug')),"40 MILES AWAY",Y,fx=[(.05,'boing')],props=desk,ears=[(0,'mum')],hold=.05,**K_),
     S('toby',"You're at work! In another city!",[(0,'two',(0,0,0,1)),(.55,'close','toby')],
       dict(toby=still(0,0,'phone','scared')),"ANOTHER CITY",C,fx=[(.55,'squeak')],flinch=[(0,'toby')],props=held,hold=0,**B_),
     S('mum',"I was in a meeting. I've left the meeting.",[(0,'push',(0,0,0,1))],
       dict(mum=[k(0,0,0,'talk','ok'),k(.5,0,0,'talk','smug'),k(.55,0,0,'run','angry'),k(1,-2.6,-.2,'run','angry')]),
       "SHE LEFT",R,fx=[(.55,'boom')],props=desk,ears=[(0,'mum')],hold=.05,**K_),
     S('n',"So I hid in a cupboard and sucked one. Silently.",[(0,'wide',(0,0,0,1)),(.6,'push',(0,0,0,.9))],
       dict(toby=still(0,0,'hold','scared')),"SILENT",Y,fx=[(.7,'squeak')],props=cupboard,sweat=[(.4,'toby')],hold=.1,set='bedroom'),
     S('mum',"I can hear you not chewing.",[(0,'two',(.3,0,0,1)),(.5,'close','mum')],
       dict(toby=still(0,0,'hold','scared'),mum=still(1.45,-.1,'talk','smug')),"NOT CHEWING",G,
       fx=[(0,'thud'),(.5,'ding')],props=held,ears=[(0,'mum')],flinch=[(0,'toby')],double=[(.15,'toby')],look='mum',hold=.05,**B_),
     S('dad',"I hid a chocolate bar in 1998. Still haven't had it.",[(0,'close','dad'),(.6,'two',(0,0,0,1))],
       dict(dad=still(0,0,'talk','sad')),"SINCE 1998",C,props=bar,hold=.15,**K_),
     S('n',"What can't you open quietly? Ask my mum, because",[(0,'push',(0,-.2,0,.9))],
       dict(toby=still(0,0,'hold','scared'),mum=still(-1.15,.3,'point','angry')),"WHAT GIVES YOU AWAY?",G,
       fx=[(.1,'ding'),(.6,'riser')],props=heap,ears=[(0,'mum')],look='toby',hold=0,**B_),
    ]
