import math
from common import both,face
def setup(g):
    globals().update(g)
    global SH
    R,G,C=R_,G_,C_
    F.VOICES.update(moon=V({'am_fenrir':1},.98,(1,.92,.5),.8,',aecho=0.8:0.7:70:0.3'))
    def moon(x=0,y=3.0,z=3.0,s=1.0,mood='ok',talk=False,bill=False):
        def p(c,u,t,pos):
            yy=y+math.sin(t*1.6)*.08
            for i in range(11):
                dy=(i-5)*.2; w=2*math.sqrt(max(.08,1.15**2-dy*dy))
                c((w*s,.205*s,.5*s),(x,yy+dy*s,z),rgb(255,238,160),.75)
            for dx,dy_,d in ((-.75,.55,.24),(.72,-.45,.3),(.55,.68,.16),(-.7,-.55,.18)):
                c((d*s,d*s,.04),(x+dx*s,yy+dy_*s,z-.27*s),rgb(215,195,125),.5)
            face(c,rgb,x,yy,z-.29*s,t,mood,talk,1.25*s)
            if bill:
                c((.6*s,.75*s,.05),(x+.8*s,yy-.85*s,z-.5*s),rgb(250,250,250),.6)
                for i in range(3): c((.4*s,.05*s,.02),(x+.8*s,yy-(.7+i*.14)*s,z-.54*s),rgb(60,60,70))
                c((.3*s,.12*s,.02),(x+.8*s,yy-1.12*s,z-.54*s),rgb(230,40,50),.6)
        return p
    def lamp(on=True,x=.55,z=-.3):
        def p(c,u,t,pos):
            c((.5,.08,.4),(x,.05,z),rgb(70,70,80)); c((.09,1.3,.09),(x,.7,z),rgb(70,70,80))
            c((.6,.4,.5),(x,1.45,z),rgb(255,220,130) if on else rgb(110,110,120),.9 if on else 0)
        return p
    def torch(c,u,t,pos):
        x,y,z,s=pos['toby']
        c((.18,.45,.18),(x+.5,y+1.55,z-.45),rgb(220,60,60)); c((.28,.14,.28),(x+.5,y+1.82,z-.45),rgb(200,200,210)); c((.2,.06,.2),(x+.5,y+1.92,z-.45),rgb(255,250,180),1)
    def money(c,u,t,pos):
        for i in range(18):
            q=(t*.5+i*.17)%1
            c((.3,.16,.03),(math.sin(i*4.1)*1.8,4.0-q*3.9,-.3+math.cos(i*2.3)*.8),rgb(110,210,120),.4)
    def window(c,u,t,pos):
        for dx,dy,w,h in ((0,1.15,2.9,.16),(0,-1.15,2.9,.16),(-1.45,0,.16,2.4),(1.45,0,.16,2.4)):
            c((w,h,.12),(.9+dx,2.25+dy,2.6),rgb(245,245,245),.2)
    def bedprop(c,u,t,pos):
        c((2.2,.3,1.0),(0,.25,.2),rgb(150,100,60)); c((2.1,.16,.9),(0,.46,.2),rgb(120,160,240))
    N=dict(set='night')
    SH=[
 S('n',"You use a night light once. The moon sends you a bill.",[(0,'wide',(0,0,0,1.0)),(.55,'crash',(0,1.5,3,1.0))],
   dict(toby=[k(0,0,0,'idle','ok'),k(.55,0,0,'idle','ok'),k(.7,0,0,'panic','scared',hop=.7),k(1,0,0,'panic','scared')]),"YOU GOT MAIL",C,fx=[(.55,'boom')],props=moon(0,3.4,3,bill=True),**N),
 S('moon',"You owe me forty dollars.",[(0,'push',(0,1.3,3,1.0)),(.55,'crash',(0,1.6,3,1.0))],
   dict(toby=still(-1.2,0,'idle','scared')),"PAY UP",R,fx=[(0,'thud'),(.55,'cash')],props=moon(0,3.1,3,mood='angry',talk=True),hold=.5,**N),
 S('toby',"For what? You're just up there!",[(0,'low','toby'),(.6,'close','toby')],
   dict(toby=still(-.3,0,'point','angry')),"FOR WHAT?",C,props=moon(.7,3.2,3.4,s=.8),**N),
 S('moon',"Moonlight. Every night. Since you were born.",[(0,'wide',(0,0,0,1.0)),(.5,'push',(0,1.3,3,1.0))],
   dict(toby=still(-.9,0,'idle','scared')),"RENT DUE",R,fx=[(.5,'gavel')],props=moon(.2,3.1,3,mood='angry',talk=True,bill=True),**N),
 S('n',"You run away. But the moon is very good at following.",[(0,'side','toby'),(.55,'wide','toby')],
   dict(toby=[k(0,-4,0,'run','scared'),k(1,4,0,'run','scared')]),"IT'S FOLLOWING",R,fx=[(0,'riser'),(.55,'boing')],props=lambda c,u,t,pos:moon(pos['toby'][0]-.2,2.5,2.4,s=.6,mood='angry')(c,u,t,pos),hold=.5,**N),
 S('mum',"Toby, there's a moon at the window asking for money.",[(0,'push','mum'),(.55,'wide',(.2,0,0,1.0))],
   dict(mum=still(-.6,0,'point','scared',yaw=-.6),toby=still(-1.8,.3,'idle','scared',yaw=-.6)),"MUM!",C,fx=[(.55,'ding')],props=both(window,moon(.9,2.2,3.4,s=.9))),
 S('toby',"Tell him I'm not home.",[(0,'crash','toby'),(.55,'side','toby')],
   dict(toby=[k(0,0,0,'talk','scared'),k(.55,0,0,'kneel','scared'),k(1,0,0,'kneel','scared')]),"NOT HOME",G,fx=[(.55,'squeak')],props=lambda c,u,t,pos:c((1.1,.75,.4),(0,.38,-.65),rgb(230,80,80)) if u>.55 else None),
 S('moon',"I can see you. I'm the moon.",[(0,'crash',(0,1.3,3,1.0)),(.5,'push',(0,1.3,3,1.0))],
   dict(toby=still(-1.1,0,'idle','scared')),"I SEE YOU",R,fx=[(0,'boom')],props=moon(0,2.9,2.4,s=1.25,mood='ok',talk=True),hold=.6,**N),
 S('n',"You offer him a torch. He is deeply insulted.",[(0,'wide',(0,0,0,1.0)),(.55,'crash',(0,1.3,3,1.0))],
   dict(toby=still(-.7,0,'reach','happy')),"INSULTED",C,fx=[(.55,'scream')],props=both(torch,lambda c,u,t,pos:moon(.3,3.1,3,mood='ok' if u<.55 else 'angry')(c,u,t,pos)),**N),
 S('n',"So you get a job. Holding a lamp so he can sleep.",[(0,'side','toby'),(.55,'crane','toby')],
   dict(toby=[k(0,-2.4,0,'carry','sad'),k(.5,0,0,'reach','sad'),k(1,0,0,'reach','sad')]),"NEW JOB",G,fx=[(.5,'ding')],props=both(lambda c,u,t,pos:lamp(True,pos['toby'][0]+.85,.6)(c,u,t,pos),moon(.6,3.6,3.4,s=.8,mood='happy'),money),**N),
 S('moon',"Bad news. I'm full tonight. Full price.",[(0,'wide',(0,.6,2,1.0)),(.5,'push',(0,1.3,3,1.0))],
   dict(toby=[k(0,-2.3,1.4,'idle','sad'),k(.6,-2.3,1.4,'panic','scared'),k(1,-2.3,1.4,'panic','scared')]),"FULL PRICE",R,fx=[(0,'cash'),(.6,'boom')],props=both(moon(.0,3.1,3,s=1.3,mood='happy',talk=True,bill=True)),hold=.6,**N),
 S('n',"Send this to someone who owes you money.",[(0,'wide',(0,0,0,1.0)),(.5,'push','toby')],
   dict(toby=still(-.4,0,'wave','sad')),None,props=both(lamp(x=.9),moon(.5,3.2,3,mood='happy'),money),hold=1.2,nxt="FOLLOW FOR MORE",**N),
    ]
NAME="The Moon Is Following Me For Money"
