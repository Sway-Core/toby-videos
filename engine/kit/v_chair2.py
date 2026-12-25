import math
from common import both
def setup(g):
    globals().update(g)
    global SH
    R,G,C=R_,G_,C_
    global SEAT
    SEAT=g['SEAT']=.46   # sitters rest on top of Toby's lap instead of inside him
    def desk(c,u,t,pos):
        c((2.2,.14,.9),(.3,1.0,-.7),rgb(130,85,55))
        for x in (-.7,1.3): c((.14,1.0,.14),(x,.5,-.7),rgb(100,65,45))
        c((.7,.45,.08),(.9,1.32,-.7),rgb(40,40,50))
    def coins(n):
        def p(c,u,t,pos):
            for i in range(n):
                x=-.6+(i%5)*.3; y=.06+(i//5)*.09
                c((.22,.07,.22),(x,y,-.9),rgb(255,205,70),.3)
        return p
    def flying(c,u,t,pos):
        for i in range(14):
            q=(t*1.1+i/14)%1; c((.14,.14,.04),(math.sin(i*2.4)*1.8,3.6-q*3.2,-.3+math.cos(i)*.5),rgb(255,205,70),.5)
    on_=lambda who_x=0: still(who_x,-.1,'sit','happy',y=SEAT,yaw=0)
    SH=[
 S('n',"You are still a chair. It's been a year.",[(0,'crane','toby'),(.55,'crash','toby')],
   dict(toby=still(0,0,'sit','sad',yaw=0)),"ONE YEAR LATER",C,fx=[(0,'boom')]),
 S('finch',"Good news, chair. You're employee of the month.",[(0,'push','finch'),(.55,'side','toby')],
   dict(toby=still(0,.1,'sit','happy',yaw=0),finch=on_()),"PROMOTED",G,fx=[(0,'ding'),(.55,'squeak')],lap=1),
 S('n',"She pays you five cents a sit.",[(0,'wide','toby'),(.55,'close','toby')],
   dict(toby=still(0,0,'sit','smug',yaw=0),finch=[k(0,1.4,0,'talk','happy',yaw=.8),k(1,1.3,0,'talk','happy',yaw=.8)]),"5 CENTS",G,fx=[(.3,'cash'),(.6,'cash')],props=coins(3)),
 S('toby',"I'm going to buy myself back.",[(0,'low','toby'),(.55,'crash','toby')],
   dict(toby=[k(0,0,0,'sit','angry',yaw=0),k(.4,0,0,'point','angry',yaw=0,hop=.8),k(1,0,0,'point','angry',yaw=0)]),"FREEDOM",R,fx=[(.4,'boom')],props=coins(5)),
 S('n',"So you work overtime. People sit on you all night.",[(0,'side','toby'),(.55,'wide','toby')],
   dict(toby=still(0,.1,'sit','scared',yaw=0),man=[k(0,2.5,0,'walk','happy'),k(.3,0,-.1,'sit','happy',yaw=0,y=SEAT,hop=.8),k(.6,0,-.1,'sit','happy',yaw=0,y=SEAT),k(1,-2.5,0,'run','happy')],pip=[k(0,3.5,0,'walk','happy'),k(.6,1.5,0,'walk','happy'),k(.85,0,-.1,'sit','happy',yaw=0,y=SEAT,hop=.8),k(1,0,-.1,'sit','happy',yaw=0,y=SEAT)]),"OVERTIME",R,fx=[(.3,'squeak'),(.85,'squeak')],lap=1,props=coins(10)),
 S('n',"Finally, you have the five dollars.",[(0,'push','toby'),(.5,'crane','toby')],
   dict(toby=[k(0,0,0,'sit','happy',yaw=0),k(.5,0,0,'cheer','happy',yaw=0,hop=.9),k(1,0,0,'cheer','happy',yaw=0)]),"$5!",G,fx=[(.5,'cash')],props=coins(25)),
 S('man',"Actually, chairs went up. It's a million now.",[(0,'low','man'),(.6,'crash','man')],
   dict(man=still(0,0,'point','happy'),toby=still(-1.4,.2,'idle','scared',yaw=-.8)),"$1,000,000",R,set='town',fx=[(0,'gavel')],tag="CHAIR PRICES UP"),
 S('n',"Then your mum kicks the door in.",[(0,'wide',(0,0,0,1.0)),(.55,'low','mum')],
   dict(mum=[k(0,3.6,0,'run','angry'),k(.4,.4,0,'point','angry',yaw=.4,hop=1),k(1,.4,0,'point','angry',yaw=.4)],toby=still(-1.2,0,'sit','scared',yaw=-.6)),"MUM?!",C,fx=[(.35,'boom')]),
 S('mum',"That is my son. I mean my chair. I mean my son!",[(0,'close','mum'),(.6,'push','mum')],
   dict(mum=still(0,0,'talk','angry'),toby=still(-1.3,.3,'sit','happy',yaw=-.6)),"MY SON!",R),
 S('n',"She pays the whole million. In coupons.",[(0,'crane','mum'),(.5,'crash','finch')],
   dict(mum=still(-.5,0,'cheer','happy',yaw=-.4),finch=still(.9,.2,'cheer','happy',yaw=.6)),"COUPONS",G,fx=[(0,'cash'),(.5,'cash')],props=flying),
 S('mum',"Come on, sweetie. Let's go home. We need a new table.",[(0,'push','mum'),(.65,'crash','toby')],
   dict(mum=still(.8,0,'talk','happy',yaw=.6),toby=[k(0,-.6,0,'idle','happy',yaw=-.6),k(.65,-.6,0,'idle','happy',yaw=-.6),k(.75,-.6,0,'idle','scared',yaw=0),k(1,-.6,0,'idle','scared',yaw=0)]),"A TABLE?!",R,fx=[(.7,'boom')],hold=.5),
 S('n',"Send this to someone who owes you a chair.",[(0,'wide','toby'),(.5,'push','toby')],
   dict(toby=[k(0,0,0,'reach','sad'),k(1,0,0,'reach','sad')],mum=still(1.5,.4,'wave','happy',yaw=.6)),None,hold=1.2,nxt="FOLLOW FOR MORE",props=desk),
    ]
    # a wooden chair strapped to Toby whenever he is sitting, so nobody sits on thin air
    def chair(keys):
        def p(c,u,t,pos):
            x_,z_,y_,yaw,pose,mood=g['state'](keys,u)
            if pose!='sit': return
            x,y,z,s=pos['toby']; a=yaw-1.05; bx,bz=math.sin(a),math.cos(a); rx_,rz_=math.cos(a),-math.sin(a)
            wood,dark=rgb(176,116,62),rgb(128,80,42)
            def bit(side,back,h,size,col=wood): c((size[0],size[1],size[0]),(x+rx_*side+bx*back,h,z+rz_*side+bz*back),col)
            for i in range(9):
                for j in range(9): bit((i-4)*.095,(j-4)*.095+.02,.2,(.11,.08))   # seat
            for side in (-.38,.38):
                for back in (-.36,.4): bit(side,back,.09,(.11,.18),dark)        # legs
                for i in range(12): bit(side,.42,.24+i*.1,(.11,.11),dark)       # back posts
            for h in (.8,1.1,1.34):
                for i in range(9): bit((i-4)*.095,.43,h,(.11,.12))              # back rails
        return p
    for sh in SH:
        keys=sh['act'].get('toby',[])
        if any(kk['pose']=='sit' for kk in keys):
            old=sh.get('props')
            sh['props']=both(chair(keys),old) if old else chair(keys)
NAME="My Mum Bought Me Back"
