def setup(g):
    globals().update(g)
    global SH
    R,G,C=R_,G_,C_
    def bars(n,who='dad'):
        def p(c,u,t,pos):
            x,y,z,s=pos[who]
            for i in range(4):
                on_=i<n; h=.12+i*.1
                c((.11,h*1.3,.08),(x+.5+i*.17,y+1.55*s+h*.65+math.sin(t*4)*.03,z-.3),rgb(80,255,120) if on_ else rgb(110,110,120),1 if on_ else 0)
        return p
    def both(*f):
        def p(*a):
            for q in f: q(*a)
        return p
    def phones(c,u,t,pos):
        for n in pos:
            if n!='dad':
                x,y,z,s=pos[n]; c((.2,.34,.06),(x+.22,y+1.15*s,z-.55),rgb(30,30,40)); c((.15,.27,.02),(x+.22,y+1.15*s,z-.59),rgb(140,220,255),1)
    def router(c,u,t,pos):
        c((1,.18,.5),(1.4,.5,.2),rgb(30,30,36)); c((.06,.6,.06),(1.0,.9,.2),rgb(30,30,36)); c((.06,.6,.06),(1.8,.9,.2),rgb(30,30,36)); c((.9,.4,.6),(1.4,.2,.2),rgb(150,100,60))
    SH=[
 S('n',"One morning, your dad wakes up as the WiFi.",[(0,'crash','dad'),(.55,'wide','toby')],
   dict(dad=[k(0,0,0,'idle','ok'),k(.3,0,0,'cheer','scared',hop=.7),k(1,0,0,'idle','scared')],toby=[k(0,-3,0,'walk','ok'),k(.6,-1.3,0,'idle','scared',yaw=-1),k(1,-1.3,0,'idle','scared',yaw=-1)]),"DAD IS WIFI",G,fx=[(.3,'ding')],props=bars(4)),
 S('dad',"Don't panic. I'm still your father. Password is banana.",[(0,'close','dad'),(.6,'low','dad')],
   dict(dad=[k(0,0,0,'talk','happy'),k(1,0,0,'point','happy')],toby=still(-1.4,.2,'idle','scared',yaw=-.9)),"PASSWORD: BANANA",props=bars(4)),
 S('n',"Within a minute, the whole family is standing very close to him.",[(0,'crane','dad'),(.55,'side','dad')],
   dict(dad=still(0,0,'idle','scared'),toby=[k(0,-3.4,-.2,'run','happy'),k(.4,-.8,-.2,'idle','happy',yaw=-.8),k(1,-.8,-.2,'idle','happy',yaw=-.8)],mum=[k(0,3.4,-.2,'run','happy'),k(.45,.8,-.2,'idle','happy',yaw=.8),k(1,.8,-.2,'idle','happy',yaw=.8)]),"TOO CLOSE",R,fx=[(.42,'boing')],props=both(bars(4),phones)),
 S('dad',"I need to use the toilet.",[(0,'close','dad'),(.55,'crash','mum')],
   dict(dad=still(0,0,'talk','sad'),toby=still(-.8,-.2,'idle','scared',yaw=-.8),mum=still(.8,-.2,'idle','angry',yaw=.8)),"UH OH",R,props=both(bars(4),phones)),
 S('mum',"You are not going anywhere. I'm on episode nine!",[(0,'low','mum'),(.6,'wide','mum')],
   dict(mum=[k(0,.8,-.2,'point','angry',yaw=.8),k(1,.6,-.2,'point','angry',yaw=.9)],dad=still(-.3,0,'idle','scared',yaw=-.6)),"EPISODE 9!",R,fx=[(0,'boom')],props=both(bars(4),phones)),
 S('n',"He makes a run for it.",[(0,'side','dad')],
   dict(dad=[k(0,-.5,0,'run','scared'),k(1,4.5,0,'run','scared')],toby=[k(0,-2,-.3,'run','scared'),k(1,2.6,-.3,'run','scared')],mum=[k(0,-3,.4,'run','angry'),k(1,1.8,.4,'run','angry')]),"RUN!",fx=[(0,'riser'),(.6,'boing')],props=bars(3),hold=.5),
 S('n',"One bar. The television starts buffering. So does Grandma.",[(0,'push','gran'),(.55,'crash','gran')],
   dict(gran=[k(0,0,0,'talk','happy'),k(.45,0,0,'wave','scared'),k(.5,0,0,'idle','scared'),k(1,0,0,'idle','scared')]),"1 BAR",R,fx=[(.5,'squeak')],props=bars(0,'gran')),
 S('gran',"Bring... back... my... son.",[(0,'close','gran')],
   dict(gran=still(0,0,'reach','angry')),"BUFFERING 99%",C,fx=[(0,'thud'),(.3,'thud'),(.6,'thud')]),
 S('n',"So you all build him a little shelf in the hallway.",[(0,'crane','dad'),(.5,'wide',(-.5,0,0,1.0))],
   dict(dad=[k(0,0,0,'idle','sad'),k(.4,0,0,'idle','sad',y=.45,hop=.6),k(1,0,0,'idle','sad',y=.45)],toby=[k(0,-1.4,0,'cheer','happy',yaw=-.8),k(1,-1.4,0,'cheer','happy',yaw=-.8)],mum=still(1.4,0,'cheer','happy',yaw=.8)),"SHELF DAD",G,fx=[(.4,'gavel'),(.7,'gavel')],
   props=both(bars(4),lambda c,u,t,pos:(c((1.5,.14,.9),(0,.38,0),rgb(150,100,60)),c((.14,.4,.14),(-.6,.2,.2),rgb(150,100,60)),c((.14,.4,.14),(.6,.2,.2),rgb(150,100,60))))),
 S('dad',"This is actually the most this family has ever talked to me.",[(0,'push','dad'),(.6,'close','dad')],
   dict(dad=still(0,0,'talk','happy',y=.45),toby=still(-1.3,0,'idle','happy',yaw=-.8),mum=still(1.3,0,'idle','happy',yaw=.8)),"AWWW",G,props=both(bars(4),phones)),
 S('n',"Then the neighbour asks for the password.",[(0,'side','man'),(.55,'crash','man')],
   dict(man=[k(0,3.4,0,'walk','happy'),k(.5,.6,0,'wave','happy',yaw=.6),k(1,.5,0,'wave','happy',yaw=.6)],dad=still(-1.2,0,'idle','scared',y=.45,yaw=-.7)),"NOT HIM",R,fx=[(.5,'boing')],props=bars(4)),
 S('n',"Send this to whoever changes the WiFi password.",[(0,'push','dad'),(.5,'wide','dad')],
   dict(dad=still(0,0,'wave','happy'),toby=still(-1.3,-.2,'wave','happy',yaw=-.4),mum=still(1.3,-.2,'wave','happy',yaw=.4)),None,props=bars(4),hold=1.2,nxt="FOLLOW FOR MORE"),
    ]
NAME="My Dad Became WiFi"
SH=None
