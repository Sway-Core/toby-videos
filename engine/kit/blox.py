"""Roblox-shorts style, opt-in: call blox.install(g) after the video's own setup.
Flat decal faces and plain shirts (v_words.py, F.BLOX), punch-in on every cut, brighter colour."""
import math, numpy as np

def grade(buf,seed):
    a=buf[...,:3].astype(np.float32); m=a.mean(axis=2,keepdims=True)
    buf[...,:3]=np.clip((m+(a-m)*1.28-128)*1.05+132,0,255).astype(np.uint8)

def install(g):
    g['F'].BLOX=True
    s=g['script']; s.grade=grade
    base=s.camera
    def camera(kind,p,v):
        eye,at,f=base(kind,p,v)
        return eye,at,f*(1+.16*math.exp(-v*16))
    s.camera=camera
