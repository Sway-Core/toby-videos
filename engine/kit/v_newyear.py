# My Dad Refuses To Leave 2026 (New Year, family)
from look import *
import look, math, random
NAME="My Dad Refuses To Leave 2026"
MUSIC='sneaky'
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    M=rgb
    g['script'].SETS['nye']=(g['YARD'],dict(sun=(-.4,.75,-.55),sc=(.75,.74,.95),top=(.02,.03,.12),low=(.14,.16,.34),amb=(.6,.6,.8),fog=(.1,.12,.25),aur=0,stars=1))
    def clock(c,u,t,pos):
        x,y,z,s=pos['dad']; look.clock(c,x,y+1.05*s,z-.6,t,rgb,.6)
    def batteries(c,u,t,pos):
        clock(c,u,t,pos)
        r=random.Random(31)
        for _ in range(26):
            x,z=r.uniform(-1.6,1.6),r.uniform(-1.1,.2)
            c((.1,.24,.1),(x,.13,z),M(60,200,110)); c((.05,.05,.05),(x,.27,z),M(230,230,235))
    def boom(c,u,t,pos):
        clock(c,u,t,pos); look.fireworks(c,t,rgb)
    def sky(c,u,t,pos): look.fireworks(c,t,rgb)
    E_=dict(set='nye')
    dad_=lambda pose,mood,x=0: still(x,0,pose,mood)
    SH=[
     S('n',"My Dad refuses to leave twenty twenty six.",[(0,'close','dad'),(.55,'two',(0,0,0,1.0))],
       dict(dad=dad_('hold','angry')),"NOT GOING",R_,props=clock,fx=[(0,'boom')],hold=.1,**E_),
     S('toby',"Dad! It's nearly midnight!",[(0,'face','toby'),(.55,'two',(0,0,0,1.0))],
       dict(toby=still(-.8,0,'point','scared',yaw=-.4),dad=dad_('hold','ok',.7)),"11:59",C_,props=clock,fx=[(.5,'riser')],hold=.1,**E_),
     S('dad',"I only just learned to write it.",[(0,'close','dad')],
       dict(dad=dad_('hold','sad')),"ONE MORE YEAR",(1,.85,.15),props=clock,hold=.1,**E_),
     S('n',"So he took the batteries out of every clock.",[(0,'two',(0,0,0,1.05)),(.55,'push',(0,.1,0,1.05))],
       dict(dad=dad_('hold','happy')),"EVERY CLOCK",R_,props=batteries,fx=[(.3,'thud')],hold=.1,**E_),
     S('mum',"Darling. Midnight doesn't need batteries.",[(0,'close','mum'),(.6,'two',(0,0,0,1.0))],
       dict(mum=still(-.8,0,'sip','ok'),dad=dad_('hold','scared',.7)),None,props=batteries,look='mum',hold=.1,**E_),
     S('toby',"Three! Two! One!",[(0,'face','toby'),(.55,'wide',(0,.3,0,1.2))],
       dict(toby=still(-.8,0,'cheer','happy'),mum=still(1.5,.2,'sip','ok'),dad=dad_('hold','scared',.4)),"3 2 1",G_,props=boom,fx=[(.6,'boom'),(.85,'boom')],flinch=[(.6,'dad')],hold=.25,**E_),
     S('dad',"Nope. Happy December the thirty second.",[(0,'close','dad'),(.6,'push',(0,0,0,1.05))],
       dict(dad=dad_('cheer','happy')),"DEC 32",(1,.85,.15),props=sky,fx=[(.6,'ding')],hold=.35,**E_),
     S('n',"Which year would you stay in? Answer fast, because",[(0,'push',(0,.1,0,1.05))],
       dict(dad=dad_('hold','happy',.5),toby=still(-.8,0,'idle','scared',yaw=-.4)),"WHICH YEAR?",G_,props=boom,fx=[(.6,'riser')],hold=0,**E_),
    ]
