from secund import *
def tronco(s,hw=140,nw=36,y0=100,tipo='camiseta',num=None,tono=.5,musc=False,caida=1.0,cuello_='v',base=520):
    """busto de frente bajo una cabeza en (0,0)"""
    sh=y0+92
    n=poly([(-nw,y0-30),(nw,y0-30),(nw*1.02,sh-26),(nw*1.5,sh),(0,sh+60),(-nw*1.5,sh),(-nw*1.02,sh-26)]); s.fill(n)
    with s.clip(n): s.hatch(poly([(-nw*1.4,y0-30),(nw*1.4,y0-30),(nw*1.2,y0+44),(0,y0+58),(-nw*1.1,y0+36)]),-68,6,2.8,.95,.15,.4)
    s.contour(n,6)
    t=1.35 if musc else 1.0
    P=[(-nw*1.25,sh-22,1),(-hw*.55,sh-4*t),(-hw*.88,sh+18),(-hw*1.06,sh+62),(-hw*1.14,sh+150),(-hw*1.18,base,1),(hw*1.18,base,1),(hw*1.14,sh+150),(hw*1.06,sh+62),(hw*.88,sh+18),(hw*.55,sh-4*t),(nw*1.25,sh-22,1)]
    esc={'v':[(nw*.9,sh+14),(0,sh+62,1),(-nw*.9,sh+14)],'o':[(nw*.95,sh+18),(0,sh+42),(-nw*.95,sh+18)]}[cuello_]
    return poly(P+esc),sh,esc
def pliegues(s,hw,sh,base,col=BK):
    for g_ in(1,-1):
        s.ink([(g_*hw*.74,sh+92),(g_*hw*.70,sh+150),(g_*hw*.71,base)],4.6,.2,.8,col=col); s.ink([(g_*hw*.72,sh+100),(g_*hw*.56,sh+90),(g_*hw*.42,sh+96)],3.2,.7,.05,col=col); s.ink([(g_*hw*.72,sh+126),(g_*hw*.58,sh+122)],3,.7,.05,col=col)
def equip(s,num,hw=140,nw=36,y0=100,tono=.5,libero=False,musc=False,size=120,base=520):
    g,sh,esc=tronco(s,hw,nw,y0,musc=musc,base=base)
    s.fill(g) if libero else s.tone(g,tono)
    with s.clip(g):
        for g_ in(1,-1):
            q=limb([(g_*hw*.98,sh+20),(g_*hw*.66,sh+110),(g_*hw*.66,base)],[24,26,26]); s.fill(q,BK if libero else WH); s.contour(q,3)
        s.hatch(g.difference(affinity.translate(g,-26,-8)),-52,7,2.7,.95,.2,.3)
    s.contour(g,6.6); c=limb([(-nw*1.2,sh-20),*[(p[0],p[1]) for p in esc[::-1]],(nw*1.2,sh-20)],[10,13,13,13,10]); s.fill(c,BK if libero else WH); s.contour(c,3.6)
    pliegues(s,hw,sh,base)
    if num: s.text(num,0,sh+92+size*.86,size,'Anton-Regular',WH,out=6,outcol=BK)
