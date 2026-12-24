import math, random
from common import both,face
FONT=dict(M="1000111011101011000110001",A="010101111101101",Y="101101010010010",O="111101101101111",R="110101110101101",
 N="1000111001101011001110001",I="111010010010111",S="111100111001111",G="111100101101111",D="110101101101110",U="101101101101111",E="111100110100111")
def setup(g):
    globals().update(g)
    global SH
    R,G,C=R_,G_,C_
    F.VOICES.update(monday=V({'bf_emma':1},.9,(.55,.75,1),.78,',aecho=0.8:0.7:50:0.25'))
    def word(c,txt,x,y,z,s,col,e=.3):
        ws=[len(FONT[ch])//5 for ch in txt]; cx=x-(sum(ws)+len(ws)-1)*s/2
        for ch,n in zip(txt,ws):
            for i,bit in enumerate(FONT[ch]):
                if bit=='1': c((s*1.02,s*1.02,.05),(cx+(i%n)*s+s/2,y-(i//n)*s,z),rgb(*col),e)
            cx+=(n+1)*s
    def confetti(c,u,t,pos):
        q=random.Random(5)
        for i in range(70):
            x=q.uniform(-4,4); z=q.uniform(-1.5,3); p=(t*q.uniform(.25,.5)+q.random())%1
            c((.09,.13,.03),(x+math.sin(t*3+i)*.12,4.6-p*4.5,z),rgb(*[(255,80,100),(255,215,60),(80,200,255),(120,230,120),(200,130,255)][i%5]),.5)
    def sash(who='toby'):
        def p(c,u,t,pos):
            x,y,z,s=pos[who]
            for i in range(7): c((.13,.1,.04),(x-.27*s+i*.09*s,y+(1.14-i*.08)*s,z-.27*s),rgb(225,45,55),.35)
            c((.17,.17,.05),(x,y+.74*s,z-.33*s),rgb(255,215,60),.7)
            for i in range(7): c((.05,.05,.04),(x+(i-3)*.075*s,y+(.83+abs(i-3)*.055)*s,z-.3*s),rgb(255,215,60),.6)
        return p
    def office(c,u,t,pos):
        c((18,8,.1),(0,4,3.9),rgb(122,82,58))
        for i in range(-9,10): c((.06,8,.06),(i*.95,4,3.83),rgb(95,62,44))
        c((18,.14,.12),(0,1.25,3.8),rgb(225,185,90),.2)
        for x in (-3.0,3.0):   # columns
            c((.45,5,.3),(x,2.5,3.6),rgb(238,232,218))
            for y in (.15,3.9): c((.65,.22,.45),(x,y,3.6),rgb(225,185,90),.2)
        c((1.5,1.7,.06),(0,3.0,3.78),rgb(225,185,90),.2); c((1.28,1.48,.05),(0,3.0,3.73),rgb(60,90,140))
        face(c,rgb,0,3.0,3.68,t,'happy',False,1.1); c((.7,.22,.04),(0,3.68,3.66),rgb(255,215,60),.6)
        for x,col in ((-2.0,(225,60,60)),(2.0,(60,110,220))):   # flags
            c((.08,3.2,.08),(x,1.6,3.3),rgb(225,185,90),.2); c((.14,.14,.14),(x,3.28,3.3),rgb(255,215,60),.6)
            for i in range(6): c((.14,.85,.05),(x+(i+1)*.13*(1 if x<0 else -1),2.7+math.sin(t*3+i)*.04,3.3),rgb(*col))
        c((2.6,.14,.9),(0,.95,1.5),rgb(150,95,55)); c((2.4,.85,.7),(0,.45,1.55),rgb(115,70,42))
        for x,h in ((-.95,.34),(-.6,.2),(.9,.28)): c((.3,h,.4),(x,1.02+h/2,1.5),rgb(248,246,235),.15)
        c((.24,.12,.16),(.45,1.08,1.35),rgb(190,40,50),.2); c((.07,.2,.07),(.45,1.22,1.35),rgb(70,45,30))
    def calendar(x=1.3,y=2.3,z=1.8,crossed=False,gone=False,s=1.0):
        def p(c,u,t,pos):
            c((1.5*s,1.5*s,.1),(x,y,z),rgb(250,250,245),.25); c((1.5*s,.36*s,.12),(x,y+.6*s,z-.02),rgb(225,55,60),.3)
            for sx in (-.45,.45): c((.08*s,.24*s,.14),(x+sx*s,y+.82*s,z-.04),rgb(120,120,135))
            if gone:
                c((1.1*s,.8*s,.03),(x,y-.1*s,z-.08),rgb(25,20,30))
            else: word(c,"MON",x,y+.12*s,z-.09,.105*s,(30,30,45))
            if crossed and u>.3:
                for i in range(15):
                    for d in (1,-1): c((.11*s,.11*s,.04),(x+(i-7)*.085*s,y-.08*s+d*(i-7)*.055*s,z-.14),rgb(235,30,40),.7)
        return p
    def square(c,u,t,pos):
        for i in range(-16,17):   # bunting
            y=3.55+(i/16)**2*.7
            c((.24,.24,.04),(i*.28,y-.14,3.0),rgb(*[(255,80,100),(255,215,60),(80,200,255),(120,230,120)][i%4]),.35); c((.29,.025,.025),(i*.28,y,3.0),rgb(90,70,50))
        c((2.9,.9,.1),(0,2.45,3.4),rgb(60,90,170),.2); word(c,"MAYOR",0,2.63,3.33,.12,(255,225,70),.6)
        for x in (-1.6,1.6): c((.09,2.4,.09),(x,1.2,3.45),rgb(140,100,60))
        for i in range(14):   # balloons
            x=-3.6+i*.55+math.sin(t*1.5+i)*.08; y=1.6+(i%3)*.35+math.sin(t*2+i*2)*.07
            if abs(x)>1.7:
                c((.34,.42,.3),(x,y,3.6),rgb(*[(255,90,110),(90,180,255),(255,210,70)][i%3]),.3); c((.02,y-.2,.02),(x,(y-.2)/2,3.6),rgb(230,230,230))
    def roast(c,u,t,pos):
        c((2.4,.12,.9),(0,.82,-.55),rgb(160,100,60))
        for x in (-1.05,1.05): c((.12,.8,.12),(x,.4,-.55),rgb(120,75,45))
        c((.9,.06,.6),(0,.91,-.55),rgb(245,245,245),.2); c((.55,.3,.38),(0,1.08,-.55),rgb(175,100,45),.15)
        for sx in (-.36,.36): c((.2,.12,.12),(sx,1.06,-.6),rgb(215,150,90))
        for i in range(9): c((.1,.1,.1),(-.8+i*.2 if i<4 else -.0+i*.12,.95,-.75),rgb(90,170,70) if i%2 else rgb(245,140,40),.2)
        for i in range(8):
            q=(t*.6+i/8)%1; c((.07,.1,.03),(math.sin(i*2.1)*.25,1.3+q*.8,-.55),rgb(245,245,245),.5*(1-q))
    def bins(c,u,t,pos):
        for x,col in ((-1.9,(70,130,90)),(1.7,(80,90,120)),(2.55,(70,130,90))):
            c((.75,1.15,.7),(x,.58,.9),rgb(*col)); c((.85,.12,.8),(x,1.2,.9),rgb(*col)*.75); c((.3,.3,.04),(x,.7,.52),rgb(235,235,235),.2)
        for i in range(10):
            r=random.Random(i); c((.22,.03,.28),(r.uniform(-2.5,2.5),.03,r.uniform(-1.2,.2)),rgb(240,238,225),.15)
        c((.1,3,.1),(-3.0,1.5,1.5),rgb(60,60,70)); c((.4,.3,.4),(-3.0,3.1,1.5),rgb(255,225,150),.95)
    def monday(x=.5,z=0,mood='sad',talk=False,y=.95,walk=False):
        def p(c,u,t,pos):
            yy=y+abs(math.sin(t*(7 if walk else 2)))*(.14 if walk else .04)
            c((1.3,1.35,.35),(x,yy,z),rgb(115,150,230),.12); c((1.32,.34,.38),(x,yy+.58,z),rgb(60,85,170),.12)
            word(c,"MON",x,yy+.66,z-.22,.05,(255,255,255),.6)
            face(c,rgb,x,yy-.1,z-.19,t,mood,talk,1.05)
            for sx in (-.35,.35): c((.17,.3,.17),(x+sx,yy-.8,z),rgb(40,50,100))
            for sx in (-.78,.78): c((.15,.55,.15),(x+sx,yy-.2,z),rgb(115,150,230))
            if mood=='sad':
                for sx in (-.32,.32):
                    for k_ in range(2):
                        q=(t*1.7+k_*.5+sx)%1; c((.08,.13,.04),(x+sx,yy-.05-q*.8,z-.24),rgb(120,215,255),.8)
        return p
    def missing(c,u,t,pos):
        c((1.6,1.7,.08),(1.2,2.2,1.6),rgb(250,245,225),.25); word(c,"MISSING",1.2,2.9,1.54,.05,(200,30,40),.4)
        c((.85,.8,.03),(1.2,2.1,1.54),rgb(115,150,230),.3); face(c,rgb,1.2,2.08,1.51,t,'happy',False,.7)
        word(c,"MON",1.2,1.62,1.54,.07,(30,30,45))
    def bulbs(c,u,t,pos):
        for i in range(5):
            q=(t*2.3+i*.37)%1
            if q<.18: c((.3,.3,.05),(-2.4+i*1.2,1.2+(i%2)*.7,-.9+(i%3)*.2),rgb(255,255,255),1)
    Y=dict(set='yard'); N=dict(set='night')
    SH=[
 S('n',"You blink for one second. Now you're the mayor.",[(0,'crash','toby'),(.55,'wide',(0,0,0,1.0))],
   dict(toby=[k(0,0,0,'idle','ok'),k(.5,0,0,'idle','ok'),k(.65,0,0,'panic','scared',hop=.6),k(1,0,0,'panic','scared')],man=still(-1.7,.5,'cheer','happy'),mum=still(1.7,.5,'cheer','happy')),"YOU'RE MAYOR",G,fx=[(0,'ding'),(.55,'boom')],props=both(square,sash(),confetti,bulbs),**Y),
 S('man',"Sign here, here, and here, your honour.",[(0,'wide',(0,0,0,1.0)),(.5,'close','man')],
   dict(man=still(-1.3,.2,'reach','happy',yaw=-.6),toby=still(.6,0,'idle','scared',yaw=.6)),"SIGN HERE",C,fx=[(0,'thud'),(.35,'thud'),(.7,'thud')],props=both(office,sash())),
 S('toby',"Wait. What did I just sign?",[(0,'crash','toby'),(.55,'low','toby')],
   dict(toby=still(0,0,'point','scared'),man=still(-1.8,.6,'idle','happy')),"WHAT DID I SIGN?",R,fx=[(0,'squeak')],props=both(office,sash())),
 S('n',"Your first law. Mondays are now illegal.",[(0,'wide',(0,.2,1,1.0)),(.55,'push',(.6,.3,1.2,1.0))],
   dict(toby=still(-1.0,0,'cheer','happy')),"NO MONDAYS",R,fx=[(.45,'gavel')],props=both(office,sash(),calendar(crossed=True)),hold=.5),
 S('n',"The town goes wild. Your mum names a sandwich after you.",[(0,'crane',(0,0,0,1.0)),(.5,'crash','mum')],
   dict(toby=still(-.2,.6,'wave','happy'),mum=still(-1.5,-.1,'cheer','happy'),dad=still(1.5,0,'cheer','happy'),gran=still(2.7,.5,'cheer','happy')),"HERO",G,fx=[(0,'cash'),(.5,'ding')],
   props=both(square,sash(),confetti,lambda c,u,t,pos:[c((.5,h,.26),(-1.5,y,-.55),rgb(*col),.15) for h,y,col in ((.09,1.0,(225,170,95)),(.05,1.07,(110,190,80)),(.05,1.12,(235,90,90)),(.09,1.19,(225,170,95)))]),**Y),
 S('n',"Then Monday goes missing. Actually missing.",[(0,'push',(.6,.3,1.2,1.0)),(.5,'crash',(.9,.45,1.4,1.0))],
   dict(toby=still(-1.2,0,'idle','scared',yaw=-.6)),"MONDAY IS GONE",R,fx=[(0,'riser'),(.5,'boom')],props=both(office,sash(),calendar(gone=True)),hold=.5),
 S('finch',"Sir, Monday did not come home last night.",[(0,'side','finch'),(.55,'wide',(0,0,0,1.0))],
   dict(finch=still(-.4,0,'talk','sad'),toby=still(-1.9,.5,'idle','scared',yaw=-.6)),"MISSING",C,fx=[(.55,'thud')],props=both(office,sash(),missing)),
 S('dad',"It's been Sunday for nine days. I can't cook another roast!",[(0,'wide',(0,0,0,1.0)),(.55,'crash','dad')],
   dict(dad=still(-.4,.2,'panic','angry'),mum=still(1.5,.3,'idle','sad',yaw=.5),toby=still(-1.9,.3,'idle','scared',yaw=-.6)),"SUNDAY #9",R,fx=[(.55,'scream')],props=both(roast,sash())),
 S('n',"You find Monday, crying behind the bins.",[(0,'wide',(0,0,0,1.0)),(.55,'push',(.5,0,0,1.0))],
   dict(toby=[k(0,-3.2,-.2,'walk','ok'),k(.6,-1.0,-.1,'idle','scared',yaw=-1),k(1,-1.0,-.1,'idle','scared',yaw=-1)]),"FOUND HIM",C,fx=[(.55,'squeak')],props=both(bins,sash(),monday()),**N),
 S('monday',"Nobody has ever been happy to see me.",[(0,'crash',(.5,-.1,0,1.0)),(.55,'push',(.5,-.1,0,1.0))],
   dict(toby=still(-1.3,-.1,'idle','sad',yaw=-1)),"POOR MONDAY",C,props=both(bins,sash(),monday(talk=True)),hold=.7,**N),
 S('toby',"Fine. You can come back. But only on Tuesdays.",[(0,'side','toby'),(.55,'wide',(0,0,0,1.0))],
   dict(toby=still(-.9,0,'point','happy',yaw=-.5)),"DEAL",G,fx=[(.55,'boing')],props=both(bins,sash(),monday(x=.8,mood='happy',walk=True),confetti),hold=.5,**N),
 S('n',"Send this to someone who hates Mondays.",[(0,'wide',(0,0,0,1.0)),(.5,'push',(0,0,0,1.0))],
   dict(toby=still(-.9,0,'wave','happy'),mum=still(-2.3,.6,'cheer','happy'),dad=still(2.2,.6,'cheer','happy')),None,props=both(square,sash(),monday(x=.6,mood='happy',walk=True),confetti),hold=1.2,nxt="FOLLOW FOR MORE",**Y),
    ]
NAME="I Blinked And Became Mayor"
