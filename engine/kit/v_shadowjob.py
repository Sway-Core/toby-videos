from hand import *
from common import both,face
import hand
def mix(g): hand.mix(g,NAME)
NAME="My Shadow Got A Better Job"
def setup(g):
    globals().update(g)
    global SH
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    orig=F.character
    def ch(m,name,x,z,t,pose='idle',mood='ok',yaw=0,y=0,*a):
        if name=='shadow': F.shadow_body(m,'toby',x,z,yaw,y,.95,pose,t)
        else: orig(m,name,x,z,t,pose,mood,yaw,y,*a)
    F.character=ch
    F.CAST['shadow']=dict(F.CAST['toby'],s=.95)
    def tie(who='shadow'):
        def p(c,u,t,pos):
            x,y,z,s=pos[who]
            c((.14,.1,.04),(x,y+1.55*s,z-.25*s),rgb(225,40,55),.5)
            for i in range(5): c((.11+i*.015,.11,.04),(x,y+(1.45-i*.1)*s,z-.25*s),rgb(225,40,55),.5)
        return p
    def office(c,u,t,pos):
        wall(c,rgb,(110,130,175),(150,110,80),(90,108,150))
        c((3.4,2.1,.06),(0,2.7,3.75),rgb(150,205,255),.55)
        q=random.Random(5)
        for i in range(9): h=q.uniform(.5,1.5); c((.3,h,.05),(-1.55+i*.39,1.65+h/2,3.7),rgb(70,90,140))
    def desk(x=0,z=-.55):
        def p(c,u,t,pos):
            c((2.3,.12,.8),(x,.9,z),rgb(130,75,40))
            for sx in (-1.0,1.0): c((.2,.85,.6),(x+sx,.44,z),rgb(105,60,32))
            c((.55,.09,.3),(x-.6,1.01,z),rgb(225,180,90),.3)
            c((.34,.3,.3),(x+.7,1.12,z),rgb(240,60,60),.2); c((.36,.07,.32),(x+.7,1.3,z),rgb(225,225,230),.2)
            c((1.0,1.6,.12),(x,1.5,z+1.0),rgb(70,35,35))
        return p
    def sandwich(c,u,t,pos):
        for h,y,col in ((.08,1.0,(225,170,95)),(.05,1.07,(110,190,80)),(.05,1.12,(235,90,90)),(.08,1.19,(225,170,95))): c((.45,h,.28),(.05,y,-.6),rgb(*col),.15)
    def sticker(c,u,t,pos):
        x,y,z,s=pos['toby']
        for i in range(11):
            c((.11,.04,.05),(x-.55+i*.11,1.82,z+.25),rgb(255,255,255),.8); c((.11,.04,.05),(x-.55+i*.11,.02,z-.35),rgb(255,255,255),.8)
        for i in range(17):
            for sx in (-.6,.6): c((.04,.11,.05),(x+sx,.05+i*.11,z+.25),rgb(255,255,255),.8)
    def disco(c,u,t,pos):
        cols=[(255,70,120),(70,200,255),(255,220,60),(130,240,110),(190,110,255)]
        for i in range(-4,5):
            for j in range(-2,4): c((.8,.03,.8),(i*.82,.05,j*.82),rgb(*cols[(i+j+int(t*4))%5]),.45)
        c((.55,.55,.55),(0,3.2,1.0),rgb(225,230,245),.5+.4*abs(math.sin(t*9)))
    def shirt(c,u,t,pos):
        x,y,z,s=pos['toby']
        for sx in (-.1,.1): c((.17,.09,.04),(x+sx,y+1.54*s,z-.27*s),rgb(255,255,255),.4)
    def both3(*f): return both(*f)
    office_=both(office,tie())
    Yd=dict(set='yard')
    SH=[
 S('n',"You wake up, and your shadow is wearing a tie.",[(0,'crash','shadow'),(.55,'wide',(0,0,0,1.0))],
   dict(toby=still(-.8,0,'idle','scared',yaw=-.7),shadow=still(.75,0,'idle','ok',yaw=.3)),"A TIE?",C,fx=[(0,'thud'),(.55,'ding')],props=tie()),
 S('toby',"Where are you going? You're supposed to copy me.",[(0,'close','toby'),(.55,'side','shadow')],
   dict(toby=still(-1.0,0,'panic','scared',yaw=-.8),shadow=[k(0,.2,0,'walk','ok'),k(.55,.6,0,'walk','ok'),k(1,2.6,0,'walk','ok')]),"COPY ME!",Y,fx=[(.55,'steps')],props=tie()),
 S('shadow',"I got a job. I'm a CEO now.",[(0,'low','shadow'),(.6,'crash','shadow')],
   dict(shadow=still(0,0,'point','ok')),"HE'S A CEO NOW",G,fx=[(0,'boom'),(.6,'ding')],props=tie(),set='night'),
 S('n',"He has a big desk, a fancy chair, and your lunch.",[(0,'wide',(0,0,-.3,1.0)),(.6,'push',(.1,0,-.5,.85))],
   dict(shadow=still(0,.05,'flex','happy')),"YOUR LUNCH",R,fx=[(0,'thud'),(.6,'squeak')],props=both(office_,desk(),sandwich)),
 S('n',"Meanwhile, you have no shadow. People think you're a sticker.",[(0,'push','toby'),(.55,'wide',(0,0,0,1.0))],
   dict(toby=still(-.5,0,'idle','sad'),finch=[k(0,2.8,.2,'walk','ok'),k(.55,.9,.2,'point','scared',yaw=.7),k(1,.9,.2,'point','scared',yaw=.7)]),"STICKER BOY",Y,fx=[(.55,'boing')],props=sticker,**Yd),
 S('mum',"Why can't you be more like your shadow?",[(0,'low','mum'),(.55,'crash','toby')],
   dict(mum=still(.9,0,'point','angry',yaw=.6),toby=still(-.8,0,'idle','sad',yaw=-.6)),"OUCH",R,fx=[(.6,'womp')],props=lambda c,u,t,pos:(c((1.0,1.2,.08),(-.2,2.7,3.9),rgb(225,185,90),.3),c((.78,.96,.06),(-.2,2.7,3.84),rgb(60,60,90)),face(c,rgb,-.2,2.65,3.79,t,'happy',False,.8))),
 S('n',"So you put on your only shirt, and go to ask him for work.",[(0,'side','toby'),(.55,'wide',(0,0,0,1.0))],
   dict(toby=[k(0,-3.0,0,'walk','ok'),k(.65,-.7,0,'idle','scared',yaw=-.5),k(1,-.7,0,'idle','scared',yaw=-.5)],shadow=still(1.1,.3,'idle','ok',yaw=.6)),"JOB INTERVIEW",C,fx=[(0,'steps'),(.65,'ding')],props=both(office_,shirt)),
 S('shadow',"So. What are your skills?",[(0,'close','shadow'),(.55,'wide',(0,0,0,1.0))],
   dict(shadow=still(.9,.1,'talk','ok',yaw=.5),toby=still(-.9,0,'idle','scared',yaw=-.5)),"SKILLS?",Y,fx=[(.6,'cricket')],props=both(office_,shirt),hold=.5),
 S('toby',"I can stand next to things. Sometimes, behind them.",[(0,'push','toby'),(.55,'side','toby')],
   dict(toby=[k(0,-.3,0,'flex','happy'),k(.55,-.3,0,'idle','happy'),k(1,.3,1.2,'idle','happy')]),"VERY STRONG CV",G,fx=[(.6,'squeak')],props=both(office,shirt,lambda c,u,t,pos:(c((.9,1.2,.5),(.2,.6,.35),rgb(120,200,140)),c((1.0,.1,.6),(.2,1.25,.35),rgb(90,170,110))))),
 S('shadow',"Perfect. You start Monday. As my shadow.",[(0,'low','shadow'),(.55,'crash','toby')],
   dict(shadow=still(.8,0,'point','happy',yaw=.6),toby=still(-.8,0,'idle','scared',yaw=-.6)),"YOU'RE HIRED",R,fx=[(0,'ding'),(.55,'boom')],props=office_),
 S('n',"Now you copy everything he does. He does a lot of dancing.",[(0,'wide',(0,0,0,1.0)),(.5,'crane',(0,0,0,1.0))],
   dict(shadow=[k(0,-.8,0,'cheer','happy'),k(.25,-.3,0,'panic','happy',hop=.5),k(.5,-.8,0,'flex','happy',hop=.5),k(.75,-.3,0,'cheer','happy',hop=.5),k(1,-.8,0,'panic','happy')],
        toby=[k(0,.8,.2,'idle','scared'),k(.12,.8,.2,'cheer','scared'),k(.37,1.3,.2,'panic','scared',hop=.5),k(.62,.8,.2,'flex','scared',hop=.5),k(.87,1.3,.2,'cheer','scared',hop=.5),k(1,.8,.2,'cheer','scared')]),"DANCE!",C,fx=[(0,'cheer'),(.25,'boing'),(.5,'boing'),(.75,'boing')],props=both(tie(),disco),set='night',hold=.6),
 S('n',"Send this to someone who needs a job.",[(0,'wide',(0,0,0,1.0)),(.5,'push',(0,0,0,1.0))],
   dict(toby=still(-.8,0,'wave','happy'),shadow=still(.8,0,'wave','happy')),None,fx=[(0,'ding')],props=tie(),hold=1.2,nxt="FOLLOW FOR MORE",**Yd),
    ]
    hand.voices(F,SH)
