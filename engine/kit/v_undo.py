# I Found The Undo Button (idea 34, what-if)
from look import *
import look
NAME="I Found The Undo Button"
MUSIC='lofi'
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    M=rgb
    def empty():
        o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(34)
        for i in range(-14,15):
            for j in range(-8,12): c((1.5,.2,1.5),(i*1.5,-.1,j*1.5),M(120,180,90)*r.uniform(.9,1.08))
        for hx in (-6.5,0,6.5):   # bare foundations where the houses were
            c((4.6,.04,2.6),(hx,.02,8.5),M(176,156,128)); c((4.2,.05,2.2),(hx,.025,8.5),M(150,130,104))
            c((1.0,1.9,.1),(hx+.3,.95,7.3),M(128,76,44)); c((.09,.09,.08),(hx+.6,.9,7.2),M(255,205,70),.4)   # only the doors are left
        for _ in range(500): c((.04,r.uniform(.05,.14),.04),(r.uniform(-10,10),.05,r.uniform(-4,7)),M(80,150,60)*r.uniform(.8,1.3))
        return np.concatenate(o)
    g['script'].SETS['empty']=(empty(),g['script'].SETS['kitchen'][1] if False else dict(sun=(-.4,.75,-.55),sc=(1.0,.94,.84),top=(.3,.55,.9),low=(.8,.9,1),amb=(.55,.57,.66),fog=(.75,.85,.95),aur=0,stars=0))
    def button(c,u,t,pos):
        x,y,z,s=pos['toby']; y_=y+1.02*s; press=.03 if (t*5)%2<1 else 0
        c((.46,.14,.3),(x,y_,z-.5),M(70,74,90)); c((.3,.13,.22),(x,y_+.12-press,z-.5),M(235,50,60),.35)
    def house(c,x,z,k_):
        "a house that shrinks to nothing as k_ goes 1 -> 0"
        if k_<=0: return
        c((2.2*k_,1.8*k_,1*k_),(x,.9*k_,z),M(226,204,160)); c((2.6*k_,.45*k_,1.2*k_),(x,2.0*k_,z),M(150,72,60)); c((1.7*k_,.45*k_,1*k_),(x,2.4*k_,z),M(150,72,60))
        c((.5*k_,.9*k_,.06),(x,.45*k_,z-.52*k_),M(128,76,44))
        for d in (-.65,.65): c((.45*k_,.45*k_,.06),(x+d*k_,1.15*k_,z-.52*k_),M(118,178,228),.3)
    def vanishing(c,u,t,pos):
        button(c,u,t,pos)
        for i,(x,z) in enumerate(((-2.3,2.6),(2.3,2.4),(.1,4.4))): house(c,x,z,max(0,min(1,(.3+i*.28-u)*7)))
    def one(c,u,t,pos): button(c,u,t,pos)
    def sandwich(c,u,t,pos):
        button(c,u,t,pos)
        for dy,col,w in ((.05,(220,170,90),.5),(.11,(110,180,70),.56),(.16,(235,90,80),.52),(.22,(220,170,90),.5)): c((w,.06,w*.8),(.75,dy,-.5),M(*col))
    E_=dict(set='empty')
    SH=[
     S('n',"I pressed undo, and the town left.",[(0,'two',(0,0,0,1.0)),(.55,'push',(0,.1,0,1.05))],
       dict(toby=still(0,0,'hold','scared')),"OOPS",R_,fx=[(0,'boom'),(.25,'boing')],props=vanishing,sweat=[(.6,'toby')],hold=.1,**E_),
     S('toby',"I only dropped a sandwich!",[(0,'close','toby'),(.55,'two',(.3,0,0,1.0))],
       dict(toby=still(0,0,'hold','sad')),"ONE SANDWICH",C_,props=sandwich,hold=.1,**E_),
     S('toby',"So I kept pressing. Like, a thousand times.",[(0,'face','toby'),(.45,'wide',(0,.3,0,1.2))],
       dict(toby=still(0,0,'hold','happy')),"x 1000",(1,.85,.15),props=vanishing,fx=[(.5,'thud'),(.75,'thud')],hold=.1,**E_),
     S('mum',"Toby. Where is the post office?",[(0,'close','mum'),(.6,'two',(0,0,0,1.0))],
       dict(mum=still(.75,0,'sip','ok'),toby=still(-.85,0,'hold','scared',yaw=-.4)),"MUM NOTICED",R_,props=one,look='mum',hold=.15,**E_),
     S('toby',"Probably fine.",[(0,'face','toby')],
       dict(toby=still(0,0,'hold','ok')),"PROBABLY FINE",G_,props=one,stare=('toby',.1),fx=[(.5,'ding')],hold=.5,**E_),
     S('dad',"Good news! You also undid our mortgage.",[(0,'close','dad'),(.55,'push',(0,0,0,1.05))],
       dict(dad=still(0,0,'cheer','happy'),toby=still(-1.35,0,'hold','happy',yaw=-.4),mum=still(1.35,.1,'sip','ok',yaw=.4)),"NO MORTGAGE",(1,.85,.15),props=one,fx=[(.5,'cash')],look='dad',hold=.15,**E_),
     S('mum',"Touch redo and you're grounded.",[(0,'close','mum')],
       dict(mum=still(0,0,'point','angry'),toby=still(-1.3,0,'hold','scared',yaw=-.4)),"NO REDO",R_,props=one,flinch=[(.55,'toby')],hold=.15,**E_),
     S('n',"Would you press redo? Think carefully, because last time",[(0,'push',(0,.1,0,1.05))],
       dict(toby=still(0,0,'hold','scared')),"PRESS REDO?",G_,props=one,fx=[(.1,'ding'),(.6,'riser')],hold=0,**E_),
    ]
