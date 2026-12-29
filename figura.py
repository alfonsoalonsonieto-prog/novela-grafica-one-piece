from cuerpo import *
import claudia as Cl, pablo as Pa
FEM=[(17,-.03),(38,.02),(56,.075),(60,.15),(49,.27),(50,.38),(44,.52),(37,.68),(41,.82),(51,.97),(53,1.06)]
MAS=[(24,-.05),(52,.0),(84,.05),(92,.14),(74,.29),(76,.42),(68,.60),(60,.80),(61,1.0),(63,1.12)]
class Torso:
    """tronco paramétrico: columna N->P con hombros y caderas orientables"""
    def __init__(t,N,P,sd=(1,0),hd=(1,0),bend=0,perfil=FEM,k=1,lejos=(1,1)):
        t.N,t.P=V(*N),V(*P); t.s=V(*sd)/np.hypot(*sd); t.h=V(*hd)/np.hypot(*hd); d=t.P-t.N; t.C=(t.N+t.P)/2+V(-d[1],d[0])/np.hypot(*d)*bend; t.pf=perfil; t.k=k; t.l=lejos; t.L=np.hypot(*d)
    def sp(t,v): return (1-v)**2*t.N+2*v*(1-v)*t.C+v*v*t.P if 0<=v<=1 else (t.N+(t.C-t.N)*2*v if v<0 else t.P+(t.P-t.C)*2*(v-1))
    def pt(t,x,v):
        d=t.s*(1-min(1,max(0,v)))+t.h*min(1,max(0,v)); d=d/np.hypot(*d); return tuple(t.sp(v)+d*x*t.k*(t.l[0] if x<0 else t.l[1]))
    def geom(t,v1=None):
        pf=t.pf if v1 is None else [p for p in t.pf if p[1]<=v1]
        return poly([(*t.pt(-x,v),) for x,v in pf]+[(*t.pt(0,pf[-1][1]+.02),)]+[(*t.pt(x,v),) for x,v in pf[::-1]]+[(*t.pt(0,pf[0][1]+.03),)])
    def matriz(t,v):
        """aplica el marco del pecho en la altura v"""
        o=t.sp(v); d=t.s*(1-v)+t.h*v; return o[0],o[1],math.degrees(math.atan2(d[1],d[0]))
def dorsal(s,t,n,v=.46,size=62,x=0,font='Anton-Regular',sx=1):
    X,Y,a=t.matriz(v); q=t.pt(x,v)
    with s.at(q[0],q[1],1,a):
        s.c.save(); s.c.scale(sx,1); s.text(n,0,size*.36,size,font,WH,out=4.6,outcol=BK); s.c.restore()
def camiseta(s,t,mangas=(),tono=.5,num=None,vnum=.46,size=62,franja=True,cuello=True,w=6.4,liso=None,xn=0,sx=1,texto=None):
    """mangas: lista de geometrías que se funden con el tronco"""
    T=t.geom(); G=melt([T]+[m for m in mangas],3) if mangas else T
    s.tone(G,tono) if liso is None else s.fill(G,liso)
    with s.clip(G):
        if franja:
            for sg in(1,-1):
                p=limb([t.pt(sg*(t.pf[4][0]-2),t.pf[4][1]),t.pt(sg*(t.pf[-3][0]+2),.68),t.pt(sg*(t.pf[-1][0]+1),1.14)],[8*t.k,17*t.k,15*t.k]); s.fill(p); s.contour(p,2.8)
        sh=G.difference(affinity.translate(G,-14*t.k*s.flipd,-4)); s.hatch(sh,-52,6.5,2.5,.95,.2,.3)
    if num: dorsal(s,t,num,vnum,size,xn,sx=sx)
    if texto:
        X,Y,a=t.matriz(.2); q=t.pt(xn,.2)
        with s.at(q[0],q[1],1,a): s.text(texto,0,5,11.5*t.k,'Anton-Regular',WH,out=1.6,outcol=BK,track=.8)
    s.contour(G,w)
    if cuello:
        c=limb([t.pt(-t.pf[0][0]-1,-.035),t.pt(-9*t.k,.045),t.pt(0,.075),t.pt(9*t.k,.045),t.pt(t.pf[0][0]+1,-.035)],[6*t.k,8*t.k,8*t.k,8*t.k,6*t.k]); s.fill(c); s.contour(c,3)
    return G
