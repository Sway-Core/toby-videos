# TEST (not for posting): toon look, first-person story
from look import *
import look, toon
NAME="Test My Boss Is On My Sofa"
MUSIC='sunny'
HD=True
TRUE60=True
def setup(g):
    globals().update(g)
    global SH
    look.install(g); toon.install(g,{'boss','sofa','lie','door','soup','games','busy','here','better','late','in'})
    M=rgb
    F.CAST['toby'].update(toon=True,head=1.24,glasses=False,pattern=None,s=.86)
    F.CAST['boss']=dict(F.CAST['dad'],coat=M(44,52,82),legs=M(40,40,52),hair=M(178,178,186),s=1.04,pattern='suit',shoe=M(24,22,28),head=1.14,glasses=True,neat=True)
    warm='highpass=f=65,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1.2:g=1.5,equalizer=f=7500:t=q:w=1:g=-3,aecho=0.9:0.85:17|29:0.10|0.06'
    for who,v,sp in (('n',{'am_michael':.6,'am_puck':.4},1.1),('toby',{'am_michael':.6,'am_puck':.4},1.13),('boss',{'bm_george':.65,'bm_fable':.35},1.03)):
        F.VOICES[who]=(v,sp,(1,1,1),1.0,warm)
    def pot(c,pos,t):
        x,y,z,s=pos['boss']; yy=y+1.08*s
        c((.44,.3,.36),(x,yy,z-.78),M(214,62,52)); c((.48,.05,.4),(x,yy+.17,z-.78),M(236,92,76)); c((.12,.07,.12),(x,yy+.23,z-.78),M(40,32,34))
        for d in (-.27,.27): c((.1,.05,.1),(x+d,yy+.08,z-.78),M(40,32,34))
        for i in range(5):
            p=(t*.5+i/5)%1; k_=.028*(1-p*.6)
            c((k_,k_*2.2,k_),(x-.14+i*.07+math.sin(t*2+i*2)*.02,yy+.3+p*.3,z-.78),M(255,240,225),.1)
    def pad(c,x,y,z):
        c((.36,.17,.1),(x,y,z),M(44,44,56))
        for d in (-.17,.17): c((.11,.24,.11),(x+d,y-.06,z),M(44,44,56))
        c((.05,.05,.02),(x+.09,y+.02,z-.06),M(255,80,90),1); c((.05,.05,.02),(x-.09,y+.02,z-.06),M(80,220,255),1)
    def laptop(c,pos):
        x,y,z,s=pos['boss']; c((.72,.05,.46),(x,.93,z-.62),M(170,176,188)); c((.72,.46,.04),(x,1.17,z-.86),M(150,156,170)); c((.14,.14,.02),(x,1.19,z-.89),M(250,250,255),1)
    def soup(c,u,t,pos): pot(c,pos,t)
    def phone(c,u,t,pos):
        x,y,z,s=pos['toby']; c((.19,.34,.06),(x+.27,y+1.2*s,z-.56),M(250,176,50)); c((.08,.08,.02),(x+.3,y+1.3*s,z-.6),M(40,40,50))
    def gamer(c,u,t,pos):
        x,y,z,s=pos['toby']; pad(c,x,y+.98*s,z-.62)
    def console(c,u,t,pos):
        c((.62,.16,.44),(.1,.1,-.2),M(240,242,248)); c((.5,.02,.02),(.1,.14,-.43),M(80,200,255),1); pad(c,-.45,.09,-.3)
    def work(c,u,t,pos): laptop(c,pos); pot(c,{'boss':(pos['boss'][0]-1.0,0,pos['boss'][2]-.2,.6)},t) if False else None
    def tissues(c,u,t,pos):
        laptop(c,pos); x,y,z,s=pos['boss']
        for i in range(12):
            r=random.Random(i); c((.07,.05,.06),(x+r.uniform(-1.1,1.1),.04,z-1+r.uniform(-.5,.3)),M(250,250,250))
    seat=lambda x,mood,pose='bench',who_s=1.04,**k_:[k(0,x,1.35,pose,mood,y=.70-.78*who_s,**k_),k(1,x,1.35,pose,mood,y=.70-.78*who_s,**k_)]
    TY=.86
    def Q(who,line,cuts,act,set_='den',**kw): kw.setdefault('hold',.04); return S(who,line,cuts,act,kw.pop('pop',None),set=set_,**kw)
    SH=[
     Q('n',"So... my boss is on my sofa.",[(0,'cu','boss'),(.5,'wide',(0,0,1.0,1))],
       dict(boss=seat(.55,'smug'),toby=still(-.95,.2,'reach','scared',yaw=-.7)),props=lambda c,u,t,pos:laptop(c,pos),fx=[(0,'boom')],sweat=[(.6,'toby')]),
     Q('n',"And all I did, was tell one little lie.",[(0,'med','toby'),(.55,'cu','toby')],
       dict(toby=seat(-.3,'smug','phone',TY)),props=phone),
     Q('n',"I texted him: can't come in today, I'm really sick.",[(0,'high','toby')],
       dict(toby=seat(-.3,'happy','phone',TY)),props=phone,over=look.chat([(0,'text','Toby',"can't come in"),(.4,'text','Toby',"i am VERY sick"),(.8,'text','Boss',"omw")],top=250,title="BOSS"),fx=[(.8,'ding')]),
     Q('n',"Twenty minutes later... he's at my door.",[(0,'wide',(0,0,3.0,1)),(.55,'low','boss')],
       dict(boss=[k(0,0,6.0,'walk','happy'),k(.55,0,3.2,'hold','happy'),k(1,0,3.2,'hold','happy')]),set_='door',props=soup,fx=[(.55,'thud')]),
     Q('boss',"Surprise! I made you some soup!",[(0,'cu','boss'),(.55,'med','boss')],
       dict(boss=still(0,2.6,'hold','happy')),set_='door',props=soup,fx=[(.0,'ding')]),
     Q('toby',"Oh! Wow... thank you so much.",[(0,'cul','toby'),(.55,'med','toby')],
       dict(toby=[k(0,0,0,'idle','scared'),k(.55,0,0,'cough','sad'),k(1,0,0,'cough','sad')]),set_='door',sweat=[(.1,'toby')],fx=[(.62,'cough')]),
     Q('n',"And then... he saw my games.",[(0,'high',(0,0,.2,.8)),(.5,'cu','boss')],
       dict(boss=still(.85,.1,'point','angry',yaw=.5),toby=still(-1.0,.5,'idle','scared',yaw=-.5)),props=console,fx=[(.5,'riser')]),
     Q('boss',"Hmm. You look very busy, for a dying man.",[(0,'low','boss'),(.55,'cu','boss')],
       dict(boss=still(0,0,'talk','smug')),fx=[(.55,'boom')]),
     Q('boss',"No problem. I'll just work from here, until you're better.",[(0,'med','boss'),(.6,'wide',(0,0,1.0,1))],
       dict(boss=seat(.4,'happy'),toby=still(-1.2,.2,'idle','scared',yaw=-.6)),props=lambda c,u,t,pos:laptop(c,pos),look='boss',fx=[(0,'thud')]),
     Q('toby',"I'm better! Look at me, I'm so much better!",[(0,'cu','toby'),(.55,'med','toby')],
       dict(toby=[k(0,0,0,'cheer','scared'),k(.5,0,0,'cheer','happy',hop=.35),k(1,0,0,'cheer','happy')]),fx=[(.5,'boing')]),
     Q('boss',"Ah... too late. I think I've caught it.",[(0,'cul','boss'),(.6,'med','boss')],
       dict(boss=[k(0,.2,1.35,'bench','sad',y=-.11),k(.6,.2,1.35,'cough','happy',y=-.11),k(1,.2,1.35,'cough','happy',y=-.11)]),props=tissues,fx=[(.6,'cough')],hold=.5),
     Q('n',"So, be honest. Would you have let him in? Because now...",[(0,'wide',(0,0,1.0,1)),(.55,'cu','toby')],
       dict(boss=seat(.55,'happy'),toby=still(-.95,.2,'idle','sad',yaw=-.6)),props=tissues,pop="WOULD YOU LET HIM IN?",col=(.4,1,.45),hold=0),
    ]
    for i,sh in enumerate(SH):
        cs=[]
        for j,(u,kind,tg) in enumerate(sh['cuts']):
            u1=sh['cuts'][j+1][0] if j+1<len(sh['cuts']) else 1
            cs.append((u,kind,tg))
            if isinstance(tg,str) and u1-u>.7 and not sh.get('over'):
                cs.append((u+(u1-u)*.55,{'cu':'med','cul':'med','med':'cu','low':'cul','high':'cu','wide':'cu'}[kind],tg))
        sh['cuts']=cs
    base=g['script'].camera
    def camera(kind,p,v):
        g['script'].ROLL=dict(cu=.05,cul=-.06,med=-.025,low=.075,high=-.05,wide=.015)[kind]
        return base(kind,p,v)
    g['script'].camera=camera
    for sh in SH:   # background life behind every shot
        bg=toon.life(F,M,sh['set']); fg=sh.get('props')
        def both(c,u,t,pos,bg=bg,fg=fg):
            bg(c,u,t,pos)
            if fg: fg(c,u,t,pos)
        sh['props']=both
