# The Ducks Elected Me (idea 20)
from look import *
import look
NAME="The Ducks Elected Me"
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    st=look.life(rgb)
    F.VOICES['duck']=({'bm_george':1},1.05,(1,.85,.25),1.0,'highpass=f=80')
    orange,white,black=rgb(250,140,30),rgb(248,246,238),rgb(24,20,24)
    def duck(c,x,z,t,ph=0,s=1.0,mad=False,talk=0.0,y=0.0,col=None,crown=False,face=1):
        "a blocky duck looking at the camera; face=+1 turns its side towards +x"
        col=white if col is None else col
        b=abs(math.sin(t*5+ph))*.04; y=y+b*s
        def B(w,h,d,dx,dy,dz,colr,e=0): c((w*s,h*s,d*s),(x+dx*s,y+dy*s,z+dz*s),colr,e)
        for q in (-.1,.1): B(.1,.05,.18,q,.025,-.03,orange); B(.05,.12,.05,q,.1,0,orange)
        B(.46,.3,.4,0,.3,0,col); B(.16,.14,.14,-.24*face,.42,.14,col)
        for q in (-.26,.26): B(.08,.2,.3,q,.32,.02,col*.9)
        hx,hy=.05*face,.64+(.03*math.sin(t*3+ph))
        B(.3,.3,.28,hx,hy,-.08,col)
        B(.17,.055,.14,hx,hy-.01,-.27,orange)
        B(.15,.04+.0*talk,.11,hx,hy-.07-.07*talk,-.25,orange*.85)
        for q in (-.08,.08):
            B(.05,.06,.02,hx+q,hy+.06,-.228,black)
            if mad: B(.09,.025,.02,hx+q,hy+.115+(.012 if q>0 else -.012)*0,-.232,black); B(.04,.025,.02,hx+q*.55,hy+.095,-.233,black)
        if crown:
            gold=rgb(255,200,40)
            B(.26,.07,.24,hx,hy+.19,-.08,gold,.35)
            for q in (-.1,0,.1): B(.055,.09,.055,hx+q,hy+.26,-.18,gold,.35)
    r=random.Random(20)
    back=[(-4.2+i*.52+r.uniform(-.15,.15)+(j%2)*.25, .75+j*.55+r.uniform(-.1,.1), r.random()*6, r.uniform(.78,1.0)) for j in range(6) for i in range(17)]
    front=[(x,z,r.random()*6,r.uniform(.8,1.0)) for x,z in ((-1.75,-.9),(-1.2,-1.35),(1.25,-1.3),(1.8,-.8),(-2.3,-.2),(2.35,-.1),(-.55,-1.75),(.62,-1.7))]
    def flock(c,t,mad=False,hide=(),near=True):
        for i,(x,z,ph,s) in enumerate(back):
            if not any(abs(x-hx)<.45 and abs(z-hz)<.5 for hx,hz in hide): duck(c,x,z,t,ph,s,mad,col=None if i%7 else rgb(150,112,80))
        if near:
            for x,z,ph,s in front: duck(c,x,z,t,ph,s,mad,face=1 if x<0 else -1)
    def plinth(c,t,x,z,mad=False,crown=True):
        "the head duck, up on a bread crate"
        c((.8,.55,.6),(x,.28,z),rgb(176,124,72))
        for q in (.12,.3,.46): c((.82,.04,.62),(x,q,z),rgb(130,88,52))
        op=F.TALK.get('duck',0)
        duck(c,x,z,t,1.3,1.35,mad,talk=op,y=.55,col=rgb(120,150,90) if False else white,crown=crown,face=-1)
    def loaf(c,x,y,z,s=1.0):
        c((.5*s,.22*s,.3*s),(x,y,z),rgb(196,132,62)); c((.44*s,.1*s,.26*s),(x,y+.13*s,z),rgb(214,150,74))
    def crown(c,x,y,z):
        gold=rgb(255,200,40); c((.5,.14,.44),(x,y,z),gold,.35)
        for q in (-.18,0,.18): c((.1,.18,.1),(x+q,y+.14,z-.17),gold,.35); c((.06,.06,.06),(x+q,y+.02,z-.23),rgb(220,50,70),.3)
    def bread_bits(c,t,x,z,n=14,y=1.1):
        for i in range(n):
            p=(t*.9+i/n)%1; a=i*2.4
            c((.09,.07,.07),(x+math.cos(a)*p*1.7,y+1.6*p-2.6*p*p,z-.4+math.sin(a)*p*.6),rgb(232,196,130))
    def coronation(c,u,t,pos):
        st(c,u,t,pos); flock(c,t)
        x,y,z,s=pos['toby']; q=min(1,u/.28)
        crown(c,x,y+1.76+(1-q*q)*2.2,z-.02)
    def wearing(c,pos):
        x,y,z,s=pos['toby']; crown(c,x,y+1.76,z-.02)
    def speech(c,u,t,pos): st(c,u,t,pos); flock(c,t,hide=((1.0,.9),),near=False); plinth(c,t,.9,.1); 
    def argue(c,u,t,pos): st(c,u,t,pos); flock(c,t,near=False); plinth(c,t,.95,0); wearing(c,pos)
    def duties(c,u,t,pos):
        st(c,u,t,pos); flock(c,t); wearing(c,pos)
        for i in range(5): loaf(c,.95+(i%2)*.06,.12+i*.24,-.35)
        bread_bits(c,t,.2,-.5)
    def tea(c,u,t,pos): st(c,u,t,pos); flock(c,t,near=False); 
    def empty(c,u,t,pos):
        st(c,u,t,pos); flock(c,t,mad=True); wearing(c,pos)
        x,y,z,s=pos['toby']
        c((.34,.4,.16),(x,.78,z-.62),rgb(226,206,170)); c((.36,.06,.18),(x,1.0,z-.62),rgb(190,70,60))
    def resign(c,u,t,pos): st(c,u,t,pos); flock(c,t,mad=True,near=False); plinth(c,t,.95,0,True); wearing(c,pos)
    def goose(c,u,t,pos):
        st(c,u,t,pos)
        # every duck swings round to the goose
        for x,z,ph,s in front: duck(c,x,z,t,ph,s,True,face=1)
        for x,z,ph,s in back[:55]: duck(c,x,z,t,ph,s,True,face=1)
        wearing(c,pos)
        grey=rgb(150,148,150); gx,gz=1.3,-.2
        for q in (-.13,.13): c((.07,.38,.07),(gx+q,.19,gz),orange)
        c((.7,.46,.5),(gx,.6,gz),grey); c((.17,.8,.17),(gx-.22,1.1,gz-.08),grey); c((.32,.26,.3),(gx-.24,1.58,gz-.1),rgb(60,56,62))
        c((.2,.07,.14),(gx-.34,1.55,gz-.3),orange)
        for q in (-.3,-.16): c((.04,.05,.02),(gx+q,1.63,gz-.27),rgb(250,250,250),.5)
    def last(c,u,t,pos):
        st(c,u,t,pos); flock(c,t); wearing(c,pos)
    def mumsip(x,z): return still(x,z,'sip','happy')
    SH=[
     S('n',"Four hundred ducks are outside. One of them brought me a crown.",[(0,'crane',(0,0,0,1)),(.55,'push','toby')],
       dict(toby=[k(0,0,0,'idle','scared'),k(.28,0,0,'idle','scared'),k(.42,0,0,'reach','scared',hop=.4),k(1,0,0,'reach','scared')]),"ALL HAIL?!",R,
       fx=[(.02,'riser'),(.28,'thud'),(.5,'squeak')],land=[(.28,(0,1.5,0))],props=coronation,set='yard'),
     S('duck',"Congratulations. You won by one crumb.",[(0,'wide',(0,0,0,1)),(.55,'push',(.9,-.5,.1,.9))],
       dict(toby=still(-1.0,0,'idle','scared')),"ONE CRUMB",Y,fx=[(0,'ding')],props=argue,set='yard'),
     S('n',"The job is simple. Bread. Daily. For everyone.",[(0,'two',(0,0,0,1)),(.55,'close','toby')],
       dict(toby=still(-.4,0,'idle','sad')),"BREAD. DAILY.",G,fx=[(.45,'thud')],props=duties,set='yard'),
     S('mum',"That's lovely, sweetheart. Is it paid?",[(0,'push','mum'),(.6,'close','mum')],
       dict(mum=mumsip(0,0),toby=still(1.25,.2,'idle','sad')),"SIP",C,props=tea,set='yard',hold=.45),
     S('n',"By Thursday the bread ran out. So did their manners.",[(0,'wide',(0,0,0,1)),(.5,'low','toby')],
       dict(toby=still(0,0,'give','scared'),mum=mumsip(-1.45,.3)),"NO BREAD",R,fx=[(.5,'boom'),(.7,'squeak')],props=empty,set='yard'),
     S('toby',"I resign.",[(0,'close','toby')],dict(toby=still(-.9,0,'talk','angry')),None,props=resign,set='yard'),
     S('duck',"You can't. It's for life.",[(0,'push',(.95,-.5,0,.9)),(.6,'face','toby')],
       dict(toby=still(-.9,0,'idle','scared')),"FOR LIFE",Y,fx=[(.6,'thud')],props=resign,set='yard',stare=('toby',.6),hold=.55),
     S('n',"So I did what every leader does. I blamed a goose.",[(0,'wide',(.2,0,0,1)),(.55,'push',(.55,0,-.1,1))],
       dict(toby=still(-.55,0,'point','angry',yaw=-.9),mum=mumsip(-1.7,.5)),"BLAME THE GOOSE",G,fx=[(.45,'boing'),(.6,'ding')],props=goose,set='yard'),
     S('n',"What's your first duck law? Hurry, because",[(0,'push','toby'),(.5,'crane',(0,0,0,1))],
       dict(toby=still(0,0,'idle','scared')),"YOUR FIRST LAW?",G,fx=[(0,'ding'),(.55,'riser')],props=last,set='yard',hold=0),
    ]
