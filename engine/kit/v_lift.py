from hand import *
from common import both,face
import hand
def mix(g): hand.mix(g,NAME)
NAME="The Lift Only Goes Sideways"
def setup(g):
    globals().update(g)
    global SH
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    def lift(speed=0.0,openx=0):
        "steel lift car; the corridor behind the window slides past sideways"
        def p(c,u,t,pos):
            wall(c,rgb,(70,75,90),(120,125,140))
            for sx in (-1.55,1.55): c((.18,3.4,2.0),(sx,1.7,.5),rgb(175,185,200))
            c((3.3,.2,2.2),(0,3.45,.5),rgb(175,185,200)); c((.9,.06,.5),(0,3.3,.4),rgb(255,250,220),1)
            c((3.1,.9,.1),(0,.45,1.45),rgb(160,170,188)); c((3.1,.7,.1),(0,3.05,1.45),rgb(160,170,188))
            for sx in (-1.3,1.3): c((.5,1.8,.1),(sx,1.8,1.45),rgb(160,170,188))
            for i in range(-4,5):
                x=(i*1.3+t*speed*3)%10.4-5.2
                c((.6,2.4,.08),(x,1.6,2.6),rgb(*[(235,110,100),(100,180,235),(240,200,90),(130,210,130)][i%4]),.15); c((.09,.09,.06),(x+.18,1.5,2.53),rgb(255,230,120),.6)
            for j in range(3):
                for i in range(2): c((.13,.13,.05),(1.0+i*.2,1.55-j*.2,.0+.9),rgb(255,215,60) if (i+j*2)==int(t*3)%6 else rgb(230,230,235),.7)
        return p
    def bath(c,u,t,pos):
        wall(c,rgb,(150,215,220),(235,240,245),(130,195,200))
        c((2.0,.7,.9),(.8,.38,0),rgb(250,250,252),.15); c((2.1,.1,1.0),(.8,.76,0),rgb(225,230,240))
        q=random.Random(6)
        for i in range(28):
            s=q.uniform(.12,.28); c((s,s,s),(q.uniform(-.1,1.7),.8+s/2+math.sin(t*3+i)*.03,q.uniform(-.5,-.2)),rgb(255,255,255),.45)
        c((.08,1.8,.08),(2.0,1.4,.5),rgb(190,195,210)); c((.3,.12,.2),(1.85,2.3,.4),rgb(190,195,210))
        c((.22,.16,.2),(-.0,1.0,-.55),rgb(255,215,40),.4); c((.14,.13,.13),(-.06,1.13,-.58),rgb(255,215,40),.4)
    def soup(c,u,t,pos):
        c((2.0,.12,.9),(0,.82,-.55),rgb(160,100,60))
        for x in (-.85,.85): c((.12,.8,.12),(x,.4,-.55),rgb(120,75,45))
        c((.6,.2,.45),(.0,.98,-.6),rgb(250,250,250),.2); c((.5,.04,.36),(0,1.09,-.6),rgb(235,120,45),.3)
        for i in range(8):
            q=(t*.6+i/8)%1; c((.06,.1,.03),(math.sin(i*2.1+t)*.18,1.2+q*.8,-.6),rgb(245,245,245),.5*(1-q))
    def stamps(c,u,t,pos):
        x,y,z,s=pos['toby']
        c((.3,.24,.04),(x-.02,y+1.82*s,z-.3*s),rgb(250,250,245),.3); c((.2,.15,.04),(x-.02,y+1.82*s,z-.33*s),rgb(225,55,60),.4)
        c((.55,.2,.04),(x,y+1.0*s,z-.3*s),rgb(225,45,55),.4)
    def parcels(c,u,t,pos):
        q=random.Random(3)
        for x,z,s in ((-2.0,.8,.8),(-1.9,.8,.55),(1.9,1.0,.9),(2.5,.6,.5),(1.5,2.2,.7)):
            y=s/2 if s!=.55 else 1.1
            c((s,s,s),(x,y,z),rgb(195,145,90)); c((s*1.02,.1,s*1.02),(x,y,z),rgb(230,210,160))
    def tilt(c,u,t,pos):
        for i,(w,col) in enumerate(((2.6,(235,190,120)),)):
            x=-2.6+u*5.2
            c((2.4,1.8,1.0),(x,2.6,3.0),rgb(*col),.1); c((2.8,.4,1.2),(x,3.7,3.0),rgb(175,70,60)); c((1.8,.4,1.0),(x,4.05,3.0),rgb(175,70,60))
            c((.5,.6,.1),(x-.6,2.7,2.45),rgb(150,220,255),.7); c((.5,.9,.1),(x+.5,2.2,2.45),rgb(110,70,45))
            for j in range(5): c((.6,.06,.06),(x-1.7-j*.1,1.9+j*.3,3.0),rgb(255,255,255),.7)
    Yd=dict(set='yard')
    SH=[
 S('n',"You step into the lift, and press three.",[(0,'wide',(0,0,0,1.0)),(.55,'crash','toby')],
   dict(toby=[k(0,-1.0,-1.2,'walk','happy'),k(.4,0,0,'idle','happy'),k(.55,0,0,'point','happy'),k(1,0,0,'point','happy')]),"FLOOR 3",G,fx=[(0,'steps'),(.6,'ding')],props=lift(0)),
 S('n',"The lift goes left.",[(0,'crash','toby'),(.5,'wide',(0,0,0,1.0))],
   dict(toby=[k(0,0,0,'idle','scared'),k(.25,.7,0,'panic','scared'),k(1,.8,0,'panic','scared')]),"LEFT?!",R,fx=[(0,'scratch'),(.25,'thud')],props=lift(1.4),hold=.8),
 S('n',"Ding. You're in your neighbour's bathroom.",[(0,'wide',(0,0,0,1.0)),(.5,'push','gran')],
   dict(gran=still(.85,.25,'sit','scared',y=.45,yaw=1.05),toby=[k(0,-3.0,-.2,'walk','ok'),k(.6,-1.0,-.1,'idle','scared',yaw=-.8),k(1,-1.0,-.1,'idle','scared',yaw=-.8)]),"WRONG FLAT",Y,fx=[(0,'ding'),(.6,'squeak')],props=bath),
 S('gran',"Wipe your feet. Then pass me the shampoo.",[(0,'close','gran'),(.6,'wide',(0,0,0,1.0))],
   dict(gran=still(.85,.25,'sit','angry',y=.45,yaw=1.05),toby=still(-1.0,-.1,'idle','scared',yaw=-.8)),"SHAMPOO. NOW.",C,fx=[(.6,'boing')],props=bath),
 S('n',"You press the ground floor. It goes even more left.",[(0,'push','toby'),(.55,'low','toby')],
   dict(toby=[k(0,0,0,'point','scared'),k(.45,0,0,'point','scared'),k(.6,.9,0,'lie','scared'),k(1,.9,0,'lie','scared')]),"MORE LEFT",R,fx=[(.45,'scratch'),(.6,'thud')],props=lift(3.0)),
 S('n',"Ding. A man is eating soup. He is not surprised.",[(0,'wide',(0,0,0,1.0)),(.55,'crash','man')],
   dict(man=still(.3,.1,'sit','ok',yaw=1.05),toby=[k(0,-3.0,0,'walk','ok'),k(.5,-1.2,0,'idle','scared',yaw=-.8),k(1,-1.2,0,'idle','scared',yaw=-.8)]),"SOUP",Y,fx=[(0,'ding'),(.55,'cricket')],props=soup,hold=.4),
 S('man',"You're the third child today. Sit down.",[(0,'close','man'),(.55,'side','toby')],
   dict(man=still(.5,.1,'talk','ok',yaw=.5),toby=still(-1.0,0,'idle','scared',yaw=-.7)),"THIRD TODAY",G,fx=[(.55,'thud')],props=soup),
 S('n',"By lunch, every neighbour has received you at least twice.",[(0,'crane',(0,0,0,1.0)),(.5,'wide',(0,0,0,1.0))],
   dict(toby=[k(0,-3.0,0,'run','scared'),k(.33,0,0,'panic','scared',hop=1.0),k(.66,3.0,0,'run','scared',hop=1.0),k(1,-1.0,0,'run','scared')],man=still(-1.6,1.0,'point','angry',yaw=-.4),gran=still(0,1.6,'panic','scared'),finch=still(1.6,1.0,'point','angry',yaw=.4)),"DELIVERED x2",C,fx=[(0,'boing'),(.33,'boing'),(.66,'boing')],props=parcels,hold=.5,**Yd),
 S('finch',"I did not order this. I'm sending him back.",[(0,'low','finch'),(.55,'wide',(0,0,0,1.0))],
   dict(finch=still(.8,.1,'point','angry',yaw=.6),toby=still(-.9,0,'idle','sad',yaw=-.6)),"RETURNS",R,fx=[(0,'thud'),(.55,'womp')],props=parcels,**Yd),
 S('n',"So they put a stamp on your head, and write fragile.",[(0,'crash','toby'),(.55,'push','toby')],
   dict(toby=still(0,0,'idle','sad')),"FRAGILE",Y,fx=[(0,'thud'),(.5,'thud')],props=both(lift(2.0),stamps)),
 S('n',"Finally, the doors open at home. Then your house goes sideways.",[(0,'wide',(0,0,0,1.0)),(.45,'wide',(0,.6,0,1.0))],
   dict(toby=[k(0,-2.6,0,'walk','happy'),k(.35,-.5,0,'cheer','happy'),k(.5,-.5,0,'panic','scared',hop=.5),k(1,-.5,0,'panic','scared')],mum=still(1.3,.4,'wave','happy',yaw=.5)),"HOUSE TOO?!",R,fx=[(.45,'thunder'),(.5,'scratch')],props=tilt,hold=.4,**Yd),
 S('n',"Send this to someone who always presses the wrong button.",[(0,'wide',(0,0,0,1.0)),(.5,'push',(0,0,0,1.0))],
   dict(toby=still(-.4,0,'wave','happy'),man=still(1.0,.5,'wave','happy',yaw=.3),gran=still(-1.6,.6,'wave','happy',yaw=-.3)),None,fx=[(0,'ding')],props=lift(1.0),hold=1.2,nxt="FOLLOW FOR MORE"),
    ]
    # 2026-12-26: cut to under 30 s, no follow card
    SH[:]=[s for i,s in enumerate(SH) if i not in (6, 9, 11)]
    hand.voices(F,SH)