def manga(S,E,k,largo=.5,w=(40,46,46)):
    a=mid(S,E,-.12); return limb([a,mid(S,E,largo*.5),mid(S,E,largo)],[x*k for x in w])
def puno(s,S,E,k,largo=.5,w=46):
    """ribete blanco de la manga"""
    p=limb([mid(S,E,largo-.11),mid(S,E,largo)],[w*k+.5,w*k+.5]); s.fill(p); s.contour(p,3)
def cuello(s,H,N,w=(34,40),musc=False):
    g=limb([H,mid(H,N,.5),N],[w[0],w[0],w[1]]); s.fill(g)
    with s.clip(g): s.hatch(poly([(H[0]-w[0],H[1]-8),(H[0]+w[0],H[1]-8),(H[0]+w[0],mid(H,N,.62)[1]),(H[0]-w[0]*.6,mid(H,N,.4)[1])]),-70,4.6,2.6,.95,.15,.4)
    s.contour(g,5.6); return g
def pantalon(s,t,Hl,Kl,Hr,Kr,k=1,largo=.36,w=(70,74),negro=True,holgado=1.0,franja=True):
    pel=poly([t.pt(-t.pf[-2][0]-1,.90),t.pt(t.pf[-2][0]+1,.90),t.pt(t.pf[-1][0]+4,1.12),t.pt(0,1.30),t.pt(-t.pf[-1][0]-4,1.12)])
    a=limb([Hl,mid(Hl,Kl,largo*.5),mid(Hl,Kl,largo)],[w[0]*k*holgado,w[1]*k*holgado,w[1]*k*holgado]); b=limb([Hr,mid(Hr,Kr,largo*.5),mid(Hr,Kr,largo)],[w[0]*k*holgado,w[1]*k*holgado,w[1]*k*holgado])
    g=unary_union([pel,a,b]).difference(Polygon([t.pt(-260,1.035),t.pt(260,1.035),t.pt(260,-.6),t.pt(-260,-.6)])); g=melt([g],3); s.fill(g,BK if negro else WH); c=WH if negro else BK
    with s.clip(g):
        if franja:
            for H,K,sg in((Hl,Kl,1),(Hr,Kr,-1)):
                f=limb([mid(H,K,-.2,sg*(w[1]*k*holgado/2-9*k)),mid(H,K,largo+.1,sg*(w[1]*k*holgado/2-8*k))],[7*k,8*k]); s.fill(f,WH); 
                if not negro: s.fill(f,BK)
        m=t.pt(0,1.2); s.ink([m,(m[0]-2,m[1]-26*k)],3,.7,.1,col=c)
        for H,K,sg in((Hl,Kl,-1),(Hr,Kr,1)):
            q=mid(H,K,largo*.45,-sg*w[1]*k*.18); s.ink([(m[0]+sg*6*k,m[1]+2),q],2.8,.6,.05,col=c)
            s.ink([mid(H,K,largo-.02,-sg*w[1]*k*.1),mid(H,K,largo*.55,-sg*w[1]*k*.02)],2.8,.6,.05,col=c)
    s.contour(g,6); return g
