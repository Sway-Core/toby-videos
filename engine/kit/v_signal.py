# Our Neighbour Is Stealing My Dad (Dad WiFi, part 2)
from look import *
import look
NAME="Our Neighbour Is Stealing My Dad"
MUSIC='lofi'
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    M=rgb
    F.CAST['man']=dict(F.CAST['dad'],coat=M(250,190,50),legs=M(70,60,56),hair=M(30,22,18),s=1.08,pattern=None,shoe=M(150,90,60))
    F.VOICES['man']=({'bm_george':1},1.08,(1,.85,.2),1.0,'highpass=f=60')
    st=look.life(rgb)
    def bars(c,pos,t,n=3,who='dad'):
        x,y,z,s=pos[who]
        for i in range(4):
            on_=i<n; h=.2+i*.14
            c((.17,h*1.3,.1),(x-.36+i*.24,y+2.12*s+h*.65+math.sin(t*4)*.03,z-.1),M(80,255,120) if on_ else M(110,110,120),1 if on_ else 0)
    def phone(c,pos,who):
        x,y,z,s=pos[who]; c((.2,.34,.06),(x-.28,y+1.15*s,z-.6),M(30,30,40)); c((.15,.27,.02),(x-.28,y+1.15*s,z-.64),M(140,220,255),1)
    def wifi(c,u,t,pos): st(c,u,t,pos); bars(c,pos,t)
    def leech(c,u,t,pos): st(c,u,t,pos); bars(c,pos,t); phone(c,pos,'man')
    def low_(c,u,t,pos): st(c,u,t,pos); bars(c,pos,t,1)
    def scroll(c,u,t,pos):
        "terms and conditions that never end"
        st(c,u,t,pos); bars(c,pos,t,4)
        x,y,z,s=pos['man']; q=min(1,u*1.6)
        c((.66,.72,.05),(x,1.22,z-.55),M(252,252,246),.25)
        c((.66,q*1.0+.05,.05),(x,max(.03,.86-q*.5),z-.55),M(252,252,246),.25)
        for i in range(12):
            yy=1.5-i*.11
            if yy>.86-q: c((.5-(i%3)*.08,.028,.02),(x,yy,z-.6),M(60,60,76))
    def bored(c,u,t,pos):
        scroll(c,u,t,pos); x,y,z,s=pos['man']; look.snooze(c,x+.3,2.1,z-.4,t,M)
    def tug(c,u,t,pos):
        st(c,u,t,pos); bars(c,pos,t,2)
    Y_=dict(set='yard')
    SH=[
     S('n',"Our neighbour is stealing my dad.",[(0,'push',(0,0,0,1.05)),(.55,'wide',(0,0,0,1))],
       dict(dad=[k(0,-.5,0,'reach','scared'),k(1,.3,0,'reach','scared')],man=[k(0,.6,0,'reach','happy',yaw=1.2),k(1,1.4,0,'reach','happy',yaw=1.2)],toby=[k(0,-1.4,.1,'reach','scared',yaw=-1.2),k(1,-.7,.1,'reach','scared',yaw=-1.2)]),
       "GIVE HIM BACK",R,fx=[(0,'boom'),(.4,'squeak')],sweat=[(.2,'dad')],props=tug,hold=.05,**Y_),
     S('man',"Relax. I only need him for one film.",[(0,'two',(.4,0,0,1))],
       dict(man=still(1.0,0,'talk','smug'),dad=still(-.55,0,'idle','sad')),"ONE FILM",Y,props=leech,look='man',hold=.05,**Y_),
     S('dad',"Son, I think he's using me.",[(0,'close','dad')],
       dict(dad=still(0,0,'talk','sad')),"BUFFERING...",C,fx=[(.5,'squeak')],props=low_,hold=.05,**Y_),
     S('mum',"Thirty years married. Change the password.",[(0,'two',(0,0,0,1)),(.55,'close','mum')],
       dict(mum=still(-.8,0,'point','angry'),dad=still(.9,0,'idle','scared')),"NEW PASSWORD",R,fx=[(.6,'thud')],flinch=[(.6,'dad')],props=wifi,look='mum',hold=.05,**Y_),
     S('man',"I guessed it. It's your anniversary. He forgot. I didn't.",[(0,'low','man'),(.55,'two',(0,0,0,1))],
       dict(man=still(.8,0,'point','smug'),mum=still(-1.0,0,'idle','angry'),dad=still(2.0,.4,'idle','scared')),"HE FORGOT?!",R,fx=[(.55,'boom')],sweat=[(.65,'dad')],props=wifi,hold=.1,**Y_),
     S('n',"So Dad made him accept the terms and conditions.",[(0,'two',(.4,0,0,1)),(.6,'push',(1.0,0,0,1.08))],
       dict(man=still(1.0,0,'read','ok'),dad=still(-.7,0,'point','smug')),"TERMS & CONDITIONS",G,fx=[(0,'ding')],props=scroll,look='man',hold=.1,**Y_),
     S('n',"That was on Tuesday.",[(0,'wide',(.4,0,0,1))],
       dict(man=still(1.0,0,'read','sad'),dad=still(-.7,0,'sip','happy')),"DAY FOUR",Y,fx=[(.5,'thud')],props=bored,hold=.3,**Y_),
     S('n',"Would you click accept? He did, and now",[(0,'push',(.2,0,0,1.05))],
       dict(dad=still(-.4,0,'reach','scared'),man=still(.8,0,'reach','happy',yaw=1.2)),"WOULD YOU ACCEPT?",G,fx=[(.1,'ding'),(.6,'riser')],props=tug,hold=0,**Y_),
    ]
