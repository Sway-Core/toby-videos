# My Reflection Quit (idea 46, mystery)
from look import *
import look
NAME="My Reflection Quit"
MUSIC='sneaky'
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    M=rgb
    F.CAST['boty']=dict(F.CAST['toby'])   # same letters as 'toby' so the hair tufts match
    b=F.VOICES['toby']; F.VOICES['boty']=({'am_puck':1},.98,(.45,.9,1),b[3],b[4])
    def bath():
        o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(46)
        for i in range(-12,13):
            for j in range(-12,8): c((.6,.2,.6),(i*.6,-.095,j*.6),M(236,236,240) if (i+j)%2 else M(70,80,104))
        c((15,8,.3),(0,4,2.4),M(120,196,190))
        for i in range(-24,25): c((.025,2.4,.02),(i*.34,1.2,2.24),M(232,244,242))
        for y in (.6,1.2,1.8,2.4): c((15,.025,.02),(0,y,2.24),M(232,244,242))
        # the mirror, right of centre: gold frame round a pale glass
        c((1.7,2.5,.06),(.95,1.4,.75),M(196,226,246),.35)
        for dx in (-.9,.9): c((.14,2.72,.16),(.95+dx,1.4,.66),M(226,180,60),.15)
        for y in (.1,2.72): c((1.94,.14,.16),(.95,y,.66),M(226,180,60),.15)
        for d,h in ((-.45,1.0),(-.28,.5)): c((.05,h,.01),(.95+d,1.95,.71),M(255,255,255),.8)
        c((1.0,.16,.6),(-2.5,1.0,1.8),M(250,250,252)); c((.2,.95,.2),(-2.5,.5,1.9),M(230,232,236)); c((.06,.3,.06),(-2.5,1.2,2.0),M(190,196,205))
        c((.5,.9,.04),(2.9,1.7,2.2),M(236,90,90)); c((.7,.06,.06),(2.9,2.18,2.15),M(190,196,205))   # towel
        c((.14,.34,.14),(-2.85,1.25,1.8),M(240,120,190)); c((.12,.24,.12),(-2.2,1.2,1.75),M(90,170,240))
        return np.concatenate(o)
    g['script'].SETS['bath']=(bath(),g['script'].SETS['kitchen'][1])
    T=lambda pose='idle',mood='scared':still(-.75,0,pose,mood,yaw=-.45)
    B=lambda pose='idle',mood='smug',x=.9,z=.25:still(x,z,pose,mood,yaw=.4)
    mid=(.05,0,0,1.0); P=dict(set='bath')
    SH=[
     S('n',"My reflection waved. I hadn't.",[(0,'two',mid),(.55,'push',mid)],
       dict(toby=T('idle'),boty=B('wave','happy')),"IT WAVED FIRST",R_,fx=[(0,'boom'),(.3,'boing')],sweat=[(.5,'toby')],look='boty',hold=.1,**P),
     S('toby',"Hey! You're meant to copy me.",[(0,'close','toby')],
       dict(toby=T('point','angry'),boty=B('idle')),"COPY ME",C_,look='toby',hold=.1,**P),
     S('boty',"For fifteen years. You never did anything good.",[(0,'close','boty')],
       dict(toby=T('idle','sad'),boty=B('talk')),"15 YEARS",(1,.85,.15),fx=[(.55,'thud')],sideeye=[(.05,'boty',-1)],look='boty',hold=.15,**P),
     S('boty',"You lost an argument with a shampoo bottle. Twice.",[(0,'two',mid),(.6,'face','toby')],
       dict(toby=T('idle','sad'),boty=B('point')),"TWICE",R_,fx=[(.6,'ding')],sideeye=[(.62,'toby',1)],hold=.15,look='toby',**P),
     S('boty',"I quit. I'm going to reflect somebody with a job.",[(0,'wide',mid),(.6,'push',(0,0,0,1.0))],
       dict(toby=T('reach'),boty=[k(0,.9,.25,'talk','smug',yaw=.4),k(.35,.6,-.35,'walk','smug',yaw=.4),k(1,.2,-.6,'talk','smug',yaw=.4)]),"I QUIT",R_,fx=[(.3,'riser')],hold=.1,**P),
     S('mum',"Oh, keep this one. He made his bed.",[(0,'close','mum'),(.6,'two',(0,0,0,1.0))],
       dict(mum=still(0,0,'sip','happy'),boty=still(1.2,.2,'wave','happy',yaw=.35),toby=still(-1.2,.1,'idle','sad',yaw=-.35)),"MUM PICKED HIM",G_,
       fx=[(.05,'ding')],sideeye=[(.6,'toby',1)],look='mum',hold=.2,set='bath'),
     S('n',"Would you swap? Decide fast, because yesterday",[(0,'push',mid)],
       dict(toby=T('idle'),boty=B('idle')),"WOULD YOU SWAP?",G_,fx=[(.1,'ding'),(.6,'riser')],sideeye=[(.3,'toby',1)],look='boty',hold=0,**P),
    ]
