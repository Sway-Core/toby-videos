"""The current cartoon look, shared: detailed cast, kitchen/shop/bedroom/street sets (from v_words.py),
a passing cat and birds, and a phone group-chat card. New videos: call look.install(g) first in setup(g)."""
import math, cairocffi as cairo
import v_words
from style import grade, captions
HANDMADE=True
FRAMERATE=60
VIG,FOCUS=.15,1.75
COLS=dict(n=(1,1,1),toby=(.55,1,.45),mum=(1,.65,.85),dad=(.6,.82,1),gran=(.82,.72,1),rich=(1,.85,.25))

def install(g):
    v_words.setup(g)   # cast, sets, street, camera, voices and mix
    F=g['F']
    for who,col in COLS.items():
        b,sp,_,pi,fx=F.VOICES[who]; F.VOICES[who]=(b,sp,col,pi,fx)
    base=g['script'].camera
    def camera(kind,p,v):
        x,y,z,s=p; e=g['sm'](v)
        # 'phone': aim high so the cast sits low and a chat card fits above their heads
        if kind=='phone': return (x+.7-.9*e,2.3,z-7.0+.8*e),(x,2.45,z),1900
        return base(kind,p,v)
    g['script'].camera=camera

def life(rgb):
    "flapping birds and a cat strolling past (street scenes)"
    def p(c,u,t,pos):
        for i in range(3):
            bx=((t*(.55+i*.12)+i*4.3)%16)-8; by=4.3+i*.45+math.sin(t*2+i)*.1; fl=math.sin(t*11+i*2)*.11
            c((.14,.07,.09),(bx,by,6.0),rgb(40,40,52))
            for d in (-1,1): c((.18,.035,.09),(bx+d*.15,by+fl,6.0),rgb(62,62,78))
        cx=((t*.7)%13)-6.5; z=1.75; o=rgb(240,156,60)
        c((.46,.2,.18),(cx,.28,z),o); c((.2,.2,.2),(cx+.3,.42,z),o); c((.06,.08,.05),(cx+.26,.55,z),o); c((.06,.08,.05),(cx+.36,.55,z),o)
        c((.06,.3,.06),(cx-.26,.45+math.sin(t*4)*.03,z),o)
        for i,d in enumerate((-.16,-.05,.09,.18)): c((.06,.18,.06),(cx+d+math.sin(t*9+i*1.6)*.04,.09,z),o*.85)
    return p

def pigeon(c,x,z,t,rgb,y=0.0,ph=0.0,s=1.0,face=-1):
    "recurring extra: a pigeon that bobs its head; face=-1 looks towards -x"
    bob=max(0,math.sin(t*4.2+ph)); grey=rgb(132,136,152); pink=rgb(230,130,120)
    def B(w,h,d,dx,dy,dz,col,e=0): c((w*s,h*s,d*s),(x+dx*s,y+dy*s,z+dz*s),col,e)
    for q in (-.07,.07): B(.035,.12,.035,q,.06,0,pink)
    B(.34,.22,.24,0,.22,0,grey); B(.16,.1,.16,-.2*face,.27,0,grey*.75)
    hx,hy=face*(.15+.07*bob),.43-.05*bob
    B(.1,.14,.12,face*.12,.34,0,rgb(90,150,130)); B(.16,.15,.15,hx,hy,-.02,grey*1.1)
    B(.08,.04,.05,hx+face*.11,hy-.02,-.04,rgb(240,170,60)); B(.035,.04,.01,hx+face*.02,hy+.02,-.1,rgb(20,16,20))

def cat(c,x,y,z,t,rgb,s=1.0,talk=0.0,glasses=True,tie=True):
    "recurring extra: an orange cat who is better with money than Toby; sits facing the camera"
    o=rgb(240,156,60); d=rgb(196,112,36); w=rgb(252,244,230); ink=rgb(26,20,22)
    def B(bw,bh,bd,dx,dy,dz,col,e=0): c((bw*s,bh*s,bd*s),(x+dx*s,y+dy*s,z+dz*s),col,e)
    B(.62,.6,.5,0,.3,0,o); B(.34,.42,.04,0,.28,-.26,w)
    for q in (-.19,.19): B(.18,.12,.24,q,.06,-.25,w)
    for i in range(5): B(.14,.14,.14,.36+i*.07,.1+i*.13+math.sin(t*3+i*.6)*.025*i,.12,o if i<4 else w)   # tail
    B(.7,.54,.48,0,.87,-.04,o)
    for q in (-.23,.23): B(.17,.2,.14,q,1.2,-.02,o); B(.08,.11,.03,q,1.19,-.1,rgb(240,140,150))
    for q in (-.1,0,.1): B(.045,.11,.02,q,1.08,-.29,d)
    blink=(t*.7)%3.1<.12
    for q in (-.16,.16):
        B(.15,.025 if blink else .13,.02,q,.94,-.29,rgb(150,220,90),.3)
        if not blink: B(.04,.11,.015,q,.94,-.305,ink)
        if glasses:
            for dx,dy,ww,hh in ((0,.095,.22,.022),(0,-.095,.22,.022),(-.11,0,.022,.2),(.11,0,.022,.2)): B(ww,hh,.02,q+dx,.94+dy,-.33,ink)
    if glasses: B(.11,.022,.02,0,.97,-.33,ink)
    B(.28,.17,.04,0,.76,-.29,w); B(.07,.045,.03,0,.81,-.32,rgb(235,110,130))
    B(.09,.025+.1*talk,.02,0,.73-.04*talk,-.315,rgb(90,30,40))
    for q in (-1,1):
        for dy in (.79,.73): B(.2,.012,.01,q*.29,dy,-.31,w)
    if tie: B(.12,.07,.03,0,.56,-.29,rgb(40,60,120)); B(.09,.3,.02,0,.39,-.3,rgb(60,90,180))

