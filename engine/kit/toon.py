"""Toon look (test, 2026-12-27): big-eyed bigger-headed characters with fingers, a warm lived-in den, tight drifting
close-ups, warm grade, one-word captions with the key words in capitals. Call toon.install(g) after look.install(g)."""
import math, random, numpy as np, cairocffi as cairo

def grade(buf,seed):
    a=buf[...,:3].astype(np.float32); m=a.mean(axis=2,keepdims=True); a=m+(a-m)*1.06
    a*=np.array((.98,1.0,1.02),np.float32)   # warm (channels are B,G,R)
    buf[...,:3]=np.clip((a-128)*.97+134,0,255).astype(np.uint8)

def captions_for(caps):
    "one word at a time; words in `caps` are shown in capitals"
    def captions(surf,sh,sec,seg):
        line,a0,a1=seg[0]
        for l,x,y in seg:
            if sec>=float(x): line,a0,a1=l,x,y
        a0,a1=float(a0),float(a1); ws=str(line).split(); tot=sum(len(w)+2 for w in ws); acc=0; pick=ws[-1]; start=a0
        for w in ws:
            if max(0,sec-a0)/(a1-a0)*tot<=acc+len(w)+2: pick=w; start=a0+acc/tot*(a1-a0); break
            acc+=len(w)+2
        txt=pick.strip('.,!"') or pick; txt=txt.upper() if txt.strip('?').lower() in caps else txt
        c=cairo.Context(surf); c.select_font_face("Montserrat",0,1); size=112*(1+.18*max(0,1-(sec-start)/.1)); c.set_font_size(size); e=c.text_extents(txt)
        c.set_line_join(1); c.move_to(540-e[2]/2-e[0],1430); c.text_path(txt); c.set_source_rgb(0,0,0); c.set_line_width(22); c.stroke_preserve(); c.set_source_rgb(1,1,1); c.fill()
        if sh['pop']:
            size=86; c.set_font_size(size); e=c.text_extents(sh['pop']); size*=min(1,940/e[2]); c.set_font_size(size); e=c.text_extents(sh['pop'])
            c.new_path(); c.move_to(540-e[2]/2-e[0],270); c.text_path(sh['pop']); c.set_source_rgb(0,0,0); c.set_line_width(size*.24); c.stroke_preserve(); c.set_source_rgb(*sh['col']); c.fill()
        surf.flush()
    return captions

