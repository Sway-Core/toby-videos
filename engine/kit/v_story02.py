# Weekly story 02: Dad goes to a job that doesn't exist
from look import *
import look
from common import both
NAME="My Dad Goes To A Job That Doesn't Exist"
MUSIC="lofi"
def setup(g):
    globals().update(g)
    global SH
    look.install(g)
    R,G,C,Y=R_,G_,C_,(1,.85,.15)
    M=rgb
    F.CAST['dad']=dict(F.CAST['dad'],coat=M(52,66,104),legs=M(44,52,82),pattern='suit',hat=False)
    F.CAST['intern']=dict(F.CAST['toby'],coat=M(70,74,92),pattern='suit',hat=False)
    st=look.life(rgb)
    BX=4.9
    def bench(x,z,pose='bench',mood='ok',s=1.12,**kw): return still(x,z,pose,mood,y=.70-.78*s,**kw)
    dadb=lambda mood='ok',x=BX-.52,pose='bench': bench(x,1.8,pose,mood)
    kidb=lambda mood='ok': still(BX+.58,1.8,'bench',mood,y=.70-.78*.8)
    def gerald(c,u,t,pos):
        look.pigeon(c,BX-1.15,1.05,t,rgb,s=1.15,face=1)
    def flock(c,u,t,pos):
        gerald(c,u,t,pos)
        for i,(dx,dz,f) in enumerate(((-1.7,.5,1),(.9,.8,-1),(1.35,1.3,-1),(-.5,.35,1))): look.pigeon(c,BX+dx,dz,t,rgb,ph=i*1.7,face=f)
    def duck(c,u,t,pos):
        gerald(c,u,t,pos)
        x,z=BX+.75,.75; w=M(248,246,238); o=M(250,140,30)
        def B(a,b,d,dx,dy,dz,col): c((a,b,d),(x+dx,dy,z+dz),col)
        for q in (-.1,.1): B(.1,.05,.18,q,.025,-.03,o); B(.05,.12,.05,q,.1,0,o)
        B(.46,.3,.4,0,.3,0,w); hy=.64+.02*math.sin(t*3)
        B(.3,.3,.28,-.05,hy,-.08,w); B(.17,.06,.14,-.05,hy-.02,-.27,o)
        for q in (-.13,.03): B(.045,.055,.02,q,hy+.06,-.23,M(24,20,24))
        B(.08,.17,.03,-.05,.34,-.22,M(60,120,230))
    def table(c,u,t,pos,x=0,z=-.72):
        wood,dk=M(168,108,66),M(122,76,46)
        c((1.9,.1,.8),(x,.86,z),wood); c((1.94,.03,.84),(x,.92,z),M(244,236,224))
        for dx in (-.83,.83): c((.11,.84,.11),(x+dx,.42,z-.25),dk); c((.11,.84,.11),(x+dx,.42,z+.25),dk)
    def laptop(c,u,t,pos):
        table(c,u,t,pos)
        c((.62,.04,.4),(0,.96,-.75),M(160,166,180)); c((.62,.4,.04),(0,1.17,-.96),M(70,76,92)); c((.14,.12,.02),(0,1.18,-.99),M(150,220,255),.8)
    def lunch(who):
        "a red lunch box held in front"
        def p(c,u,t,pos):
            x,y,z,s=pos[who]
            c((.46*s,.26*s,.2),(x,y+.98*s,z-.66*s),M(206,62,58)); c((.2*s,.06,.06),(x,y+1.15*s,z-.66*s),M(90,90,100))
        return p
    def note(lines,a0=0.0):
        "Mum's lunch note, appearing line by line: lines = [(u, text)]"
        def over(surf,sec,u):
            if u<a0: return
            c=cairo.Context(surf); c.select_font_face("Poppins",0,1)
            shown=[t for q,t in lines if u>=q]
            c.save(); c.translate(540,640); c.rotate(-.03)
            c.set_source_rgba(0,0,0,.35); c.rectangle(-390,-228,800,480); c.fill()
            c.set_source_rgb(1,.95,.7); c.rectangle(-400,-240,800,480); c.fill()
            c.set_source_rgb(.82,.25,.2); c.set_font_size(36); c.move_to(-360,-175); c.show_text("note in the lunch box")
            c.set_source_rgb(.14,.12,.2); c.set_font_size(54)
            for i,t_ in enumerate(shown): c.move_to(-360,-80+i*88); c.show_text(t_)
            c.restore(); surf.flush()
        return over
    K_=dict(set='kitchen'); Y_=dict(set='yard')
    at=lambda x,y=0.0,z=1.6,s=1.0:(x,y,z,s)
    B_=at(BX-.2)
    SH=[
 S('dad',"Great meeting, everyone. Same time tomorrow?",[(0,'close','dad'),(.55,'wide',B_)],
   dict(dad=dadb('happy')),"DAD'S OFFICE",R,fx=[(0,'boom'),(.55,'boing')],props=flock,**Y_),
 S('n',"Every morning at seven, my dad puts on a tie and leaves for work.",[(0,'two',(0,0,0,1)),(.6,'close','dad')],
   dict(dad=[k(0,-.3,0,'idle','happy'),k(.45,-.3,0,'idle','happy'),k(1,2.2,0,'walk','happy')],mum=still(-1.4,.2,'sip','happy'),toby=still(.9,.7,'idle','ok')),
   "7:00 AM",Y,fx=[(.1,'ding')],props=lunch('dad'),**K_),
 S('dad',"Huge day. Massive. So many spreadsheets.",[(0,'face','dad'),(.6,'two',(.5,0,0,1))],
   dict(dad=still(0,0,'talk','happy'),toby=still(1.25,.2,'idle','ok')),"SPREADSHEETS",C,**K_),
 S('n',"Then on Tuesday I had a free period, and caught him reporting to a pigeon.",[(0,'wide',at(1.2,z=1.2)),(.55,'push',at(BX-.7,z=1.4))],
   dict(toby=[k(0,.2,.4,'walk','ok'),k(.45,1.9,.8,'walk','scared'),k(1,1.9,.8,'idle','scared')],dad=dadb('happy')),"TUESDAY",Y,fx=[(.55,'squeak')],props=gerald,**Y_),
 S('dad',"I gave this company nineteen years, Gerald.",[(0,'push',at(BX-.7,z=1.5)),(.6,'face','dad')],
   dict(dad=dadb('sad')),"GERALD?",G,props=gerald,**Y_),
 S('n',"The office closed in October. He has not told one single person.",[(0,'close','toby'),(.5,'face','toby')],
   dict(toby=still(1.9,.8,'idle','scared')),"OCTOBER?!",R,fx=[(0,'thud')],hold=.5,**Y_),
 S('dad',"Unbelievable. Craig microwaved fish again.",[(0,'close','dad'),(.6,'face','mum')],
   dict(dad=still(0,0,'talk','angry'),mum=still(-1.4,.3,'sip','happy'),toby=still(1.3,.3,'idle','scared')),"CRAIG!",C,fx=[(.6,'ding')],**K_),
 S('n',"There is no Craig. Craig is a duck.",[(0,'wide',at(BX,z=1.2)),(.5,'push',at(BX+.75,-.5,.75,.9))],
   dict(dad=dadb('angry')),"CRAIG",Y,fx=[(.5,'squeak')],props=duck,hold=.55,**Y_),
 S('n',"So I did the mature thing. I put on a tie and joined the company.",[(0,'wide',at(BX,z=1.4)),(.62,'push',at(BX,z=1.7))],
   dict(dad=dadb('scared'),intern=[k(0,1.6,.9,'walk','happy'),k(.55,BX+.58,1.3,'walk','happy'),k(.62,BX+.58,1.8,'bench','happy',y=.70-.78*.8),k(1,BX+.58,1.8,'bench','happy',y=.70-.78*.8)]),
   "NEW HIRE",G,fx=[(.62,'thud')],props=gerald,**Y_),
 S('dad',"Please don't tell your mum. She thinks I'm somebody.",[(0,'two',at(BX,z=1.8)),(.5,'face','dad')],
   dict(dad=dadb('sad'),intern=kidb('sad')),None,rate=.9,hold=1.2,props=gerald,**Y_),
 S('n',"Nobody said anything for ages. Not even Gerald.",[(0,'wide',at(BX,z=1.5)),(.55,'crane',at(BX,z=1.5))],
   dict(dad=dadb('sad'),intern=kidb('sad')),None,hold=1.0,props=gerald,**Y_),
 S('n',"Then he opened his lunch. There is always a note.",[(0,'push',at(BX-.52,z=1.8)),(.6,'close','dad')],
   dict(dad=dadb('ok'),intern=kidb('ok')),None,fx=[(.45,'ding')],props=both(gerald,lunch('dad')),**Y_),
 S('mum',"Eat on the good bench. The one with shade. P S. I know.",[(0,'wide',at(BX,.2,1.5))],
   dict(dad=dadb('scared',pose='bench'),intern=kidb('scared')),"SHE KNOWS",R,fx=[(.72,'boom')],hold=1.1,props=both(gerald,lunch('dad')),
   over=note([(0,"Eat on the good bench."),(.34,"The one with shade."),(.72,"P.S. I know.")]),**Y_),
 S('n',"She had known since October. She kept packing lunch anyway.",[(0,'face','dad'),(.55,'face','intern')],
   dict(dad=dadb('sad'),intern=kidb('sad')),None,hold=.8,props=gerald,**Y_),
 S('dad',"Why didn't you say anything?",[(0,'two',at(BX-.9,z=1.5)),(.5,'close','mum')],
   dict(dad=dadb('sad'),mum=[k(0,1.2,1.0,'walk','ok'),k(.5,BX-1.55,1.1,'sip','happy'),k(1,BX-1.55,1.1,'sip','happy')]),None,hold=.6,**Y_),
 S('mum',"You looked like you needed somewhere to be.",[(0,'face','mum')],
   dict(mum=still(BX-1.55,1.1,'talk','happy')),None,hold=.8,**Y_),
 S('mum',"And I didn't marry your job, love. I've met it. Very boring.",[(0,'push','mum'),(.6,'face','dad')],
   dict(mum=still(BX-1.55,1.1,'talk','smug'),dad=dadb('happy')),"VERY BORING",Y,fx=[(.6,'ding')],hold=.8,**Y_),
 S('n',"Dad laughed. A real one. Then he asked us to help him apply for things.",[(0,'two',(0,0,0,1)),(.6,'close','dad')],
   dict(dad=still(0,0,'read','happy'),mum=still(-1.45,.1,'sip','happy'),toby=still(1.4,.1,'point','happy')),"APPLICATION 1",G,fx=[(.1,'ding')],props=laptop,**K_),
 S('n',"He still does Tuesdays on the bench, though. Gerald has needs.",[(0,'wide',B_),(.55,'push',at(BX-.9,-.6,1.2,.9))],
   dict(dad=dadb('happy'),intern=kidb('happy')),"STAFF MEETING",C,fx=[(.55,'boing')],props=flock,**Y_),
 S('n',"So. Who are you still pretending to be fine for?",[(0,'push',at(BX,z=1.7)),(.55,'crane',at(BX,z=1.5))],
   dict(dad=dadb('happy'),intern=kidb('happy'),mum=still(BX+1.55,1.1,'sip','happy')),"WHO ARE YOU FINE FOR?",G,fx=[(0,'ding')],hold=1.8,props=flock,**Y_),
    ]
