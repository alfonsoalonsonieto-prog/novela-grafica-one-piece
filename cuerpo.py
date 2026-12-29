"""Manos, balón y extremidades."""
from cabezas import *
def V(*a): return np.array(a,float)
# ---------------- MANOS: muñeca en el origen, dedos hacia arriba ----------------
def mano(s,tipo,x,y,rot=0,sc=1,flip=False,vendas=False,w=5.4):
    with s.at(x,y,sc,rot,flip):
        D=[];lin=[];palma=None
        if tipo=='abierta':
            palma=poly([(-12,6),(12,6),(17,-12),(20,-32),(4,-38),(-16,-35),(-18,-14)])
            D=[((-14,-30),(-20,-48),(-27,-66),6.6,5),((-4,-34),(-6,-56),(-8,-77),6.8,5.2),((7,-34),(11,-54),(14,-73),6.6,5),((16,-28),(25,-43),(33,-57),6,4.4),((-14,-8),(-30,-18),(-41,-34),7.4,5.6)]
            lin=[[(-9,-6),(-4,-16),(-8,-26)],[(14,-20),(4,-24),(-8,-24)]]
        elif tipo=='colocar':   # dedos en copa, algo flexionados
            palma=poly([(-12,6),(12,6),(16,-12),(18,-28),(2,-34),(-15,-31),(-17,-12)])
            D=[((-13,-27),(-24,-42),(-24,-60),6.6,5),((-3,-30),(-9,-50),(-5,-69),6.8,5.2),((7,-30),(10,-50),(15,-67),6.6,5),((15,-25),(25,-38),(31,-51),6,4.4),((-13,-8),(-31,-14),(-40,-30),7.4,5.6)]
            lin=[[(-9,-6),(-4,-14),(-8,-22)]]
        elif tipo=='puño':
            palma=poly([(-12,6),(11,6),(19,-8),(22,-26),(14,-38),(-10,-38),(-20,-26),(-18,-8)])
            lin=[[(-9,-37),(-10,-26),(-7,-19)],[(1,-39),(1,-27),(3,-19)],[(11,-38),(12,-27),(13,-20)],[(-19,-22),(-4,-16),(10,-18),(16,-14)],[(-18,-10),(-6,-6),(6,-9),(12,-17)]]
        elif tipo=='relajada':
            palma=poly([(-9,6),(9,6),(15,-10),(15,-30),(-4,-36),(-14,-22),(-13,-6)])
            D=[((9,-26),(12,-42),(6,-56),6.4,4.8),((2,-29),(4,-46),(-3,-60),6.4,4.8),((-5,-28),(-5,-44),(-11,-56),6,4.4),((13,-20),(19,-34),(16,-47),5.6,4.2),((-10,-10),(-21,-22),(-22,-38),6.6,5)]
        elif tipo=='señala':
            palma=poly([(-11,6),(11,6),(18,-8),(20,-26),(8,-36),(-12,-34),(-17,-10)])
            D=[((-9,-30),(-12,-52),(-13,-74),6.4,4.8),((-13,-10),(-24,-18),(-14,-30),6.6,5.4)]
            lin=[[(0,-36),(0,-25),(3,-18)],[(9,-35),(11,-25),(13,-18)],[(-2,-17),(8,-13),(17,-14)]]
        elif tipo=='pulgar':
            palma=poly([(-12,6),(11,6),(20,-8),(20,-28),(10,-36),(-12,-34),(-18,-20),(-17,-6)])
            D=[((-10,-26),(-16,-44),(-20,-62),7.4,6)]
            lin=[[(20,-26),(4,-26),(-4,-22)],[(20,-17),(4,-17),(-3,-14)],[(18,-8),(4,-8),(-2,-6)],[(-4,-30),(-6,-18),(-4,-6)]]
        elif tipo=='uve':
            palma=poly([(-11,6),(11,6),(17,-8),(18,-26),(8,-35),(-12,-34),(-17,-10)])
            D=[((-9,-30),(-17,-52),(-23,-73),6.4,4.8),((1,-32),(6,-54),(10,-76),6.4,4.8),((-13,-8),(-14,-20),(4,-22),6.6,5.6)]
            lin=[[(9,-34),(11,-24),(12,-18)]]
        elif tipo=='plana':   # tendida de canto
            palma=poly([(-9,6),(9,6),(13,-14),(12,-34),(-2,-40),(-11,-30),(-12,-10)])
            D=[((8,-30),(10,-52),(9,-74),6.6,4.8),((-1,-34),(0,-54),(1,-68),6.2,4.6),((-9,-12),(-22,-26),(-26,-44),6.8,5.2)]
        elif tipo=='coge':    # agarra algo cilíndrico horizontal
            palma=poly([(-12,6),(12,6),(19,-8),(21,-24),(12,-34),(-10,-34),(-20,-24),(-18,-8)])
            D=[((-12,-30),(-13,-38),(-12,-42),7,6.4),((-1,-33),(-1,-41),(0,-45),7,6.4),((10,-31),(11,-39),(11,-42),6.8,6.2),((18,-24),(20,-31),(20,-35),6,5.4)]
            lin=[[(-7,-38),(-6,-26)],[(5,-40),(5,-27)],[(15,-36),(15,-25)]]
        gs=[palma]+[unary_union([cap(a,b,r1,(r1+r2)/2+.4),cap(b,c,(r1+r2)/2+.4,r2)]) for a,b,c,r1,r2 in D]
        g=melt(gs,1.6); s.fill(g,WH)
        # separación entre dedos que se tocan
        for h in gs[1:]:
            with s.clip(g.buffer(-.2)): s.contour(h.difference(palma.buffer(-4)),2.4,.1)
        s.fill(palma.buffer(-3.2),WH)
        for l in lin: s.ink(l,3,.4,.1)
        if vendas:
            for a,b,c,r1,r2 in D[:3]:
                q=limb([tuple(V(*a)*.35+V(*b)*.65),tuple(V(*b)*.55+V(*c)*.45)],[2*r1+2,2*r2+3]); s.fill(q,WH); s.contour(q,2.4,.1)
                m=(V(*a)*.1+V(*b)*.75+V(*c)*.15); n=V(b[1]-a[1],a[0]-b[0]); n=n/np.hypot(*n)*r1; s.ink([tuple(m-n),tuple(m+n)],1.8,.8,.8)
        s.contour(g,w)
        return g
