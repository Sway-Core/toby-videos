import math
from common import both,face
def setup(g):
    globals().update(g)
    global SH
    R,G,C=R_,G_,C_
    F.VOICES.update(vend=V({'bf_emma':1},1.0,(1,.45,.75),1.14,',aecho=0.8:0.8:18:0.5'))
    SN=((250,200,60),(90,200,250),(240,90,90),(140,220,110),(200,130,240),(255,150,60))
    def machine(x=.6,z=.5,mood='happy',talk=False,veil=False,shake=False,stuck=False):
        def p(c,u,t,pos):
            xx=x+(math.sin(t*38)*.07 if shake else 0)
            c((1.45,2.7,.7),(xx,1.35,z),rgb(215,45,75)); f=z-.37
            c((1.15,1.2,.04),(xx-.02,1.0,f),rgb(35,50,80),.2)
            for i in range(9):
                c((.24,.28,.04),(xx-.36+(i%3)*.36,1.42-(i//3)*.39,f-.04),rgb(*SN[i%6]),.5)
            if stuck: c((.26,.3,.05),(xx,1.28+math.sin(t*20)*.02,f-.12),rgb(255,230,80),.8)
            c((.85,.18,.05),(xx,.24,f),rgb(20,20,28))
            face(c,rgb,xx,2.15,f-.02,t,mood,talk,.8)
            if veil:
                c((1.6,.12,.8),(xx,2.78,z),rgb(255,255,255),.5)
                for sx in (-.82,.82): c((.14,1.2,.3),(xx+sx,2.2,z-.1),rgb(245,245,255),.5)
        return p
    def snacks(n=30):
        def p(c,u,t,pos):
            for i in range(n):
                q=(t*.55+i*.137)%1
                c((.2,.27,.08),(math.sin(i*5.3)*2.0,4.2-q*4.1,-.2+math.cos(i*3.1)*1.0),rgb(*SN[i%6]),.4)
        return p
    def hearts(c,u,t,pos):
        for i in range(8):
            q=(t*.5+i/8)%1; x=math.sin(i*2.7)*1.6; y=.8+q*2.8
            for dx,dy,w in ((-.07,.05,.13),(.07,.05,.13),(0,-.05,.17),(0,-.14,.08)):
                c((w,.12,.05),(x+dx,y+dy,-.3),rgb(255,70,130),.8)
    def ring(c,u,t,pos):
        x,y,z,s=pos['toby']
        c((.2,.06,.06),(x+.5,y+1.0,z-.45),rgb(255,215,60),.6); c((.11,.11,.06),(x+.5,y+1.09,z-.45),rgb(160,240,255),1)
    def coins(n):
        def p(c,u,t,pos):
            for i in range(n):
                c((.22,.07,.22),(-.9+(i%4)*.24+math.sin(i)*.04,.08+(i//4)*.08,-.8),rgb(255,205,60),.4)
        return p
    def sofa(c,u,t,pos):
        gone=pos['dad'][0]  # the sofa carries him off
        c((2.0,.5,.8),(-.1+gone,.35,.3),rgb(80,110,200)); c((2.0,.9,.25),(-.1+gone,.8,.65),rgb(80,110,200))
        for sx in (-1.05,1.05): c((.25,.8,.8),(-.1+sx+gone,.5,.3),rgb(60,85,165))
    SH=[
 S('n',"You're hungry. So you propose to a vending machine.",[(0,'wide',(0,0,0,1.0)),(.55,'crash','toby')],
   dict(toby=[k(0,-2.6,0,'walk','ok',yaw=-.4),k(.45,-.9,0,'kneel','happy',yaw=-.6),k(1,-.9,0,'kneel','happy',yaw=-.6)]),"PROPOSAL",G,fx=[(.45,'ding')],props=both(machine(),ring)),
 S('toby',"Will you marry me? Or at least give me crisps?",[(0,'close','toby'),(.6,'side','toby')],
   dict(toby=still(-.6,0,'kneel','happy',yaw=-.5)),"PLEASE",C,props=both(machine(.9,.5,mood='ok'),ring)),
 S('vend',"Beep. Beep. B four.",[(0,'push',(.6,.3,.5,1.0)),(.55,'crash',(.6,.45,.4,1.0))],
   dict(toby=still(-1.2,0,'idle','scared',yaw=-.8)),"IT SAID YES (B4)",R,fx=[(0,'ding'),(.55,'boom')],props=both(machine(talk=True),hearts),hold=.6),
 S('n',"The wedding is at three. Your mum cries into a sandwich.",[(0,'wide',(0,0,0,1.0)),(.5,'crash','mum')],
   dict(mum=still(-1.4,.2,'reach','sad',yaw=-.5),toby=still(-.3,-.1,'cheer','happy'),dad=still(1.9,-.1,'cheer','happy',yaw=.6)),"THE WEDDING",G,set='yard',fx=[(0,'ding'),(.5,'squeak')],
   props=both(machine(.8,.8,veil=True),hearts,lambda c,u,t,pos:(c((.34,.1,.2),(-1.4,1.05,-.4),rgb(225,170,95)),c((.34,.05,.2),(-1.4,1.11,-.4),rgb(110,190,80))))),
 S('mum',"She's very tall. And she has a coin slot.",[(0,'close','mum'),(.6,'low','mum')],
   dict(mum=still(-.3,0,'talk','sad'),toby=still(-1.7,.4,'idle','happy',yaw=-.6)),"COIN SLOT",C,set='yard',props=machine(1.4,.8,veil=True)),
 S('n',"Then the honeymoon. It's just snacks.",[(0,'crane','toby'),(.5,'push','toby')],
   dict(toby=still(-.5,0,'cheer','happy')),"HONEYMOON",G,fx=[(0,'cash'),(.3,'boing'),(.6,'boing')],props=both(machine(.9,.7,talk=False),snacks())),
 S('toby',"This is the happiest day of my stomach.",[(0,'crash','toby'),(.55,'wide','toby')],
   dict(toby=still(-.3,0,'lie','happy')),"SO FULL",G,props=both(machine(1.3,.8),snacks(14))),
 S('vend',"Exact change only.",[(0,'low',(.4,-.2,.4,1.0)),(.5,'crash',(.4,.5,.4,1.0))],
   dict(toby=still(-1.2,0,'panic','scared',yaw=-.8)),"EXACT CHANGE",R,set='night',fx=[(0,'thud'),(.5,'thud')],props=machine(.4,.4,mood='angry',talk=True),hold=.6),
 S('n',"You have no change. Your marriage is in trouble.",[(0,'push','toby'),(.55,'side','toby')],
   dict(toby=[k(0,-.8,0,'idle','sad'),k(.5,-.8,0,'kneel','sad'),k(1,-.8,0,'kneel','sad')]),"TROUBLE",R,set='night',fx=[(.5,'squeak')],props=machine(1.0,.6,mood='angry')),
 S('dad',"Why are you selling the sofa? I'm on it!",[(0,'wide',(0,0,0,1.0)),(.55,'crash','dad')],
   dict(dad=[k(0,0,.2,'sit','angry',yaw=0,y=.46),k(.55,0,.2,'sit','scared',yaw=0,y=.46),k(1,3.2,.2,'sit','scared',yaw=0,y=.46)],toby=still(-1.6,-.3,'point','smug',yaw=-.6)),"SOFA: SOLD",C,fx=[(0,'gavel'),(.55,'riser')],props=both(sofa,coins(16))),
 S('vend',"I love you too. Item stuck.",[(0,'push',(.5,.2,.4,1.0)),(.6,'wide',(0,0,0,1.0))],
   dict(toby=[k(0,-1.0,0,'cheer','happy',yaw=-.8),k(.55,-1.0,0,'cheer','happy',yaw=-.8),k(.65,-.6,0,'pull','angry',yaw=-1.2),k(1,-.6,0,'pull','angry',yaw=-1.2)]),"ITEM STUCK",R,fx=[(.6,'boom'),(.8,'thud')],props=both(machine(.5,.4,talk=True,shake=True,stuck=True),coins(8)),hold=.9),
 S('n',"Send this to someone who loves snacks too much.",[(0,'wide',(0,0,0,1.0)),(.5,'push','toby')],
   dict(toby=still(-.6,0,'wave','happy')),None,props=both(machine(.8,.6,veil=True),hearts,snacks(12)),hold=1.2,nxt="FOLLOW FOR MORE"),
    ]
    # 2026-12-26: cut to under 30 s, no follow card, open close up
    SH[:]=[s for i,s in enumerate(SH) if i not in (4, 6, 11)]
    SH[0]['cuts']=[(0,'close',(.7,.1,.4,.9)),(.55,'wide',(0,0,0,1.0))]
NAME="I Accidentally Married A Vending Machine"
