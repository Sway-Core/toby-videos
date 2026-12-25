from hand import *
from common import both,face
import hand
def mix(g): hand.mix(g,NAME)
NAME="I Trained A Potato"
def setup(g):
    globals().update(g)
    global SH
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    def spud(x=0,y=0,z=-.7,s=1.0,mood='ok',collar=True,eye=False,talk=False,drop=False):
        "Gerald: a potato that never moves"
        def p(c,u,t,pos):
            yy=y
            if drop: yy=y+max(0,1-u*5)*2.2
            for w,h,oy,d in ((.62,.16,.08,.42),(.8,.34,.32,.52),(.66,.2,.58,.44),(.4,.1,.72,.3)):
                c((w*s,h*s,d*s),(x,yy+oy*s,z),rgb(190,145,85),.08)
            for ox,oy in ((-.3,.2),(.27,.5),(.2,.14)): c((.06*s,.05*s,.04),(x+ox*s,yy+oy*s,z-.27*s),rgb(140,100,55))
            face(c,rgb,x,yy+.34*s,z-.28*s,t,mood,talk,.55*s)
            if collar: c((.72*s,.07*s,.54*s),(x,yy+.15*s,z),rgb(225,45,55),.3); c((.1*s,.11*s,.05),(x,yy+.09*s,z-.3*s),rgb(255,215,60),.6)
            if eye:
                c((.14*s,.34*s,.12*s),(x+.1*s,yy+.9*s,z),rgb(150,220,90),.6); c((.34*s,.34*s,.12*s),(x+.1*s,yy+1.14*s,z),rgb(250,250,250),.5); c((.14*s,.14*s,.06),(x+.1*s,yy+1.14*s,z-.09*s),rgb(20,20,25))
        return p
    def plinth(x=0,z=-.7,h=.8):
        def p(c,u,t,pos): c((.95,h,.7),(x,h/2,z),rgb(120,90,200)); c((1.05,.1,.8),(x,h,z),rgb(255,215,60),.3)
        return p
    def dog(c,x,z,col,t,spin=0):
        y=.0+spin
        c((.7,.34,.34),(x,y+.45,z),rgb(*col),.1); c((.36,.34,.34),(x-.42,y+.75,z),rgb(*col),.1); c((.16,.14,.2),(x-.65,y+.7,z),rgb(*col),.1)
        for sx in (-.36,.24):
            for dz in (-.1,.1): c((.11,.32,.11),(x+sx,y+.16,z+dz),rgb(*col),.1)
        c((.09,.28,.09),(x+.4,y+.75+math.sin(t*12+x)*.05,z),rgb(*col),.1)
        c((.06,.07,.03),(x-.5,y+.82,z-.18),rgb(20,20,25)); c((.09,.09,.05),(x-.73,y+.72,z-.1),rgb(20,20,25))
        c((.12,.22,.08),(x-.32,y+.94,z-.12),rgb(*col)*.7)
    def dogs(c,u,t,pos):
        dog(c,-1.5,.3,(235,235,240),t,abs(math.sin(t*5))*.7); dog(c,1.5,.3,(150,100,60),t,abs(math.sin(t*6+1))*.5); dog(c,.3,1.6,(60,60,70),t,abs(math.sin(t*7))*.4)
    def poodle(c,u,t,pos):
        h=abs(math.sin(t*4))*1.0
        dog(c,-.7,-.5,(255,190,220),t,h)
        for ox,oy in ((-1.12,1.0),(-.3,.95),(-.95,.72)): c((.22,.22,.2),(ox,oy+h,-.5),rgb(255,210,232),.2)
    def table(c,u,t,pos):
        c((2.0,.12,.9),(0,.82,-.6),rgb(160,100,60))
        for x in (-.85,.85): c((.12,.8,.12),(x,.4,-.6),rgb(120,75,45))
        c((.9,.06,.6),(.3,.92,-.7),rgb(245,245,245),.2); c((.08,.03,.5),(-.35,.91,-.7),rgb(200,205,215),.3)
    def rosette(c,u,t,pos):
        x,y,z,s=pos['finch']
        c((.22,.22,.05),(x-.15,y+1.15*s,z-.3*s),rgb(70,130,240),.5); c((.3,.4,.04),(x+.35,y+.95*s,z-.4),rgb(250,250,245),.3)
    def trophy(c,u,t,pos):
        x,z=.5,1.4; q=min(1,u*2.2); q=q*q*(3-2*q)
        c((1.2,.35,.7),(x,.2,z),rgb(110,70,45)); c((.3,1.0*q,.3),(x,.38+.5*q,z),rgb(255,205,60),.5); c((1.5*q,1.2*q,.6),(x,.4+1.6*q,z),rgb(255,205,60),.5); c((1.7*q,.16,.7),(x,.4+2.2*q,z),rgb(255,230,120),.6)
        for sx in (-.95,.95): c((.16,.7*q,.16),(x+sx*q,.4+1.7*q,z),rgb(255,205,60),.5)
    def confetti(c,u,t,pos):
        q=random.Random(5)
        for i in range(80):
            x=q.uniform(-4,4); z=q.uniform(-1.5,3); p=(t*q.uniform(.25,.5)+q.random())%1
            c((.09,.13,.03),(x+math.sin(t*3+i)*.12,4.6-p*4.5,z),rgb(*[(255,80,100),(255,215,60),(80,200,255),(120,230,120),(200,130,255)][i%5]),.5)
    def mics(c,u,t,pos):
        for i,(x,col) in enumerate(((-.5,(225,60,60)),(0,(60,110,220)),(.5,(90,180,90)))):
            c((.06,.7,.06),(x*1.6,.45,-1.15),rgb(60,60,70)); c((.2,.2,.2),(x*1.4,.85,-1.15),rgb(*col),.3)
        if int(t*5)%4==0: c((.4,.4,.05),(-1.5,2.0,-.5),rgb(255,255,255),1)
        if int(t*5)%4==2: c((.4,.4,.05),(1.5,1.7,-.5),rgb(255,255,255),1)
    arena=dict(set='arena'); Yd=dict(set='yard')
    SH=[
 S('n',"You get a new puppy. Except it's a potato.",[(0,'wide',(0,0,-.3,.9)),(.55,'push',(0,0,-.7,.55))],
   dict(toby=still(-.9,.2,'cheer','happy',yaw=-.5)),"POTATO",G,fx=[(0,'thud'),(.55,'ding')],props=spud(.35,0,-.7)),
 S('toby',"Sit. Stay. Good boy.",[(0,'close','toby'),(.6,'push',(0,0,-.7,.55))],
   dict(toby=still(-.9,.1,'point','happy',yaw=-.6)),"SIT. STAY. GOOD.",Y,fx=[(.65,'ding')],props=spud(.35,0,-.7),hold=.5),
 S('n',"He does both, perfectly. He has never moved in his life.",[(0,'crash',(.2,0,-.7,.55)),(.55,'side',(0,0,-.4,.8))],
   dict(toby=still(-1.0,.1,'cheer','happy',yaw=-.6)),"GENIUS",C,fx=[(0,'cheer'),(.55,'cricket')],props=spud(.35,0,-.7,mood='happy'),**Yd),
 S('mum',"Toby. That is dinner.",[(0,'low','mum'),(.55,'crash',(.2,.3,-.6,.7))],
   dict(mum=still(1.1,.2,'point','angry',yaw=.6),toby=still(-1.1,.1,'panic','scared',yaw=-.6)),"DINNER?!",R,fx=[(0,'boom'),(.55,'scratch')],props=both(table,spud(.3,.95,-.7,s=.85,mood='scared')),hold=.4),
 S('toby',"His name is Gerald, and he has a show on Saturday.",[(0,'push','toby'),(.55,'wide',(0,0,0,1.0))],
   dict(toby=still(0,0,'carry','angry')),"GERALD",G,fx=[(0,'ding'),(.55,'boing')],props=spud(0,.75,-.65,s=.75)),
 S('n',"At the dog show, every other dog does tricks. Gerald does nothing.",[(0,'crane',(0,0,0,1.0)),(.55,'push',(0,.4,-.7,.8))],
   dict(toby=still(-1.9,1.0,'idle','scared',yaw=-.5)),"DOG SHOW",Y,fx=[(0,'cheer'),(.55,'cricket')],props=both(dogs,plinth(),spud(0,.85,-.7)),hold=.4,**arena),
 S('finch',"Look at that stillness. I've never seen anything like it.",[(0,'close','finch'),(.55,'wide',(0,0,0,1.0))],
   dict(finch=still(1.0,.2,'talk','scared',yaw=.6)),"WOW",C,fx=[(0,'ding')],props=both(rosette,plinth(-.6),spud(-.6,.85,-.7)),**arena),
 S('man',"My poodle can do a backflip!",[(0,'low','man'),(.5,'wide',(0,.2,0,1.0))],
   dict(man=still(1.0,.2,'panic','angry',yaw=.6)),"BACKFLIP!",R,fx=[(0,'boing'),(.5,'boing')],props=poodle,**arena),
 S('finch',"Yes. But can it do nothing, for nine hours?",[(0,'crash','finch'),(.55,'push',(0,.4,-.7,.8))],
   dict(finch=still(1.0,.2,'point','smug' if False else 'ok',yaw=.6),man=still(-1.5,.6,'idle','sad',yaw=-.6)),"NINE HOURS",Y,fx=[(.55,'thud')],props=both(rosette,plinth(),spud(0,.85,-.7,mood='happy')),**arena),
 S('n',"Gerald wins. His trophy is bigger than your house.",[(0,'wide',(0,.4,0,1.0)),(.55,'low',(0,.5,0,1.0))],
   dict(toby=still(-1.4,0,'cheer','happy',yaw=-.4),man=still(1.9,.6,'idle','sad',yaw=.5)),"WINNER",G,fx=[(0,'cheer'),(.05,'boom')],props=both(plinth(-.4),spud(-.4,.85,-.7,mood='happy'),trophy,confetti),hold=.5,**arena),
 S('n',"Then he grows an eye, and starts doing interviews.",[(0,'push',(0,.5,-.7,.9)),(.55,'wide',(0,0,0,1.0))],
   dict(toby=still(-1.6,.5,'idle','sad',yaw=-.6)),"HE CHANGED",R,fx=[(0,'squeak'),(.55,'ding')],props=both(plinth(),spud(0,.85,-.7,eye=True,talk=True),mics),**arena),
 S('n',"Send this to someone who is basically a potato.",[(0,'wide',(0,0,0,1.0)),(.5,'push',(0,0,0,1.0))],
   dict(toby=still(-.9,0,'wave','happy'),mum=still(1.1,.3,'wave','happy',yaw=.3)),None,fx=[(0,'ding')],props=both(plinth(.1,-.6,.5),spud(.1,.55,-.6,mood='happy'),confetti),hold=1.2,nxt="FOLLOW FOR MORE",**Yd),
    ]
    # 2026-12-26: cut to under 30 s, no follow card, open close up
    SH[:]=[s for i,s in enumerate(SH) if i not in (6, 7, 8, 11)]
    SH[0]['cuts']=[(0,'close',(.35,-.75,-.7,.9)),(.55,'wide',(0,0,-.3,.9))]
    hand.voices(F,SH)