def _round(c,x,y,w,h,r):
    c.new_sub_path()
    for cx,cy,a in ((x+w-r,y+r,-1.5708),(x+w-r,y+h-r,0),(x+r,y+h-r,1.5708),(x+r,y+r,3.1416)): c.arc(cx,cy,r,a,a+1.5708)
    c.close_path()

def _bowl(c,x,y,hat=False):
    c.set_source_rgb(.93,.9,.85); _round(c,x,y,190,130,16); c.fill()
    c.set_source_rgb(.82,.25,.2); c.arc(x+95,y+66,56,0,math.pi); c.fill()
    c.set_source_rgb(1,.62,.15); c.save(); c.translate(x+95,y+66); c.scale(1,.3); c.arc(0,0,56,0,6.2832); c.restore(); c.fill()
    c.set_source_rgba(.5,.5,.55,.7); c.set_line_width(5)
    for d in (-24,8) if not hat else (-42,42):
        c.move_to(x+95+d,y+42); c.curve_to(x+80+d,y+30,x+110+d,y+20,x+95+d,y+8); c.stroke()
    if hat:
        c.set_source_rgb(.08,.08,.1); c.rectangle(x+70,y+8,50,46); c.fill(); c.rectangle(x+52,y+50,86,11); c.fill()
        c.set_source_rgb(.95,.75,.2); c.rectangle(x+70,y+39,50,9); c.fill()

def _crisps(c,x,y):
    c.set_source_rgb(.93,.9,.85); _round(c,x,y,190,130,16); c.fill()
    bread=(.86,.62,.3)
    for dy,col in ((88,bread),(30,bread)):
        c.set_source_rgb(*col); _round(c,x+28,y+dy,134,26,12); c.fill()
    for i,(dx,dy) in enumerate(((40,62),(72,54),(104,64),(132,56),(58,74),(92,76),(122,76))):
        c.set_source_rgb(1,.85-.05*(i%2),.2); c.save(); c.translate(x+dx,y+dy); c.rotate(i); c.scale(1,.55); c.arc(0,0,22,0,6.2832); c.restore(); c.fill()

def _thumb(c,x,y,s=1.0):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_source_rgb(1,.8,.25)
    _round(c,0,34,20,46,6); c.fill()
    c.move_to(24,36); c.line_to(40,26); c.line_to(48,2); c.curve_to(64,-2,68,16,60,32); c.line_to(82,32)
    c.curve_to(98,34,94,50,86,51); c.curve_to(94,58,88,66,82,66); c.curve_to(86,72,80,80,70,80); c.line_to(38,80); c.line_to(24,72); c.close_path(); c.fill()
    c.restore()

