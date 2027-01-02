# A Pigeon Stole My Identity (idea 36)
from look import *
import look, math, random
NAME="A Pigeon Stole My Identity"
MUSIC='sneaky'
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    M=rgb; R,G,C,Y=R_,G_,C_,(1,.85,.15)
    def office():
        o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(36)
        for i in range(-16,17): c((.5,.2,14),(i*.51,-.095,0),M(112,122,150)*r.uniform(.9,1.08))
        c((18,9,.3),(0,4.5,4.2),M(214,220,214))
        for x in (-3.4,0,3.4):
            c((2.2,1.8,.08),(x,3.0,4.0),M(240,240,245)); c((2.0,1.6,.06),(x,3.0,3.95),M(140,205,255),.5)
            for j in range(6): c((2.0,.05,.04),(x,2.35+j*.26,3.9),M(240,240,245))
        for x in (-3.2,3.2):   # other desks, grey monitors
            c((1.7,.1,.8),(x,.85,2.4),M(190,150,110)); c((1.5,.8,.1),(x,.4,2.6),M(120,126,140)); c((.7,.5,.08),(x,1.25,2.5),M(40,44,56))
        c((.5,.6,.5),(-2.0,.3,3.4),M(180,100,60)); 
        for i in range(14): c((.22,.3,.16),(-2.0+r.uniform(-.3,.3),.75+r.random()*.6,3.4+r.uniform(-.2,.2)),M(70,150,80)*r.uniform(.8,1.2))
        return np.concatenate(o)
    g['script'].SETS['office']=(office(),g['script'].SETS['kitchen'][1])
    DX=.85   # the desk
    def desk(c):
        c((1.5,.12,.8),(DX,.78,-.1),M(196,150,104))
        for d in (-.66,.66): c((.1,.72,.7),(DX+d,.36,-.1),M(140,104,70))
        c((.5,.09,.25),(DX-.3,.89,-.35),M(60,64,78))
    def bird(c,t,x,y,z,s=2.3,tie=True):
        look.pigeon(c,x,z,t,M,y=y,s=s)
        if tie: c((.07*s,.04*s,.03),(x-.13*s,y+.3*s,z-.13*s),M(220,50,60),.3); c((.05*s,.13*s,.02),(x-.13*s,y+.21*s,z-.135*s),M(220,50,60),.3)
    def mine(c,u,t,pos):   # the pigeon on Toby's desk
        desk(c); bird(c,t,DX+.1,.84,-.15); look.feathers(c,DX,1.6,-.2,t,M)
    def lanyard(c,u,t,pos):
        mine(c,u,t,pos); c((.34,.22,.02),(DX+.4,.98,-.52),M(250,250,250),.2); c((.1,.12,.01),(DX+.32,.98,-.535),M(240,170,130)); c((.14,.03,.01),(DX+.46,1.0,-.535),M(40,40,50))
    def seeds(c,u,t,pos):
        mine(c,u,t,pos); r=random.Random(5)
        for i in range(int(20+60*u)): c((.04,.02,.03),(DX+r.uniform(-.65,.65),.85,-.1+r.uniform(-.35,.3)),M(232,196,90),.2)
    def pet(c,u,t,pos):   # Mum's kitchen: the new son at the table
        c((1.3,.1,.8),(.6,.75,-.1),M(196,150,104)); bird(c,t,.55,.8,-.15); c((.3,.04,.22),(.1,.82,-.35),M(245,245,245)); c((.18,.06,.14),(.1,.86,-.35),M(196,140,80))
        look.feathers(c,.6,1.5,-.2,t,M,6)
    def roost(c,u,t,pos):
        x,y,z,s=pos['toby']; bird(c,t,x+1.0,0,z-.2,1.9)
        r=random.Random(7)
        for i in range(40): c((.05,.025,.04),(x+r.uniform(-.8,1.4),.02,z+r.uniform(-.7,.2)),M(232,196,90),.2)
        look.feathers(c,x+.5,1.7,z,t,M)
    O_=dict(set='office'); P_=(DX+.1,.35,-.15,.7)
    SH=[
     S('n',"A pigeon stole my identity. And my desk.",[(0,'close',P_),(.55,'two',(0,0,0,1.05))],
       dict(toby=still(-1.0,0,'reach','scared',yaw=-.4)),"HE'S ME",R,fx=[(0,'boom'),(.25,'boing')],props=lanyard,sweat=[(.6,'toby')],gasp=[(.55,'toby')],hold=.05,**O_),
     S('toby',"I'm Toby! He is a pigeon!",[(0,'face','toby'),(.55,'two',(0,0,0,1.0))],
       dict(toby=still(-.9,0,'point','angry',yaw=-.4)),"I'M TOBY",C,props=lanyard,hold=.05,**O_),
     S('rich',"Toby is on time. You are late, and large.",[(0,'close','rich'),(.6,'two',(-.4,0,0,1.2))],
       dict(rich=still(-.35,0,'point','smug'),toby=still(-1.4,.3,'idle','sad',yaw=-.6)),"LATE AND LARGE",Y,props=mine,look='rich',fx=[(.6,'thud')],hold=.05,**O_),
     S('n',"He typed one report. It was seeds. They promoted him.",[(0,'push',P_),(.65,'two',(0,0,0,1.05))],
       dict(toby=still(-1.0,0,'idle','scared',yaw=-.4)),"PROMOTED",G,props=seeds,fx=[(.7,'cash')],gasp=[(.68,'toby')],hold=.05,**O_),
     S('mum',"My new son actually eats his crusts.",[(0,'close','mum'),(.55,'two',(0,0,0,1.0))],
       dict(mum=still(-.7,0,'sip','happy')),"NEW SON",R,props=pet,look='mum',hold=.1,set='kitchen'),
     S('toby',"Fine. Then I'll be the pigeon.",[(0,'face','toby'),(.55,'two',(.3,0,0,1.0))],
       dict(toby=still(-.4,0,'cheer','smug')),"NEW PLAN",C,fx=[(.6,'boing')],props=roost,hold=.1,set='yard'),
     S('n',"No rent. No meetings. Would you swap? Careful, because",[(0,'push',(.2,0,0,1.1))],
       dict(toby=still(-.4,0,'idle','happy')),"WOULD YOU SWAP?",G,fx=[(.1,'ding'),(.6,'riser')],props=roost,hold=0,set='yard'),
    ]
