from fx import *
class Cam:
    """cámara 3D: x derecha, y arriba, z fondo (metros)"""
    def __init__(c,pos,yaw=0,pitch=0,f=900,cx=0,cy=0,roll=0): c.p=V(*pos); c.y,c.t,c.r=map(math.radians,(yaw,pitch,roll)); c.f=f; c.cx,c.cy=cx,cy
    def v(c,P):
        x,y,z=V(*P)-c.p; a=c.y; x,z=x*math.cos(a)-z*math.sin(a),x*math.sin(a)+z*math.cos(a); a=c.t; y,z=y*math.cos(a)-z*math.sin(a),y*math.sin(a)+z*math.cos(a); a=c.r; x,y=x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a); return V(x,y,z)
    def q(c,v): return (c.cx+c.f*v[0]/v[2],c.cy-c.f*v[1]/v[2])
    def __call__(c,x,y,z): v=c.v((x,y,z)); v[2]=max(v[2],.05); return c.q(v)
    def seg(c,A,B,n=.15):
        a,b=c.v(A),c.v(B)
        if a[2]<n and b[2]<n: return None
        if a[2]<n: a=a+(b-a)*(n-a[2])/(b[2]-a[2])
        elif b[2]<n: b=b+(a-b)*(n-b[2])/(a[2]-b[2])
        return c.q(a),c.q(b)
    def pol(c,P,n=.15):
        W=[c.v(p) for p in P]; O=[]
        for i in range(len(W)):
            a,b=W[i],W[(i+1)%len(W)]
            if a[2]>=n: O.append(a)
            if (a[2]>=n)!=(b[2]>=n): O.append(a+(b-a)*(n-a[2])/(b[2]-a[2]))
        if len(O)<3: return None
        g=Polygon([c.q(o) for o in O]); return g if g.is_valid else g.buffer(0)
def L3(s,c,A,B,w=2.6,t=.75,col=BK,lim=None):
    g=c.seg(A,B)
    if not g: return
    (x0,y0),(x1,y1)=g; d=math.hypot(x1-x0,y1-y0)
    if d<1: return
    if d>6000: x0,y0,x1,y1=[max(-6000,min(6000,v)) for v in(x0,y0,x1,y1)]
    k=s.R.uniform(-.0025,.0025)*d; m=((x0+x1)/2-(y1-y0)/d*k,(y0+y1)/2+(x1-x0)/d*k); s.ink([(x0,y0),m,(x1,y1)],w,t,t,L=.1,nib=.05,col=col)
def P3(s,c,P,fill=WH,w=3,tono=None,hat=None,col=BK):
    g=c.pol(P)
    if g is None or g.is_empty: return None
    if fill is not None: s.fill(g,fill)
    if tono: s.tone(g,tono,opaque=fill is not None)
    if hat: s.hatch(g,*hat)
    if w:
        for i in range(len(P)): L3(s,c,P[i],P[(i+1)%len(P)],w,col=col)
    return g
def red(s,c,z=18,h=2.43,x0=-4.75,x1=4.75,w=2.0,paso=.25):
    for x in(x0-.25,x1+.25): P3(s,c,[(x-.05,0,z),(x+.05,0,z),(x+.05,h+.12,z),(x-.05,h+.12,z)],BK,2)
    n=int((x1-x0)/paso)
    for i in range(n+1): L3(s,c,(x0+i*paso,h-1,z),(x0+i*paso,h-.06,z),w)
    for i in range(1,5): L3(s,c,(x0,h-i*.2,z),(x1,h-i*.2,z),w)
    P3(s,c,[(x0-.2,h-.07,z),(x1+.2,h-.07,z),(x1+.2,h+.02,z),(x0-.2,h+.02,z)],WH,3); P3(s,c,[(x0-.2,h-1.05,z),(x1+.2,h-1.05,z),(x1+.2,h-.98,z),(x0-.2,h-.98,z)],WH,2.4)
    for x in(x0+.25,x1-.25):
        for k in range(9): P3(s,c,[(x-.025,h-1+k*.2,z),(x+.025,h-1+k*.2,z),(x+.025,h-.8+k*.2,z),(x-.025,h-.8+k*.2,z)],BK if k%2 else WH,1.4)