def chat(items,top=350,title="THE FAMILY"):
    """Overlay: a phone group chat. items = [(u, kind, sender, value)], kind: text, soup, hat, crisps, thumb, note.
    Items appear at their u; the newest ones stay and older ones scroll off."""
    H=dict(text=112,soup=190,hat=190,crisps=190,thumb=140,note=76)
    def over(surf,sec,u):
        show=[i for i in items if i[0]<=u+1e-9]
        c=cairo.Context(surf); c.select_font_face("Poppins",0,1)
        keep=[]; h=0
        for it in reversed(show):
            if h+H[it[1]]+14>430: break
            keep.insert(0,it); h+=H[it[1]]+14
        x,w=130,820
        c.set_source_rgba(0,0,0,.35); _round(c,x+10,top+12,w,h+106,38); c.fill()
        c.set_source_rgb(.91,.89,.86); _round(c,x,top,w,h+106,38); c.fill()
        c.set_source_rgb(.04,.36,.32); _round(c,x,top,w,84,38); c.fill(); c.rectangle(x,top+44,w,40); c.fill()
        c.set_source_rgb(1,1,1); c.set_font_size(42); c.move_to(x+34,top+57); c.show_text(title)
        y=top+98
        for u0,kind,who,val in keep:
            a=min(1,(u-u0)*30) if u0>0 else 1
            if kind=='note':
                c.set_font_size(36); e=c.text_extents(val); c.set_source_rgb(1,.93,.7); _round(c,540-e[2]/2-26,y,e[2]+52,68,18); c.fill()
                c.set_source_rgb(.25,.2,.1); c.move_to(540-e[2]/2-e[0],y+47); c.show_text(val)
            else:
                mine=who=='Toby'
                c.set_font_size(42); e=c.text_extents(val or '')
                bw=240 if kind!='text' else max(e[2]+56,200)
                bx=x+w-bw-24 if mine else x+24
                bx+=(1-a)*(60 if mine else -60)
                c.set_source_rgb(*((.86,.97,.8) if mine else (1,1,1))); _round(c,bx,y,bw,H[kind],22); c.fill()
                c.set_source_rgb(*dict(Gran=(.45,.3,.75),Dad=(.15,.45,.8),Mum=(.8,.25,.5),Toby=(.2,.55,.2)).get(who,(.75,.35,.1))); c.set_font_size(30); c.move_to(bx+24,y+36); c.show_text(who)
                if kind=='text': c.set_source_rgb(.08,.08,.1); c.set_font_size(42); c.move_to(bx+24,y+90); c.show_text(val)
                elif kind=='thumb': _thumb(c,bx+70,y+48)
                elif kind=='crisps': _crisps(c,bx+25,y+46)
                else: _bowl(c,bx+25,y+46,kind=='hat')
            y+=H[kind]+14
        surf.flush()
    return over

def steam(c,x,y,z,t,rgb,n=7,s=1.0):
    "rising puffs off hot food"
    for i in range(n):
        p=(t*.6+i/n)%1; k_=(.04+.07*p)*s*(1-p*.5)
        c((k_,k_,k_),(x+math.sin(i*2.1+t*2)*.12*s*(.4+p),y+p*.75*s,z),rgb(250,250,252),.55)

def clock(c,x,y,z,t,rgb,rate=1.0):
    "a wall clock whose hands visibly go round"
    ink=rgb(30,30,40); c((.86,.86,.05),(x,y,z),rgb(60,50,60)); c((.74,.74,.05),(x,y,z-.02),rgb(250,250,245),.15)
    for dx,dy in ((0,.29),(0,-.29),(.29,0),(-.29,0)): c((.05,.05,.02),(x+dx,y+dy,z-.05),ink)
    for a,ln,w in ((t*rate*6.0,.27,.04),(t*rate*.5,.18,.06)):
        for i in range(1,7): c((w,w,.02),(x+math.sin(a)*ln*i/6,y+math.cos(a)*ln*i/6,z-.07),ink)

def snooze(c,x,y,z,t,rgb,n=3):
    "cartoon Z's floating off somebody who is bored or asleep"
    for i in range(n):
        p=(t*.55+i/n)%1; k_=.05+.07*p; zx,zy=x+p*.55+math.sin(p*6)*.05,y+p*.8; col=rgb(150,215,255)
        c((k_*3,k_*.7,.03),(zx,zy+k_,z),col,.8); c((k_*3,k_*.7,.03),(zx,zy-k_,z),col,.8)
        for d in (-1,0,1): c((k_,k_*.8,.03),(zx+d*k_*.8,zy+d*k_*.65,z),col,.8)

def fireworks(c,t,rgb,n=4):
    "bursts of sparks in the night sky that open, droop and fade"
    cols=((255,80,110),(255,210,70),(90,220,255),(150,255,130))
    for i in range(n):
        p=(t*.55+i/n)%1; R=.2+1.5*p**.5; x,y=-2.1+(i*1.45)%4.4,3.0+(i%2)*.8-p*p*.5
        for j in range(16):
            a=j*.3927+i; k_=.11*(1-p)+.02
            c((k_,k_,k_),(x+math.cos(a)*R,y+math.sin(a)*R,5.0),rgb(*cols[i%4]),1)

def feathers(c,x,y,z,t,rgb,n=9,col=(170,174,190)):
    "loose feathers rocking as they drift down from around (x,y,z)"
    for i in range(n):
        p=(t*.35+i*.618)%1; fx=x+((i*.73)%1-.5)*1.6+math.sin(t*3+i)*.18*p; fy=y+.5-p*1.6
        tilt=math.sin(t*3+i)*.05
        for d in (-1,0,1): c((.07,.03 if d else .045,.02),(fx+d*.065,fy+d*tilt,z-((i*.31)%1)*.5),rgb(*col),.35)