def den(F,M):
    o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(77)
    for i in range(-16,17):   # floor planks
        z=-9.0
        while z<4.2:
            l=r.uniform(1.2,2.6); c((.42,.2,l-.02),(i*.43,-.095,z+l/2),M(178,116,70)*r.uniform(.84,1.14)); z+=l
    c((16,8,.3),(0,4,4.2),M(248,218,168)); c((16,.22,.1),(0,.11,4.02),M(250,244,232))
    for x in (-5.2,5.2): c((.3,8,13),(x,4,-2),M(232,168,124))
    # window on the evening street
    c((2.5,2.1,.1),(-.2,2.35,4.02),M(250,246,236)); c((2.3,1.9,.08),(-.2,2.35,3.97),M(255,176,110),.55)
    for x,w,h,col in ((-1.0,.7,.85,(150,70,90)),(-.25,.6,1.15,(96,66,120)),(.5,.75,.7,(60,90,130))):
        c((w,h,.04),(x,1.4+h/2,3.92),M(*col),.25)
        for k in range(5): c((.11,.13,.02),(x+r.uniform(-w/3,w/3),1.55+r.uniform(0,h-.3),3.89),M(255,224,130),1)
    for dx,dy,w in ((.72,2.0,.42),(.92,2.22,.3),(.58,2.28,.26)): c((w,w*.8,.05),(dx,dy,3.88),M(96,150,84),.2)
    c((.07,1.9,.06),(-.2,2.35,3.85),M(250,246,236)); c((2.3,.07,.06),(-.2,2.35,3.85),M(250,246,236))
    for d in (-1.55,1.15):
        for q in range(4): c((.13,2.4,.1),(d+q*.1,2.2,3.9+(q%2)*.05),M(218,88,70)*(1-.13*(q%2)))
    c((3.6,.08,.12),(-.2,3.45,3.9),M(108,72,48))
    # bookshelf
    c((1.6,3.3,.34),(-2.9,1.65,3.95),M(122,78,48))
    for y in (.35,1.05,1.75,2.45):
        c((1.46,.06,.4),(-2.9,y,3.86),M(168,112,70)); x=-3.6
        while x<-2.25:
            w=r.uniform(.07,.14); h=r.uniform(.3,.52); c((w,h,.26),(x+w/2,y+.04+h/2,3.76),M(*r.choice([(214,66,66),(58,122,200),(238,186,54),(84,160,104),(146,96,184),(240,238,228)]))); x+=w+.012
    # posters, clock, shelf plant
    c((1.0,1.25,.06),(2.2,2.7,4.02),M(120,80,50)); c((.86,1.11,.05),(2.2,2.7,3.98),M(250,236,208),.1); c((.5,.5,.03),(2.3,2.9,3.95),M(244,150,70),.3); c((.86,.34,.03),(2.2,2.3,3.95),M(70,140,130))
    c((.66,.66,.06),(3.4,3.1,4.02),M(250,250,244),.15); c((.04,.24,.03),(3.4,3.19,3.97),M(40,34,40)); c((.18,.04,.03),(3.48,3.1,3.97),M(40,34,40))
    # ceiling lamp
    for x in (-1.7,1.7): c((.03,1.6,.03),(x,4.5,2.4),M(60,48,44)); c((.66,.34,.66),(x,3.62,2.4),M(238,150,60),.35); c((.4,.1,.4),(x,3.42,2.4),M(255,244,200),1)
    # sofa: seat top .54
    g=M(62,140,108)
    c((3.0,.42,1.0),(0,.23,1.5),g*.85); 
    for x in (-.96,0,.96): c((.93,.14,.86),(x,.47,1.45),g*1.05); c((.93,.8,.3),(x,.98,2.0),g)
    for x in (-1.66,1.66): c((.34,.78,1.05),(x,.45,1.5),g*.92); c((.4,.12,1.08),(x,.88,1.5),g*1.08)
    c((.42,.42,.16),(-1.28,.78,1.72),M(246,190,60)); c((.42,.42,.16),(1.28,.78,1.72),M(226,96,86))
    # rug, table, mug, plant, tv
    c((4.2,.02,2.6),(0,.012,.2),M(206,72,70)); c((3.8,.025,2.2),(0,.015,.2),M(244,206,150)); c((3.2,.028,1.7),(0,.018,.2),M(214,104,90))
    c((.85,1.3,.5),(3.7,.65,2.9),M(120,80,56)); c((2.0,1.15,.09),(3.7,1.95,2.85),M(30,30,38)); c((1.86,1.02,.04),(3.7,1.95,2.8),M(96,176,240),.55)
    c((.5,.5,.5),(-4.0,.25,2.8),M(196,98,70))
    for k in range(16): c((r.uniform(.2,.42),.12,r.uniform(.2,.4)),(-4.0+r.uniform(-.3,.3),.6+r.uniform(0,.9),2.8+r.uniform(-.25,.25)),M(66,148,80)*r.uniform(.8,1.3))
    # wallpaper stripes, panelling and ceiling beam
    for i in range(-22,23):
        x=i*.23
        if i%2==0: c((.05,4.2,.01),(x,3.0,4.045),M(240,200,146))
        for j in range(3): c((.035,.035,.008),(x+.11,1.6+j*.95+(i%2)*.3,4.042),M(232,150,110))
    c((10.4,.9,.04),(0,.55,4.03),M(236,212,178)); c((10.4,.09,.09),(0,1.02,4.0),M(252,246,236))
    for i in range(-12,13): c((.3,.55,.02),(i*.42,.55,4.0),M(226,198,160))
    c((10.4,.2,.2),(0,4.15,3.95),M(150,100,64))
    # family photos, switch and socket
    for px,py,w,h,col in ((-1.95,3.05,.36,.44,(120,170,220)),(1.55,3.25,.42,.34,(230,140,150)),(1.6,2.72,.3,.36,(150,200,130)),(3.0,2.35,.44,.34,(240,190,90))):
        c((w+.08,h+.08,.05),(px,py,4.0),M(96,62,44)); c((w,h,.03),(px,py,3.96),M(250,246,236),.1); c((w*.72,h*.7,.02),(px,py,3.94),M(*col),.15); c((.08,.09,.01),(px,py+.02,3.925),M(240,196,160),.2); c((.12,.08,.01),(px,py-.07,3.925),M(90,70,110))
    c((.16,.2,.04),(1.35,1.5,4.0),M(250,250,246)); c((.05,.08,.03),(1.35,1.5,3.97),M(200,196,190)); c((.22,.16,.03),(2.4,.4,3.98),M(250,250,246))
    for d in (-.04,.04): c((.025,.045,.01),(2.4+d,.4,3.96),M(60,56,60))
    # curtain ties, radiator, things on the sill
    for x in (-1.6,1.19): c((.34,.07,.14),(x,1.75,3.89),M(150,50,44))
    for i in range(-9,10): c((.07,.55,.12),(-.2+i*.11,.55,3.95),M(246,242,236))
    c((2.8,.09,.34),(-.2,1.27,3.86),M(250,246,236))
    c((.22,.24,.2),(-1.05,1.43,3.78),M(196,98,70))
    for k in range(8): c((.07,.16,.06),(-1.05+r.uniform(-.09,.09),1.62+r.uniform(0,.12),3.78+r.uniform(-.06,.06)),M(80,160,86)*r.uniform(.8,1.3))
    c((.34,.3,.24),(.75,1.47,3.78),M(150,210,240),.45); c((.1,.06,.03),(.72,1.45,3.65),M(255,140,50),.6); c((.3,.02,.2),(.75,1.63,3.78),M(230,248,255),.5)
    # bookshelf ornaments
    c((.2,.22,.2),(-3.3,3.42,3.8),M(250,206,70),.2); c((.3,.06,.24),(-3.3,3.31,3.8),M(120,80,50)); c((.34,.26,.2),(-2.55,3.43,3.8),M(70,140,130))
    for d in (-.07,.07): c((.09,.09,.03),(-2.55+d,3.45,3.68),M(250,250,244),.2)
    # sofa stitching, throw blanket
    for x in (-.96,0,.96):
        c((.86,.012,.01),(x,.545,1.02),g*1.45); c((.86,.012,.01),(x,1.36,1.84),g*1.45); c((.05,.05,.02),(x,1.04,1.84),g*.65)
    for x in (-1.45,1.45): c((.07,.14,.07),(x,.03,1.1),M(120,80,50))
    for i in range(6): c((.08,.62,.05),(1.4+i*.085,.82-(i%2)*.02,1.01),M(250,214,120) if i%2 else M(232,120,90)); c((.02,.1,.03),(1.4+i*.085,.47,1.0),M(250,240,210))
    for px,col in ((-1.28,(190,130,30)),(1.28,(160,56,50))):
        for d in (-.1,.1): c((.03,.34,.01),(px+d,.78,1.635),M(*col)); c((.34,.03,.01),(px,.78+d,1.632),M(*col))
    # rug fringe and pattern
    for i in range(-20,21): c((.035,.012,.16),(i*.103,.018,-1.17),M(250,240,214)); c((.035,.012,.16),(i*.103,.018,1.55),M(250,240,214))
    for i in range(-7,8):
        for z in (-.55,.95): c((.09,.012,.09),(i*.21,.038,z),M(250,226,180) if i%2 else M(70,130,120))
    # clutter on the floor: cereal box, crisps packet, sock, stacked games, magazines, mug
    c((.34,.5,.14),(-2.25,.25,.5),M(250,190,40)); c((.24,.14,.02),(-2.25,.32,.42),M(214,62,70)); c((.14,.1,.02),(-2.25,.15,.42),M(250,246,236))
    c((.3,.06,.24),(2.05,.06,-.15),M(70,130,220)); c((.12,.012,.1),(2.05,.095,-.15),M(250,226,80))
    c((.34,.05,.12),(-1.75,.05,-.55),M(240,240,236)); c((.12,.052,.122),(-1.62,.05,-.55),M(214,62,70))
    for i,col in enumerate(((214,62,70),(70,130,220),(90,170,110),(150,100,190))): c((.34,.05,.24),(1.85+(i%2)*.03,.05+i*.052,.55),M(*col))
    for i,col in enumerate(((250,246,236),(240,120,150),(250,246,236))): c((.4,.022,.3),(-2.1-(i%2)*.04,.03+i*.024,-.35),M(*col))
    c((.17,.19,.17),(2.35,.11,.35),M(250,250,246)); c((.13,.01,.13),(2.35,.21,.35),M(120,74,44)); c((.05,.1,.06),(2.46,.11,.35),M(250,250,246))
    for i in range(70): c((r.uniform(.012,.03),.006,r.uniform(.012,.03)),(r.uniform(-2.4,2.4),.04,r.uniform(-1.4,1.0)),M(250,214,130)*r.uniform(.8,1.15))   # crumbs
    return np.concatenate(o)