def pabellon(s,c,redz=None,gradas=True,puerta=True,det=1,ancho=13,largo=34,alto=7.5,luz=False,hred=2.24,suelo=True):
    W,D,H=ancho,largo,alto
    # techo a dos aguas con cerchas
    P3(s,c,[(-W,H,-2),(0,H+3,-2),(0,H+3,D),(-W,H,D)],WH,0,.30); P3(s,c,[(W,H,-2),(0,H+3,-2),(0,H+3,D),(W,H,D)],WH,0,.42)
    for x in np.linspace(-W,W,15): y=H+3*(1-abs(x)/W); L3(s,c,(x,y,0),(x,y,D),2)
    for z in range(2,D+1,4):
        L3(s,c,(-W,H,z),(W,H,z),5); L3(s,c,(-W,H,z),(0,H+3,z),5); L3(s,c,(W,H,z),(0,H+3,z),5)
        X=np.linspace(-W,W,11)
        for i in range(10): a,b=X[i],X[i+1]; f=lambda x:H+3*(1-abs(x)/W); L3(s,c,(a,H if i%2 else f(a),z),(b,f(b) if i%2 else H,z),2.6)
        if z%8==2:
            for x in(-6,0,6): 
                L3(s,c,(x,H,z),(x,H-.7,z),2.4); P3(s,c,[(x-.7,H-1.1,z),(x+.7,H-1.1,z),(x+.35,H-.7,z),(x-.35,H-.7,z)],WH,3)
    # pared del fondo
    P3(s,c,[(-W,0,D),(W,0,D),(W,H,D),(0,H+3,D),(-W,H,D)],WH,4); 
    for y in np.arange(.6,H,.6): L3(s,c,(-W,y,D),(W,y,D),1.5)
    for i in range(6):
        x=-W+1.2+i*4.1
        if abs(x+1.4)<3.2 and puerta: continue
        P3(s,c,[(x,4.4,D),(x+2.8,4.4,D),(x+2.8,6.6,D),(x,6.6,D)],WH,3.4,.12)
        for k in(1,2,3): L3(s,c,(x+.7*k,4.4,D),(x+.7*k,6.6,D),1.8)
        L3(s,c,(x,5.5,D),(x+2.8,5.5,D),1.8)
    P3(s,c,[(-W,0,D),(W,0,D),(W,1.5,D),(-W,1.5,D)],WH,2.4,.28)
    # paredes laterales
    for sg in(-1,1):
        x=sg*W; P3(s,c,[(x,0,-2),(x,0,D),(x,H,D),(x,H,-2)],WH,4,.08 if sg<0 else .16)
        for y in np.arange(.75,H,.75): L3(s,c,(x,y,-2),(x,y,D),1.5)
        for z in range(0,D,4):
            L3(s,c,(x,0,z+2),(x,H,z+2),4); P3(s,c,[(x,4.6,z+2.6),(x,4.6,z+5.4),(x,6.7,z+5.4),(x,6.7,z+2.6)],WH,3); 
            for k in(1,2,3): L3(s,c,(x,4.6,z+2.6+.7*k),(x,6.7,z+2.6+.7*k),1.8)
            L3(s,c,(x,5.65,z+2.6),(x,5.65,z+5.4),1.8)
        P3(s,c,[(x,0,-2),(x,0,D),(x,1.4,D),(x,1.4,-2)],WH,2.4,.34)
    if gradas:
        for i in range(5):
            x=-W+(4-i)*.85+.85; y=(i+1)*.45
            P3(s,c,[(x-.85,y,2),(x,y,2),(x,y,D-3),(x-.85,y,D-3)],WH,2.4); P3(s,c,[(x,y-.45,2),(x,y,2),(x,y,D-3),(x,y-.45,D-3)],WH,2.6,.3)
    if suelo: suelo_(s,c,W,D)
    if redz: red(s,c,redz,hred)