def b_claudia(s,**k):
    Cl.atras34(s,20)
    n=limb([(4,80),(6,150),(8,196)],[62,60,84]); s.fill(n); s.contour(n,6)
    P=[(-34,166),(-86,182),(-124,212),(-138,280),(-142,520,1),(160,520,1),(154,280),(138,212),(98,182),(46,166)]
    g=poly(P); s.fill(g); 
    with s.clip(g): s.hatch(g.difference(affinity.translate(g,-24,-10)),-52,7,2.6,.95,.15,.3)
    s.contour(g,6.4)
    for g_ in(1,-1): s.ink([(6+g_*24,236),(6+g_*62,226),(6+g_*102,232)],3.6,.5,.05)
    s.ink([(-104,330),(-112,420),(-112,520)],4,.1,.7); s.ink([(118,330),(128,420),(130,520)],4,.1,.7)
    # escote palabra de honor discreto
    t=poly([(-112,344),(-50,330),(6,338),(62,330),(122,344),(132,530,1),(-118,530,1)]); s.fill(t); s.tone(t,.1); s.contour(t,6); s.ink([(-104,362),(6,354),(114,362)],2.6,.3,.3); s.ink([(-60,400),(-40,440)],3,.5,.05); s.ink([(80,396),(62,446)],3,.5,.05)
    # colgante de concha
    s.ink([(-40,196),(-20,262),(4,286)],3.4,.7,.7); s.ink([(52,196),(32,262),(8,286)],3.4,.7,.7)
    c=s.shape([(6,282),(22,290),(26,308),(16,322),(6,326),(-4,322),(-14,308),(-10,290)],WH,4.4)
    for x in(-6,0,6,12,18): s.ink([(6,286),(x*1.15-1,318)],2.2,.5,.3)
    # pañuelo anudado
    q=poly([(44,176),(78,206),(104,262),(98,322),(84,356,1),(64,318),(44,336,1),(40,276),(30,212)]); s.fill(q); s.tone(q,.08); s.ink([(46,196),(66,246),(66,316)],3,.3,.1); s.ink([(56,196),(84,250),(84,330)],3,.3,.1); s.contour(q,5.4)
    q=poly([(-58,116),(-20,140),(20,144),(62,122),(70,156),(56,190),(20,204),(-20,202),(-52,186),(-64,152)]); s.tone(q,.4)
    with s.clip(q):
        for x,y,r in((-34,150,10),(-10,176,13),(18,162,9),(42,178,12),(50,146,8),(-44,178,8),(2,150,6)):
            for a in range(5): s.dot(x+r*.62*math.cos(a*1.257),y+r*.62*math.sin(a*1.257),r*.5,WH)
            s.dot(x,y,r*.3,BK)
        s.ink([(-56,140),(0,172),(60,146)],3,.2,.2); s.ink([(-50,176),(0,192),(54,172)],3,.2,.2)
    s.contour(q,5.8)
    q=s.shape([(26,176),(48,168),(62,184),(52,204),(30,202)],WH,5); s.tone(q,.4); s.contour(q,5)
    Cl.cara34(s,**k); Cl.delante34(s,20)
def b_pablo(s,**k):
    g,sh,esc=tronco(s,196,52,116,cuello_='o',musc=True); s.fill(g)
    with s.clip(g): s.hatch(g.difference(affinity.translate(g,-30,-10)),-52,7.4,2.7,.95,.15,.3)
    s.contour(g,6.8); c=limb([(-64,sh-20),(-50,sh+16),(0,sh+42),(50,sh+16),(64,sh-20)],[9,12,12,12,9]); s.fill(c); s.contour(c,3.6); pliegues(s,196,sh,520)
    s.ink([(-54,sh-30),(-44,sh+30),(-14,sh+100),(0,sh+122)],7,.9,.9); s.ink([(54,sh-30),(44,sh+30),(14,sh+100),(0,sh+122)],7,.9,.9)
    s.ink([(-30,sh+76),(-60,sh+66),(-88,sh+72)],3,.6,.05); s.ink([(40,sh+130),(70,sh+150),(96,sh+146)],3,.6,.05)
    Pa.cabeza34(s,**k)
def b_marta(s,**k): equip(s,'1',122,34,92,libero=True); marta(s,**k)
def b_nuria(s,**k):
    equip(s,'4',134,34,100)
    # chaqueta de capitana sobre los hombros
    for g_ in(1,-1):
        q=poly([(g_*46,160,1),(g_*92,168),(g_*150,186),(g_*196,230),(g_*214,330),(g_*224,530,1),(g_*112,530,1),(g_*104,380),(g_*84,260)]); s.fill(q,BK); s.contour(q,6)
        l=poly([(g_*46,160,1),(g_*74,166),(g_*104,250),(g_*128,360),(g_*134,530,1),(g_*112,530,1),(g_*104,380),(g_*84,260)]); s.fill(l,WH); s.contour(l,4)
        e=poly([(g_*108,170),(g_*160,184),(g_*196,216),(g_*188,236),(g_*150,212),(g_*104,196)]); s.fill(e,WH); s.contour(e,4)
        for i in range(6): x=112+i*15; s.ink([(g_*x,200+i*5),(g_*(x+4),222+i*7)],4,.8,.4,col=WH)
        s.ink([(g_*170,280),(g_*182,380),(g_*186,500)],3.4,.1,.4,col=WH)
    nuria(s,**k)
