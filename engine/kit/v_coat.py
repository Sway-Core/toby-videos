# My Teacher Is Three Kids In A Coat (idea 18)
from look import *
import look
NAME="My Teacher Is Three Kids In A Coat"
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    tan=(178,140,92)
    kid=F.CAST['toby']
    F.CAST['low']=dict(kid,coat=rgb(70,110,200),hair=rgb(30,22,18),glasses=False,legs=rgb(60,60,70))
    F.CAST['mid']=dict(kid,coat=rgb(*tan),hair=rgb(190,120,50),glasses=True,long=True)
    F.CAST['top']=dict(kid,coat=rgb(*tan),hair=rgb(36,28,24),glasses=False)
    F.VOICES['mid']=({'af_heart':1},1.14,(1,.8,.4),1.0,'highpass=f=70')
    F.VOICES['top']=({'am_fenrir':1},.98,(.6,.82,1),1.0,'highpass=f=60')
    def room():
        o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(14)
        for i in range(-16,17): c((.5,.2,14),(i*.51,-.095,0),rgb(196,150,106)*r.uniform(.86,1.08))
        c((18,8,.3),(0,4,4.2),rgb(236,226,188)); c((18,1.1,.04),(0,.55,4.02),rgb(120,160,140))
        c((4.8,2.2,.1),(-.3,2.35,4.0),rgb(150,104,66)); c((4.55,1.98,.06),(-.3,2.35,3.93),rgb(44,92,70))
        for x,y,w in ((-1.6,2.95,1.3),(-1.4,2.6,1.7),(-1.8,2.2,.9),(1.0,2.8,.8),(.8,1.9,1.2)):
            for k_ in range(int(w/.13)): c((.08,r.uniform(.05,.12),.02),(x-w/2+k_*.13,y,3.89),rgb(225,232,226),.15)
        c((1.3,1.7,.1),(3.7,2.4,4.0),rgb(245,245,240)); c((1.1,1.5,.08),(3.7,2.4,3.95),rgb(140,200,250),.5); c((.05,1.5,.05),(3.7,2.4,3.9),rgb(245,245,240))
        c((.66,.66,.08),(-3.7,3.3,4.0),rgb(250,250,245),.15); c((.04,.24,.03),(-3.7,3.4,3.94),rgb(30,30,40)); c((.18,.04,.03),(-3.63,3.3,3.94),rgb(30,30,40))
        for x in (-3.1,3.1):
            for z in (.9,2.5):
                c((1.2,.09,.7),(x,.85,z),rgb(170,112,66))
                for dx in (-.5,.5): c((.09,.82,.09),(x+dx,.41,z),rgb(90,80,80))
                c((.4,.06,.3),(x-.2,.93,z),rgb(*r.choice([(220,70,70),(70,130,210),(240,190,60)])))
        return np.concatenate(o)
    g['script'].SETS['class']=(room(),dict(sun=(-.4,.75,-.55),sc=(.96,.9,.8),top=(.3,.55,.9),low=(.8,.9,1),amb=(.56,.56,.6),fog=(.8,.8,.76),aur=0,stars=0))
    def coat(c,x,z,y0=.42,y1=2.42,slit=None,flap=0.0):
        "one long trench coat over a stack of kids; slit=(lo,hi) leaves a gap with a face in it"
        col=rgb(*tan); dk=col*.72; w,d=1.12,.62
        def B(sx,sy,sz,px,py,pz,colr=col,e=0): c((sx,sy,sz),(x+px,py,z+pz),colr,e)
        h=y1-y0; my=(y0+y1)/2
        B(w,h,.06,0,my,d/2)
        for s in (-1,1): B(.07,h,d,s*(w/2-.035),my,0,col*.9)
        parts=[(y0,y1)] if not slit else [(y0,slit[0]),(slit[1],y1)]
        for a,b in parts: B(w,b-a,.07,0,(a+b)/2,-d/2)
        if slit:
            a,b=slit
            for s in (-1,1): B(.3,b-a,.07,s*(w/2-.15),(a+b)/2,-d/2)
            for q in (a,b): B(.56,.05,.09,0,q,-d/2-.01,dk)
        B(w+.04,.09,d+.04,0,y1,0,dk)
        for s in (-1,1): B(.24,.16,.06,s*.17,y1-.1,-d/2-.05,dk)
        B(.09,.17,.03,0,y1-.11,-d/2-.09,rgb(190,50,60))
        for q in (.62,.92,1.22,1.52):
            if not (slit and slit[0]-.05<q<slit[1]+.05) and q<y1-.4: B(.09,.09,.04,.06,q,-d/2-.05,rgb(60,44,34))
        B(w+.02,.1,d+.02,0,1.14,0,dk) if not (slit and slit[0]-.1<1.14<slit[1]+.1) else None
    def stack(x=0,z=0,mood=('ok','ok','ok'),pose='idle'):
        return dict(low=still(x,z,'idle',mood[0]),mid=still(x,z,'idle',mood[1],y=.55),top=still(x,z,pose,mood[2],y=1.2))
    S_=(1.79,2.24)
    def teacher(slit=None,sneeze=False,x=0):
        def p(c,u,t,pos):
            coat(c,x,0,slit=slit)
            if sneeze:
                for u0,y,dx in ((.18,2.72,.34),(.55,1.32,-.34)):
                    a=(u-u0)/.22
                    if 0<=a<1:
                        for i in range(12):
                            an=i*.52; rr=.15+a*.8
                            c((.07*(1-a)+.02,)*3,(x+dx+math.cos(an)*rr*.9,y+math.sin(an)*rr*.6,-.45-a*.4),rgb(190,230,255),.8)
        return p
    def payslip(c,u,t,pos):
        coat(c,0,0)
        y=2.0+math.sin(t*4)*.05
        c((.62,.42,.04),(.85,y,-.55),rgb(252,252,246),.3)
        for i in range(3): c((.44,.035,.02),(.82,y+.1-i*.1,-.58),rgb(90,100,130))
        c((.14,.14,.02),(1.02,y-.1,-.58),rgb(70,190,100),.4)
    def quitting(c,u,t,pos):
        x,y,z,s=pos['mid']
        coat(c,0,0,y0=max(.05,y-.13),y1=pos["top"][1]+1.22)
    def legs(c,u,t,pos): coat(c,0,0,slit=(1.27,1.77))
    B=dict(set='class')
    drop=lambda x,y0,pose,mood:[k(0,0,0,pose,mood,y=y0),k(.34,0,0,pose,mood,y=y0),k(.5,0,0,pose,'scared',y=y0-.5),k(1,0,0,pose,'scared',y=y0-.5)]
    SH=[
     S('n',"Our maths teacher just sneezed. Twice. From two different places.",[(0,'wide',(0,.25,0,1)),(.55,'push',(0,.3,0,1))],
       dict(stack(mood=('ok','scared','scared')),toby=[k(0,-1.45,-.35,'reach','scared'),k(.24,-1.45,-.35,'reach','scared'),k(.46,-1.4,-.35,'reach','scared',hop=.55),k(1,-1.4,-.35,'point','scared')]),
       "THE COAT MOVED",R,fx=[(.18,'boom'),(.55,'boing')],props=teacher(sneeze=True),**B),
     S('toby',"Sir. Why is your stomach wearing glasses?",[(0,'close','toby'),(.55,'close',(0,.55,0,.8))],
       dict(stack(),toby=still(-1.45,-.35,'point','ok',yaw=-.5)),"GLASSES?",Y,fx=[(.55,'ding')],props=teacher(S_),look='toby',**B),
     S('mid',"Please don't. We have been him since September.",[(0,'close',(0,.55,0,.8)),(.6,'push',(0,.45,0,1))],
       dict(stack(mood=('ok','scared','ok')),toby=still(-1.45,-.35,'idle','scared')),"SINCE SEPTEMBER",C,props=teacher(S_),**B),
     S('top',"We get paid. We have a parking space.",[(0,'close','top'),(.55,'wide',(0,.25,0,1))],
       dict(stack(mood=('ok','ok','smug'),pose='talk'),toby=still(-1.45,-.35,'idle','ok')),"PAID?!",G,fx=[(.3,'cash')],props=payslip,**B),
     S('n',"Then the legs quit. Something about unpaid overtime.",[(0,'wide',(0,0,0,1)),(.55,'push',(.3,0,0,1))],
       dict(low=[k(0,0,0,'idle','angry'),k(.2,0,0,'walk','angry'),k(1,3.6,-.2,'walk','angry')],
            mid=drop(0,.55,'idle','ok'),top=drop(0,1.2,'panic','ok'),toby=still(-1.45,-.35,'idle','scared')),
       "LEGS QUIT",R,fx=[(.5,'thud'),(.2,'squeak')],land=[(.5,(0,.05,0))],props=quitting,hold=.3,**B),
     S('top',"Toby. How do you feel about shoes?",[(0,'close','top'),(.6,'face','toby')],
       dict(mid=still(0,0,'idle','sad',y=.05),top=still(0,0,'talk','smug',y=.7),toby=still(-1.6,-.3,'idle','scared')),"HIRING",Y,
       props=lambda c,u,t,pos:coat(c,0,0,y0=.05,y1=1.92),stare=('toby',.6),hold=.6,**B),
     S('n',"So now I am the legs. No lunch. No pension.",[(0,'wide',(0,.25,0,1)),(.5,'face','toby')],
       dict(toby=still(0,0,'idle','sad'),mid=still(0,0,'idle','happy',y=.55),top=still(0,0,'talk','happy',y=1.2)),"4TH KID",C,
       fx=[(.05,'boing')],land=[(.05,(0,.05,0))],props=legs,hold=.35,**B),
     S('n',"Head or legs? Choose quickly, because",[(0,'wide',(0,.25,0,1)),(.55,'push',(0,.3,0,1))],
       dict(toby=still(0,0,'idle','scared'),mid=still(0,0,'idle','scared',y=.55),top=still(0,0,'idle','scared',y=1.2)),"HEAD OR LEGS?",G,
       fx=[(0,'ding'),(.6,'riser')],props=legs,hold=0,**B),
    ]
