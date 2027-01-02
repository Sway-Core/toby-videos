# My Dad Is Stuck In The TV (idea 49)
from look import *
import look, math, random
NAME="My Dad Is Stuck In The TV"
MUSIC='lofi'
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    M=rgb; R,G,C,Y=R_,G_,C_,(1,.85,.15)
    F.CAST['tv']=dict(F.CAST['dad'],s=.72); F.VOICES['tv']=F.VOICES['dad']
    def lounge():
        o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(49)
        for i in range(-16,17): c((.5,.2,14),(i*.51,-.095,0),M(150,100,70)*r.uniform(.86,1.08))
        c((18,9,.3),(0,4.5,4.2),M(70,120,130))
        for i in range(-18,19): c((.06,9,.02),(i*.5,4.5,4.03),M(86,138,146))
        c((3.6,.03,2.4),(0,.02,-.2),M(200,80,90))
        for x in (-3.2,3.2): c((.9,.7,.06),(x,2.9,4.0),M(240,200,90)); c((.7,.5,.04),(x,2.9,3.95),M(150,200,240),.3)
        c((.5,.6,.5),(3.0,.3,3.3),M(180,100,60))
        for i in range(14): c((.22,.3,.16),(3.0+r.uniform(-.3,.3),.75+r.random()*.7,3.3+r.uniform(-.2,.2)),M(70,150,80)*r.uniform(.8,1.2))
        return np.concatenate(o)
    g['script'].SETS['lounge']=(lounge(),g['script'].SETS['kitchen'][1])
    TX=.6; Y0=.62   # telly centre and the floor Dad stands on inside it
    def telly(c,t,screen,static=True):
        wood=M(96,62,44)
        c((2.0,Y0-.05,.9),(TX,(Y0-.05)/2,.1),M(140,96,64))   # cabinet
        c((1.9,.14,.8),(TX,Y0-.06,.05),wood); c((1.9,.16,.8),(TX,Y0+1.72,.05),wood)
        for d in (-.93,.93): c((.16,1.85,.8),(TX+d,Y0+.85,.05),wood)
        c((1.75,1.7,.06),(TX,Y0+.84,.45),M(*screen),.55)
        for d,a in ((-.18,-1),(.18,1)):
            for i in range(6): c((.035,.09,.035),(TX+d+a*i*.05,Y0+1.82+i*.08,.2),M(190,195,205))
        if static:
            r=random.Random(int(t*12))
            for _ in range(28): c((r.uniform(.03,.14),.018,.01),(TX+r.uniform(-.82,.82),Y0+r.uniform(.05,1.62),.4),M(235,240,250),.8)
    def on(c,u,t,pos): telly(c,t,(70,110,200))
    def remote(c,u,t,pos):
        on(c,u,t,pos); x,y,z,s=pos['mum']; c((.1,.28,.07),(x+.36*s,1.05*s,z-.55*s),M(30,30,36)); c((.04,.04,.02),(x+.36*s,1.14*s,z-.6*s),M(240,60,60),.8)
    def weather(c,u,t,pos):
        telly(c,t,(90,170,240),False)
        for dx,dy in ((-.52,1.34),(-.34,1.4),(-.16,1.33),(.5,1.3),(.66,1.36)): c((.26,.2,.03),(TX+dx,Y0+dy,.38),M(245,248,255),.4)
        for i in range(12):   # rain over the cloud
            p=(t*1.4+i*.41)%1; c((.02,.09,.02),(TX-.62+(i%6)*.11,Y0+1.25-p*.7,.36),M(40,90,220),.6)
        c((.26,.26,.03),(TX+.58,Y0+.95,.37),M(255,210,60),.9)
    dad_=lambda pose,mood: [k(0,TX,0,pose,mood,y=Y0),k(1,TX,0,pose,mood,y=Y0)]
    side=lambda pose,mood,x=-1.15: still(x,0,pose,mood,yaw=-.5)
    L_=dict(set='lounge'); T_=(TX,.65,0,.72)
    SH=[
     S('n',"My dad is stuck in the telly. Channel seven.",[(0,'close',T_),(.55,'two',(0,0,0,1.15))],
       dict(tv=dad_('reach','scared'),toby=side('reach','scared')),"CHANNEL 7 DAD",R,fx=[(0,'boom'),(.25,'boing')],props=on,gasp=[(.6,'toby')],look='tv',hold=.05,**L_),
     S('toby',"Dad! Can you get out?",[(0,'face','toby'),(.55,'two',(0,0,0,1.15))],
       dict(tv=dad_('idle','ok'),toby=side('point','scared')),"GET OUT!",C,props=on,hold=.05,**L_),
     S('tv',"Why would I? I'm on again at nine.",[(0,'close','tv'),(.6,'push',T_)],
       dict(tv=dad_('wave','happy'),toby=side('idle','scared')),"HE'S BOOKED",Y,props=on,hold=.05,**L_),
     S('mum',"Turn him over. My show is on.",[(0,'close','mum'),(.55,'two',(0,0,0,1.15))],
       dict(tv=dad_('idle','scared'),mum=still(-1.1,0,'sip','ok',yaw=-.4)),"WRONG CHANNEL",R,props=remote,look='mum',fx=[(.7,'ding')],gasp=[(.75,'tv')],hold=.1,**L_),
     S('n',"So she did. Now Dad does the weather.",[(0,'push',(TX,.2,0,.95))],
       dict(tv=dad_('point','happy')),"NOW: WEATHER",G,props=weather,hold=.05,**L_),
     S('tv',"Tonight, a high chance of you mowing the lawn.",[(0,'close','tv'),(.6,'two',(0,0,0,1.15))],
       dict(tv=dad_('point','smug'),toby=side('idle','sad')),"LAWN WARNING",Y,props=weather,fx=[(.65,'thud')],gasp=[(.68,'toby')],look='tv',hold=.05,**L_),
     S('mum',"Relax. I muted him years ago.",[(0,'close','mum'),(.6,'two',(0,0,0,1.15))],
       dict(tv=dad_('cheer','happy'),mum=still(-1.1,0,'sip','ok',yaw=-.4)),"ON MUTE",C,props=weather,look='mum',stare=('mum',.6),hold=.15,**L_),
     S('n',"What channel is your dad? Choose fast, because",[(0,'push',(0,0,0,1.15))],
       dict(tv=dad_('wave','happy'),toby=side('idle','scared')),"WHAT CHANNEL?",G,props=on,fx=[(.1,'ding'),(.6,'riser')],hold=0,**L_),
    ]