# ---------------- BALÓN ----------------
def _rot(ax,ay,az):
    a,b,c=map(math.radians,(ax,ay,az)); X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);Y=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]);Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]); return Z@Y@X
def balon(s,x,y,r,rot=(25,-30,10),w=6,sombra=True,squash=None):
    R=_rot(*rot)
    F=[((1,0,0),(0,1,0),(0,0,1)),((-1,0,0),(0,1,0),(0,0,1)),((0,1,0),(0,0,1),(1,0,0)),((0,-1,0),(0,0,1),(1,0,0)),((0,0,1),(1,0,0),(0,1,0)),((0,0,-1),(1,0,0),(0,1,0))]
    cx=contextmanager(lambda:(yield))
    with s.at(x,y,1,squash[1] if squash else 0,sy=1):
        with s.at(0,0,1,sy=squash[0] if squash else 1):
            k=r/100
            with s.at(0,0,k):
                C=Point(0,0).buffer(100,48); s.fill(C,WH); lines=[]
                with s.clip(C):
                    for n,u,v in F:
                        n,u,v=map(lambda q:np.array(q,float),(n,u,v))
                        for j,d in((-1,.5),(0,0),(1,.13)):
                            a,b=j*2/3-1/3,j*2/3+1/3; T=np.linspace(-1,1,13)
                            B=[(t,a) for t in T]+[(1,q) for q in np.linspace(a,b,6)[1:]]+[(t,b) for t in T[::-1][1:]]+[(-1,q) for q in np.linspace(b,a,6)[1:-1]]
                            P=np.array([n+u*p+v*q for p,q in B]); P/=np.linalg.norm(P,axis=1)[:,None]; P=P@R.T
                            if P[:,2].max()<.02: continue
                            Q=P[:,:2]*100
                            bad=P[:,2]<0
                            if bad.any(): l=np.hypot(Q[bad,0],Q[bad,1]); Q[bad]=Q[bad]/l[:,None]*101
                            g=Polygon(Q); g=g if g.is_valid else g.buffer(0)
                            if d: s.tone(g,d,opaque=False)
                            lines.append((g,3.4))
                    for g,wd in lines: s.contour(g,wd,.1,noise=.03)
                    if sombra:
                        sh=C.difference(affinity.translate(C,-26,-30)); s.hatch(sh,-45,7,2.6,.9,.2,.3)
                    s.fill(limb([(-62,-34),(-42,-60),(-12,-74)],[2,13,2]),WH)
                s.contour(C,w)
