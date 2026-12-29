"""Plumilla manga: trazo variable, rayado, tramas y rotulación sobre skia."""
import math, random, os
import numpy as np, skia
from contextlib import contextmanager
from shapely.geometry import Polygon, LineString, MultiPolygon, Point, MultiLineString, box
from shapely.ops import unary_union
from shapely import affinity
HERE=os.path.dirname(os.path.abspath(__file__))
BK=0xFF0B0B0B; WH=0xFFFFFFFF

# ---------- curvas ----------
def _cr(P,closed,step=3.0):
    P=[np.array(p[:2],float) for p in P]
    n=len(P)
    if n==1: return np.array(P)
    if n==2 and not closed:
        d=np.linalg.norm(P[1]-P[0]); m=max(2,int(d/step)); return np.array([P[0]+(P[1]-P[0])*i/m for i in range(m+1)])
    if closed: Q=[P[-1]]+P+[P[0],P[1]]
    else: Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]
    out=[]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=Q[i-1:i+3]
        a=.5
        t0=0;t1=t0+max(np.linalg.norm(p1-p0)**a,1e-4);t2=t1+max(np.linalg.norm(p2-p1)**a,1e-4);t3=t2+max(np.linalg.norm(p3-p2)**a,1e-4)
        m=max(3,int(np.linalg.norm(p2-p1)/step))
        for k in range(m):
            t=t1+(t2-t1)*k/m
            A1=(t1-t)/(t1-t0)*p0+(t-t0)/(t1-t0)*p1;A2=(t2-t)/(t2-t1)*p1+(t-t1)/(t2-t1)*p2;A3=(t3-t)/(t3-t2)*p2+(t-t2)/(t3-t2)*p3
            B1=(t2-t)/(t2-t0)*A1+(t-t0)/(t2-t0)*A2;B2=(t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3
            out.append((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2)
    if not closed: out.append(P[-1])
    return np.array(out)
def segs(pts,closed=False,step=3.0):
    """trocea por esquinas (tercer valor =1) y suaviza cada tramo"""
    pts=[tuple(p) for p in pts]
    cor=[i for i,p in enumerate(pts) if len(p)>2 and p[2]]
    if closed:
        if not cor: return [_cr(pts,True,step)],True
        pts=pts[cor[0]:]+pts[:cor[0]]+[pts[cor[0]]]
        cor=[i for i,p in enumerate(pts) if len(p)>2 and p[2]]
    idx=sorted(set([0]+cor+[len(pts)-1]))
    return [_cr(pts[a:b+1],False,step) for a,b in zip(idx,idx[1:])],False
def flat(pts,closed=True,step=3.0):
    sg,c=segs(pts,closed,step); return np.concatenate(sg)
def poly(pts,step=3.0):
    p=Polygon(flat(pts,True,step))
    return p if p.is_valid else p.buffer(0)
def along(q,sp):
    """remuestrea una polilínea a paso uniforme"""
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
    if d[-1]<1e-6: return q
    n=max(2,int(round(d[-1]/sp))+1); t=np.linspace(0,d[-1],n)
    return np.c_[np.interp(t,d,q[:,0]),np.interp(t,d,q[:,1])]
def geoms(g):
    if g.is_empty: return []
    return [x for x in (g.geoms if hasattr(g,'geoms') else [g]) if x.geom_type=='Polygon' and x.area>.5]
def cap(p,q,r1,r2=None):
    r2=r2 or r1; a=Point(p).buffer(r1,24); b=Point(q).buffer(r2,24)
    return unary_union([a,b]).convex_hull
def limb(pts,ws,step=3.0):
    """cinta con grosor izq/der variable. ws: lista de w o (izq,der)"""
    q=along(flat(pts,False,step),step); n=len(q); L=[];R=[]
    ws=[(w/2,w/2) if not isinstance(w,tuple) else w for w in ws]
    tx=np.linspace(0,1,len(ws)); 
    from numpy import interp
    def sm(vals,t):
        i=min(int(t*(len(vals)-1)),len(vals)-2); u=t*(len(vals)-1)-i; u=u*u*(3-2*u); return vals[i]*(1-u)+vals[i+1]*u
    l=[w[0] for w in ws]; r=[w[1] for w in ws]
    for i in range(n):
        a=q[max(i-1,0)];b=q[min(i+1,n-1)];d=b-a;d=d/(np.hypot(*d) or 1);t=i/(n-1)
        L.append(q[i]+np.array([d[1],-d[0]])*sm(l,t)); R.append(q[i]-np.array([d[1],-d[0]])*sm(r,t))
    p=Polygon(np.array(L+R[::-1])); return p if p.is_valid else p.buffer(0)
def melt(gs,r=3):
    """une piezas y redondea los encuentros"""
    g=unary_union(gs); return g.buffer(r,16).buffer(-2*r,16).buffer(r,16) if r else g

_faces={}
def face(n):
    if n not in _faces: _faces[n]=skia.Typeface.MakeFromFile(f'{HERE}/fonts/{n}.ttf')
    return _faces[n]

class Lienzo:
    def __init__(s,W,H,sc=1.0,seed=1):
        s.W,s.H,s.sc=W,H,sc
        s.sf=skia.Surface.MakeRaster(skia.ImageInfo.Make(int(round(W*sc)),int(round(H*sc)),skia.kGray_8_ColorType,skia.kOpaque_AlphaType))
        s.c=s.sf.getCanvas(); s.c.clear(WH); s.c.scale(sc,sc); s.k=1.0; s.a=.72; s.R=random.Random(seed); s.nr=np.random.default_rng(seed); s.flipd=1
        s._tile={}
    # --- transformaciones
    @contextmanager
    def at(s,x=0,y=0,sc=1,rot=0,flip=False,skew=0,sy=1):
        s.c.save(); s.c.translate(x,y)
        if rot: s.c.rotate(rot)
        s.c.scale(-sc if flip else sc,sc*sy)
        if skew: s.c.skew(skew,0)
        k,f=s.k,s.flipd; s.k*=sc; s.flipd*=-1 if flip else 1
        yield s
        s.k,s.flipd=k,f; s.c.restore()
    @contextmanager
    def clip(s,g):
        s.c.save(); s.c.clipPath(s.path(g),skia.ClipOp.kIntersect,True); yield s; s.c.restore()
    def lw(s,w): return w/s.k**s.a
    # --- básicos
    def path(s,g):
        p=skia.Path()
        if hasattr(g,'geom_type'):
            for x in geoms(g):
                for r in [x.exterior,*x.interiors]:
                    c=np.array(r.coords); p.addPoly([skia.Point(float(a),float(b)) for a,b in c[:-1]],True)
            p.setFillType(skia.PathFillType.kEvenOdd); return p
        q=g if isinstance(g,np.ndarray) else flat(g,True)
        p.addPoly([skia.Point(float(a),float(b)) for a,b in q],True); return p
    def fill(s,g,col=WH): s.c.drawPath(s.path(g),skia.Paint(Color=col,AntiAlias=True))
    def stroke_poly(s,q,wf,col=BK):
        """q: polilínea densa; wf: array de grosores"""
        n=len(q)
        if n<2: return
        d=np.gradient(q,axis=0); l=np.hypot(d[:,0],d[:,1]); l[l==0]=1; nx,ny=-d[:,1]/l,d[:,0]/l; h=wf/2
        A=np.c_[q[:,0]+nx*h,q[:,1]+ny*h];B=np.c_[q[:,0]-nx*h,q[:,1]-ny*h]
        p=skia.Path(); p.addPoly([skia.Point(float(a),float(b)) for a,b in np.r_[A,B[::-1]]],True)
        pt=skia.Paint(Color=col,AntiAlias=True); s.c.drawPath(p,pt)
        for i in(0,-1):
            if h[i]>.3: s.c.drawCircle(float(q[i,0]),float(q[i,1]),float(h[i]),pt)
    def _noise(s,n,amp):
        m=max(4,n//14); v=s.nr.normal(0,1,m); return 1+amp*np.interp(np.linspace(0,m-1,n),np.arange(m),v)
    def ink(s,pts,w=5,t0=0.0,t1=0.0,L=.38,nib=.22,col=BK,raw=False,noise=.05,closed=False):
        """trazo de plumilla: t0/t1 grosor relativo en los extremos"""
        sg=[np.asarray(pts,float)] if raw else segs(pts,closed,3.0/max(s.k,.6))[0]
        W=s.lw(w)
        for i,q in enumerate(sg):
            q=along(q,max(1.2,2.6/max(s.k,.4))); n=len(q)
            if n<2: continue
            t=np.linspace(0,1,n); a=t0 if i==0 else .75; b=t1 if i==len(sg)-1 else .75
            f=np.minimum(a+(1-a)*np.sin(np.clip(t/L,0,1)*math.pi/2), b+(1-b)*np.sin(np.clip((1-t)/L,0,1)*math.pi/2))
            d=np.gradient(q,axis=0); an=np.arctan2(d[:,1],d[:,0]*s.flipd)
            f=f*(1+nib*np.cos(2*(an-math.radians(65))))*s._noise(n,noise)
            s.stroke_poly(q,np.maximum(f*W,.01),col)
    def contour(s,g,w=6,shade=.38,noise=.05,col=BK,la=(.45,.9)):
        """perfila una geometría cerrada; más grueso abajo a la derecha"""
        W=s.lw(w)
        rings=[]
        if hasattr(g,'geom_type'):
            for x in geoms(g): rings+=[np.array(r.coords)[:-1] for r in [x.exterior,*x.interiors]]
        else: rings=[flat(g,True)]
        for q in rings:
            ar=.5*np.sum(q[:,0]*np.roll(q[:,1],-1)-np.roll(q[:,0],-1)*q[:,1])
            q=along(np.r_[q,q[:1]],max(1.2,2.6/max(s.k,.4)))
            d=(np.roll(q,-2,0)-np.roll(q,2,0)); l=np.hypot(d[:,0],d[:,1]); l[l==0]=1
            nrm=np.c_[d[:,1]/l,-d[:,0]/l]*(1 if ar>0 else -1)
            f=1+shade*(nrm[:,0]*la[0]*s.flipd+nrm[:,1]*la[1])
            k=np.ones(5)/5; f=np.convolve(np.r_[f[-2:],f,f[:2]],k,'valid')
            nz=s._noise(len(q),noise); nz[-8:]=np.linspace(nz[-8],nz[0],8) if len(q)>16 else 1
            s.stroke_poly(q,f*W*nz,col)
    def shape(s,pts,fill=WH,w=6,shade=.38,geom=None):
        g=geom if geom is not None else poly(pts)
        if fill is not None: s.fill(g,fill)
        if w: s.contour(g,w,shade)
        return g
    # --- tramas y rayados
    def _dots(s,d,p):
        key=(round(d,3),)
        if key not in s._tile:
            T=96; im=skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(T,T)); c=im.getCanvas(); c.clear(0)
            inv=d>.5; e=1-d if inv else d; r=T*math.sqrt(e/(2*math.pi))
            if inv: c.clear(BK)
            pt=skia.Paint(Color=BK if not inv else WH,AntiAlias=True)
            for x,y in((T/2,T/2),(0,0),(T,0),(0,T),(T,T)): c.drawCircle(x,y,r,pt)
            s._tile[key]=im.makeImageSnapshot()
        m=skia.Matrix(); 
        ctm=s.c.getTotalMatrix(); inv=skia.Matrix(); ctm.invert(inv)
        pg=skia.Matrix(); pg.setScale(s.sc*p/96,s.sc*p/96); m=skia.Matrix.Concat(inv,pg)
        return s._tile[key].makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),m)
    def tone(s,g,d=.25,p=6.4,opaque=True):
        """trama de puntos, densidad d, paso p en unidades de página"""
        path=s.path(g)
        if opaque: s.c.drawPath(path,skia.Paint(Color=WH,AntiAlias=True))
        s.c.drawPath(path,skia.Paint(Shader=s._dots(d,p),AntiAlias=True))
    def grad(s,g,f,p=6.4):
        """trama degradada: f(x,y)->densidad en coordenadas locales"""
        m=s.c.getTotalMatrix(); inv=skia.Matrix(); m.invert(inv); path=s.path(g); b=m.mapRect(path.getBounds()); q=p*s.sc; r2=q/2
        s.c.save(); s.c.clipPath(path,skia.ClipOp.kIntersect,True); s.c.resetMatrix(); pt=skia.Paint(Color=BK,AntiAlias=True)
        for j in range(int(b.top()/r2)-1,int(b.bottom()/r2)+2):
            for i in range(int(b.left()/r2)-1,int(b.right()/r2)+2):
                if (i+j)%2: continue
                X,Y=i*r2,j*r2; l=inv.mapXY(X,Y); d=f(l.x(),l.y())
                if d>.02: s.c.drawCircle(X,Y,q*math.sqrt(min(d,1.2)/(2*math.pi)),pt)
        s.c.restore()
    def hatch(s,g,ang=-60,sp=9,w=2.4,t0=.8,t1=.05,var=.35,col=BK,cross=None):
        g=g if hasattr(g,'geom_type') else poly(g)
        if g.is_empty: return
        a=math.radians(ang); d=np.array([math.cos(a),math.sin(a)]); n=np.array([-d[1],d[0]]); c=np.array(g.centroid.coords[0]); x0,y0,x1,y1=g.bounds; R=math.hypot(x1-x0,y1-y0); sp=sp/s.k**s.a
        i=-R
        while i<R:
            o=c+n*(i+s.R.uniform(-.18,.18)*sp); L=LineString([o-d*R,o+d*R]).intersection(g)
            for l in (L.geoms if hasattr(L,'geoms') else [L]):
                if l.geom_type!='LineString' or l.length<sp*.5: continue
                p=np.array(l.coords); u=1-s.R.random()*var; e=p[0]+(p[-1]-p[0])*u
                s.ink([tuple(p[0]),tuple((p[0]+e)/2+n*l.length*.012),tuple(e)],w,t0,t1,L=.7,col=col)
            i+=sp
        if cross is not None: s.hatch(g,cross,sp*s.k**s.a,w*.85,t0,t1,var,col)
    def feather(s,edge,ang,L=30,sp=7,w=2.6,var=.4,col=BK,prof=None,bend=0):
        """plumeado: rayitas que nacen en un borde y se afinan"""
        q=along(flat(edge,False),sp/s.k**s.a); a=math.radians(ang); d=np.array([math.cos(a),math.sin(a)]); n=np.array([-d[1],d[0]])
        for i,p in enumerate(q):
            t=i/max(1,len(q)-1); l=L*(prof(t) if prof else math.sin(math.pi*(.12+.76*t)))*(1-s.R.random()*var)
            s.ink([tuple(p),tuple(p+d*l*.5+n*bend*l*.12),tuple(p+d*l)],w,.95,.03,L=.8,col=col)
    def dot(s,x,y,r,col=BK,ry=None): s.c.drawOval(skia.Rect.MakeLTRB(x-r,y-(ry or r),x+r,y+(ry or r)),skia.Paint(Color=col,AntiAlias=True))
    # --- letras
    def textpath(s,t,size,font,track=0):
        f=skia.Font(face(font),size); g=f.textToGlyphs(t); w=f.getWidths(g); p=skia.Path(); x=0
        for gi,wi in zip(g,w):
            q=f.getPath(gi)
            if q: p.addPath(q,x,0)
            x+=wi+track
        return p,x-track
    def textw(s,t,size,font): return skia.Font(face(font),size).measureText(t)
    def text(s,t,x,y,size,font='ComicNeue-Bold',col=BK,anc='m',out=0,outcol=WH,track=0):
        p,w=s.textpath(t,size,font,track); dx=x-(w/2 if anc=='m' else w if anc=='e' else 0)
        s.c.save()
        if s.flipd<0: s.c.translate(2*x if anc=='m' else x,0); s.c.scale(-1,1); dx=dx if anc=='m' else (0 if anc!='e' else -w)
        s.c.translate(dx,y)
        if out: s.c.drawPath(p,skia.Paint(Color=outcol,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=out*2,StrokeJoin=skia.Paint.kRound_Join))
        s.c.drawPath(p,skia.Paint(Color=col,AntiAlias=True)); s.c.restore(); return w
    def img(s): return np.array(s.sf.makeImageSnapshot().toarray(colorType=skia.kGray_8_ColorType))[...,0] if False else s.sf.makeImageSnapshot()
    def save(s,fn): s.sf.makeImageSnapshot().save(fn,skia.kPNG)
