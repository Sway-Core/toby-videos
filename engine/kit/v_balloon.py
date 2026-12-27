# The Principal Is A Balloon (idea 33)
from look import *
import look
NAME="The Principal Is A Balloon"
MUSIC='lofi'
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    M=rgb
    F.CAST['prin']=dict(F.CAST['dad'],coat=M(150,60,70),legs=M(60,50,60),hair=M(190,190,196),head=1.75,s=.9,glasses=True,pattern=None,bulk=1.3)
    F.VOICES['prin']=({'bm_george':1},1.05,(1,.6,.45),1.0,'highpass=f=60')
    def hall():
        o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(33)
        for i in range(-16,17): c((.5,.2,14),(i*.51,-.095,0),M(196,150,106)*r.uniform(.86,1.08))
        c((18,9,.3),(0,4.5,4.2),M(236,226,188)); c((18,1.1,.04),(0,.55,4.02),M(120,160,140))
        for x in (-4.2,4.2):
            c((2.0,1.9,.08),(x,3.0,4.0),M(245,245,245)); c((1.8,1.7,.06),(x,3.0,3.95),M(140,205,255),.5); c((.07,1.7,.04),(x,3.0,3.9),M(245,245,245))
        for i in range(-20,21):   # bunting
            c((.16,.22,.03),(i*.3,4.6-.25*math.sin((i%10)/10*math.pi),3.9),M(*((250,80,90),(250,215,60),(90,200,255),(120,230,120))[i%4]),.2)
        return np.concatenate(o)
    g['script'].SETS['hall']=(hall(),g['script'].SETS['kitchen'][1])
    def string(c,a,b):
        for i in range(1,26):
            q=i/26; c((.025,.09,.025),(a[0]+(b[0]-a[0])*q+math.sin(q*7)*.05,a[1]+(b[1]-a[1])*q,a[2]+(b[2]-a[2])*q),M(250,250,250),.4)
    def clock(c,u,t,pos): look.clock(c,1.7,3.2,3.9,t,M)
    def tied(c,u,t,pos):
        "string from Toby's hand up to the principal"
        clock(c,u,t,pos); x,y,z,s=pos['prin']; hx,_,hz,hs=pos['toby']; string(c,(hx+.45,1.25*hs,hz-.45),(x,y,z))
    def outside(c,u,t,pos):
        x,y,z,s=pos['prin']; string(c,(x+.35,y-1.3,z),(x,y,z))
    def loose(c,u,t,pos):
        clock(c,u,t,pos); outside(c,u,t,pos)
    def bob(x,z,y0,y1,pose='talk',mood='angry',u0=0):
        "floating: rises from y0 to y1 after u0, swaying"
        return [k(i/16,x+math.sin(i*.8)*.16,z,pose,mood,y=y0+(y1-y0)*max(0,(i/16-u0)/(1-u0))+math.sin(i*1.3)*.07) for i in range(17)]
    H_=dict(set='hall'); O_=dict(set='yard')
    SH=[
     S('n',"Our principal is a balloon. And I just let go.",[(0,'wide',(0,.5,0,1.05)),(.55,'push',(0,.5,0,1.1))],
       dict(toby=still(-1.0,0,'reach','scared'),prin=bob(.5,0,1.1,2.4,'panic','scared')),"I LET GO",R,
       fx=[(0,'boom'),(.3,'boing')],props=loose,sweat=[(.6,'toby')],look='prin',hold=.05,**H_),
     S('prin',"Toby. Get me down this instant.",[(0,'close','prin'),(.6,'two',(0,.5,0,1.1))],
       dict(prin=bob(0,0,1.5,1.9,'point'),toby=still(-1.3,0,'reach','scared')),"GET ME DOWN",Y,props=loose,hold=.05,**H_),
     S('toby',"You said hold on until assembly ended!",[(0,'close','toby'),(.6,'two',(0,.2,0,1))],
       dict(toby=still(-.8,0,'point','angry'),prin=bob(.9,.3,2.1,2.2,'idle')),"ASSEMBLY ENDED",C,fx=[(.6,'ding')],props=loose,look='toby',hold=0,**H_),
     S('prin',"Assembly has ended. Your detention has not.",[(0,'push',(0,.9,0,1))],
       dict(prin=bob(0,0,1.0,1.2,'point','smug'),toby=still(-1.25,-.1,'hold','sad')),"DETENTION",R,fx=[(.6,'thud')],props=tied,hold=.05,**H_),
     S('n',"I let go again. Honestly, on purpose.",[(0,'wide',(0,1.3,0,1.6))],
       dict(toby=still(-1.0,0,'wave','happy'),prin=bob(.4,0,.6,3.2,'panic','scared',.3)),"ON PURPOSE",G,
       fx=[(.35,'boing'),(.4,'riser')],props=outside,look='prin',hold=.1,**O_),
     S('prin',"Tuck your shirt in!",[(0,'wide',(0,1.6,0,1.7))],
       dict(toby=still(-1.2,0,'idle','scared'),prin=bob(.5,.3,2.4,3.0,'point')),"STILL GOING",Y,props=outside,flinch=[(0,'toby')],look='prin',hold=.1,**O_),
     S('mum',"He's emailed. From the clouds. About your shirt.",[(0,'close','mum'),(.6,'two',(0,0,0,1))],
       dict(mum=still(0,0,'sip','ok'),toby=still(-1.3,0,'idle','sad')),"FROM THE CLOUDS",C,fx=[(.05,'ding')],look='mum',hold=.1,set='kitchen'),
     S('n',"Would you have held on? I wish I had, because",[(0,'push',(0,.4,0,1.1))],
       dict(toby=still(-1.0,0,'reach','scared'),prin=bob(.5,0,1.1,1.6,'panic','scared')),"WOULD YOU HOLD ON?",G,
       fx=[(.1,'ding'),(.6,'riser')],props=loose,look='prin',hold=0,**H_),
    ]