# ---------------- EXTREMIDADES ----------------
def ang(a,b): return math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
def mid(a,b,t=.5,n=0):
    a,b=V(*a),V(*b); d=b-a; l=np.hypot(*d) or 1; return tuple(a+d*t+V(-d[1],d[0])/l*n)
def brazo(s,S,E,M,k=1,musc=1.0,sombra=1,w=6):
    """brazo desnudo hombro-codo-muñeca; k escala de grosor"""
    a=limb([S,mid(S,E,.35,0),mid(S,E,.75,0),E],[34*k*musc,38*k*musc,31*k*musc,25*k*musc]); b=limb([E,mid(E,M,.28),mid(E,M,.7),M],[26*k*musc,31*k*musc,23*k*musc,18*k])
    g=melt([a,b,Point(E).buffer(13.2*k*musc)],5*k); s.fill(g,WH)
    if sombra:
        with s.clip(g):
            sh=g.difference(affinity.translate(g,-7*k*s.flipd,-5*k)); s.hatch(sh,-50,6,2.2,.9,.2,.3)
    s.contour(g,w); return g
def pierna(s,H,K,A,k=1,sombra=1,w=6,gem=1,ini=.14):
    a=limb([mid(H,K,ini),mid(H,K,.36,-3*gem*k),mid(H,K,.72),K],[64*k,63*k,48*k,37*k]); b=limb([K,mid(K,A,.3,-3*gem*k),mid(K,A,.72,-1*gem*k),A],[37*k,(24*k,20*k) if gem>0 else (20*k,24*k),29*k,21*k])
    g=melt([a,b,Point(K).buffer(19*k)],7*k); s.fill(g,WH)
    if sombra:
        with s.clip(g):
            sh=g.difference(affinity.translate(g,-11*k*s.flipd,-3*k)); s.hatch(sh,-50,6.5,2.3,.9,.2,.3)
    s.contour(g,w); return g
def rodillera(s,H,K,A,k=1,negro=True):
    r=(ang(H,K)+ang(K,A))/2-90
    with s.at(K[0],K[1],k,r):
        g=poly([(-23,-29),(0,-33),(23,-29),(26,0),(22,28),(0,32),(-22,28),(-26,0)])
        if negro: s.fill(g,BK)
        else: s.fill(g,WH)
        c=WH if negro else BK
        s.ink([(-14,-12),(0,-4),(14,-13)],3,.2,.2,col=c); s.ink([(-13,10),(0,18),(13,9)],3,.2,.2,col=c); s.ink([(-16,-24),(-19,-4),(-17,18)],2.6,.1,.1,col=c)
        s.contour(g,5)
def zapatilla(s,A,rot=0,k=1,flip=False,tipo='lado',venda=False):
    """tobillo en A; puntera hacia la derecha (flip: izquierda)"""
    with s.at(A[0],A[1],k,rot,flip):
        if tipo=='lado':
            c=poly([(-15,-22,1),(15,-24,1),(16,2),(-15,4)]); s.fill(c,WH); s.contour(c,4.4); 
            for y in(-15,-8): s.ink([(-13,y),(2,y+2),(14,y-1)],2.2,.5,.5)
            g=s.shape([(-20,-4),(-6,-8),(16,-8),(30,6),(52,17),(72,26),(78,42),(66,48),(-18,48),(-26,32),(-25,12)],WH,5.6)
            with s.clip(g):
                s.fill(poly([(-30,38,1),(20,42),(84,38,1),(84,60,1),(-30,60,1)]),WH); s.ink([(-30,37),(20,41),(82,36)],4,.9,.9)
                s.fill(poly([(-6,-14,1),(9,-14,1),(26,38,1),(8,38,1)]),BK)
                s.ink([(52,16),(48,28),(56,40)],3,.4,.2)
            for i in range(4): s.ink([(17+i*8.5,2+i*4.6),(27+i*8.5,-6+i*4.6)],3.6,.7,.5)
        else: # frente
            g=s.shape([(-17,-10),(17,-10),(24,14),(27,40),(16,52),(-16,52),(-27,40),(-24,14)],WH,5.6)
            s.ink([(-26,40),(0,45),(26,40)],3.6,.7,.7); s.ink([(-13,10),(0,20),(13,10)],3,.3,.3)
            for y in(-4,3,11): s.ink([(-9,y),(9,y+4)],3,.6,.4); s.ink([(9,y),(-9,y+4)],3,.6,.4)