def b_paula(s,**k): equip(s,'9',136,33,104); paula(s,**k)
def b_javi(s,**k): equip(s,'5',160,40,120); javi(s,**k)
def b_hector(s,**k):
    g=limb([(0,60),(0,170)],[170,210]); s.fill(g); s.hatch(poly([(-100,110),(100,110),(104,176),(0,190),(-104,170)]),-68,6,2.8,.95,.15,.4); s.contour(g,6.4)
    equip(s,'11',268,84,112,musc=True,size=150); hector(s,**k)
def polo(s,hw,nw,y0,tono,silbato=True,crono=False):
    g,sh,esc=tronco(s,hw,nw,y0); s.tone(g,tono) if tono else s.fill(g)
    with s.clip(g): s.hatch(g.difference(affinity.translate(g,-26,-8)),-52,7,2.7,.95,.2,.3)
    s.contour(g,6.6); pliegues(s,hw,sh,520)
    for g_ in(1,-1): s.shape([(g_*nw*1.2,sh-34,1),(g_*nw*1.72,sh+6),(g_*nw*1.0,sh+56,1),(g_*4,sh+64,1),(g_*nw*.8,sh+10)],WH,5)
    s.ink([(0,sh+62),(1,sh+130),(0,520)],3.6,.8,.8)
    if silbato:
        s.ink([(-nw*1.3,sh-10),(-34,sh+80),(-6,sh+128)],3.6,.8,.8); s.ink([(nw*1.3,sh-10),(36,sh+80),(4,sh+128)],3.6,.8,.8)
        if not crono:
            q=melt([Point(-4,sh+150).buffer(20),box(-6,sh+131,34,sh+147)],2); s.fill(q); s.contour(q,5); s.dot(-4,sh+150,7)
        else:
            q=Point(0,sh+158).buffer(28); s.shape(None,geom=box(-6,sh+120,6,sh+134),w=4); s.shape(None,geom=q,w=5.5); s.ink([(0,sh+158),(0,sh+140)],3.4,.9,.5); s.ink([(0,sh+158),(12,sh+164)],3.4,.9,.5)
            for a in range(12): s.ink([(23*math.cos(a*.5236),sh+158+23*math.sin(a*.5236)),(19*math.cos(a*.5236),sh+158+19*math.sin(a*.5236))],2,.9,.9)
def b_rafa(s,**k):
    polo(s,164,46,110,0); 
    with s.at(116,386,1,-14): # libreta de flechas
        s.shape([(-86,-74,1),(70,-74,1),(74,84,1),(-86,84,1)],WH,6)
        for y in range(-62,80,17): s.ink([(-94,y),(-78,y)],4,.9,.9)
        for p in([(-50,40),(-20,-10),(24,-30)],[(-40,-40),(0,20),(40,30)],[(50,60),(10,50),(-30,64)]): s.ink(p,4.4,.4,.9); a=math.atan2(p[2][1]-p[1][1],p[2][0]-p[1][0]); [s.ink([p[2],(p[2][0]-15*math.cos(a+d),p[2][1]-15*math.sin(a+d))],4,.9,.5) for d in(.5,-.5)]
        for x,y in((-60,-54),(50,-56),(-56,66),(56,0)): s.ink([(x-7,y-7),(x+7,y+7)],3.4,.6,.6); s.ink([(x+7,y-7),(x-7,y+7)],3.4,.6,.6)
    rafa(s,**k)
def b_santi(s,**k): polo(s,138,36,132,.62,crono=True); santi(s,**k)
def b_sofia(s,**k):
    g,sh,esc=tronco(s,104,30,88,cuello_='o'); s.fill(g)
    with s.clip(g):
        for y in range(sh+20,540,46): q=box(-200,y,200,y+22); s.fill(q,BK)
        s.hatch(g.difference(affinity.translate(g,-20,-8)),-52,7,2.7,.95,.2,.3)
    s.contour(g,6.4); c=limb([(-40,sh-20),(-28,sh+16),(0,sh+38),(28,sh+16),(40,sh-20)],[9,12,12,12,9]); s.fill(c); s.contour(c,3.6)
    balon(s,0,sh+200,92,(30,10,-10)); 
    for g_ in(1,-1): mano(s,'coge',g_*92,sh+232,g_*-46,1.25,flip=g_>0)
    sofia(s,**k)
