def setup(g):
    globals().update(g)
    global SH
    R,G,C=R_,G_,C_
    def table(plates=1,steam=True):
        def p(c,u,t,pos):
            c((2.6,.14,1.0),(0,.82,-.55),rgb(150,100,60))
            for x in (-1.15,1.15): c((.14,.8,.14),(x,.4,-.55),rgb(120,80,50))
            for i in range(plates):
                x=-.9+(i%4)*.55; y=.93+(i//4)*.22
                c((.46,.06,.4),(x,y,-.65),rgb(245,245,250)); c((.3,.14,.26),(x,y+.09,-.65),rgb(220,130,60))
                if steam and i<4:
                    q=(t*.8+i*.3)%1; c((.07,.07,.07),(x,y+.25+q*.5,-.65),rgb(240,240,240),.4)
        return p
    def bar(label,frac,col):
        def f(surf,sec,u):
            c=cairo.Context(surf); fr_=frac(u) if callable(frac) else frac
            c.set_source_rgb(0,0,0); c.rectangle(140,330,800,70); c.fill()
            c.set_source_rgb(*col); c.rectangle(150,340,780*fr_,50); c.fill()
            c.select_font_face("Poppins",0,1); c.set_font_size(46); e=c.text_extents(label); c.move_to(540-e[2]/2,455); c.text_path(label); c.set_source_rgb(0,0,0); c.set_line_width(10); c.stroke_preserve(); c.set_source_rgb(1,1,1); c.fill()
        return f
    gran=bar("GRANDMA",1.0,(.95,.15,.2))
    SH=[
 S('n',"You tell your grandma you're full. The music changes.",[(0,'wide',(0,0,0,1.0)),(.55,'crash','gran')],
   dict(toby=still(-1,0,'talk','happy',yaw=-.5),gran=[k(0,.9,0,'idle','happy',yaw=.4),k(.55,.9,0,'idle','angry',yaw=.3),k(1,.9,0,'idle','angry',yaw=.3)]),"UH OH",R,fx=[(.55,'boom')],props=table(1)),
 S('gran',"Full? You've only had two plates.",[(0,'low','gran')],
   dict(gran=still(0,.2,'point','angry')),"FINAL BOSS",R,fx=[(0,'thud'),(.1,'riser')],over=gran,props=table(2)),
 S('n',"Her health bar appears. It doesn't end.",[(0,'crane','gran'),(.55,'push','gran')],
   dict(gran=[k(0,0,.2,'flex','smug'),k(1,0,.2,'flex','smug')]),"HP: ENDLESS",C,over=gran,props=table(4)),
 S('toby',"I choose... no thank you.",[(0,'close','toby'),(.55,'side','toby')],
   dict(toby=still(0,.1,'talk','scared')),"ATTACK",G,fx=[(.5,'squeak')],over=bar("YOU",.6,(.3,.9,.35)),props=table(2)),
 S('n',"It has no effect. She was already serving.",[(0,'wide',(0,0,0,1.0)),(.5,'crash','toby')],
   dict(gran=[k(0,1.6,.2,'carry','happy',yaw=1),k(.5,.5,.2,'reach','happy',yaw=1),k(1,.5,.2,'reach','happy',yaw=1)],toby=still(-.9,.2,'idle','scared',yaw=-.8)),"NO EFFECT",R,fx=[(.5,'gavel')],props=table(6)),
 S('dad',"Don't fight her, son. I've been eating since Tuesday.",[(0,'push','dad'),(.6,'wide','dad')],
   dict(dad=still(0,.4,'lie','sad'),toby=still(1.3,.2,'idle','scared',yaw=.8)),"SINCE TUESDAY",C,set='home'),
 S('n',"So you hide the food in your sock. She knows.",[(0,'side','toby'),(.55,'close','gran')],
   dict(toby=still(-.4,0,'kneel','smug'),gran=[k(0,1.3,0,'idle','ok',yaw=.9),k(1,1.0,0,'idle','angry',yaw=.9)]),"SHE KNOWS",R,fx=[(.55,'boom')],props=table(5)),
 S('gran',"Is something wrong with my cooking?",[(0,'crash','gran'),(.5,'low','gran')],
   dict(gran=still(0,.2,'idle','sad'),toby=still(-1.5,0,'idle','scared',yaw=-.8)),"CRITICAL HIT",R,fx=[(0,'scream')],over=gran,props=table(8)),
 S('n',"There is only one way out of this. You ask for more.",[(0,'push','toby'),(.55,'crane','toby')],
   dict(toby=[k(0,0,0,'idle','sad'),k(.55,0,0,'idle','sad'),k(.7,0,0,'cheer','happy',hop=.6),k(1,0,0,'cheer','happy')]),"MORE PLEASE",G,fx=[(.6,'ding')],props=table(8)),
 S('n',"Her health bar starts dropping. From happiness.",[(0,'wide',(0,0,0,1.0)),(.5,'close','gran')],
   dict(gran=[k(0,0,.2,'cheer','happy'),k(1,0,.2,'cheer','happy')]),"IT'S WORKING",G,fx=[(0,'cash')],over=bar("GRANDMA",lambda u:max(.04,1-u*1.1),(.95,.15,.2)),props=table(8)),
 S('gran',"Such a good boy. Now, dessert.",[(0,'close','gran'),(.55,'crash','toby')],
   dict(gran=still(.3,.2,'talk','happy'),toby=still(-1,0,'panic','scared',yaw=-.6)),"PHASE TWO",R,fx=[(.55,'boom')],over=gran,props=table(8),hold=.5),
 S('n',"Send this to someone who is still at the table.",[(0,'push','toby'),(.55,'wide',(0,0,0,1.0))],
   dict(toby=still(-.7,0,'wave','sad'),gran=still(.8,.2,'wave','happy')),None,props=table(8),hold=1.2,nxt="FOLLOW FOR MORE"),
    ]
NAME="My Grandma Is A Final Boss"
