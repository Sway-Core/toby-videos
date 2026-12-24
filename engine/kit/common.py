import math
def both(*f):
    def p(*a):
        for q in f: q(*a)
    return p
def face(c,rgb,x,y,z,t,mood='ok',talk=False,s=1.0):
    "cube face whose front is at z (camera looks towards +z)"
    for sx in (-.3,.3):
        eh=.3 if mood!='happy' else .12
        c((.28*s,eh*s,.05),(x+sx*s,y+.22*s,z),rgb(250,250,250),.35); c((.13*s,min(eh,.15)*s,.05),(x+sx*s,y+.2*s,z-.04),rgb(20,20,25))
        if mood=='angry':
            for i in range(3): c((.13*s,.07*s,.05),(x+sx*s+(i-1)*.11*s,y+.46*s+(i-1)*.05*s*(1 if sx>0 else -1),z-.05),rgb(25,15,15))
    mo=(.08+.22*abs(math.sin(t*11)))*s if talk else .08*s
    c((.55*s,mo,.05),(x,y-.2*s,z-.02),rgb(45,10,15))
    if mood=='happy' and not talk:
        for sx in (-.3,.3): c((.1*s,.14*s,.05),(x+sx*s,y-.14*s,z-.02),rgb(45,10,15))
