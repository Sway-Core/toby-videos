# Weekly story 01: Gran leaves the family group chat
from look import *
import look
from common import both
NAME="My Grandma Left The Family Group Chat"
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    st=look.life(rgb)
    wood,dk=rgb(168,108,66),rgb(122,76,46)
    def table(x=0,z=-.72,soup=True,hat=False,w=1.9):
        def p(c,u,t,pos):
            c((w,.1,.8),(x,.86,z),wood); c((w+.04,.03,.84),(x,.92,z),rgb(244,236,224))
            for dx in (-w/2+.12,w/2-.12): c((.11,.84,.11),(x+dx,.42,z-.25),dk); c((.11,.84,.11),(x+dx,.42,z+.25),dk)
            if soup:
                c((.46,.14,.4),(x,1.01,z),rgb(205,66,52)); c((.38,.03,.32),(x,1.09,z),rgb(255,160,40),.2)
                for i in range(3):
                    q=(t*.6+i/3)%1; c((.05*(1-q)+.01,)*3,(x-.1+i*.1+math.sin(t*3+i)*.03,1.16+q*.45,z),rgb(235,238,245),.5)
                if hat: c((.34,.04,.3),(x,1.12,z),rgb(24,24,30)); c((.2,.22,.2),(x,1.24,z),rgb(24,24,30)); c((.21,.05,.21),(x,1.18,z),rgb(240,190,50),.3)
        return p
    def chair(x,z):
        def p(c,u,t,pos):
            c((.56,.08,.52),(x,.5,z),wood); c((.56,.66,.08),(x,.9,z+.24),dk); c((.44,.1,.02),(x,1.06,z+.19),wood)
            for dx in (-.23,.23):
                for dz in (-.2,.2): c((.07,.48,.07),(x+dx,.24,z+dz),dk)
        return p
    def phone(*names):
        "a phone in each named character's hands, screen glowing"
        def p(c,u,t,pos):
            for n in names:
                x,y,z,s=pos[n]
                c((.2*s,.3*s,.05),(x,y+1.14*s,z-.62*s),rgb(30,30,38)); c((.16*s,.25*s,.02),(x,y+1.14*s,z-.655*s),rgb(150,220,255),.7)
        return p
    chairs=both(chair(-1.65,-.55),chair(1.65,-.55),chair(1.05,.45))
    K_,B_=dict(set='kitchen'),dict(set='bedroom')
    soupmsg=lambda u,k='soup':(u,k,'Gran','')
    SH=[
 S('n',"My grandma just left the family group chat. She is eighty one. She did it on purpose.",
   [(0,'phone',(0,0,0,1)),(.52,'face','toby'),(.76,'phone',(0,0,0,1))],
   dict(toby=still(0,0,'reach','scared'),mum=still(-1.35,.4,'idle','scared'),dad=still(1.4,.4,'idle','scared')),"GRAN LEFT!",R,fx=[(0,'boom'),(.76,'thud')],
   over=lambda s_,sec,u: chat([soupmsg(0),(0,'note',None,"Gran left the group")])(s_,sec,u) if not .52<=u<.76 else None,**K_),
 S('n',"For four years, at exactly noon, she sent us a photo of her lunch.",
   [(0,'wide',(0,0,-.3,1)),(.55,'phone',(0,0,0,1))],
   dict(gran=still(0,0,'read','happy')),"EVERY. DAY.",Y,fx=[(.55,'ding')],props=both(table(),phone('gran')),
   over=lambda s_,sec,u: chat([soupmsg(.55)])(s_,sec,u) if u>=.55 else None,**K_),
 S('n',"Soup. Soup. More soup. One time, soup wearing a tiny hat.",
   [(0,'phone',(0,0,0,1))],dict(gran=still(0,0,'give','happy')),"SOUP",C,fx=[(0,'ding'),(.17,'ding'),(.34,'ding'),(.68,'boing')],props=table(hat=False),
   over=chat([soupmsg(0),soupmsg(.17),soupmsg(.34),soupmsg(.68,'hat')]),hold=.6,**K_),
 S('n',"Dad replied to every single one with a thumbs up. He never once looked.",
   [(0,'phone',(0,0,0,1)),(.66,'close','dad')],
   dict(dad=still(0,0,'give','happy')),"SEEN?",Y,fx=[(.12,'ding'),(.3,'ding'),(.48,'ding')],props=phone('dad'),
   over=lambda s_,sec,u: chat([soupmsg(0),(.12,'thumb','Dad',''),(.3,'thumb','Dad',''),(.48,'thumb','Dad','')])(s_,sec,u) if u<.66 else None),
 S('mum',"I was going to answer. I was answering in my head.",
   [(0,'two',(.6,0,0,1)),(.55,'face','mum')],dict(mum=still(0,0,'talk','happy'),toby=still(1.25,.2,'idle','ok')),None,props=phone(),**K_),
 S('toby',"I muted her. In year two.",
   [(0,'close','toby'),(.6,'face','toby')],dict(toby=still(0,0,'talk','smug')),"MUTED",R,fx=[(.6,'thud')],hold=.6,**B_),
 S('n',"So when she left, noon came, and our phones stayed quiet. Honestly? We enjoyed it.",
   [(0,'phone',(0,0,0,1)),(.6,'wide','dad')],
   dict(toby=[k(0,-1.35,0,'idle','ok'),k(.6,-1.35,0,'cheer','happy'),k(1,-1.35,0,'cheer','happy')],dad=still(0,.3,'idle','happy'),mum=still(1.35,.1,'idle','happy')),"MONDAY",C,
   fx=[(.6,'ding')],over=lambda s_,sec,u: chat([(0,'note',None,"12:00"),(.25,'note',None,"No new messages")])(s_,sec,u) if u<.6 else None),
 S('n',"By Wednesday, Dad was staring at his phone like it owed him money.",
   [(0,'wide',(0,0,0,1)),(.45,'face','dad')],
   dict(dad=still(0,0,'give','angry'),toby=still(-1.6,.5,'idle','scared')),"WEDNESDAY",R,fx=[(.45,'riser')],props=phone('dad'),look='dad',**K_),
 S('n',"So he did something nobody in this family had ever done. He scrolled up.",
   [(0,'push','dad'),(.6,'phone',(0,0,0,1))],
   dict(dad=still(0,0,'read','scared'),mum=still(-1.4,.4,'idle','scared'),toby=still(1.4,.3,'idle','scared')),"HE SCROLLED UP",Y,fx=[(.6,'riser')],props=phone('dad'),look='dad',
   over=lambda s_,sec,u: chat([soupmsg(.6),soupmsg(.72,'hat'),soupmsg(.84)])(s_,sec,u) if u>=.6 else None,**K_),
 S('dad',"Under every bowl of soup, she wrote the same thing.",
   [(0,'two',(.6,0,0,1)),(.55,'face','dad')],dict(dad=still(0,0,'talk','sad'),toby=still(1.25,.1,'idle','sad')),None,hold=.5,props=phone('dad'),**K_),
 S('toby',"Have you eaten today?",
   [(0,'phone',(0,0,0,1))],dict(toby=still(-.5,0,'read','sad'),dad=still(.8,.2,'idle','sad')),None,rate=.82,hold=1.3,props=phone('toby'),
   fx=[(.02,'ding'),(.3,'ding'),(.58,'ding')],
   over=chat([soupmsg(0),(0,'text','Gran',"Have you eaten today?"),(.3,'text','Gran',"Have you eaten today?"),(.58,'text','Gran',"Have you eaten today?")]),**K_),
 S('n',"Four years. It was never about her lunch.",
   [(0,'face','toby'),(.5,'push','toby')],dict(toby=still(0,0,'idle','sad')),None,hold=.9,fx=[(.5,'thud')],**K_),
 S('n',"We ran. All of us. Even Dad, who does not run.",
   [(0,'wide',(0,0,0,1)),(.55,'low',(0,0,0,1))],
   dict(toby=[k(0,-1.4,0,'run','scared'),k(1,2.4,0,'run','scared')],mum=[k(0,-2.7,.5,'run','scared'),k(1,1.2,.5,'run','scared')],dad=[k(0,-3.9,.2,'run','angry'),k(1,.1,.2,'run','angry')]),"RUN",G,set='yard',fx=[(0,'boing')],props=st),
 S('n',"She was fine. She was at her table, with one bowl, and three empty chairs.",
   [(0,'crane',(0,0,0,1)),(.55,'push',(0,0,-.3,1))],dict(gran=still(0,0,'idle','sad')),None,hold=.9,props=both(table(),chairs),**K_),
 S('gran',"Nobody answered, love. I thought I was bothering you.",
   [(0,'close','gran'),(.55,'face','gran')],dict(gran=still(0,0,'talk','sad')),None,rate=.9,hold=1.1,props=both(table(),chairs),**K_),
 S('n',"Nobody argued. Dad just pulled out a chair. Then we all did.",
   [(0,'wide',(0,0,0,1)),(.5,'two',(0,0,0,1))],
   dict(gran=still(0,0,'idle','happy'),dad=[k(0,3.4,.35,'walk','sad'),k(.45,1.6,.2,'idle','happy'),k(1,1.6,.2,'idle','happy')],
        toby=[k(0,-3.6,.1,'walk','sad'),k(.6,-1.6,.1,'idle','happy'),k(1,-1.6,.1,'idle','happy')],
        mum=[k(0,-4.6,.6,'walk','sad'),k(.75,-.95,.55,'idle','happy'),k(1,-.95,.55,'idle','happy')]),None,fx=[(.45,'thud'),(.75,'ding')],hold=.6,
   look='gran',props=both(table(),chair(-1.65,-.55),chair(1.65,-.55),chair(1.05,.75)),**K_),
 S('n',"Now, at noon, I send her my lunch first.",
   [(0,'phone',(0,0,0,1))],dict(toby=still(0,0,'give','happy')),"12:00",Y,fx=[(.45,'ding')],props=phone('toby'),hold=.4,
   over=chat([(0,'note',None,"You added Gran"),(.45,'crisps','Toby','')]),**B_),
 S('gran',"That is not lunch. That is crisps in bread.",
   [(0,'close','gran'),(.55,'phone',(0,0,0,1))],dict(gran=still(0,0,'point','angry')),"EXCUSE ME?",R,fx=[(.55,'boing')],props=phone(),
   over=lambda s_,sec,u: chat([(0,'crisps','Toby',''),(.55,'text','Gran',"That is NOT lunch.")])(s_,sec,u) if u>=.55 else None,**K_),
 S('n',"Dad is typing her a whole sentence. He started on Thursday.",
   [(0,'phone',(0,0,0,1)),(.6,'close','dad')],dict(dad=still(0,0,'read','scared')),None,fx=[(.6,'squeak')],props=phone('dad'),hold=.4,
   over=lambda s_,sec,u: chat([(0,'text','Gran',"That is NOT lunch."),(0,'note',None,"Dad is typing..."[:int(12+(sec*3)%4)])])(s_,sec,u) if u<.6 else None,**K_),
 S('n',"So. Who is still waiting for you to reply?",
   [(0,'group',(0,0,0,1)),(.55,'push',(0,0,0,1))],
   dict(gran=still(0,0,'wave','happy'),toby=still(-1.05,-.05,'idle','happy'),dad=still(1.45,.3,'idle','happy'),mum=still(.8,.7,'idle','happy')),"WHO'S WAITING?",G,
   fx=[(0,'ding')],hold=1.6,props=both(table(),chairs),look='gran',**K_),
    ]
