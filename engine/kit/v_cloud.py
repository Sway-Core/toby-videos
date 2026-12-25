from hand import *
from common import both,face
import hand
def mix(g): hand.mix(g,NAME)
NAME="I Returned A Baby Cloud"
def setup(g):
    globals().update(g)
    global SH
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    def cloud(x,y,z,mood='sad',s=1.0,rain=True,talk=False,follow=None,dx=0):
        def p(c,u,t,pos):
            cx,cy,cz=x,y+math.sin(t*3)*.06,z
            if follow: cx=pos[follow][0]+dx
            for ox,oy,w,h in ((0,0,1.1,.62),(-.55,-.07,.55,.42),(.55,-.07,.55,.42),(-.22,.34,.6,.4),(.3,.3,.48,.36)):
                c((w*s,h*s,.42*s),(cx+ox*s,cy+oy*s,cz+abs(ox)*.02+oy*.03),rgb(238,244,255),.22)
            face(c,rgb,cx,cy-.02,cz-.25*s,t,mood,talk or mood=='sad',.75*s)
            if rain: drops(c,rgb,t,cx-.6*s,cx+.6*s,cy-.3,cz-.2,cz+.15,22,11)
        return p
    def shop(c,u,t,pos):
        wall(c,rgb,(245,205,120),(120,150,170),(230,185,100))
        for y in (1.5,2.3,3.1):
            c((5.4,.1,.5),(0,y,3.6),rgb(140,95,60))
            q=random.Random(int(y*10))
            for i in range(11): c((.3,q.uniform(.25,.5),.3),(-2.4+i*.48,y+.25,3.6),rgb(*q.choice([(220,70,70),(70,130,210),(240,190,60),(90,170,110),(150,100,190)])))
    def counter(c,u,t,pos):
        c((1.7,.9,.55),(1.2,.45,-.35),rgb(160,100,60)); c((1.85,.1,.7),(1.2,.95,-.35),rgb(235,225,205))
        c((.4,.28,.3),(1.6,1.14,-.3),rgb(60,60,70)); c((.25,.12,.05),(1.6,1.2,-.47),rgb(120,255,160),.8)
    def inside(c,u,t,pos):
        drops(c,rgb,t,-3,3,4.2,-1.6,3.4,150,3)
        c((6.5,.05+.05*u,4.5),(0,.07,.6),rgb(90,170,235),.25)
    def umbrella(who):
        def p(c,u,t,pos):
            x,y,z,s=pos[who]
            c((.05,1.0,.05),(x+.4,y+1.75*s,z-.2),rgb(60,60,70)); c((1.3,.14,1.0),(x+.3,y+2.55*s,z-.2),rgb(230,60,90),.2); c((.7,.14,.55),(x+.3,y+2.66*s,z-.2),rgb(230,60,90),.2)
        return p
    def canoe(c,u,t,pos):
        x,y,z,s=pos['dad']
        c((2.0,.42,.75),(x,.3,z-.1),rgb(170,95,45)); c((.4,.24,.5),(x-1.15,.45,z-.1),rgb(170,95,45)); c((.4,.24,.5),(x+1.15,.45,z-.1),rgb(170,95,45))
        c((.07,1.5,.07),(x+.75,1.0,z-.55),rgb(120,80,45)); c((.28,.4,.05),(x+.75,.35,z-.55),rgb(120,80,45))
    def flash(c,u,t,pos):
        if int(t*7)%3==0:
            for ox,oy in ((0,0),(.18,-.3),(.02,-.6),(.2,-.9)): c((.14,.36,.08),(-.9+ox,2.1+oy,-.2),rgb(255,240,90),1)
    def snow(c,u,t,pos):
        drops(c,rgb,t,-3,3,4.2,-1.5,3.2,130,8,(255,255,255),(.09,.09,.05),.45)
        for i,col in enumerate(((255,80,90),(255,170,60),(255,230,80),(90,220,110),(80,170,255),(160,110,240))):
            r=2.2-i*.14
            for k_ in range(17):
                a=math.pi*k_/16; c((.36,.13,.05),(math.cos(a)*r,1.3+math.sin(a)*r,3.3),rgb(*col),.6)
    def mop(c,u,t,pos):
        x,y,z,s=pos['toby']
        c((.07,1.5,.07),(x+.45,.85,z-.35),rgb(170,120,70)); c((.45,.2,.3),(x+.45,.12,z-.35),rgb(235,235,240),.2)
    yard=dict(set='yard')
    SH=[
 S('n',"You adopt a baby cloud. It will not stop crying.",[(0,'crash','toby'),(.55,'wide',(.2,0,0,1.0))],
   dict(toby=[k(0,-.8,0,'cheer','happy',yaw=-.4),k(.45,-.8,0,'cheer','happy',yaw=-.4),k(.55,-.8,0,'panic','scared',yaw=-.4),k(1,-.8,0,'panic','scared',yaw=-.4)]),"BABY CLOUD",C,fx=[(0,'ding'),(.45,'rain')],props=cloud(-.15,2.35,0,s=.75),**yard),
 S('n',"So you take it back to the shop, without a receipt.",[(0,'wide',(0,0,0,1.0)),(.55,'push',(0,0,0,1.0))],
   dict(toby=[k(0,-2.6,0,'walk','ok'),k(.6,-.9,0,'idle','sad',yaw=-.7),k(1,-.9,0,'idle','sad',yaw=-.7)],finch=still(1.2,.2,'idle','ok',yaw=.5)),"NO RECEIPT",Y,fx=[(0,'steps'),(.65,'ding')],props=both(shop,counter,cloud(-.9,2.3,0,s=.8,follow='toby',dx=.25))),
 S('finch',"No receipt, no refund. Is it always this wet?",[(0,'close','finch'),(.55,'wide',(0,0,0,1.0))],
   dict(finch=still(1.2,.2,'talk','angry',yaw=.5),toby=still(-.9,0,'idle','sad',yaw=-.7)),"NO REFUNDS",R,fx=[(0,'thud')],props=both(shop,counter,cloud(-.55,2.2,0,s=.8))),
 S('toby',"He's just tired. And hungry. And also thunder.",[(0,'low','toby'),(.6,'crash',(-.6,.4,0,1.0))],
   dict(toby=still(-.6,0,'talk','scared'),finch=still(1.6,.6,'idle','scared',yaw=.5)),"THUNDER",Y,fx=[(.62,'thunder')],props=both(shop,cloud(.2,2.25,0,'angry',s=.9),flash)),
 S('n',"The baby screams. Now it's raining in every room of the shop.",[(0,'crash',(0,.5,0,1.0)),(.5,'crane',(0,0,0,1.0))],
   dict(toby=still(-1.2,0,'panic','scared',yaw=-.4),finch=still(1.2,.2,'panic','scared',yaw=.4)),"IT'S CRYING INSIDE",C,fx=[(0,'thunder'),(.05,'rain'),(.5,'rain')],props=both(shop,cloud(0,2.3,.6,s=1.25),inside),hold=.4),
 S('man',"I only came in for a toaster.",[(0,'push','man'),(.55,'close','man')],
   dict(man=still(0,0,'talk','sad')),"ONE TOASTER",Y,fx=[(0,'rain'),(.7,'womp')],props=both(shop,inside,umbrella('man'),lambda c,u,t,pos:(c((.5,.34,.34),(-.05,1.0,-.55),rgb(200,205,215),.2),c((.3,.06,.1),(-.05,1.19,-.55),rgb(40,40,45))))),
 S('n',"The manager arrives by canoe. He has been waiting for this.",[(0,'side','dad'),(.55,'low','dad')],
   dict(dad=[k(0,-2.6,0,'sit','happy',yaw=1.57),k(.6,0,0,'sit','happy',yaw=1.57),k(1,0,0,'sit','happy',yaw=1.05)]),"BY CANOE",G,fx=[(0,'cheer'),(0,'rain')],props=both(shop,inside,canoe)),
 S('dad',"Sing to it, or we lose the ground floor.",[(0,'close','dad'),(.55,'wide',(0,0,0,1.0))],
   dict(dad=still(.9,.1,'point','scared',yaw=.6),toby=still(-1.0,0,'idle','scared',yaw=-.7)),"SING!",R,fx=[(0,'thud'),(.55,'boing')],props=both(shop,inside,cloud(-.1,2.3,.4,s=.9))),
 S('toby',"Twinkle, twinkle, little, please stop crying.",[(0,'push','toby'),(.55,'crash',(0,.5,0,1.0))],
   dict(toby=still(-.5,0,'wave','scared',yaw=-.3)),"SING BETTER",Y,fx=[(0,'squeak'),(.6,'squeak')],props=both(shop,inside,cloud(.6,2.1,0,s=.85))),
 S('n',"The cloud loves it. It is so happy, it starts snowing.",[(0,'wide',(0,0,0,1.0)),(.5,'crane',(0,0,0,1.0))],
   dict(toby=still(-1.1,0,'cheer','happy',yaw=-.4),finch=still(1.2,.2,'idle','scared',yaw=.4),man=still(2.4,.8,'idle','scared',yaw=.4)),"SNOW?!",C,fx=[(0,'ding'),(.5,'cheer')],props=both(shop,cloud(0,2.25,.3,'happy',rain=False),snow),hold=.4),
 S('finch',"Congratulations. You're its mum now. Here's a mop.",[(0,'close','finch'),(.55,'crash','toby')],
   dict(finch=still(.9,.1,'point','happy',yaw=.6),toby=still(-.8,0,'idle','scared',yaw=-.6)),"YOU'RE THE MUM",G,fx=[(.6,'thud'),(.65,'womp')],props=both(shop,mop,cloud(-.8,2.15,0,'happy',s=.75,rain=False))),
 S('n',"Send this to someone who cries at everything.",[(0,'wide',(0,0,0,1.0)),(.5,'push',(0,0,0,1.0))],
   dict(toby=still(-.8,0,'wave','happy'),finch=still(1.1,.3,'wave','happy'),man=still(2.3,.8,'wave','happy')),None,fx=[(0,'ding')],props=cloud(0,2.45,.2,'happy',s=.9),hold=1.2,nxt="FOLLOW FOR MORE",**yard),
    ]
    hand.voices(F,SH)