def door(F,M):
    "the hall: a blue front door standing open onto the evening street"
    o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(41)
    for i in range(-16,17): c((.42,.2,13),(i*.43,-.095,-2.3),M(178,116,70)*r.uniform(.84,1.14))
    for x,w in ((-3.55,4.9),(3.55,4.9)): c((w,8,.3),(x,4,4.2),M(248,218,168)); c((w,.22,.1),(x,.11,4.02),M(250,244,232))
    c((2.2,4.8,.3),(0,5.55,4.2),M(248,218,168))
    for x in (-1.14,1.14): c((.16,3.25,.4),(x,1.6,4.1),M(250,246,236))
    c((2.44,.18,.4),(0,3.2,4.1),M(250,246,236))
    # open door
    c((.14,3.05,1.6),(1.3,1.53,3.25),M(46,108,170)); 
    for y in (.8,1.9): c((.03,.8,1.1),(1.21,y,3.25),M(70,136,198))
    c((.1,.12,.12),(1.19,1.45,2.65),M(255,208,80),.4)
    # outside
    c((14,.2,6),(0,-.11,7.4),M(150,142,140)); c((24,9,.2),(0,4.5,11.5),M(255,170,116),.45)
    for x,w,h,col in ((-2.6,2.2,2.6,(150,72,86)),(0,2.0,3.3,(92,70,128)),(2.4,2.3,2.3,(56,96,134))):
        c((w,h,.6),(x,h/2,9.4),M(*col))
        for i in range(-1,2):
            for j in range(int(h/.8)): c((.32,.4,.04),(x+i*.6,.7+j*.75,9.07),M(255,220,130),.9 if r.random()<.6 else .1)
    for i in range(17):
        x=-2.4+i*.3; y=2.9-math.sin(i/16*math.pi)*.35
        c((.08,.11,.08),(x,y,5.2),M(*r.choice([(255,230,140),(255,180,120),(255,246,210)])),1); c((.3,.015,.015),(x,y+.07,5.2),M(40,30,40))
    for k,(px,py) in enumerate(((-2.2,1.15),(-2.5,1.3))): c((.9,.7,.04),(px-.3*k,2.0+k*.02,4.0),M(120,80,50)) if k==0 else None
    c((.74,.56,.03),(-2.2,2.0,3.96),M(140,200,236),.25); c((.74,.18,.02),(-2.2,1.82,3.93),M(100,160,90))
    c((.6,.6,.5),(2.5,.3,3.6),M(196,98,70))
    for k in range(12): c((r.uniform(.18,.34),.12,r.uniform(.18,.3)),(2.5+r.uniform(-.28,.28),.66+r.uniform(0,.7),3.6+r.uniform(-.2,.2)),M(66,148,80)*r.uniform(.8,1.3))
    for i in range(-22,23):
        x=i*.23
        if abs(x)>1.3:
            c((.05,4.2,.01),(x,3.0,4.045),M(240,200,146)) if i%2==0 else None
            for j in range(3): c((.035,.035,.008),(x+.11,1.6+j*.95+(i%2)*.3,4.042),M(232,150,110))
    # coat hooks with a coat and scarf, shoes, umbrella stand, welcome mat, number
    c((1.3,.1,.08),(-2.2,2.95,3.95),M(122,78,48))
    for x in (-2.7,-2.2,-1.7): c((.06,.06,.14),(x,2.92,3.86),M(226,190,90),.2)
    c((.42,.95,.14),(-2.7,2.4,3.82),M(70,100,170)); c((.16,.5,.16),(-2.95,2.55,3.8),M(64,92,158)); c((.16,.5,.16),(-2.45,2.55,3.8),M(64,92,158))
    for i in range(7): c((.14,.12,.1),(-1.7+math.sin(i)*.02,2.85-i*.12,3.82),M(232,90,70) if i%2 else M(250,226,180))
    for x,col in ((-2.6,(214,62,70)),(-2.1,(250,246,236)),(-1.65,(90,70,60))):
        for d in (-.09,.09): c((.14,.11,.3),(x+d,.06,3.7),M(*col)); c((.15,.04,.31),(x+d,.02,3.7),M(60,56,66))
    c((.34,.6,.34),(1.85,.3,3.7),M(70,140,130))
    for d,col in ((-.07,(214,62,70)),(.08,(60,60,80))): c((.08,.7,.08),(1.85+d,.8,3.7),M(*col)); c((.13,.05,.05),(1.88+d,1.17,3.7),M(150,100,60))
    c((1.5,.015,.7),(0,.012,3.35),M(150,110,70))
    for i in range(-12,13): c((.02,.012,.66),(i*.06,.022,3.35),M(176,134,88))
    for i,w in enumerate((.1,.04)): c((w,.22,.03),(1.62+i*.1,2.35,3.98),M(250,206,70),.35)
    for y in (.5,2.5): c((.02,.1,.06),(1.2,y,2.7),M(226,190,90),.3)
    # brick fronts and a parked scooter across the street
    for x0 in (-2.6,0,2.4):
        for j in range(9):
            for i in range(5): c((.3,.03,.02),(x0-.8+i*.4+(j%2)*.2,.25+j*.26,9.06),M(225,170,150),.12)
    for dx in (-.35,.35): c((.26,.26,.12),(-.5+dx,.15,7.4),M(36,34,42))
    c((.8,.28,.2),(-.5,.38,7.4),M(70,170,190)); c((.1,.6,.1),(-.14,.65,7.4),M(200,205,212)); c((.3,.1,.2),(-.68,.56,7.4),M(40,34,40))
    return np.concatenate(o)