# ================= FIGURAS =================
def claudia_heroe(s,**cara):
    hs=.56; N=(8,90); P=(-4,322); t=Torso(N,P,(1,.10),(1,-.14),bend=-9)
    Hl,Kl,Al=(-26,338),(-44,520),(-76,712); Hr,Kr,Ar=(28,332),(74,508),(92,706)
    with s.at(0,0,hs): Cl.atras34(s,46)
    # piernas
    pierna(s,Hr,Kr,Ar,.92,gem=1); pierna(s,Hl,Kl,Al,.92,gem=-1)
    rodillera(s,Hr,Kr,Ar,.88); rodillera(s,Hl,Kl,Al,.88)
    zapatilla(s,Ar,2,.86); zapatilla(s,Al,-2,.86,flip=True)
    # brazo en la cadera (detrás del tronco)
    S1,E1,M1=(-46,116),(-116,196),(-62,268); a1=brazo(s,S1,E1,M1,.86)
    cuello(s,(4,56),(8,104))
    pantalon(s,t,Hl,Kl,Hr,Kr,.9)
    S2,E2,M2=(62,120),(132,186),(158,86); brazo(s,S2,E2,M2,.86)
    m1,m2=manga(S1,E1,.92),manga(S2,E2,.92); camiseta(s,t,[m1,m2],num='7',vnum=.5,size=70,texto='GUADARRAMA'); puno(s,S1,E1,.92); puno(s,S2,E2,.92)
    # mano en la cadera
    g=melt([cap((-60,266),(-40,282),10,9),cap((-46,276),(-26,276),6,5),cap((-44,284),(-24,288),6,5),cap((-46,291),(-28,299),5.6,4.6)],2); s.fill(g); s.contour(g,5); s.ink([(-42,280),(-26,282)],2.4,.6,.2); s.ink([(-42,288),(-28,293)],2.4,.6,.2)
    s.ink([t.pt(-38,.7),t.pt(-18,.75),t.pt(-6,.73)],3,.5,.05); s.ink([t.pt(40,.62),t.pt(22,.7),t.pt(8,.7)],3,.5,.05); s.ink([t.pt(-34,.82),t.pt(-20,.85)],2.6,.5,.05)
    # balón girando en el dedo
    mano(s,'señala',M2[0],M2[1],10,.95,flip=True)
    balon(s,178,-38,54,(30,20,-15)); 
    for r,a0,a1_ in((66,200,250),(76,215,262),(66,20,70),(76,35,80)):
        q=[(178+r*math.cos(math.radians(a)),-38+r*.98*math.sin(math.radians(a))) for a in np.linspace(a0,a1_,8)]; s.ink(q,4,.05,.05)
    with s.at(0,0,hs,-3): Cl.cara34(s,**cara); Cl.delante34(s,46)
def pablo_heroe(s,**cara):
    hs=.56; N=(4,98); P=(2,372); t=Torso(N,P,(1,-.06),(1,.05),bend=6,perfil=MAS)
    Hl,Kl,Al=(-34,398),(-56,594),(-82,806); Hr,Kr,Ar=(38,398),(70,596),(92,808)
    # brazo tras la nuca
    S2,E2,M2=(84,124),(172,50),(30,-14); 
    pierna(s,Hr,Kr,Ar,1.12,gem=1); pierna(s,Hl,Kl,Al,1.12,gem=-1)
    rodillera(s,Hr,Kr,Ar,1.05); rodillera(s,Hl,Kl,Al,1.05)
    zapatilla(s,Ar,2,1.05); zapatilla(s,Al,-2,1.05,flip=True)
    with s.at(Ar[0],Ar[1]):  # venda en el tobillo derecho
        g=limb([(-3,-66),(0,-14)],[30,30]); s.fill(g); 
        with s.clip(g):
            for y in range(-74,0,11): s.ink([(-20,y+9),(18,y)],2.6,.7,.7)
        s.contour(g,4)
    b2=brazo(s,S2,E2,M2,1.18,1.1)
    cuello(s,(2,62),(4,116),(48,60))
    pantalon(s,t,Hl,Kl,Hr,Kr,1.12,largo=.46,w=(72,80))
    S1,E1,M1=(-80,130),(-146,236),(-150,346)
    m2=manga(S2,E2,1.2,.46,(46,54,54)); m1=manga(S1,E1,1.2,.46,(46,54,54)); camiseta(s,t,[m1,m2],num='14',vnum=.52,size=92,franja=False,texto='GUADARRAMA'); puno(s,S2,E2,1.2,.46,54)
    s.ink([t.pt(-56,.8),t.pt(-30,.86),t.pt(-8,.84)],3.2,.5,.05); s.ink([t.pt(60,.7),t.pt(34,.8),t.pt(12,.8)],3.2,.5,.05); s.ink([t.pt(70,.24),t.pt(48,.3),t.pt(40,.38)],3.2,.6,.05)
    # balón bajo el brazo
    balon(s,-104,316,60,(20,50,30))
    with s.sin(m1): brazo(s,S1,E1,M1,1.18,1.1)
    s.contour(m1.intersection(box(-400,140,-40,400)),.01); puno(s,S1,E1,1.2,.46,54); s.ink([(-62,160),(-68,186),(-71,210)],3.6,.2,.1)
    mano(s,'coge',M1[0]+2,M1[1]+2,142,1.12,vendas=False)
    with s.at(0,0,hs,3): Pa.cabeza34(s,**cara)