@contextmanager
def _sin(s,g):
    s.c.save(); s.c.clipPath(s.path(g),skia.ClipOp.kDifference,True); yield s; s.c.restore()
Lienzo.sin=_sin
def _warp(s,p,f,step=2.5):
    """aplana un skia.Path y lo deforma con f(x,y)"""
    out=skia.Path(); out.setFillType(p.getFillType()); m=skia.PathMeasure(p,False,1.0)
    while True:
        L=m.getLength()
        if L>0:
            n=max(6,int(L/step)); P=[]
            for i in range(n):
                q=m.getPosTan(L*i/n)[0]; P.append(skia.Point(*map(float,f(q.x(),q.y()))))
            out.addPoly(P,True)
        if not m.nextContour(): break
    return out
Lienzo.warp=_warp
def _drawp(s,p,col=BK,out=0,outcol=WH):
    if out: s.c.drawPath(p,skia.Paint(Color=outcol,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=out*2,StrokeJoin=skia.Paint.kRound_Join))
    if col is not None: s.c.drawPath(p,skia.Paint(Color=col,AntiAlias=True))
Lienzo.drawp=_drawp
@contextmanager
def _persp(s,x,y,sc=1,px=0,py=0,rot=0,flip=False):
    """perspectiva: py<0 contrapicado (abajo más grande)"""
    s.c.save(); s.c.translate(x,y); 
    if rot: s.c.rotate(rot)
    s.c.scale(-sc if flip else sc,sc); m=skia.Matrix(); m.set9([1,0,0,0,1,0,px,py,1]); s.c.concat(m)
    k,f=s.k,s.flipd; s.k*=sc; s.flipd*=-1 if flip else 1; yield s; s.k,s.flipd=k,f; s.c.restore()
Lienzo.persp=_persp
