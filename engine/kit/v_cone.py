# I Became A Traffic Cone (idea 25)
from look import *
import look
NAME="I Became A Traffic Cone"
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    M=rgb
    F.CAST['boss']=dict(F.CAST['dad'],coat=M(250,150,30),legs=M(60,66,84),hair=M(40,28,20),s=1.08,pattern=None,hat=False)
    F.VOICES['boss']=({'bm_george':1},1.02,(1,.66,.25),1.0,'highpass=f=60')
    st=look.life(rgb)
    orange,white,black=M(245,108,24),M(250,250,244),M(40,40,46)
    def cone(c,x,z,s=1.0,y=0.0,crown=False):
        "a road cone: stepped orange with two white bands"
        def B(w,h,d,dy,col,e=0): c((w*s,h*s,d*s),(x,y+dy*s,z),col,e)
        B(.74,.07,.74,.035,black)
        for i in range(8): B(.56-i*.062,.115,.56-i*.062,.125+i*.11,white if i in (2,5) else orange,.12 if i in (2,5) else 0)
        if crown:
            B(.16,.06,.16,1.04,M(255,205,60),.4)
            for d in (-.06,0,.06): c((.035*s,.09*s,.035*s),(x+d*s,y+1.11*s,z),M(255,215,70),.6)
    def suit(c,pos,crown=False,name='toby'):
        "Toby inside a cone: body covered, face out, a little cone for a hat"
        x,y,z,s=pos[name]
        def B(w,h,d,dy,col,e=0): c((w,h,d),(x,y+dy,z),col,e)
        B(1.3,.08,1.0,.05,black)
        for i in range(10):
            w=1.14-i*.05; B(w,.108,w*.68,.14+i*.104,white if i in (3,7) else orange,.12 if i in (3,7) else 0)
        cone(c,x,z,.55,y+1.76*s/.8*.98,crown)
    def traffic(c,u,t,pos):
        st(c,u,t,pos); suit(c,pos)
        for side,col in ((-1,(70,150,230)),(1,(232,70,70))):   # drivers stuck either side of him
            x=side*(2.75+.12*max(0,math.sin(t*3.2+side))); zc=-.9
            c((1.9,.45,.8),(x,.5,zc),M(*col)); c((1.0,.38,.76),(x+side*.15,.9,zc),M(*col)*1.1); c((.1,.14,.2),(x-side*.97,.55,zc-.2),M(255,240,170),.9)
            for wx in (-.6,.6): c((.36,.36,.82),(x+wx,.24,zc),black)
    def coned(c,u,t,pos): st(c,u,t,pos); suit(c,pos)
    def row(c,u,t,pos):
        st(c,u,t,pos); suit(c,pos)
        for i,x in enumerate((-2.6,-1.55,1.55,2.6)):
            tip=min(1,max(0,(u-.55-i*.05)*6))
            cone(c,x+tip*.25,.1,1.0 if tip<.5 else .72,0)
    def promo(c,u,t,pos):
        st(c,u,t,pos); suit(c,pos,crown=u>.55)
        if u>.55:
            for i in range(26):
                p=(t*.5+i*.137)%1; c((.07,.07,.02),(math.sin(i*2.7)*1.6,3.0-p*2.6,-.4+math.cos(i)*.3),M(*((250,80,120),(90,200,255),(250,215,60),(120,230,120))[i%4]),.4)
    def home_(c,u,t,pos): x,y,z,s=pos['mum']; table(c,(x+pos['dad'][0])/2)
    def table(c,x):
        c((.9,.09,.6),(x,.86,.1),M(168,108,66))
        for dx in (-.38,.38): c((.09,.82,.09),(x+dx,.41,.1),M(122,76,46))
        c((.34,.02,.24),(x,.92,.0),M(252,252,246))
    def head(c,u,t,pos):
        st(c,u,t,pos); suit(c,pos,crown=True)
        for i in range(3): 
            x=2.4+i*1.5-min(1,u*2.2)*(.35+i*.12); c((1.2,.42,.7),(x,.5,-1.5),M(*((70,150,230),(120,200,110),(190,120,240))[i])); c((.7,.34,.66),(x,.86,-1.5),M(220,235,250),.2)
            for wx in (-.38,.38): c((.28,.28,.72),(x+wx,.26,-1.5),black)
    def motorway(c,u,t,pos):
        suit(c,pos,crown=True); st(c,u,t,pos)
        for i in range(14):
            x=((i*1.5+t*7)%18)-9; c((.8,.36,.5),(x,.42,-2.6-(i%2)*.8),M(*((232,70,70),(70,150,230),(250,215,60))[i%3]))
    Y_=dict(set='yard')
    SH=[
     S('n',"I'm a traffic cone now. It happened on my lunch break.",[(0,'push',(0,0,0,1)),(.55,'wide',(0,0,0,1))],
       dict(toby=still(0,0,'idle','scared')),"I'M A CONE",R,fx=[(0,'boom'),(.3,'boing')],sweat=[(.08,'toby'),(.55,'toby')],land=[(.02,(0,.05,0))],props=traffic,**Y_),
     S('boss',"You stood still for one second. Company policy.",[(0,'two',(.5,0,0,1)),(.6,'close','boss')],
       dict(boss=still(1.35,0,'talk','ok'),toby=still(-.5,0,'idle','scared')),"POLICY",Y,fx=[(.6,'thud')],props=coned,look='toby',**Y_),
     S('n',"The other cones respected me. I never fell over once.",[(0,'wide',(0,0,0,1)),(.55,'push',(0,0,0,1.0))],
       dict(toby=still(0,0,'idle','happy')),"NEVER FELL",G,fx=[(.6,'thud'),(.7,'thud')],props=row,**Y_),
     S('boss',"Best cone we've ever had. Congratulations. You're promoted.",[(0,'two',(.5,0,0,1)),(.55,'close','toby')],
       dict(boss=still(1.35,0,'point','happy'),toby=still(-.5,0,'idle','scared')),"PROMOTED?",C,fx=[(.55,'ding'),(.56,'cash')],flinch=[(.56,'toby')],props=promo,look='toby',**Y_),
     S('mum',"One day as a cone, and he out earns his father.",[(0,'two',(0,0,0,1)),(.6,'close','dad')],
       dict(mum=still(-1.0,0,'sip','happy'),dad=still(1.0,0,'idle','sad')),"OUCH",R,fx=[(.6,'thud')],sweat=[(.65,'dad')],set='kitchen',look='dad',props=home_,hold=.4),
     S('toby',"Head cone. Finally, people slow down when I talk.",[(0,'low','toby'),(.55,'wide',(.6,0,0,1))],
       dict(toby=still(-.3,0,'talk','smug')),"HEAD CONE",Y,fx=[(.55,'squeak')],props=head,**Y_),
     S('n',"Then they offered me the motorway.",[(0,'push',(0,0,0,1.05)),(.6,'face','toby')],
       dict(toby=still(0,0,'idle','scared')),"THE MOTORWAY",R,fx=[(0,'riser')],sweat=[(.2,'toby')],props=motorway,set='night',stare=('toby',.6),hold=.6),
     S('n',"Would you take it? I said yes, and that's why",[(0,'wide',(0,0,0,1)),(.55,'push',(0,0,0,1))],
       dict(toby=still(0,0,'idle','scared')),"WOULD YOU TAKE IT?",G,fx=[(.1,'ding'),(.6,'riser')],props=traffic,hold=0,**Y_),
    ]
