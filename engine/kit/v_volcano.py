def setup(g):
    globals().update(g)
    global SH
    R,G,C=R_,G_,C_
    def cube_(c,*a): c(*a)
    def volcano(x=0,z=3.6,face='happy',w=1.0,hat=False,smoke=True):
        def p(c,u,t,pos):
            for i in range(9):
                wd=(3.6-i*.3)*w; c((wd,.36,wd*.55),(x,.18+i*.36,z),rgb(120,80,70) if i%2 else rgb(105,70,62))
            c((1.0*w,.14,.5*w),(x,3.3,z),rgb(255,110,30),1)
            zf=z-1.05*w
            for sx in (-.42,.42):
                c((.34,.36,.06),(x+sx*w,1.7,zf),rgb(250,250,250),.3); c((.16,.18,.06),(x+sx*w,1.66,zf-.05),rgb(20,20,25))
                if face=='sad': c((.4,.08,.06),(x+sx*w,1.97+abs(sx)*0,zf-.05),rgb(30,20,20))
            mo=.14+.14*abs(math.sin(t*9)) if face=='talk' else .12
            c((.8,mo,.08),(x,1.0,zf-.12),rgb(40,10,10))
            if face=='happy':
                for sx in (-.45,.45): c((.14,.2,.08),(x+sx,1.1,zf-.12),rgb(40,10,10))
            if face=='sad':
                for sx in (-.45,.45): c((.14,.2,.08),(x+sx,.9,zf-.12),rgb(40,10,10))
                q=(t*1.2)%1
                for sx in (-.55,.55): c((.14,.24,.08),(x+sx,1.45-q*1.2,zf-.1),rgb(90,180,255),.6)
            if smoke:
                for i in range(7):
                    q=(t*.5+i/7)%1; s_=.18+q*.45
                    c((s_,s_,s_),(x+math.sin(i*2.1+t)*.4*q,3.5+q*1.8,z),rgb(225,225,230),.25)
        return p
    def both(*f):
        def p(*a):
            for q in f: q(*a)
        return p
    V0=(0,.4,3.0,1.3); VW=(0,0,1.2,1.0)
    def lava(c,u,t,pos):
        for i in range(12):
            q=(t*.9+i/12)%1; a=i*2.4
            c((.22,.22,.22),(math.cos(a)*q*3,3.4+3*q-5*q*q,3.6+math.sin(a)*q),rgb(255,120+q*80,20),1)
    def flowers(c,u,t,pos):
        x,y,z,s=pos['toby']
        c((.06,.5,.06),(x+.4,y+1.0,z-.45),rgb(60,150,60))
        for dx,dy in ((0,0),(.14,0),(-.14,0),(0,.14),(0,-.14)): c((.13,.13,.08),(x+.4+dx,y+1.3+dy,z-.5),rgb(255,230,80) if not dx and not dy else rgb(255,90,150),.3)
    def S_(who,line,cuts,act,pop=None,col=(1,.85,.15),**kw): return S(who,line,cuts,act,pop,col,set='yard',**kw)
    SH=[
 S_('n',"A volcano sneezes. And you, like an idiot, say bless you.",[(0,'wide',(0,0,1.2,1.0)),(.55,'crash','toby')],
   dict(toby=[k(0,-1.2,-1,'idle','ok'),k(.55,-1.2,-1,'idle','ok'),k(.7,-1.2,-1,'wave','happy'),k(1,-1.2,-1,'wave','happy')]),"BLESS YOU",G,fx=[(.3,'boom'),(.65,'ding')],props=both(volcano(face='talk'),lava)),
 S_('volc',"Nobody has ever said that to me.",[(0,'push',(0,.3,2.6,1.2))],
   dict(toby=still(-1.6,-1,'idle','scared')),"...",C,props=volcano(face='talk')),
 S_('volc',"Best friends? Best friends.",[(0,'wide',(0,0,1.2,1.0)),(.5,'push',(0,.3,2.6,1.2))],
   dict(toby=[k(0,0,0,'idle','scared'),k(1,0,0,'idle','scared')]),"BEST FRIENDS",R,fx=[(0,'ding'),(.5,'boing')],props=volcano(face='happy')),
 S_('n',"You didn't agree to anything. But it's very big.",[(0,'close','toby'),(.55,'crane','toby')],
   dict(toby=still(0,0,'idle','scared')),"HELP",R,props=volcano(face='happy')),
 S_('n',"The next morning, it's outside your school.",[(0,'side','toby'),(.55,'wide',(0,0,1.2,1.0))],
   dict(toby=[k(0,-3,-.5,'walk','ok'),k(.5,-.5,-.5,'idle','scared'),k(1,-.5,-.5,'idle','scared')]),"IT FOLLOWED YOU",R,fx=[(.5,'boom')],props=volcano(face='happy')),
 S_('volc',"I made you a gift. It's lava.",[(0,'push',(0,.3,2.6,1.2)),(.6,'close','toby')],
   dict(toby=still(.3,-.6,'panic','scared')),"IT'S LAVA",R,fx=[(.6,'scream')],props=both(volcano(face='talk'),lava)),
 S('finch',"Toby, is that volcano with you?",[(0,'close','finch'),(.6,'wide','finch')],
   dict(finch=[k(0,-.6,0,'point','angry',yaw=-.4),k(1,-.6,0,'point','angry',yaw=-.6)],toby=still(1,.2,'idle','sad',yaw=.4)),"DETENTION?",set='yard',props=volcano(z=4.4,face='happy',w=.8)),
 S_('n',"You tell it you need some space.",[(0,'side','toby'),(.55,'crash','toby')],
   dict(toby=[k(0,0,-.3,'talk','sad',yaw=-.3),k(1,0,-.3,'talk','sad',yaw=.3)]),"IT'S NOT YOU",C,props=volcano(face='happy')),
 S_('volc',"Oh. Okay. I'll just go and sit by myself. Forever.",[(0,'push',(0,.3,2.6,1.2)),(.6,'wide',(0,0,1.2,1.0))],
   dict(toby=still(-1.4,-1,'idle','sad',yaw=-.5)),"OH.",C,fx=[(0,'squeak')],props=volcano(face='sad'),hold=.5),
 S_('n',"Now you feel terrible. So you bring it flowers.",[(0,'crane','toby'),(.5,'side','toby')],
   dict(toby=[k(0,-2.6,-1,'walk','sad'),k(.5,-.4,0,'idle','happy'),k(1,-.4,.4,'reach','happy')]),"SORRY BRO",G,fx=[(.5,'ding')],props=both(volcano(face='sad'),flowers)),
 S_('volc',"Flowers? For me? I'm going to cry. You should run.",[(0,'push',(0,.3,2.6,1.2)),(.65,'crash','toby')],
   dict(toby=still(0,0,'idle','scared')),"HAPPY TEARS",R,fx=[(.4,'riser'),(.7,'boom')],props=both(volcano(face='talk'),lava)),
 S_('n',"Send this to someone who is too polite.",[(0,'wide','toby'),(.5,'push','toby')],
   dict(toby=[k(0,-3,-.6,'run','scared'),k(.45,0,-.6,'wave','happy'),k(1,0,-.6,'wave','happy')]),None,props=both(volcano(face='happy'),lava),hold=1.2,nxt="FOLLOW FOR MORE"),
    ]
    # 2026-12-26: cut to under 30 s, no follow card
    SH[:]=[s for i,s in enumerate(SH) if i not in (3, 6, 11)]
NAME="I Said Bless You To A Volcano"
