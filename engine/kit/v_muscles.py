# Brock Lost His Muscles (idea 23)
from look import *
import look
NAME="Brock Lost His Muscles"
MUSIC="sneaky"
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    M=rgb
    F.CAST['brock']=dict(F.CAST['toby'],coat=M(220,40,45),legs=M(30,32,44),hair=M(245,205,80),s=1.15,glasses=False,bulk=.3,shoe=M(245,245,245))
    F.VOICES['muscle']=({'am_fenrir':1},1.02,(1,.55,.6),1.0,'highpass=f=60')
    def gym(wall,trim):
        o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(23)
        for i in range(-12,13):
            for j in range(-12,8): c((.62,.2,.62),(i*.62,-.095,j*.62),M(70,74,86)*r.uniform(.85,1.15))
        c((18,8,.3),(0,4,4.2),M(*wall)); c((18,.3,.04),(0,1.0,4.02),M(*trim))
        c((4.4,2.4,.08),(0,2.3,4.02),M(235,240,245)); c((4.2,2.2,.06),(0,2.3,3.97),M(160,200,225),.25)   # mirror
        for d in (-1.1,.4,1.3): c((.09,2.1,.02),(d,2.3,3.93),M(235,245,255),.5)
        for x in (-3.5,3.5):   # weight racks
            for y in (.55,1.25,1.95):
                c((1.7,.09,.5),(x,y,3.7),M(40,42,52))
                for i in range(4):
                    h=x-.6+i*.4; col=M(*r.choice([(220,60,60),(60,110,220),(240,190,60)]))
                    c((.28,.08,.1),(h,y+.2,3.65),M(190,195,205))
                    for dx in (-.15,.15): c((.1,.3,.3),(h+dx,y+.2,3.65),col)
            for dx in (-.85,.85): c((.09,2.2,.09),(x+dx,1.1,3.72),M(60,62,74))
        for x in (-5.2,5.2): c((.7,1.3,.6),(x,.65,2.6),M(90,95,110)); c((.5,.34,.04),(x,1.05,2.28),M(120,255,170),.5)
        return np.concatenate(o)
    look_=lambda f:dict(sun=(-.4,.75,-.55),sc=(.96,.9,.82),top=(.3,.55,.9),low=(.8,.9,1),amb=(.56,.56,.62),fog=f,aur=0,stars=0)
    g['script'].SETS['gym']=(gym((86,92,128),(230,70,70)),look_((.6,.62,.72)))
    g['script'].SETS['theirs']=(gym((214,104,132),(255,235,240)),look_((.82,.66,.72)))
    def muscle(c,x,y,z,t,s=1.0,talk=False,walk=False,band=True):
        "a bicep with legs and a face"
        op=F.TALK.get('muscle',0) if talk else 0
        step=math.sin(t*13+x*3) if walk else 0
        b=abs(step)*.06+(abs(math.sin(t*7))*.04 if op>.05 else math.sin(t*2.4+x*2)*.012)
        def B(w,h,d,dx,dy,dz,col,e=0): c((w*s,h*s,d*s),(x+dx*s,y+(dy+b)*s,z+dz*s),col,e)
        pink,dk=M(236,112,118),M(176,58,76)
        for side in (-1,1):
            c((.14*s,.26*s,.16*s),(x+side*.15*s,y+(.15+max(0,side*step)*.1)*s,z),dk)
            c((.2*s,.09*s,.26*s),(x+side*.15*s,y+(.045+max(0,side*step)*.1)*s,z-.04*s),M(245,245,245))
        B(.64,.34,.42,0,.45,0,pink); B(.8,.34,.48,0,.72,0,pink); B(.56,.24,.42,-.04,.97,0,pink*1.06)
        for dx in (-.3,-.16,.17,.31): B(.025,.22,.01,dx,.52,-.22,dk)
        for side in (-1,1):
            B(.18,.2,.2,side*.47,.74,0,pink); B(.15,.15,.16,side*.56,.92,0,pink*1.08)
            B(.13,.13,.02,side*.13,.8,-.25,M(250,250,250),.3)
            if (t*.8+x)%2.8>.12: B(.055,.07,.02,side*.12,.79,-.265,M(20,16,20))
            c((.17*s,.035*s,.02*s),(x+side*.13*s+(0),y+(.9+b-side*0)*s,z-.265*s),dk)
        B(.2,.035+.14*op,.02,0,.6-.04*op,-.255,M(80,20,32))
        if band: B(.82,.09,.5,0,1.04,0,M(245,245,245)); B(.82,.03,.51,0,1.04,0,M(220,50,50))
    def dumbbell(c,x,y,z,s=1.0):
        c((.5*s,.09*s,.09*s),(x,y,z),M(190,195,205))
        for d in (-.27,.27): c((.13*s,.36*s,.36*s),(x+d*s,y,z),M(45,48,60))
    def escape(c,u,t,pos):
        for i,x0 in enumerate((.55,1.45)):
            x=x0+max(0,u-.12)*3.2
            muscle(c,x,0,-.1+i*.45,t+i,.8,walk=u>.12)
        dumbbell(c,-1.3,.2,-.5)
    def counter(c,x=0,z=-.1):
        c((2.4,.85,.6),(x,.43,z),M(150,90,110)); c((2.55,.1,.75),(x,.9,z),M(250,240,236))
        c((.36,.26,.05),(x+.85,1.1,z-.2),M(60,64,76)); c((.26,.17,.02),(x+.85,1.12,z-.24),M(120,255,170),.6)
    def crew(c,u,t,pos):
        counter(c)
        muscle(c,-.55,.95,-.1,t,.95,talk=True); muscle(c,.45,.95,-.05,t+1.3,.75)
    def boss(c,u,t,pos): counter(c); muscle(c,0,.95,-.1,t,1.05,talk=True)
    def pen(c,u,t,pos):
        x,y,z,s=pos['brock']; fall=min(1,max(0,(u-.3)/.2))
        c((.13,.72,.13),(x+.1,1.3-1.0*fall*fall,z-.75),M(40,90,220)); c((.14,.13,.14),(x+.1,1.72-1.0*fall*fall,z-.75),M(250,200,60))
        counter(c,x,z-.95)
    def night(c,u,t,pos):
        muscle(c,1.25,0,.1,t,.8,walk=False); dumbbell(c,-1.4,.2,-.4)
    A,B=dict(set='gym'),dict(set='theirs')
    SH=[
     S('brock',"My muscles! They were right here!",[(0,'push',(.2,0,0,1.1)),(.55,'wide',(.8,0,0,1))],
       dict(brock=still(-.55,0,'reach','scared'),toby=still(-1.75,.35,'idle','scared')),"THEY LEFT HIM",R,
       fx=[(0,'boom'),(.3,'boing')],sweat=[(.05,'brock'),(.55,'brock')],flinch=[(.02,'brock')],props=escape,**A),
     S('toby',"Did you check your other arm?",[(0,'close','toby')],
       dict(toby=still(0,0,'talk','ok'),brock=still(1.4,.3,'idle','sad')),None,look='toby',props=lambda c,u,t,pos:None,**A),
     S('n',"We found them across the street. They'd opened their own gym.",[(0,'wide',(0,.2,0,1)),(.55,'push',(0,.3,0,1))],
       dict(toby=still(-1.9,-.5,'point','scared'),brock=still(1.95,-.4,'idle','scared')),"THEIR OWN GYM",Y,fx=[(.1,'ding')],props=crew,**B),
     S('muscle',"Ten years. Not one day off. Not one leg day.",[(0,'push',(-.15,.75,0,.8))],{},"NO LEG DAY",G,fx=[(.7,'thud')],props=boss,**B),
     S('brock',"Fine. How much to join?",[(0,'close','brock')],
       dict(brock=still(0,0,'talk','sad')),None,sweat=[(.45,'brock')],**B),
     S('muscle',"Forty a month. To cancel, come in person, on a leap year.",[(0,'push',(-.15,.75,0,.8)),(.62,'face','brock')],
       dict(brock=still(2.2,.4,'idle','scared')),"IN PERSON",C,fx=[(.1,'cash'),(.62,'thud')],sweat=[(.66,'brock')],props=boss,**B),
     S('n',"He tried to sign. He couldn't lift the pen.",[(0,'two',(0,0,0,1)),(.55,'close','toby')],
       dict(brock=still(.6,0,'reach','sad'),toby=still(-1.0,.1,'idle','ok')),"TOO HEAVY",R,fx=[(.5,'squeak')],stare=('toby',.55),props=pen,hold=.55,**B),
     S('n',"Would you take him back? They were thinking about it, when Brock woke up screaming,",[(0,'wide',(.2,0,0,1)),(.55,'push',(0,0,0,1.05))],
       dict(brock=still(-.4,0,'idle','scared'),toby=still(-1.7,.35,'idle','ok')),"TAKE HIM BACK?",G,
       fx=[(.1,'ding'),(.7,'riser')],sweat=[(.6,'brock')],props=night,hold=0,**A),
    ]
