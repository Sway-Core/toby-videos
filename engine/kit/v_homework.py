import math
from common import both,face
def setup(g):
    globals().update(g)
    global SH
    R,G,C=R_,G_,C_
    F.VOICES.update(dog=V({'am_puck':1},1.0,(.95,.65,.3),.74,',aecho=0.8:0.7:45:0.35'))
    def paper(x=0,z=0,y=0,s=1.0,mood='angry',talk=False,hop=True,grade=False):
        def p(c,u,t,pos):
            yy=y+(abs(math.sin(t*6))*.18 if hop else 0); w=1.1*s; h=1.5*s; cy=yy+h/2+.05
            c((w,h,.1),(x,cy,z),rgb(252,252,246),.25)
            for i in range(3): c((w*.8,.035*s,.02),(x,yy+.2*s+i*.13*s,z-.07),rgb(90,150,230),.2)
            face(c,rgb,x,cy+.22*s,z-.07,t,mood,talk,s*.9)
            for i in range(5):
                c((.09*s,.13*s,.05),(x+(i-2)*.11*s,cy+.22*s-.23*s,z-.14),rgb(255,255,255),.6)
            if grade:
                gx=x+.28*s; gy=cy+.8*s; f=z-.16
                c((.6*s,.4*s,.04),(gx,gy,z-.12),rgb(230,40,50),.6)
                for dx,dy,ww,hh in ((-.2,-.02,.05,.24),(-.06,-.02,.05,.24),(-.13,.11,.19,.05),(-.13,.0,.19,.045),(.15,0,.18,.05),(.15,0,.05,.18)):
                    c((ww*s,hh*s,.02),(gx+dx*s,gy+dy*s,f),rgb(255,255,255),1)
        return p
    def dog(x,z,run=0,wag=True):
        def p(c,u,t,pos):
            xx=x+run*u; b=abs(math.sin(t*9))*.06
            br=rgb(175,115,60); dk=rgb(100,62,35)
            c((.85,.42,.4),(xx,.5+b,z),br)
            for dx in (-.3,.3): c((.14,.34,.14),(xx+dx,.17,z-.08),dk)
            c((.46,.42,.42),(xx+.42,.86+b,z-.06),br); c((.12,.3,.1),(xx+.18,.9+b,z-.2),dk); c((.12,.3,.1),(xx+.66,.9+b,z-.2),dk)
            for dx in (.33,.52): c((.08,.09,.03),(xx+dx,.92+b,z-.29),rgb(15,15,18))
            c((.14,.1,.08),(xx+.42,.78+b,z-.3),rgb(20,15,15))
            c((.1,.36,.1),(xx-.46+(math.sin(t*14)*.1 if wag else 0),.82+b,z),dk)
        return p
    def desk(c,u,t,pos):
        c((1.7,.14,.8),(0,.8,-.3),rgb(170,115,65))
        for x in (-.75,.75): c((.12,.76,.12),(x,.38,-.3),rgb(110,75,45))
    def board(c,u,t,pos):
        c((4.2,2.2,.15),(0,2.1,3.6),rgb(40,90,65)); c((4.4,.12,.2),(0,.96,3.55),rgb(170,115,65))
        for i,w in enumerate((2.6,1.8,2.2)): c((w,.07,.02),(-.4,2.7-i*.42,3.5),rgb(235,240,235),.3)
    def crumbs(c,u,t,pos):
        for i in range(16):
            q=(t*1.3+i/16)%1; a=i*2.4
            c((.09,.09,.09),(math.cos(a)*q*1.6,1.0+1.8*q-3*q*q,math.sin(a)*q*.6),rgb(250,250,245),.3)
    def chunks(c,u,t,pos):
        for i in range(8):
            if u>i*.08: c((.3,.16,.16),(math.sin(i*2.3)*1.1,.1+(i%3)*.14,-.6+math.cos(i)*.2),rgb(150,100,60))
    SH=[
 S('n',"You finish your homework. Then it eats the dog.",[(0,'wide',(0,0,0,1.0)),(.5,'crash',(.2,-.3,0,1.0))],
   dict(toby=still(-1.2,.2,'panic','scared',yaw=-.6)),"GULP!",R,fx=[(.5,'boom')],props=both(paper(.3,0),lambda c,u,t,pos:dog(1.5-1.2*min(1,u*2),-.1)(c,u,t,pos) if u<.5 else None)),
 S('toby',"For once, the dog is not the problem.",[(0,'close','toby'),(.6,'crash','toby')],
   dict(toby=still(-.3,0,'talk','scared')),"OH NO",C,props=paper(1.5,.9,mood='happy')),
 S('n',"It grows teeth. Then it asks for seconds.",[(0,'push',(0,.1,0,1.0)),(.55,'side','toby')],
   dict(toby=[k(0,-1.6,.3,'idle','scared',yaw=-.7),k(.55,-1.6,.3,'panic','scared',yaw=-.7),k(1,-2.6,.3,'panic','scared',yaw=-.7)]),"SECONDS?!",R,fx=[(.2,'thud'),(.55,'scream')],props=both(paper(0,0,s=1.5,talk=True),crumbs)),
 S('n',"You drag it to school. You need a witness.",[(0,'side','toby'),(.55,'wide','toby')],
   dict(toby=[k(0,-3,0,'walk','sad'),k(1,.3,0,'walk','sad')]),"SCHOOL",G,set='yard',fx=[(0,'squeak')],props=lambda c,u,t,pos:paper(pos['toby'][0]-1.3,.2,mood='happy')(c,u,t,pos),hold=.4),
 S('finch',"Toby. Where is your homework?",[(0,'push','finch'),(.6,'close','finch')],
   dict(finch=still(0,0,'point','angry'),toby=still(-1.3,.3,'idle','scared',yaw=-.8)),"HOMEWORK?",set='yard',props=both(board,paper(1.4,.6,s=.9,mood='ok',hop=False))),
 S('toby',"Sorry, miss. It's full.",[(0,'close','toby'),(.55,'wide',(0,0,0,1.0))],
   dict(toby=still(-.7,0,'talk','sad'),finch=still(1.0,.4,'idle','ok',yaw=.6)),"IT'S FULL",C,set='yard',props=both(board,paper(0,1.0,s=1.2,mood='happy',hop=False))),
 S('finch',"So the dog ate your homework?",[(0,'low','finch'),(.55,'crash','finch')],
   dict(finch=still(0,0,'talk','smug'),toby=still(-1.3,.3,'idle','scared',yaw=-.8)),"CLASSIC",set='yard',fx=[(.55,'ding')],props=board),
 S('toby',"No. Wait. Reverse that.",[(0,'crash','toby'),(.5,'push','toby')],
   dict(toby=[k(0,0,0,'idle','scared'),k(.35,0,0,'point','angry',hop=.7),k(1,0,0,'point','angry')]),"WAIT. REVERSE THAT",R,fx=[(.35,'boom')],props=board,set='yard',hold=.45),
 S('dog',"Woof. It's actually lovely in here.",[(0,'push',(0,.2,0,1.0)),(.6,'crash',(0,.1,0,1.0))],
   dict(finch=still(1.6,.6,'panic','scared',yaw=.7),toby=still(-1.6,.6,'idle','happy',yaw=-.7)),"WOOF?",G,set='yard',fx=[(0,'squeak')],props=both(board,paper(0,0,s=1.4,talk=True,mood='happy'))),
 S('n',"The teacher wants proof. So it eats her desk.",[(0,'wide',(0,0,0,1.0)),(.5,'side','finch')],
   dict(finch=[k(0,1.4,.3,'point','angry',yaw=.6),k(.45,1.4,.3,'panic','scared',hop=.7,yaw=.6),k(1,1.8,.3,'panic','scared',yaw=.6)],toby=still(-1.5,.3,'cheer','smug',yaw=-.6)),"CRUNCH",R,set='yard',fx=[(.45,'boom'),(.55,'gavel'),(.75,'gavel')],
   props=both(board,lambda c,u,t,pos:(desk(c,u,t,pos) if u<.45 else chunks(c,u,t,pos)),lambda c,u,t,pos:paper(0,-.4 if u<.45 else .2,s=1.0 if u<.45 else 1.6,talk=True)(c,u,t,pos))),
 S('n',"Now it marks itself. A plus. Nobody argues.",[(0,'crane',(0,0,0,1.0)),(.55,'crash',(0,.5,0,1.0))],
   dict(finch=still(1.5,.4,'cheer','scared',yaw=.6),toby=still(-1.5,.4,'cheer','happy',yaw=-.6)),"A+",G,set='yard',fx=[(.1,'ding'),(.55,'cash')],props=both(board,paper(0,0,s=1.4,mood='happy',grade=True))),
 S('n',"Send this to someone who never does their homework.",[(0,'wide',(0,0,0,1.0)),(.5,'push','toby')],
   dict(toby=still(-.4,0,'wave','happy')),None,set='yard',fx=[(.5,'boing')],props=both(board,paper(1.1,.2,mood='happy',grade=True),dog(-1.9,.3)),hold=1.2,nxt="FOLLOW FOR MORE"),
    ]
    # 2026-12-26: cut to under 30 s, no follow card, open close up
    SH[:]=[s for i,s in enumerate(SH) if i not in (6, 7, 11)]
    SH[0]['cuts']=[(0,'close',(.45,.1,0,.85)),(.5,'wide',(0,0,0,1.0))]
NAME="My Homework Ate The Dog"