def life(F,M,set_):
    "small things that keep moving behind the story: Gerald the pigeon, the clock, the TV, leaves"
    def p(c,u,t,pos):
        if set_=='den':
            gx=-.05+math.sin(t*.45)*.55; bob=max(0,math.sin(t*4.4))
            for d in (-.04,.05): c((.025,.1,.02),(gx+d,1.36,3.74),M(230,130,120))
            c((.24,.17,.16),(gx,1.48,3.74),M(132,136,158)); c((.1,.07,.1),(gx-.16,1.52,3.74),M(100,104,124))
            c((.08,.1,.08),(gx+.1,1.57,3.73),M(90,150,130)); hx,hy=gx+.13+.04*bob,1.66-.03*bob
            c((.12,.11,.11),(hx,hy,3.72),M(146,150,172)); c((.07,.03,.03),(hx+.09,hy-.01,3.69),M(240,170,60)); c((.025,.028,.008),(hx+.02,hy+.015,3.66),M(20,16,20))
            a=-t*1.05; 
            for i in range(1,5): c((.028,.028,.01),(3.4+math.sin(-a)*i*.045,3.1+math.cos(-a)*i*.045,3.95),M(214,62,70))
            for i in range(6):   # something loud on the telly
                h=.15+.55*abs(math.sin(t*(2.1+i*.37)+i)); c((.18,h,.02),(3.0+i*.28,1.45+h/2,2.76),M(*((250,90,90),(250,200,60),(90,210,120))[i%3]),.8)
            for i in range(14):   # dust in the evening light
                c((.012,.012,.012),(-1.6+(i*.53+t*.07*(1+i%3))%3.0,1.0+(i*.71)%2.1+math.sin(t*.8+i)*.1,2.2+(i%4)*.35),M(255,236,190),1)
        else:
            for i in range(16):
                q=(t*.22+i*.137)%1; c((.07,.012,.05),(-1.0+(i*.31)%2.0+math.sin(t*2+i)*.18,3.1-q*3.0,4.6+(i%5)*.5),M(*((240,130,60),(214,80,60),(250,190,70))[i%3]),.35)
    return p

