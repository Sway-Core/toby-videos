# Style test: one-word captions, money counters over heads, richer street and outfits
HANDMADE=True
CAPTIONS_ON_TOP=True
FRAMERATE=60
VIG,FOCUS=.16,1.8
NAME="Every Word Costs A Dollar v2"
def setup(g):
    globals().update(g)
    global SH
    import style
    g['script'].mix=style.mix
    for who_,v_,sp_ in (('n','am_michael',1.12),('mum','af_heart',1.08),('gran','bf_emma',.98),('toby','am_puck',1.14),('dad','am_fenrir',.95),('rich','bm_george',1.18)):
        F.VOICES[who_]=({v_:1},sp_,(1,1,1),1.0,'highpass=f=60,equalizer=f=3000:t=q:w=1:g=1.5')
    M=F.rgb
    def character(m,who,x,z,t,pose='idle',mood='ok',yaw=0,y=0,ph=0,scarf=False,pack=0,lean=0):
        c=F.CAST[who]; s=c['s']; rx,ry,rz,xf=F.rx,F.ry,F.rz,F.xf
        legL=legR=0; aL=aR=(0,.04); torso=0; bob=math.sin(t*2.2+ph)*.012; head=math.sin(t*1.3+ph)*.03; turn=math.sin(t*.9+ph)*.10
        if pose in('walk','run'):
            v=1.5 if pose=='run' else 1; w=t*6.5*v+ph; sw=math.sin(w); legL=sw*.6*v; legR=-sw*.6*v; aL=(-sw*.6*v,.05); aR=(sw*.6*v,.05); bob=abs(math.cos(w))*.06; torso=.06*v
        elif pose=='talk': aR=(-.8+math.sin(t*5)*.35,.2); aL=(-.15+math.sin(t*3.1)*.15,.08); head+=math.sin(t*6)*.06
        elif pose=='point': aR=(-1.5,.02); torso=.08
        elif pose=='reach': aL=aR=(-1.5,.06); torso=.22
        elif pose=='cheer': aL=aR=(0,2.75); bob=abs(math.sin(t*7+ph))*.12
        elif pose=='wave': aR=(0,2.5+math.sin(t*9)*.4)
        elif pose=='hug': aL=aR=(-1.45,-.34+math.sin(t*2.5)*.04); torso=.16; head=.16; turn=0
        elif pose=='read': aL=aR=(-1.05,-.05); torso=.14; head=.22+math.sin(t*1.4)*.05; turn=math.sin(t*1.1)*.05
        elif pose=='give': aL=aR=(-1.35+math.sin(t*8)*.06,.04); torso=.06
        if pose=='bench': legL=legR=1.5; aL=aR=(-.55,.04); bob*=.3   # sitting: give y=.70-.78*s for a seat .54 high
        if pose=='sip':   # Mum's habit: tea, whatever is happening; the mug comes up every few seconds
            up=min(1,max(0,(math.sin(t*2.1)-.2)*2.2)); aL=(.02,.05); aR=(-.95-.82*up,-.04); head=-.12*up; turn=0
        if pose=='idle': sw=math.sin(t*1.7+ph); aL=(sw*.09,.05+abs(sw)*.03); aR=(-sw*.09,.05+abs(sw)*.03)
        if pose=='cough': q=max(0,math.sin(t*9))**2; aR=(-2.05,-.42); aL=(-.3,.12); head=.14+q*.22; torso=.08+q*.1
        if pose=='hold': aL=aR=(-1.2,-.06); torso=.04
        if pose=='phone': aR=(-1.45,-.3); aL=(-.1,.08); head+=.1
        if pose=='talk': head+=abs(math.sin(t*5.5))*.08; bob+=abs(math.sin(t*5.5))*.018; aL=(-.45+math.sin(t*4+1)*.35,.16)
        if pose=='point': aR=(-1.5+math.sin(t*7)*.14,.02); bob+=abs(math.sin(t*3.5))*.015
        if pose=='cheer': aL=(0,2.75+math.sin(t*11)*.25); aR=(0,2.75-math.sin(t*11)*.25)
        if mood=='scared' and pose in('idle','reach','talk'): bob+=max(0,math.sin(t*9+ph))*.05
        if pose=='bed': T=(((ry(1.5708)@rx(1.5708))*s).astype(np.float32),np.array((x,.82,z),np.float32)); turn=0; head=0
        else:
            q=F.SQUASH.get(who,0)   # squash on landing, stretch on the rebound
            T=((ry(yaw)*np.array((1+.6*q,1-q,1+.6*q),np.float32)*s).astype(np.float32),np.array((x,y+bob*s,z),np.float32))
        for side,a in ((-1,legL),(1,legR)):
            L=xf(*T,(side*.16,.78,0),rx(a))
            m.box(L,(.31,.72,.33),(0,-.34,0),c['legs'],.035); m.box(L,(.325,.14,.37),(0,-.71,-.02),c.get('shoe',M(52,36,30)),.04)
        B=xf(*T,(0,.78,0),rx(-torso))
        m.box(B,(.66,.76,.35),(0,.38,0),c['coat'],.035)
        m.box(B,(.665,.07,.355),(0,.02,0),c.get('belt',M(48,34,28)),.01)
        fz=-.178
        kind=None if getattr(F,'BLOX',False) else c.get('pattern')   # blox: plain shirts
        if kind=='plaid':
            for i in (-.22,-.07,.08,.23): m.box(B,(.028,.68,.008),(i,.4,fz),M(236,208,160),.002)
            for j in (.16,.34,.52,.68): m.box(B,(.655,.028,.008),(0,j,fz-.003),M(96,34,40),.002)
        elif kind=='flower':
            r=random.Random(3)
            for i in range(30):
                px,py=r.uniform(-.29,.29),r.uniform(.07,.7); col=M(*r.choice([(250,130,165),(255,238,140),(250,250,250)]))
                m.box(B,(.05,.05,.008),(px,py,fz),col,.012,rz(.8)); m.box(B,(.018,.018,.008),(px,py,fz-.005),M(255,190,40),.004)
        elif getattr(F,'BLOX',False): pass
        elif kind=='knit':
            for j in range(8): m.box(B,(.655,.035,.008),(0,.1+j*.085,fz),c['coat']*1.18,.002)
        else:
            m.box(B,(.02,.66,.008),(0,.38,fz),c['coat']*.72,.002); m.box(B,(.17,.14,.008),(.17,.46,fz),c['coat']*.85,.01)
            for j in (.2,.36,.52): m.box(B,(.04,.04,.012),(-.05,j,fz),M(245,245,240),.015)
        if kind=='suit':
            m.box(B,(.2,.5,.012),(0,.5,fz-.004),M(245,245,245),.004); m.box(B,(.075,.4,.014),(0,.47,fz-.012),M(226,180,60),.006)
            for i in (-1,1): m.box(B,(.08,.5,.016),(i*.14,.5,fz-.008),c['coat']*1.5,.004,rz(-i*.18))
        for i in (-1,1): m.box(B,(.17,.07,.02),(i*.1,.73,fz),c.get('collar',M(245,240,232)),.01,rz(-i*.5))
        for side,(a,b) in ((-1,aL),(1,aR)):
            A=xf(*B,(side*(.33+.16*c.get('bulk',1)),.68,0),(ry(.72*min(1,max(0,(math.sin(t*2.1)-.2)*2.2))) if pose=='sip' and side>0 else F.I3)@rz(side*b)@rx(-a))
            bk=c.get('bulk',1)   # arm thickness: <1 for noodle arms
            m.box(A,(.31*bk,.42,.33*bk),(0,-.14,0),c['coat'],.035); m.box(A,(.3*bk,.36,.32*bk),(0,-.52,0),F.SKIN,.035); m.box(A,(.318*bk,.05,.338*bk),(0,-.35,0),c['coat']*.8,.01)
            if c.get('toon'):   # thumb and three fingers
                m.box(A,(.09,.13,.1),(-side*.17*bk,-.6,-.1),F.SKIN,.04,rz(-side*.5))
                for q_ in (-1,0,1): m.box(A,(.082*bk,.12,.19*bk),(q_*.095*bk,-.73,-.02),F.SKIN,.04,rx(-.12))
            if pose=='sip' and side>0:
                m.box(A,(.25,.2,.25),(0,-.74,-.14),M(250,250,246),.06); m.box(A,(.2,.02,.2),(0,-.74,-.27),M(150,90,50),.008)
                m.box(A,(.06,.12,.1),(.16,-.74,-.14),M(250,250,246),.02); m.box(A,(.255,.05,.255),(0,-.79,-.14),M(232,104,152),.01)
        dp,dpa=F.STARE.get(who,(0,0))   # deadpan: slow turn to camera, half-closed eyes, flat mouth
        Hd=xf(*B,(0,.77,0),ry((turn+F.GAZE.get(who,0))*(1-dp)+dpa*dp)@rx(torso*.8+head*(1-dp)),c.get('head',1.0))
        m.box(Hd,(.16,.08,.16),(0,.03,0),F.SKIN*.92,.03)
        m.box(Hd,(.55,.53,.50),(0,.325,0),F.SKIN,.19)
        q=getattr(F,'EARS',{}).get(who,0)
        for side in (-1,1) if q else ():
            m.box(Hd,(.3*q,.44*q,.09),(side*(.27+.14*q),.36+.05*q,.02),F.SKIN,.08,rz(-side*.25))
            m.box(Hd,(.16*q,.26*q,.02),(side*(.27+.15*q),.36+.05*q,-.035),M(236,140,130),.04,rz(-side*.25))
        f=-.252; ink=M(28,20,22); blink=(t*.8+ph*.37)%2.9<.11 or pose=='bed'
        blox=getattr(F,'BLOX',False)
        up_=getattr(F,'BROW',{}).get(who,0)*(1-dp)*.055
        for side in () if blox else (-1,1):
            ex=side*.105; eh=.022 if blink else (.125 if mood=='scared' else .105)
            if c.get('toon') and dp<=.5 and not blink and mood!='happy':   # big shiny eyes
                big=1.25 if mood=='scared' else 1.0; low=.82 if mood in('smug','angry') else 1.0
                m.box(Hd,(.128*big,.15*big*low,.014),(ex,.355,f+.004),M(255,255,255),.06)
                m.box(Hd,(.092*big,.118*big*low,.012),(ex,.35,f-.006),c.get('iris',M(70,44,30)),.045)
                m.box(Hd,(.05*big,.064*big*low,.01),(ex,.347,f-.012),ink,.024)
                m.box(Hd,(.032,.034,.006),(ex+.02,.378,f-.019),M(255,255,255),.012,emis=1); m.box(Hd,(.015,.016,.006),(ex-.02,.325,f-.019),M(255,255,255),.006,emis=1)
                m.box(Hd,(.14*big,.024,.012),(ex,.355+.078*big*low,f-.008),ink,.008)
            elif dp>.5:
                m.box(Hd,(.07,.04,.016),(ex,.345,f),ink,.012); m.box(Hd,(.11,.022,.014),(ex,.378,f-.004),F.SKIN*.72,.006)
            elif getattr(F,'SIDE',{}).get(who,0):   # side-eye: pupils slide, heavy lid
                g_=F.SIDE[who]
                m.box(Hd,(.13,.09,.012),(ex,.36,f+.004),M(255,255,255),.03); m.box(Hd,(.06,.075,.016),(ex+g_*.038,.355,f-.004),ink,.028)
                m.box(Hd,(.14,.028,.016),(ex,.4,f-.008),F.SKIN*.66,.008)
            elif mood=='happy' and not blink:
                for i,d in ((-1,-.014),(0,.012),(1,-.014)): m.box(Hd,(.034,.028,.012),(ex+i*.028,.36+d,f),ink,.012)
            else:
                m.box(Hd,(.066,eh,.016),(ex,.36,f),ink,.031)
                if not blink: m.box(Hd,(.022,.026,.008),(ex+.012,.385,f-.009),M(255,255,255),.008,emis=1)
            up_=getattr(F,'BROW',{}).get(who,0)*(1-dp)*.055   # brows jump on stressed words
            br={'angry':.38,'scared':-.34,'sad':-.36,'smug':.22*side}.get(mood,0)
            m.box(Hd,(.12,.024,.012),(ex,.465+((.028 if mood=='scared' else 0))*(1-dp)-.03*dp+up_,f),c['hair']*.55,.008,rz(side*br*(1-dp)))
            m.box(Hd,(.07,.035,.008),(side*.175,.25,f+.012),M(236,150,132),.014)
        op=F.TALK.get(who,0)
        if blox:   # flat decal face: tall black eyes, one-line mouth, brows only for a feeling
            br={'angry':.45,'scared':-.4,'sad':-.4,'smug':.25}.get(mood,0)
            for side in (-1,1):
                ex=side*.11; eh=.02 if blink or dp>.5 else (.15 if mood=='scared' else .115)
                m.box(Hd,(.07,eh,.014),(ex,.37,f),ink,.03 if eh>.05 else .008)
                if br or up_: m.box(Hd,(.13,.028,.012),(ex,.48+up_,f),ink,.008,rz(side*br*(1-dp)))
        gp=getattr(F,'GASP',{}).get(who,0)
        if gp:   # jaw drop
            m.box(Hd,(.09+.04*gp,.21*gp,.016),(0,.19-.07*gp,f),M(70,24,30),min(.06,.1*gp)); m.box(Hd,(.08*gp,.05*gp,.008),(0,.19-.14*gp,f-.009),M(225,100,105),.012)
        elif dp>.5 and op<=.05: m.box(Hd,(.13,.02,.012),(0,.18,f),ink,.008)
        elif op>.05 and mood!='scared' and int(t*8.5+ph)%3==0:   # mouth shapes: a round "o" between the wide ones
            h=.05+.09*op
            m.box(Hd,(.075,h,.016),(0,.18,f),M(70,24,30),min(.036,h*.48)); m.box(Hd,(.045,h*.28,.008),(0,.18-h*.26,f-.009),M(225,100,105),.008)
        elif op>.05 and mood!='scared' and int(t*8.5+ph)%3==1 and op<.55:   # flat wide "ee" with teeth
            m.box(Hd,(.17,.052,.016),(0,.185,f),M(70,24,30),.022); m.box(Hd,(.14,.022,.008),(0,.196,f-.009),M(250,250,250),.004)
        elif op>.05 or (mood=='scared' and dp<=.5):
            h=.14 if mood=='scared' else .035+.11*op
            m.box(Hd,(.13,h,.016),(0,.19-h*.2,f),M(70,24,30),min(.05,h*.45)); m.box(Hd,(.08,h*.3,.008),(0,.19-h*.55,f-.009),M(225,100,105),.01); m.box(Hd,(.095,.022,.008),(0,.19+h*.2,f-.009),M(250,250,250),.004)
        else:
            curve={'happy':1,'smug':.6,'sad':-.8,'angry':-.5}.get(mood,.35)
            for i in range(-3,4):
                m.box(Hd,(.036,.022,.012),(i*.027,.185+curve*(i*i)*.0052-curve*.02,f),ink,.009,rz(curve*i*.16))
        hr=c['hair']; r=random.Random(sum(map(ord,who)))
        long_=c.get('long'); curly=c.get('curly')
        if blox: r.uniform=lambda a,b:(a+b)/2   # smooth hair, no random tufts
        m.box(Hd,(.58,.16,.54),(0,.585,.02),hr,.07); m.box(Hd,(.58,.40,.13),(0,.40,.235),hr,.05)
        for side in (-1,1): m.box(Hd,(.07,.24,.34),(side*.275,.45,.08),hr,.03)
        if curly:
            for i in range(46):
                a=r.uniform(0,6.28); h=r.uniform(.52,.7); rad=.27*math.cos((h-.52)*4)
                p=(math.cos(a)*rad,h,math.sin(a)*rad*.9+.04)
                if p[2]<-.17 and h<.56: continue
                m.box(Hd,(.15,.15,.15),p,hr*r.uniform(.92,1.08),.072)
        elif not blox:
            for i in range(30):
                px,pz=r.uniform(-.25,.25),r.uniform(-.2,.26)
                m.box(Hd,(r.uniform(.08,.13),r.uniform(.05,.08),r.uniform(.22,.34)),(px,.64+r.uniform(-.01,.05),pz),hr*r.uniform(.88,1.18),.028,ry(r.uniform(-.5,.5))@rx(r.uniform(-.45,.2))@rz(-px*1.2))
            for i in range(6):   # swept fringe
                m.box(Hd,(.13,.1,.11),(-.23+i*.09,.575-abs(i-2)*.008,f+.01),hr*r.uniform(.9,1.15),.03,rz(-.45+r.uniform(-.1,.1)))
        if long_:
            m.box(Hd,(.6,.62,.14),(0,.2,.27),hr,.07)
            for side in (-1,1): m.box(Hd,(.1,.6,.22),(side*.29,.22,.1),hr,.05,rz(side*.07))
        if c.get('bun'): m.box(Hd,(.26,.26,.26),(0,.74,.18),hr,.125)
        if c.get('hat'):
            m.box(Hd,(.82,.06,.76),(0,.66,.01),M(28,26,34),.025); m.box(Hd,(.5,.42,.46),(0,.89,.01),M(28,26,34),.05); m.box(Hd,(.515,.09,.475),(0,.73,.01),M(226,180,60),.02)
            for i in (-1,1): m.box(Hd,(.13,.045,.02),(i*.07,.225,f-.012),hr,.018,rz(-i*.25))
        if c.get('glasses'):
            gc=M(120,88,60)
            for side in (-1,1):
                ex=side*.11
                for dx,dy,ww,hh in ((0,.082,.17,.018),(0,-.082,.17,.018),(-.085,0,.018,.17),(.085,0,.018,.17)): m.box(Hd,(ww,hh,.014),(ex+dx,.36+dy,f-.018),gc,.006)
            m.box(Hd,(.06,.018,.014),(0,.38,f-.018),gc,.006)
    F.character=character
    def av(coat,legs,hair,s,**kw): d=K(coat,(255,255,255),legs,hair,s); d.update(kw); return d
    F.CAST['dad']=av((178,62,58),(208,188,150),(92,58,34),1.12,pattern='plaid')
    F.CAST['mum']=av((232,104,152),(72,86,140),(156,70,34),1.0,pattern='knit',long=True,shoe=M(245,245,245))
    F.CAST['gran']=av((104,104,178),(86,74,96),(222,222,230),.97,pattern='flower',curly=True,bun=True,glasses=True)
    F.CAST['toby']=av((96,186,62),(52,76,128),(66,40,24),.8,glasses=True,shoe=M(245,245,245))
    F.CAST['rich']=av((36,36,48),(30,30,40),(70,56,46),1.15,pattern='suit',hat=True,shoe=M(20,20,24))
    def kitchen():
        o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(8)
        for i in range(-12,13):
            for j in range(-12,8): c((.6,.2,.6),(i*.6,-.095,j*.6),M(232,222,200) if (i+j)%2 else M(170,96,80))
        c((15,8,.3),(0,4,4.2),M(250,214,150))
        for i in range(-20,21): c((.03,1.5,.02),(i*.36,2.0,4.04),M(236,226,210))
        c((15,1.5,.02),(0,2.0,4.045),M(214,232,232))
        for i in range(-7,8):   # cupboards
            x=i*.92; c((.88,1.05,.7),(x,.52,3.6),M(88,148,150)); c((.7,.75,.03),(x,.52,3.24),M(108,170,170)); c((.07,.18,.05),(x+.28,.62,3.2),M(250,220,120),.3)
            if abs(i)>1: c((.88,.85,.45),(x,3.2,3.85),M(88,148,150)); c((.07,.18,.05),(x-.28,3.0,3.6),M(250,220,120),.3)
        c((13.8,.09,.8),(0,1.09,3.6),M(226,216,204))
        c((1.5,1.3,.1),(0,2.55,4.0),M(250,250,246)); c((1.3,1.1,.08),(0,2.55,3.95),M(140,200,250),.55); c((.05,1.1,.05),(0,2.55,3.9),M(250,250,246)); c((1.3,.05,.05),(0,2.55,3.9),M(250,250,246))
        for d in (-.95,.95):
            for q_ in range(4): c((.13,1.45,.08),(d+(q_-1.5)*.1,2.5,3.9+(q_%2)*.04),M(226,92,92)*(1-.1*(q_%2)))
        c((1.15,2.5,.8),(-3.3,1.25,3.1),M(236,240,244)); c((1.1,.03,.03),(-3.3,1.55,2.68),M(150,156,164)); c((.06,.5,.08),(-2.85,1.95,2.66),M(150,156,164))
        for q_ in range(9): c((.11,.11,.03),(-3.7+r.random()*.8,1.7+r.random()*.7,2.68),M(*r.choice([(240,80,80),(250,210,60),(80,160,240),(110,200,110)])))
        for x,col in ((1.9,(220,70,60)),(2.6,(70,120,200))): c((.4,.3,.4),(x,1.3,3.45),M(*col)); c((.46,.05,.46),(x,1.47,3.45),M(60,60,68))
        for q_ in range(8): c((.16,.16,.16),(-1.8+r.random()*.6,1.22+r.random()*.08,3.45),M(*r.choice([(236,70,60),(250,160,40),(150,200,60)])))
        c((.62,.62,.08),(3.3,2.9,4.0),M(250,250,245),.15); c((.04,.22,.03),(3.3,2.99,3.94),M(30,30,40)); c((.17,.04,.03),(3.37,2.9,3.94),M(30,30,40))
        return np.concatenate(o)
    def shop():
        o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(21)
        for i in range(-12,13):
            for j in range(-12,8): c((.62,.2,.62),(i*.62,-.095,j*.62),M(196,186,170)*r.uniform(.92,1.06))
        c((15,8,.3),(0,4,4.6),M(96,70,120))
        for y_ in (.55,1.45,2.35,3.25):
            for sx_ in (-3.4,0,3.4):
                c((3.0,.09,.6),(sx_,y_,4.15),M(150,104,66))
                x=sx_-1.35
                while x<sx_+1.35:
                    w=r.uniform(.16,.34); h=r.uniform(.3,.66); col=M(*r.choice([(236,80,80),(250,190,50),(80,170,230),(120,200,100),(240,120,190),(250,250,240)]))
                    c((w,h,.3),(x+w/2,y_+.05+h/2,4.15),col); c((w*.7,h*.25,.02),(x+w/2,y_+.05+h*.5,3.99),M(252,252,248)); x+=w+.05
        for i in range(-12,13): c((.6,.4,.12),(i*.6,4.3,3.7),M(232,70,80) if i%2 else M(250,244,232))
        for x in (-3,0,3): c((.06,1.0,.06),(x,5.0,1.6),M(60,50,60)); c((.55,.24,.55),(x,4.4,1.6),M(255,226,150),.8)
        for x in (-3.3,3.3): c((1.6,.95,.8),(x,.47,1.5),M(160,108,70)); c((1.75,.09,.95),(x,.99,1.5),M(226,216,204))
        c((.5,.34,.4),(-3.3,1.2,1.4),M(60,64,76)); c((.34,.2,.02),(-3.3,1.26,1.18),M(120,255,170),.6)
        for q_ in range(14): c((.2,.2,.2),(3.3+r.uniform(-.6,.6),1.14+r.random()*.12,1.5+r.uniform(-.25,.25)),M(*r.choice([(236,70,60),(250,160,40),(150,200,60)])))
        return np.concatenate(o)
    def bedroom():
        o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(33)
        for i in range(-16,17): c((.5,.2,14),(i*.51,-.095,0),M(150,104,74)*r.uniform(.85,1.1))
        c((15,8,.3),(0,4,3.6),M(86,96,150))
        for i in range(-12,13):
            for j in range(9): c((.09,.09,.02),(i*.62+(j%2)*.31,.9+j*.5,3.43),M(150,160,214))
        c((1.7,1.5,.1),(-2.0,2.6,3.4),M(230,232,240)); c((1.5,1.3,.08),(-2.0,2.6,3.35),M(16,22,58),.6); c((.34,.34,.05),(-1.6,2.95,3.3),M(255,244,190),1)
        for q_ in range(16): c((.035,.035,.03),(-2.65+r.random()*1.3,2.05+r.random()*1.1,3.29),M(255,255,255),1)
        c((3.0,.36,1.25),(0,.3,0),M(130,88,60)); c((2.9,.18,1.15),(0,.58,0),M(244,244,250)); c((.2,1.3,1.3),(1.55,.65,0),M(130,88,60)); c((.55,.2,.8),(1.05,.72,0),M(250,250,255))
        c((.7,.7,.6),(2.5,.35,.6),M(120,80,56)); c((.1,.35,.1),(2.5,.88,.6),M(90,80,80)); c((.5,.36,.5),(2.5,1.22,.6),M(255,214,140),.95)
        c((3.4,.03,1.6),(-.2,.02,-1.2),M(180,70,96)); c((2.8,.04,1.2),(-.2,.025,-1.2),M(232,196,150))
        return np.concatenate(o)
    def L(sc,top,low,amb,fog): return dict(sun=(-.4,.75,-.55),sc=sc,top=top,low=low,amb=amb,fog=fog,aur=0,stars=0)
    g['script'].SETS=dict(
        kitchen=(kitchen(),L((.9,.84,.74),(.3,.55,.9),(.8,.9,1),(.58,.55,.58),(.8,.75,.7))),
        shop=(shop(),L((.9,.82,.7),(.25,.2,.35),(.5,.35,.5),(.58,.52,.6),(.5,.35,.5))),
        bedroom=(bedroom(),L((.55,.6,.95),(.02,.03,.12),(.1,.14,.3),(.56,.56,.78),(.08,.1,.22))))
    def street():
        o=[]; c=lambda s,p,col,e=0:F.cube(o,s,p,col,e); r=random.Random(5)
        def tri(a,b,d,col):
            a,b,d=(np.array(v,np.float32) for v in (a,b,d)); n=np.cross(b-a,d-a); n/=np.linalg.norm(n)
            if n[1]<0: n=-n
            o.append(np.array([np.concatenate([p,n,col,[0]]) for p in (a,b,d)],np.float32))
        c((60,.2,26),(0,-.094,-13.1),M(82,86,96))
        for _ in range(2600):   # asphalt grain
            c((r.uniform(.03,.08),.006,r.uniform(.03,.08)),(r.uniform(-13,13),.008,r.uniform(-9,-.1)),M(82,86,96)*r.uniform(.72,1.38))
        for i in range(-10,11): c((1.0,.012,.12),(i*2.1,.014,-3.4),M(244,206,70))
        c((60,.2,.18),(0,-.06,-.05),M(150,148,146))
        for i in range(-24,25):
            for j in range(2): c((.97,.2,.97),(i,-.08,.55+j),M(204,198,188)*r.uniform(.93,1.05))
        c((60,.2,14),(0,-.092,9),M(84,142,54))
        for _ in range(3200):   # grass blades
            h=r.uniform(.04,.14); c((.022,h,.022),(r.uniform(-12,12),h/2,r.triangular(2.1,8.0,2.1)),M(84,142,54)*r.uniform(.75,1.65))
        for hx,wall,roof in ((-8.6,(206,120,96),(86,62,66)),(-2.2,(152,188,152),(92,96,112)),(4.4,(226,204,160),(150,72,60)),(10.8,(132,168,196),(70,72,86))):
            base=M(*wall); front=8.6
            c((5.0,3.0,1.6),(hx,1.5,front+.85),base*.93)
            for row in range(14): c((5.04,.17,.08),(hx,.13+row*.215,front),base*(1.06 if row%2 else .96))
            for k_ in range(9):
                w=5.7*(1-k_/9.5); c((w,.2,1.9),(hx,3.08+k_*.18,front+.75),M(*roof)*(1.05 if k_%2 else .92))
            for wx in (-1.45,1.45):
                c((1.1,1.1,.1),(hx+wx,1.75,front-.08),M(248,246,240)); c((.9,.9,.08),(hx+wx,1.75,front-.13),M(118,178,228),.25)
                c((.05,.9,.08),(hx+wx,1.75,front-.17),M(248,246,240)); c((.9,.05,.08),(hx+wx,1.75,front-.17),M(248,246,240))
                c((1.1,.18,.24),(hx+wx,1.05,front-.14),M(130,84,50))
                for f_ in range(14): c((.1,.1,.1),(hx+wx-.48+r.random()*.96,1.18+r.random()*.1,front-.2),M(*r.choice([(240,90,130),(250,220,80),(190,120,240),(250,250,250)])),.12)
            c((1.05,1.95,.08),(hx,.97,front-.07),M(248,246,240)); c((.85,1.8,.08),(hx,.9,front-.12),M(128,76,44))
            for pl in range(4): c((.02,1.8,.01),(hx-.3+pl*.2,.9,front-.165),M(96,56,32))
            c((.09,.09,.08),(hx+.27,.9,front-.19),M(255,205,70),.4)
        for tx,tz,h in [(r.uniform(-16,16),r.uniform(11.5,15),r.uniform(4.6,7.2)) for _ in range(26)]+[(-5.4,7.2,3.8),(1.1,7.6,4.2),(7.7,7.0,3.6)]:   # pines
            c((.28,1.0,.28),(tx,.5,tz),M(104,74,48))
            for tier in range(4):
                y0=.7+tier*h*.17; rad=(1.25-.22*tier)*h/5; top=(tx,y0+h*.3,tz); col=M(40,104,66)*r.uniform(.85,1.2)
                pts=[(tx+math.cos(a)*rad,y0,tz+math.sin(a)*rad) for a in np.linspace(0,6.283,10)]
                for i in range(9): tri(pts[i],pts[i+1],top,col*r.uniform(.93,1.08))
        for x in range(-30,31): c((.09,.55,.07),(x*.34,.28,6.4),M(246,242,232))
        c((20.4,.07,.04),(0,.4,6.44),M(246,242,232))
        for x in (-7,-3.4,3.0,6.2):
            for _ in range(26): s_=r.uniform(.18,.34); c((s_,s_,s_),(x+r.uniform(-.55,.55),r.uniform(.1,.48),5.9+r.uniform(-.2,.2)),M(56,128,56)*r.uniform(.8,1.35))
        c((.14,4.6,.14),(-4.0,2.3,1.9),M(120,126,140)); c((.9,.1,.12),(-3.6,4.55,1.9),M(120,126,140)); c((.34,.14,.22),(-3.2,4.48,1.9),M(255,240,190),.6)
        c((.1,.8,.1),(3.2,.4,1.9),M(130,90,60)); c((.55,.34,.36),(3.2,.95,1.9),M(196,62,62)); c((.04,.26,.06),(3.5,1.14,1.9),M(250,200,60))
        for cx,cy in ((-11,9.5),(-1.5,11),(9,8.8),(17,10.5)):   # clouds
            for _ in range(9): c((r.uniform(1.0,2.2),r.uniform(.6,1.0),.6),(cx+r.uniform(-1.8,1.8),cy+r.uniform(-.3,.4),22),M(250,252,255),.55)
        for bx,bz,col in ((-6.6,1.5,(232,70,70)),(7.6,1.5,(70,150,230))):   # parked cars
            c((2.3,.55,.9),(bx,.62,bz),M(*col)); c((1.25,.48,.86),(bx-.15,1.12,bz),M(*col)*1.08); c((1.0,.34,.02),(bx-.15,1.14,bz-.44),M(170,220,255),.3)
            for wx in (-.75,.75): c((.46,.46,.2),(bx+wx,.3,bz-.42),M(28,28,34)); c((.2,.2,.05),(bx+wx,.3,bz-.53),M(200,205,212))
            c((.14,.14,.05),(bx+1.12,.68,bz-.46),M(255,240,170),.8)
        c((.3,.55,.3),(-1.7,.3,1.8),M(222,60,50)); c((.38,.1,.38),(-1.7,.62,1.8),M(240,90,70)); c((.5,.14,.16),(-1.7,.36,1.8),M(222,60,50))
        for bx in (5.0,):   # bench
            for q_ in range(3): c((1.6,.08,.14),(bx,.5,1.55+q_*.17),M(170,112,66)); c((1.6,.14,.06),(bx,.8+q_*.17,2.02),M(170,112,66))
            for wx in (-.7,.7): c((.09,.5,.45),(bx+wx,.25,1.72),M(60,60,70))
        for _ in range(130):   # pavement flowers and leaves
            c((.07,.012,.05),(r.uniform(-10,10),.03,r.uniform(.1,1.9)),M(*r.choice([(220,160,60),(190,110,50),(150,170,70)])))
        for y_,z_ in ((5.2,10),(5.7,10.4)): c((40,.02,.02),(0,y_,z_),M(30,30,36))
        return np.concatenate(o)
    g['YARD']=street()
    def camera(kind,p,v):
        x,y,z,s=p; e=g['sm'](v); q=1-(1-min(1,v*3.5))**3
        if kind=='crane': return (x-1.4+1.4*e,4.4-2.6*q,z-7.6+1.2*e),(x,1.05,z),1700
        if kind=='push': return (x+.9-.9*e,1.55,z-5.8+1.7*e),(x,1.38*s+y,z),1800
        if kind=='wide': return (x-1.3+1.1*e,2.0,z-6.8+1.0*e),(x,1.35,z),1750
        if kind=='group': return (x+1.2-1.2*e,2.1,z-9.0+1.2*e),(x+.35,1.4,z),1780
        if kind=='bed': return (x+1.25-.5*e,3.3-.4*e,z-3.5+.5*e),(x+.95,.95,z+.25),1650+250*e
        if kind=='two': return (x-.6+.6*e,2.1,z-7.0+.9*e),(x,1.3,z),1800
        if kind=='face': return (x+.35-.5*e,1.82*s+y,z-2.5+.35*e),(x,1.5*s+y,z),1850
        if kind=='close': return (x+.5-.9*e,1.8*s+y,z-3.5+.55*e),(x,1.6*s+y,z),1850
        if kind=='low': return (x+1.1-1.7*e,.5,z-4.0+.8*e),(x,1.3*s+y,z),1600
        if kind=='side': return (x+3.4-1.2*e,1.7,z-3.6+.6*e),(x,1.25*s+y,z),1700
        return (x+.3,1.75*s+y,z-4.4),(x,1.55*s+y,z),1400+800*q+200*e
    g['script'].camera=camera
    def life(c,u,t,pos):   # flapping birds and a cat on the fence side
        for i in range(3):
            bx=((t*(.55+i*.12)+i*4.3)%16)-8; by=4.3+i*.45+math.sin(t*2+i)*.1; fl=math.sin(t*11+i*2)*.11
            c((.14,.07,.09),(bx,by,6.0),rgb(40,40,52))
            for d in (-1,1): c((.18,.035,.09),(bx+d*.15,by+fl,6.0),rgb(62,62,78))
        cx=((t*.7)%13)-6.5; z=1.75; o=rgb(240,156,60)
        c((.46,.2,.18),(cx,.28,z),o); c((.2,.2,.2),(cx+.3,.42,z),o); c((.06,.08,.05),(cx+.26,.55,z),o); c((.06,.08,.05),(cx+.36,.55,z),o)
        c((.06,.3,.06),(cx-.26,.45+math.sin(t*4)*.03,z),o)
        for i,d in enumerate((-.16,-.05,.09,.18)): c((.06,.18,.06),(cx+d+math.sin(t*9+i*1.6)*.04,.09,z),o*.85)
    def coins(c,u,t,pos):
        life(c,u,t,pos)
        if u<.12: return
        ax,ay,az,as_=pos['toby']; bx,by,bz,bs=pos['dad']
        for i in range(14):
            p=(t*1.3+i/14)%1
            if u>.9 and p<.5: continue
            x=ax+(bx-ax)*p; y=1.1+(1.45-1.1)*p+math.sin(p*math.pi)*(.9+(i%5)*.12); w=abs(math.cos(t*9+i))*.2+.05
            c((w,.23,.05),(x,y,az-.3),rgb(255,206,50),.55)
    def hearts(c,u,t,pos):
        life(c,u,t,pos)
        x0=(pos['dad'][0]+pos['toby'][0])/2
        for i in range(7):
            p=(t*.45+i/7)%1; hx=x0+math.sin(i*2.4+t)*(.35+i%3*.3); hy=1.9+p*1.5; k_=.03+.016*math.sin(p*math.pi); col=rgb(255,80,120)
            for gx,gy in ((-2,1),(-1,2),(-1,1),(1,2),(1,1),(2,1),(-2,0),(-1,0),(0,0),(1,0),(2,0),(0,1),(-1,-1),(0,-1),(1,-1),(0,-2)):
                c((k_,k_,.03),(hx+gx*k_,hy+gy*k_,-.55),col,.5)
    def book(c,u,t,pos):
        x,y,z,s_=pos['dad']
        c((.62,.42,.05),(x,1.36,z-.62),rgb(196,60,66)); c((.26,.34,.02),(x-.14,1.37,z-.66),rgb(252,248,232),.25); c((.26,.34,.02),(x+.14,1.37,z-.66),rgb(252,248,232),.25)
    def money(values,extra=None):
        def over(surf,sec,u):
            sh=over.sh; q=max(i for i in range(len(sh['cuts'])) if sh['cuts'][i][0]<=u+1e-9); u0,kind,tg=sh['cuts'][q]; u1=sh['cuts'][q+1][0] if q+1<len(sh['cuts']) else 1
            P={}
            for n,keys in sh['act'].items():
                x,z,y,_,_,_=g['state'](keys,u); P[n]=(x,y,z,F.CAST[n]['s'])
            eye,at,foc=g['camera'](kind,P[tg] if isinstance(tg,str) else tg,(u-u0)/max(.01,u1-u0))
            eye,at=np.array(eye,float),np.array(at,float); nz=lambda a:a/np.linalg.norm(a)
            fw=nz(at-eye); rt=nz(np.cross((0,1,0),fw)); up=np.cross(fw,rt); cr=cairo.Context(surf); cr.select_font_face("Poppins",0,1)
            for n,fn in values.items():
                x,y,z,s=P[n]; d=(np.array((x+1.15*s,1.3,z),float) if sh['act'][n][0]['pose']=='bed' else np.array((x,y+1.2*s,z-.24*s),float))-eye; zc=d@fw
                if zc<.5: continue
                sx=540+foc*(d@rt)/zc; sy=g['H']*.46-foc*(d@up)/zc
                txt=f"{int(fn(u)):,}"; unit=foc*.36*s/zc; size=unit*.55
                size=min(size,unit*2.1/max(1,len(txt))*.95+unit*.1); cr.set_font_size(size); e=cr.text_extents(txt); w,h=max(e[2]+size*.55,unit*.95),size*1.3
                rad=h*.28
                cr.new_sub_path()
                for cx,cy,a0 in ((sx+w/2-rad,sy-h/2+rad,-1.5708),(sx+w/2-rad,sy+h/2-rad,0),(sx-w/2+rad,sy+h/2-rad,1.5708),(sx-w/2+rad,sy-h/2+rad,3.1416)): cr.arc(cx,cy,rad,a0,a0+1.5708)
                cr.close_path(); cr.set_source_rgb(.03,.13,.12); cr.fill_preserve()
                col=(.36,1,.72) if fn(u)>0 else (1,.36,.36); cr.set_source_rgb(*col); cr.set_line_width(max(3,size*.08)); cr.stroke()
                cr.move_to(sx-e[2]/2-e[0],sy-e[3]/2-e[1]); cr.show_text(txt)
                if fn(u)>fn(max(0,u-.14))+.5:
                    for j in (0,1,2):
                        p=(sec*1.8+j/3)%1; cr.set_font_size(size*.8); px,py=sx+w*.55*(j-1.3),sy-p*unit*1.3
                        cr.move_to(px,py); cr.text_path("+"); cr.set_line_join(1); cr.set_source_rgba(0,0,0,1-p); cr.set_line_width(size*.14); cr.stroke_preserve(); cr.set_source_rgba(.36,1,.62,1-p); cr.fill()
                if fn(u)<fn(max(0,u-.14)):
                    for j in (0,1):
                        p=(sec*1.6+j*.5)%1; cr.set_font_size(size*.8); px,py=sx+(w*.55)*(1 if j else -1.25),sy-p*unit*1.3
                        cr.move_to(px,py); cr.text_path("-1"); cr.set_line_join(1); cr.set_source_rgba(0,0,0,1-p); cr.set_line_width(size*.14); cr.stroke_preserve(); cr.set_source_rgba(1,.36,.36,1-p); cr.fill()
            surf.flush()
        return over
    def shot(who,line,cuts,act,values,place='yard',**kw):
        if place=='yard' and 'props' not in kw: kw['props']=life
        d=S(who,line,cuts,act,None,set=place,hold=kw.pop('hold',.12),**kw); o=money(values); o.sh=d; d['over']=o; return d
    fixed=lambda v:lambda u:v
    drop=lambda a,b:lambda u:a+(b-a)*min(1,u*1.15)
    night=dict(dad=fixed(0))
    D0=dict(dad=fixed(0))
    words=lambda start,n:(lambda u:start-min(n,int(u*(n+.6))))
    SH=[
     # hook
     shot('n',"My dad spent every word he had. I just found out why.",[(0,'face','dad'),(.55,'crane','dad')],
        dict(dad=still(0,0,'idle','sad')),D0,fx=[(0,'boom')]),
     shot('n',"In my town, every word costs one dollar.",[(0,'wide','dad'),(.55,'push','dad')],
        dict(dad=still(0,0,'idle','sad'),mum=[k(0,-3.6,.5,'walk','happy'),k(.6,-1.6,.5,'wave','happy'),k(1,-1.6,.5,'wave','happy')],
             gran=[k(0,3.6,.6,'walk','happy'),k(.6,1.6,.6,'idle','happy'),k(1,1.6,.6,'idle','happy')]),dict(dad=fixed(0),mum=fixed(40),gran=fixed(9000)),fx=[(.1,'ding')]),
     shot('mum',"Morning!",[(0,'close','mum')],dict(mum=still(0,0,'wave','happy')),dict(mum=lambda u:40 if u<.4 else 39),fx=[(.4,'cash')]),
     shot('n',"Dad has not finished a sentence since March.",[(0,'low','dad'),(.6,'face','dad')],dict(dad=still(0,0,'point','sad')),D0,fx=[(.6,'thud')]),
     shot('n',"So at dinner, we just point.",[(0,'wide','dad'),(.55,'side','dad')],
        dict(dad=still(0,.4,'point','angry'),mum=still(-1.5,.3,'point','scared'),toby=still(1.4,.1,'point','happy')),dict(dad=fixed(0),mum=fixed(39),toby=fixed(3)),place='kitchen',fx=[(.1,'boing')]),
     shot('n',"Only rich people never shut up.",[(0,'push','rich'),(.5,'low','rich')],dict(rich=[k(0,-2.8,0,'walk','smug'),k(.6,0,0,'talk','smug'),k(1,0,0,'talk','smug')]),
        dict(rich=drop(2000000,1999994)),place='shop',fx=[(0,'ding')]),
     shot('rich',"Lovely weather. Truly, lovely, lovely weather.",[(0,'close','rich'),(.5,'wide','rich')],
        dict(rich=still(0,0,'talk','happy'),dad=still(-1.7,.6,'idle','angry')),dict(rich=drop(1999994,1999987),dad=fixed(0)),place='shop',fx=[(.2,'cash'),(.55,'cash')]),
     shot('gran',"Now, let me tell you about my childhood.",[(0,'wide','gran'),(.5,'crash','gran')],
        dict(gran=still(0,0,'talk','happy'),toby=[k(0,-3.5,0,'run','scared'),k(.8,-1.3,0,'idle','scared'),k(1,-1.3,0,'idle','scared')]),dict(gran=drop(9000,8992),toby=fixed(3)),fx=[(.5,'boing')]),
     shot('toby',"Grandma, stop! That's my inheritance!",[(0,'crash','toby'),(.55,'face','toby')],dict(toby=still(0,0,'reach','scared'),gran=still(1.5,.4,'talk','happy')),dict(toby=lambda u:3 if u<.2 else (2 if u<.5 else 1),gran=drop(8992,7400)),fx=[(.2,'cash'),(.5,'cash')]),
     shot('n',"Then she started talking in her sleep.",[(0,'bed','gran')],dict(gran=still(-1.0,0,'bed','happy'),toby=still(-.55,1.15,'idle','scared',yaw=.35)),
        dict(gran=drop(7400,4100),toby=fixed(1)),place='bedroom',fx=[(0,'riser'),(.6,'cash')]),
     shot('n',"So I charged her rent for listening. I got rich.",[(0,'push','toby'),(.55,'low','toby')],
        dict(toby=[k(0,-.7,0,'point','happy'),k(.55,-.7,0,'cheer','happy'),k(1,-.7,0,'cheer','happy')],gran=still(1.0,.2,'idle','scared')),dict(toby=drop(1,6400),gran=drop(4100,1000)),fx=[(.1,'cash'),(.4,'cash'),(.7,'cash')]),
     # the reason
     shot('n',"Then Mom told me why Dad has nothing.",[(0,'side','toby'),(.5,'face','toby')],
        dict(toby=still(0,0,'idle','scared'),mum=[k(0,2.8,.2,'walk','sad'),k(.6,1.3,.2,'idle','sad'),k(1,1.3,.2,'idle','sad')]),dict(toby=fixed(6400),mum=fixed(38)),place='kitchen'),
     shot('mum',"In March, you got really sick.",[(0,'face','mum')],dict(mum=still(0,0,'talk','sad')),dict(mum=words(38,6)),place='kitchen',hold=.45),
     shot('mum',"He read to you every night, until you woke up.",[(0,'bed','toby'),(.55,'push','dad')],
        dict(toby=still(-.7,0,'bed','sad'),dad=still(.1,1.05,'read','sad')),dict(dad=drop(5000,0)),place='bedroom',props=book,hold=1.1,fx=[(.85,'thud')]),
     # payoff
     shot('n',"So I gave him everything.",[(0,'two',(0,0,0,1)),(.62,'push','dad')],dict(toby=still(-1.2,0,'give','happy',yaw=-1.0),dad=still(1.1,0,'idle','scared',yaw=.6)),
        dict(toby=drop(6400,0),dad=lambda u:6400*min(1,u*1.15)),props=coins,hold=.9,fx=[(.1,'riser'),(.6,'ding')]),
     shot('dad',"I... love... you... kid.",[(0,'face','dad')],dict(dad=still(0,0,'talk','happy')),dict(dad=words(6400,4)),rate=.78,hold=.6),
     shot('n',"I couldn't say it back. I had zero.",[(0,'close','toby')],dict(toby=still(0,0,'idle','sad')),dict(toby=fixed(0)),hold=.4),
     shot('n',"Good thing hugs are still free.",[(0,'wide','dad'),(.45,'push','dad')],
        dict(toby=[k(0,-1.5,0,'run','happy'),k(.4,-.42,0,'hug','happy',yaw=-1.15),k(1,-.42,0,'hug','happy',yaw=-1.15)],dad=still(.34,0,'hug','happy',yaw=1.15)),
        dict(toby=fixed(0),dad=fixed(6396)),props=hearts,hold=1.2,fx=[(.4,'ding')]),
     shot('n',"Who would you spend your words on?",[(0,'group','dad')],dict(dad=still(0,0,'wave','happy'),mum=still(-1.3,.3,'wave','happy'),toby=still(1.0,0,'cheer','happy'),gran=still(2.0,.5,'idle','happy')),
        dict(dad=fixed(6396),mum=fixed(20),toby=fixed(0),gran=fixed(1000)),hold=1.0),
    ]
def grade(buf,seed):
    a=buf[...,:3].astype(np.int16); m=(a.sum(axis=2,keepdims=True)//3); buf[...,:3]=np.clip(m+(a-m)*9//8,0,255).astype(np.uint8)
def captions(surf,sh,sec,seg):
    line,a0,a1=seg[0]
    for l,x,y in seg:
        if sec>=float(x): line,a0,a1=l,x,y
    a0,a1=float(a0),float(a1); ws=str(line).split(); tot=sum(len(w)+2 for w in ws); acc=0; pick=ws[-1]; start=a0
    for w in ws:
        if max(0,sec-a0)/(a1-a0)*tot<=acc+len(w)+2: pick=w; start=a0+acc/tot*(a1-a0); break
        acc+=len(w)+2
    txt=pick.strip('.,!?').lower() or pick
    c=cairo.Context(surf); c.select_font_face("Poppins",0,1); size=122*(1+.16*max(0,1-(sec-start)/.1)); c.set_font_size(size); e=c.text_extents(txt)
    c.set_line_join(1); c.move_to(540-e[2]/2-e[0],1520); c.text_path(txt); c.set_source_rgb(0,0,0); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(1,1,1); c.fill(); surf.flush()
