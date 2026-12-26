# My Mum Made Me The Dinner Table (chair, part 3)
from look import *
import look
NAME="My Mum Made Me The Dinner Table"
MUSIC='sneaky'
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    M=rgb
    wood,dark,white=M(168,108,66),M(122,76,46),M(250,250,244)
    def bowl(c,x,y,z,t):
        c((.34,.12,.3),(x,y+.06,z),white); c((.26,.02,.22),(x,y+.125,z),M(240,140,40),.3); look.steam(c,x,y+.18,z,t,M,6,.7)
    def turkey(c,x,y,z,t):
        c((.7,.05,.42),(x,y+.025,z),white); c((.46,.3,.32),(x,y+.2,z),M(186,108,42)); c((.34,.12,.26),(x,y+.38,z),M(204,128,52))
        for d in (-1,1): c((.2,.1,.1),(x+d*.28,y+.24,z-.06),M(170,96,38)); c((.08,.08,.08),(x+d*.4,y+.3,z-.06),white)
        look.steam(c,x,y+.5,z,t,M,6)
    def top(c,pos,t,feast=False,bird=False):
        "a tabletop balanced on Toby's hands"
        x,y,z,s=pos['toby']; h=1.74+y+abs(math.sin(t*7+len('toby')*1.9))*.1
        c((2.1,.1,.9),(x,h,z),wood); c((2.14,.04,.94),(x,h+.07,z),M(226,92,92))
        for d in (-1,1): c((.1,.3,.1),(x+d*.95,h-.18,z),dark)
        bowl(c,x-.7,h+.09,z,t); bowl(c,x+.72,h+.09,z,t+.4)
        if feast: turkey(c,x,h+.09,z,t)
        if bird: look.pigeon(c,x+.28,z-.3,t,M,y=h+.1,s=.9)
    def plain(c,u,t,pos): top(c,pos,t)
    def feast(c,u,t,pos): top(c,pos,t,True)
    def gerald(c,u,t,pos): top(c,pos,t,True,True)
    def crash(c,u,t,pos):
        q=min(1,u*2.2); x0=pos['toby'][0]
        for i in range(16):
            a=i*2.4; d=q*(.5+(i%5)*.28); h=max(.08,1.9+q*(1.4+(i%3)*.4)-q*q*3.4)
            col=(M(186,108,42),white,M(240,140,40),M(120,190,90))[i%4]
            c((.2,.13,.14),(x0+math.cos(a)*d*1.3,h,-.2+math.sin(a)*d*.5),col,.1)
        c((2.1,.1,.9),(x0+.2,max(.06,1.9-q*1.85),.5),wood)
    def stand(c,u,t,pos):
        x,y,z,s=pos['toby']; h=1.82+y
        c((.1,.55,.1),(x,h-.05,z+.15),dark)
        for d,col,w in ((-.62,M(70,110,200),.5),(.62,M(232,104,152),.46),(0,M(250,190,60),.4)):
            yy=h+.2 if d==0 else h-.25
            c((w,.62,.2),(x+d,yy,z+.02),col); c((w*.5,.14,.22),(x+d,yy+.34,z+.02),col*.8)
    SH=[
     S('n',"My mum needed a table. So she used me.",[(0,'push',(0,0,0,1.05)),(.55,'face','toby')],
       dict(toby=still(0,0,'cheer','scared')),"I'M THE TABLE",R,fx=[(0,'boom')],props=plain,set='kitchen',sweat=[(.1,'toby'),(.55,'toby')],hold=.05),
     S('mum',"Stand still, sweetie. That soup is hot.",[(0,'two',(.4,0,0,1))],
       dict(toby=still(-.2,0,'cheer','scared'),mum=still(1.55,-.1,'sip','happy')),"HOT SOUP",Y,fx=[(.5,'squeak')],props=plain,set='kitchen',hold=.05),
     S('toby',"Mum! I'm your son!",[(0,'crash','toby')],
       dict(toby=still(0,0,'cheer','angry')),"I'M YOUR SON",R,props=plain,set='kitchen',hold=.05),
     S('dad',"Great table, though.",[(0,'two',(-.4,0,0,1))],
       dict(toby=still(.2,0,'cheer','sad'),dad=still(-1.5,-.1,'point','happy')),"DAD...",C,fx=[(.6,'thud')],props=plain,set='kitchen',hold=.05),
     S('n',"Then Gran put the turkey on.",[(0,'wide',(0,0,0,1)),(.5,'push',(0,0,0,1.05))],
       dict(toby=still(0,0,'cheer','scared'),gran=still(1.6,-.2,'give','happy',yaw=.8)),"THE TURKEY",R,fx=[(0,'thud')],flinch=[(.02,'toby')],sweat=[(.45,'toby')],props=feast,set='kitchen',hold=.1),
     S('n',"And Gerald the pigeon came for dinner.",[(0,'push',(0,0,0,1.05))],
       dict(toby=still(0,0,'cheer','scared')),"GERALD. NO.",Y,fx=[(0,'boing'),(.6,'riser')],props=gerald,set='kitchen',hold=.1),
     S('n',"I lasted four seconds.",[(0,'wide',(0,0,0,1))],
       dict(toby=still(0,0,'reach','scared'),mum=still(1.5,0,'sip','ok'),dad=still(-1.5,0,'cheer','scared')),"CRASH",R,fx=[(0,'boom')],props=crash,set='kitchen',land=[(.25,(0,.05,-.2))],hold=.15),
     S('mum',"That's it. No more being a table. Now you're the coat stand.",[(0,'two',(.5,0,0,1)),(.6,'face','toby')],
       dict(toby=still(-.3,0,'cheer','sad'),mum=still(1.35,0,'point','angry')),"COAT STAND?!",C,fx=[(.6,'boom')],props=stand,set='kitchen',look='mum',stare=('toby',.68),hold=.1),
     S('n',"Chair, table or coat stand? Pick fast, because",[(0,'push',(0,0,0,1.05))],
       dict(toby=still(0,0,'cheer','scared')),"WHICH WOULD YOU BE?",G,fx=[(0,'ding'),(.6,'riser')],props=stand,set='kitchen',hold=0),
    ]