# ---- acción ----
def claudia_salto(s,rot=0,**cara):
    """colocación en suspensión"""
    hs=.56; N=(14,88); P=(58,306); t=Torso(N,P,(1,.16),(1,-.22),bend=-16)
    Hl,Kl,Al=(38,326),(-26,466),(62,600); Hr,Kr,Ar=(82,318),(128,476),(248,560)
    with s.at(0,0,hs,-12): Cl.atras34(s,150)
    pierna(s,Hr,Kr,Ar,.92,gem=1); zapatilla(s,Ar,62,.86); rodillera(s,Hr,Kr,Ar,.88)
    S2,E2,M2=(70,126),(140,34),(48,-100); brazo(s,S2,E2,M2,.86)
    pierna(s,Hl,Kl,Al,.92,gem=-1); zapatilla(s,Al,74,.86); rodillera(s,Hl,Kl,Al,.88)
    cuello(s,(6,56),(14,104)); pantalon(s,t,Hl,Kl,Hr,Kr,.9)
    S1,E1,M1=(-36,106),(-112,34),(-88,-88)
    m1,m2=manga(S1,E1,.92),manga(S2,E2,.92); camiseta(s,t,[m1,m2],num='7',vnum=.52,size=70,texto='GUADARRAMA'); puno(s,S2,E2,.92)
    s.ink([t.pt(-38,.72),t.pt(-16,.8),t.pt(0,.78)],3,.5,.05); s.ink([t.pt(44,.58),t.pt(22,.68),t.pt(6,.7)],3,.5,.05); s.ink([t.pt(40,.8),t.pt(18,.86)],2.6,.5,.05)
    with s.at(0,0,hs,-12): Cl.cara34(s,**cara); Cl.delante34(s,150)
    with s.sin(m1): brazo(s,S1,E1,M1,.86)
    puno(s,S1,E1,.92)
    mano(s,'colocar',M2[0],M2[1],-24,1.0,flip=True); balon(s,-26,-206,60,(15,40,-20)); mano(s,'colocar',M1[0],M1[1],14,1.0)
def pablo_bloqueo(s,**cara):
    """bloqueo a dos manos, visto desde el otro lado de la red"""
    hs=.56; N=(0,96); P=(10,362); t=Torso(N,P,(1,0),(1,.06),bend=-5,perfil=[(24,-.05),(56,-.03),(82,-.01),(84,.12),(72,.27),(75,.42),(67,.60),(60,.80),(61,1.0),(63,1.12)])
    Hl,Kl,Al=(-24,388),(-66,556),(-22,700); Hr,Kr,Ar=(46,390),(84,560),(128,716)
    pierna(s,Hr,Kr,Ar,1.12,gem=1); zapatilla(s,Ar,58,1.0); rodillera(s,Hr,Kr,Ar,1.05)
    pierna(s,Hl,Kl,Al,1.12,gem=-1); zapatilla(s,Al,66,1.0); rodillera(s,Hl,Kl,Al,1.05)
    cuello(s,(0,62),(0,114),(50,64)); pantalon(s,t,Hl,Kl,Hr,Kr,1.12,largo=.46,w=(72,80))
    A=[((-76,112),(-112,-30),(-86,-176),-6,False),((76,112),(116,-28),(94,-180),6,True)]
    ms=[manga(S,E,1.2,.42,(52,58,56)) for S,E,M,r_,f in A]
    for (S,E,M,r_,f),m in zip(A,ms): brazo(s,S,E,M,1.3,1.08)
    camiseta(s,t,ms,num='14',vnum=.52,size=92,franja=False,texto='GUADARRAMA')
    for S,E,M,r_,f in A: puno(s,S,E,1.2,.42,56)
    s.ink([t.pt(-56,.8),t.pt(-30,.9),t.pt(-8,.88)],3.2,.5,.05); s.ink([t.pt(60,.7),t.pt(34,.82),t.pt(12,.84)],3.2,.5,.05); s.ink([t.pt(-66,.2),t.pt(-46,.3),t.pt(-42,.4)],3.2,.6,.05); s.ink([t.pt(66,.2),t.pt(46,.3),t.pt(42,.4)],3.2,.6,.05)
    with s.at(0,4,hs): Pa.cabeza0(s,**cara)
    for S,E,M,r_,f in A: mano(s,'abierta',M[0],M[1]+6,r_,1.9,flip=not f,vendas=True)