def avatar(g):
    "blocky game-avatar body: rounded block head, flat face decals, smooth hair, mitten hands, printed hoodie"
    F=g['F']; M=F.rgb; rx,ry,rz,xf=F.rx,F.ry,F.rz,F.xf
    def character(m,who,x,z,t,pose='idle',mood='ok',yaw=0,y=0,ph=0,scarf=False,pack=0,lean=0):
        c=F.CAST[who]; s=c['s']; sin=math.sin
        legL=legR=0; aL=aR=(0,.03); torso=0; bob=sin(t*2.4+ph)*.014; head=sin(t*1.3+ph)*.03; turn=sin(t*.9+ph)*.09; tilt=sin(t*1.1+ph)*.035
        if pose in('walk','run'):
            v=1.5 if pose=='run' else 1; w=t*6.5*v+ph; sw=sin(w); legL=sw*.6*v; legR=-sw*.6*v; aL=(-sw*.6*v,.05); aR=(sw*.6*v,.05); bob=abs(math.cos(w))*.06; torso=.06*v
        elif pose=='talk': aR=(-.95+sin(t*5.2)*.45,.18+sin(t*3.3)*.12); aL=(-.55+sin(t*4+1.3)*.4,.2); head+=abs(sin(t*5.5))*.09; bob+=abs(sin(t*5.5))*.02
        elif pose=='point': aR=(-1.5+sin(t*7)*.12,.02); aL=(.1,.14); torso=.09
        elif pose=='reach': aL=(-1.5+sin(t*8)*.12,.08); aR=(-1.5-sin(t*8)*.12,.08); torso=.2
        elif pose=='cheer': aL=(0,2.7+sin(t*11)*.3); aR=(0,2.7-sin(t*11)*.3); bob=abs(sin(t*7+ph))*.12
        elif pose=='hold': aL=aR=(-1.2,-.08); torso=.04
        elif pose=='phone': aR=(-1.42,-.34); aL=(-.12,.08); head+=.1
        elif pose=='cough': q=max(0,sin(t*9))**2; aR=(-2.05,-.42); aL=(-.3,.12); head=.14+q*.22; torso=.08+q*.1
        elif pose=='bench': aL=aR=(-.6,.05)
        elif pose=='idle': sw=sin(t*1.7+ph); aL=(sw*.09,.05); aR=(-sw*.09,.05)
        if pose=='bench': legL=legR=1.5; bob*=.3
        if mood=='scared' and pose in('idle','reach','talk'): bob+=max(0,sin(t*9+ph))*.05
        q=F.SQUASH.get(who,0)
        T=((ry(yaw)*np.array((1+.6*q,1-q,1+.6*q),np.float32)*s).astype(np.float32),np.array((x,y+bob*s,z),np.float32))
        coat,legs,shoe=c['coat'],c['legs'],c.get('shoe',M(245,245,245))
        for side,a in ((-1,legL),(1,legR)):
            Lg=xf(*T,(side*.19,.78,0),rx(a))
            m.box(Lg,(.37,.66,.39),(0,-.31,0),legs,.045); m.box(Lg,(.385,.17,.46),(0,-.695,-.035),shoe,.06); m.box(Lg,(.39,.045,.47),(0,-.765,-.035),M(60,56,66),.015)
            m.box(Lg,(.375,.045,.395),(0,-.6,0),legs*1.25,.014)   # trouser turn-up
            m.box(Lg,(.012,.5,.008),(side*.12,-.3,-.198),legs*1.45,.003); m.box(Lg,(.2,.018,.008),(0,-.1,-.199),legs*1.5,.004,rz(side*.3))
            if c.get('pattern')!='suit':
                for dz in (-.2,-.155,-.11): m.box(Lg,(.15,.012,.022),(0,-.606,dz-.06),M(230,90,70),.004)
                m.box(Lg,(.392,.045,.25),(0,-.7,.02),M(96,186,62),.012)
        B=xf(*T,(0,.78,0),rx(-torso))
        m.box(B,(.76,.78,.40),(0,.39,0),coat,.055); m.box(B,(.765,.09,.405),(0,.045,0),c.get('belt',coat*.72),.03)
        for i in range(-9,10): m.box(B,(.012,.07,.008),(i*.038,.045,-.206),coat*(.55 if c.get('pattern')!='suit' else 1.0),.003)   # ribbed hem
        fz=-.203
        if c.get('pattern')=='suit':
            m.box(B,(.24,.56,.012),(0,.5,fz),M(248,248,250),.004); m.box(B,(.09,.46,.014),(0,.46,fz-.008),M(232,176,52),.02)
            for i in (-1,1): m.box(B,(.11,.56,.016),(i*.16,.5,fz-.006),coat*1.45,.006,rz(-i*.19))
            for i in (-1,1): m.box(B,(.15,.07,.03),(i*.095,.755,fz),M(248,248,250),.012,rz(-i*.55))
            for j in (.14,.26): m.box(B,(.05,.05,.02),(0,j,fz-.012),M(214,170,80),.024)
            m.box(B,(.13,.018,.012),(-.25,.52,fz),coat*1.6,.004); m.box(B,(.07,.06,.012),(-.25,.55,fz-.004),M(214,62,70),.012,rz(.5))
            m.box(B,(.06,.026,.012),(.25,.56,fz-.006),M(250,206,70),.01)
            for j in range(3): m.box(B,(.07,.012,.02),(0,.34+j*.1,fz-.018),M(190,130,30),.003,rz(-.5))
        else:   # hoodie: hood, strings, pocket and a drink-cup print
            m.box(B,(.54,.14,.46),(0,.76,.03),coat*.86,.065)
            for i in (-1,1): m.box(B,(.022,.2,.012),(i*.085,.64,fz-.006),M(246,246,240),.008,rz(i*.05)); m.box(B,(.04,.05,.016),(i*.09,.53,fz-.008),M(246,246,240),.014)
            m.box(B,(.5,.2,.022),(0,.17,fz),coat*.84,.012)
            m.box(B,(.17,.2,.016),(0,.415,fz-.004),M(252,250,244),.03); m.box(B,(.2,.04,.02),(0,.525,fz-.006),M(230,70,60),.012); m.box(B,(.028,.12,.02),(.03,.6,fz-.006),M(250,206,60),.01,rz(-.25)); m.box(B,(.175,.065,.02),(0,.41,fz-.008),M(255,150,40),.008)
        for side,(a,b) in ((-1,aL),(1,aR)):
            A=xf(*B,(side*.55,.68,0),rz(side*b)@rx(-a))
            m.box(A,(.34,.56,.38),(0,-.18,0),coat,.055); m.box(A,(.355,.075,.395),(0,-.47,0),coat*.78,.025)
            m.box(A,(.012,.44,.008),(-side*.09,-.17,-.194),coat*1.3,.003)
            for i in range(-4,5): m.box(A,(.01,.055,.008),(i*.036,-.47,-.201),coat*.55,.002)
            if c.get('pattern')=='suit' and side<0: m.box(A,(.33,.06,.36),(0,-.535,0),M(40,32,34),.02); m.box(A,(.12,.085,.03),(0,-.535,-.185),M(236,214,140),.03)
            for q_ in (-1,0,1): m.box(A,(.06,.028,.012),(q_*.098,-.745,-.145),F.SKIN*1.08,.01)   # nails
            m.box(A,(.31,.2,.34),(0,-.6,0),F.SKIN,.085)
            m.box(A,(.11,.15,.13),(-side*.17,-.58,-.12),F.SKIN,.052,rz(-side*.6))
            for q_ in (-1,0,1): m.box(A,(.096,.14,.25),(q_*.098,-.7,-.015),F.SKIN*(.97 if q_ else 1),.047,rx(-.1))
        dp,dpa=F.STARE.get(who,(0,0))
        Hd=xf(*B,(0,.775,0),ry((turn+F.GAZE.get(who,0))*(1-dp)+dpa*dp)@rx(torso*.8+head*(1-dp))@rz(tilt),c.get('head',1.0))
        m.box(Hd,(.66,.60,.58),(0,.335,0),F.SKIN,.17)
        for side in (-1,1): m.box(Hd,(.07,.15,.13),(side*.338,.31,.02),F.SKIN*.96,.034); m.box(Hd,(.02,.075,.06),(side*.374,.31,.01),F.SKIN*.8,.01)   # ears
        m.box(Hd,(.05,.042,.036),(0,.262,-.29),F.SKIN*.93,.018)   # nose
        if c.get('pattern')!='suit':
            for i,(dx,dy) in enumerate(((-.235,.27),(-.2,.255),(-.17,.278),(.175,.275),(.205,.254),(.24,.272))): m.box(Hd,(.014,.014,.006),(dx,dy,-.296),M(178,108,74),.006)
        else:
            for dy in (.535,.568): m.box(Hd,(.22,.011,.006),(0,dy,-.284),F.SKIN*.82,.003)
        f=-.292; ink=M(34,22,20); white=M(255,255,255)
        blink=(t*.8+ph*.37)%2.9<.11
        for side in (-1,1):
            ex=side*.128; br={'angry':.4,'scared':-.36,'sad':-.38,'smug':.24*side}.get(mood,0)
            if blink: m.box(Hd,(.11,.022,.012),(ex,.36,f),ink,.01)
            elif mood=='happy':
                for i in range(-3,4): m.box(Hd,(.024,.028,.012),(ex+i*.017,.385-(i*i)*.0042,f),ink,.012)
            else:
                big=1.22 if mood=='scared' else 1.0; low=.7 if mood in('smug','angry') else 1.0
                m.box(Hd,(.095*big,.14*big*low,.018),(ex,.355,f),ink,.047)
                m.box(Hd,(.032,.04,.008),(ex+.019,.355+.035*low,f-.012),white,.016,emis=1); m.box(Hd,(.014,.016,.006),(ex-.018,.355-.035*low,f-.012),white,.006,emis=1)
            m.box(Hd,(.14,.032,.016),(ex,.49+(.032 if mood=='scared' else 0),f),c['hair']*.6,.014,rz(side*br))
            m.box(Hd,(.095,.038,.008),(side*.215,.235,f+.014),M(255,140,120),.018)
        op=F.TALK.get(who,0)
        if op>.05 or mood=='scared':
            k_=int(t*8.5+ph)%3
            w,h=((.12,.07+.09*op) if k_==0 else (.19,.055+.03*op) if k_==1 else (.15,.05+.12*op))
            if mood=='scared': w,h=.13,.15+.03*op
            m.box(Hd,(w,h,.018),(0,.175,f),M(96,26,34),min(.06,h*.47))
            m.box(Hd,(w*.62,h*.34,.01),(0,.175-h*.27,f-.01),M(234,104,112),min(.022,h*.16))
            if h>.07: m.box(Hd,(w*.66,.024,.01),(0,.175+h*.3,f-.01),white,.009)
        else:
            curve={'happy':1.1,'smug':.8,'sad':-.9,'angry':-.6}.get(mood,.45)
            for i in range(-8,9):
                u_=i/8; skew=.018*u_ if mood=='smug' else 0
                m.box(Hd,(.019,.026,.014),(u_*.1,.17+curve*.05*(u_*u_-.35)+skew,f),ink,.0095)
        hr=c['hair']
        m.box(Hd,(.70,.20,.64),(0,.62,.015),hr,.095)
        m.box(Hd,(.70,.46,.17),(0,.43,.25),hr,.08)
        for side in (-1,1): m.box(Hd,(.09,.34,.42),(side*.318,.45,.07),hr,.042)
        rr=random.Random(sum(map(ord,who)))
        for i in range(26):   # strands catching the light
            px=-.3+i*.024; top=.722 if abs(px)<.24 else .69
            m.box(Hd,(.012,.016,rr.uniform(.2,.42)),(px,top,rr.uniform(-.04,.12)),hr*rr.uniform(1.12,1.45),.005,ry(rr.uniform(-.25,.25)))
        for i in range(12): m.box(Hd,(.012,rr.uniform(.18,.38),.012),(-.27+i*.049,.43,.338),hr*rr.uniform(1.1,1.4),.004)
        if c.get('neat'):   # short back and sides, side parting
            m.box(Hd,(.52,.11,.2),(.07,.62,f+.07),hr*1.06,.05,rz(-.09)); m.box(Hd,(.17,.09,.18),(-.23,.61,f+.07),hr*.95,.04,rz(.22))
        else:   # messy fringe and a cowlick
            for i,(px,py,a) in enumerate(((-.24,.585,.34),(-.085,.6,.12),(.075,.59,-.16),(.23,.6,-.36))):
                m.box(Hd,(.21,.13,.17),(px,py,f+.055),hr*(1.08 if i%2 else .96),.06,rz(a))
            m.box(Hd,(.1,.19,.12),(.07,.76,0),hr,.048,rz(-.55)); m.box(Hd,(.075,.13,.09),(-.02,.755,0),hr*1.08,.035,rz(.4))
        if c.get('glasses'):
            gc=M(40,34,40)
            for side in (-1,1):
                ex=side*.14
                for dx,dy,ww,hh in ((0,.095,.22,.024),(0,-.095,.22,.024),(-.11,0,.024,.2),(.11,0,.024,.2)): m.box(Hd,(ww,hh,.016),(ex+dx,.355+dy,f-.03),gc,.008)
            m.box(Hd,(.06,.022,.016),(0,.39,f-.03),gc,.008)
    F.character=character