def suelo_(s,c,W=13,D=34,tablas=True,x0=None,z0=-2):
    x0=x0 if x0 is not None else (-W+4.25); P3(s,c,[(x0,0,z0),(W,0,z0),(W,0,D),(x0,0,D)],WH,4,.07)
    if tablas:
        for x in np.arange(x0,W,.5): L3(s,c,(x,0,z0),(x,0,D),1.3)
        for i in range(90): x=x0+.5*s.R.randrange(int((W-x0)/.5)); z=s.R.uniform(z0,D-2); L3(s,c,(x,0,z),(x+.5,0,z),1.4)
    def raya(A,B,n):
        P3(s,c,[(A[0]-n[0],0,A[1]-n[1]),(B[0]-n[0],0,B[1]-n[1]),(B[0]+n[0],0,B[1]+n[1]),(A[0]+n[0],0,A[1]+n[1])],WH,2.6)
    k=.06
    for x in(-4.5,4.5): raya((x,9),(x,27),(k,0))
    for z in(9,15,18,21,27): raya((-4.5,z),(4.5,z),(0,k))
def banco(s,c,x,z,l=3,eje='x',tono=.0):
    """banco sueco de madera"""
    f=(lambda a,y,b:(x+a,y,z+b)) if eje=='x' else (lambda a,y,b:(x+b,y,z+a))
    for a in(.25,l-.35): P3(s,c,[f(a,0,.15),f(a+.12,0,.15),f(a+.12,.38,.15),f(a,.38,.15)],WH,3.2,.4); P3(s,c,[f(a,0,-.15),f(a+.12,0,-.15),f(a+.12,.38,-.15),f(a,.38,-.15)],WH,3.4,.2)
    P3(s,c,[f(0,.44,-.18),f(l,.44,-.18),f(l,.44,.18),f(0,.44,.18)],WH,3.6); P3(s,c,[f(0,.36,-.18),f(l,.36,-.18),f(l,.44,-.18),f(0,.44,-.18)],WH,3.6,.3); L3(s,c,f(0,.44,0),f(l,.44,0),1.6)
# ---------------- atrezo ----------------
def botella(s,x,y,k=1,rot=0,pegatina=True,ini=False):
    with s.at(x,y,k,rot):
        g=s.shape([(-19,-58,1),(19,-58,1),(23,-44),(24,50),(20,58,1),(-20,58,1),(-24,50),(-23,-44)],WH,5.4); s.tone(g,.5); 
        with s.clip(g): s.fill(limb([(-13,-50),(-14,0),(-13,54)],[6,7,6])); s.hatch(box(10,-58,26,60),-60,5,2.2,.9,.2,.2)
        s.contour(g,5.4); s.shape([(-13,-78,1),(13,-78,1),(15,-58,1),(-15,-58,1)],BK,4); s.ink([(-8,-80),(-10,-94),(0,-100),(10,-94),(8,-80)],5,.8,.8)
        if pegatina: 
            q=s.shape([(-13,-22),(13,-22),(15,-8),(13,10),(-13,10),(-15,-8)],WH,3); s.fill(poly([(-11,7,1),(-3,-13,1),(2,-4,1),(6,-10,1),(12,7,1)]),BK)
        if ini: s.text('P.S. 14',0,8,13,'PermanentMarker-Regular',WH,out=2.4,outcol=BK)
def mochila(s,x,y,k=1,rot=0,tono=.62):
    with s.at(x,y,k,rot):
        s.ink([(-26,-74),(-14,-104),(14,-104),(26,-74)],8,.9,.9); g=s.shape([(-52,-70),(0,-86),(52,-70),(64,0),(66,74),(50,90),(-50,90),(-66,74),(-64,0)],WH,6); s.tone(g,tono)
        with s.clip(g): s.hatch(g.difference(affinity.translate(g,-16,-6)),-52,6.5,2.6,.95,.2,.3)
        s.contour(g,6); s.ink([(-54,-40),(0,-26),(54,-40)],4.4,.8,.8); s.ink([(-54,-33),(0,-19),(54,-33)],2.6,.8,.8,col=WH)
        q=s.shape([(-40,12),(0,6),(40,12),(44,66),(34,76),(-34,76),(-44,66)],WH,5); s.tone(q,tono*.7); s.contour(q,5); s.ink([(-36,26),(0,32),(36,26)],3.6,.7,.7); s.ink([(20,30),(24,48)],5,.9,.9)
