def setup(g):
    globals().update(g)
    global SH
    R,G,C=R_,G_,C_
    def toast(y=0):
        def p(c,u,t,pos):
            x,yy,z,s=pos['dad']
            h=yy+1.2*s+max(0,math.sin(min(1,u*2)*math.pi))*1.2
            c((.3,.3,.08),(x+.55,h,z-.45),rgb(215,160,80))
        return p
    def cal(n):
        def p(c,u,t,pos):
            for i in range(min(n,40)):
                c((.3,.34,.05),(-1.9+(i%8)*.36,3.6-(i//8)*.42,4.15),rgb(250,250,250),.2); c((.3,.09,.05),(-1.9+(i%8)*.36,3.72-(i//8)*.42,4.12),rgb(230,50,60),.3)
        return p
    SH=[
 S('n',"You sneeze on Tuesday. It's Tuesday again.",[(0,'crash','toby'),(.55,'wide','toby')],
   dict(toby=[k(0,0,0,'idle','ok'),k(.25,0,0,'panic','scared',hop=.8),k(.5,0,0,'idle','scared'),k(1,0,0,'idle','scared')]),"ACHOO!",G,fx=[(.25,'boom'),(.55,'riser')],props=cal(1)),
 S('dad',"Morning. Watch me catch this toast.",[(0,'push','dad'),(.6,'close','dad')],
   dict(dad=still(0,0,'point','happy'),toby=still(-1.4,.3,'idle','ok',yaw=-.8)),"TUESDAY #2",C,props=toast()),
 S('n',"He misses. You know, because you've seen it.",[(0,'side','dad'),(.55,'crash','toby')],
   dict(dad=[k(0,0,0,'reach','happy'),k(.5,0,0,'kneel','sad'),k(1,0,0,'kneel','sad')],toby=still(-1.3,0,'idle','smug',yaw=-.8)),"MISSED",R,fx=[(.5,'thud')],props=lambda c,u,t,pos:c((.3,.07,.3),(.6,.08,-.5),rgb(215,160,80))),
 S('n',"So you sneeze again, just to check.",[(0,'close','toby')],
   dict(toby=[k(0,0,0,'idle','smug'),k(.6,0,0,'panic','scared',hop=.7),k(1,0,0,'idle','happy')]),"ACHOO!",G,fx=[(.6,'boom')],props=cal(3)),
 S('mum',"Why do I remember that?",[(0,'push','mum'),(.6,'crash','mum')],
   dict(mum=still(0,0,'talk','scared'),toby=still(-1.4,.3,'idle','scared',yaw=-.8)),"SHE REMEMBERS",R,fx=[(.6,'ding')],props=cal(4)),
 S('n',"Everyone remembers. Every single time.",[(0,'crane','toby'),(.5,'wide',(0,0,0,1.0))],
   dict(toby=still(0,-.3,'idle','scared'),mum=still(1.1,.3,'idle','angry',yaw=.7),dad=still(-1.1,.3,'idle','angry',yaw=-.7)),"UH OH",R,fx=[(0,'boom')],props=cal(9)),
 S('dad',"Son. I have dropped that toast forty eight times.",[(0,'low','dad'),(.6,'close','dad')],
   dict(dad=still(0,0,'point','angry'),toby=still(-1.4,.3,'idle','scared',yaw=-.8)),"TUESDAY #48",R,fx=[(0,'thud')],props=cal(40)),
 S('n',"The whole town is outside your house. They'd like Wednesday.",[(0,'wide',(0,0,0,1.0)),(.55,'side','man')],
   dict(man=still(0,0,'panic','angry'),finch=still(1.3,.5,'point','angry',yaw=.5),pip=still(-1.3,.4,'panic','angry',yaw=-.5)),"WE WANT WEDNESDAY",C,set='town',fx=[(0,'scream')]),
 S('finch',"I've taught the same maths lesson for a month.",[(0,'close','finch'),(.6,'crash','finch')],
   dict(finch=still(0,0,'talk','angry'),toby=still(-1.4,.3,'idle','sad',yaw=-.8)),"SAME LESSON",R,set='town'),
 S('n',"You hold your nose. It's nearly midnight. Nobody breathes.",[(0,'push','toby'),(.55,'crash','toby')],
   dict(toby=still(0,0,'reach','scared'),man=still(1.6,1.0,'idle','scared',yaw=.6),pip=still(-1.6,1.0,'idle','scared',yaw=-.6)),"DON'T SNEEZE",R,set='town',fx=[(0,'riser'),(.6,'riser')],hold=.6),
 S('pip',"Achoo.",[(0,'crash','pip'),(.6,'wide','toby')],
   dict(pip=[k(0,0,0,'panic','happy'),k(1,0,0,'idle','scared')],toby=still(-1.3,.3,'panic','angry',yaw=-.8)),"PIP!!!",R,set='town',fx=[(.1,'boom'),(.6,'scream')],hold=.7),
 S('n',"Send this to someone who sneezes too much.",[(0,'push','toby'),(.55,'wide','toby')],
   dict(toby=still(0,0,'wave','sad')),None,props=cal(40),hold=1.2,nxt="FOLLOW FOR MORE"),
    ]
    # 2026-12-26: cut to under 30 s, no follow card
    SH[:]=[s for i,s in enumerate(SH) if i not in (8, 11)]
    SH[0]['cuts']=[(0,'close','toby'),(.55,'wide','toby')]
NAME="I Sneezed And Reset Tuesday"
