import math
from common import both,face
def setup(g):
    globals().update(g)
    global SH
    R,G,C=R_,G_,C_
    F.VOICES.update(shoe=V({'af_heart':1},1.02,(1,.45,.45),1.16))
    def shoe(x,z,y=0,s=1.0,mood='angry',talk=False,hop=True,col=(230,60,60),suitcase=False):
        def p(c,u,t,pos):
            yy=y+(abs(math.sin(t*7))*.14 if hop else 0)
            c((1.1*s,.62*s,.7*s),(x,yy+.45*s,z),rgb(*col))
            c((1.25*s,.18*s,.76*s),(x,yy+.09*s,z),rgb(250,250,250),.2)
            c((.7*s,.4*s,.66*s),(x+.12*s,yy+.92*s,z),rgb(*col))
            for i in range(3): c((.5*s,.05*s,.04),(x+.12*s,yy+(.82+i*.11)*s,z-.36*s),rgb(255,255,255),.5)
            face(c,rgb,x-.02*s,yy+.45*s,z-.37*s,t,mood,talk,.75*s)
            if suitcase:
                c((.4*s,.34*s,.2),(x+.95*s,yy+.3*s,z),rgb(150,100,60)); c((.18*s,.08*s,.08),(x+.95*s,yy+.52*s,z),rgb(60,40,30))
        return p
    def flipper(c,u,t,pos):
        x,y,z,s=pos['toby']
        fl=abs(math.sin(t*8))*.12
        c((.34,.12,.5),(x-.2,.08+y+fl*.3,z-.3),rgb(40,220,120),.25)
        c((.66,.08,.36),(x-.2,.06+y+fl,z-.68),rgb(40,220,120),.25)
        for dx in (-.2,0,.2): c((.04,.03,.34),(x-.2+dx,.11+y+fl,z-.68),rgb(20,120,70))
    def bed(c,u,t,pos):
        c((2.4,.4,1.2),(-.2,.3,.6),rgb(150,100,60)); c((2.3,.18,1.1),(-.2,.56,.6),rgb(120,160,240)); c((.6,.2,.8),(-1.0,.72,.6),rgb(250,250,250))
    def hearts(x0,y0):
        def p(c,u,t,pos):
            for i in range(6):
                q=(t*.6+i/6)%1; x=x0+math.sin(i*2.7)*.8; y=y0+q*1.6
                for dx,dy,w in ((-.07,.05,.13),(.07,.05,.13),(0,-.05,.17),(0,-.14,.08)):
                    c((w,.12,.05),(x+dx,y+dy,-.3),rgb(255,70,130),.8)
        return p
    def tears(c,u,t,pos):
        x,y,z,s=pos['toby']
        for i in range(8):
            q=(t*1.1+i/8)%1; sd=1 if i%2 else -1
            c((.08,.13,.08),(x+sd*(.2+q*.5),.55-q*.5+y,z-.4),rgb(90,180,255),.7)
    def stomp(x,z,col):
        def p(c,u,t,pos):
            xx,y,zz,s=pos['man']
            shoe(xx-.3,zz-.45,y=0,s=.5,mood='happy',hop=True,col=col)(c,u,t,pos)
        return p
    SH=[
 S('n',"You wake up. Your left shoe has quit.",[(0,'wide',(0,0,0,1.0)),(.55,'crash',(.9,-.6,-.3,1.0))],
   dict(toby=[k(0,-.7,.3,'lie','ok'),k(.4,-.7,0,'idle','scared',hop=.9),k(1,-.7,0,'idle','scared')]),"SHE QUIT",R,fx=[(.4,'boom')],props=both(bed,shoe(.9,-.3,suitcase=True))),
 S('shoe',"It's not you. It's your feet.",[(0,'push',(0,-.6,0,1.0)),(.6,'crash',(0,-.7,0,1.0))],
   dict(toby=still(-1.6,.6,'idle','sad',yaw=-.7)),"I NEED SPACE",C,fx=[(0,'squeak')],props=shoe(0,0,s=1.2,talk=True,suitcase=True),hold=.5),
 S('toby',"Is there... someone else?",[(0,'close','toby'),(.6,'crash','toby')],
   dict(toby=still(-.3,0,'talk','sad')),"SOMEONE ELSE?",R,fx=[(.6,'riser')],props=shoe(1.5,.6,mood='ok',hop=False,suitcase=True)),
 S('n',"There is. It's your neighbour's foot.",[(0,'side','man'),(.55,'wide',(0,0,0,1.0))],
   dict(man=[k(0,2.8,0,'walk','happy'),k(.55,.6,0,'flex','smug'),k(1,.6,0,'flex','smug')],toby=still(-1.5,.3,'panic','scared',yaw=-.6)),"HIM?!",R,set='yard',fx=[(.55,'boom')],props=both(stomp(0,0,(230,60,60)),hearts(.4,.6))),
 S('man',"She fits me perfectly. We're very happy.",[(0,'low','man'),(.6,'close','man')],
   dict(man=still(0,0,'talk','happy'),toby=still(-1.4,.4,'idle','angry',yaw=-.6)),"PERFECT FIT",G,set='yard',fx=[(0,'ding')],props=both(shoe(1.0,-.3,s=.6,mood='happy'),hearts(.8,1.0))),
 S('n',"You go to school in one shoe. You can only walk in circles.",[(0,'wide',(0,0,0,1.0)),(.5,'crane','toby')],
   dict(toby=[k(0,0,-.9,'walk','sad'),k(.2,1.0,0,'walk','sad'),k(.4,0,.9,'walk','sad'),k(.6,-1.0,0,'walk','sad'),k(.8,0,-.9,'walk','sad'),k(1,1.0,0,'walk','sad')]),"CIRCLES",C,set='yard',fx=[(0,'squeak'),(.4,'squeak'),(.8,'squeak')]),
 S('finch',"Toby, why is your sock crying?",[(0,'push','finch'),(.55,'crash',(-1.0,-.8,0,1.0))],
   dict(finch=still(.5,0,'point','angry',yaw=.4),toby=still(-1.0,0,'idle','sad',yaw=-.5)),"SAD SOCK",C,set='yard',fx=[(.55,'squeak')],props=tears),
 S('n',"So you make her jealous. With a flipper.",[(0,'crash','toby'),(.55,'side','toby')],
   dict(toby=[k(0,0,0,'idle','smug'),k(.4,0,0,'flex','smug',hop=.7),k(1,0,0,'flex','smug')]),"NEW SHOE",G,fx=[(.1,'ding'),(.4,'boing')],props=flipper),
 S('toby',"Look at us. We're so happy. Flap, flap, flap.",[(0,'wide','toby'),(.5,'low','toby')],
   dict(toby=[k(0,-1.8,0,'walk','happy'),k(1,.2,0,'walk','happy')]),"FLAP FLAP",G,set='yard',fx=[(.2,'thud'),(.45,'thud'),(.7,'thud')],props=both(flipper,shoe(1.7,.5,mood='angry',hop=False))),
 S('shoe',"You replaced me with a fish foot?",[(0,'crash',(0,-.6,0,1.0)),(.5,'low',(0,-.5,0,1.0))],
   dict(toby=still(-1.6,.5,'idle','scared',yaw=-.7)),"BETRAYED",R,set='yard',fx=[(0,'boom'),(.5,'riser')],props=both(shoe(0,0,s=1.3,talk=True),flipper)),
 S('n',"Then your right shoe quits too. To support her.",[(0,'side',(0,-.4,0,1.0)),(.55,'wide',(0,0,0,1.0))],
   dict(toby=[k(0,-1.4,.5,'panic','scared',yaw=-.6),k(1,-1.4,.5,'panic','scared',yaw=-.6)]),"SOLIDARITY",C,set='yard',fx=[(0,'boing'),(.55,'scream')],
   props=lambda c,u,t,pos:(shoe(-.2+u*2.0,0,mood='angry',suitcase=True)(c,u,t,pos),shoe(-1.0+u*2.0,.3,mood='angry',col=(60,110,230),suitcase=True)(c,u,t,pos)),hold=.6),
 S('n',"Send this to someone who never unties their shoes.",[(0,'wide',(0,0,0,1.0)),(.5,'push','toby')],
   dict(toby=still(-.5,0,'wave','sad')),None,set='yard',props=both(flipper,shoe(1.0,-.1,mood='happy'),shoe(-1.8,.5,mood='happy',col=(60,110,230))),hold=1.2,nxt="FOLLOW FOR MORE"),
    ]
    # 2026-12-26: cut to under 30 s, no follow card, open close up
    SH[:]=[s for i,s in enumerate(SH) if i not in (6, 11)]
    SH[0]['cuts']=[(0,'close',(.9,-.75,-.3,1.0)),(.55,'wide',(0,0,0,1.0))]
NAME="My Left Shoe Quit"