def install(g,caps):
    F=g['F']; M=F.rgb; S=g['script']
    S.grade=grade; S.captions=captions_for(caps); S.VIG,S.FOCUS=.16,1.3; S.SOFT=True; avatar(g)
    L=dict(sun=(-.45,.66,-.6),sc=(.9,.8,.66),top=(.35,.4,.7),low=(1.0,.72,.5),amb=(.7,.64,.66),fog=(.8,.6,.5),aur=0,stars=0)
    S.SETS=dict(S.SETS,den=(den(F,M),L),door=(door(F,M),L))
    def camera(kind,p,v):
        "tight framing that always drifts a little"
        x,y,z,s=p; e=g['sm'](v); hy=y+1.62*s; pop=(1-min(1,v*4))**3
        if kind=='cu':    return (x+.45-.55*e,hy+.12,z-2.55+.3*e+.35*pop),(x,hy-.12,z),1900
        if kind=='cul':   return (x-.6+.5*e,hy-.15,z-2.7+.35*e+.35*pop),(x+.05,hy-.15,z),1900
        if kind=='med':   return (x+1.0-.9*e,hy+.35,z-4.3+.55*e),(x,hy-.45,z),1850
        if kind=='low':   return (x-.9+.8*e,.5,z-3.5+.6*e),(x,hy-.35,z),1750
        if kind=='high':  return (x+.6-.4*e,hy+1.4,z-3.6+.5*e),(x,hy-.45,z),1800
        if kind=='wide':  return (x+1.3-1.3*e,2.3,z-6.6+1.0*e),(x,1.15,z),1800
        return (x,hy,z-4),(x,hy,z),1800
    S.camera=camera
