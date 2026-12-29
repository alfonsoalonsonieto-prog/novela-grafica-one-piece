from busto import *
# ---------------- líneas ----------------
def foco(s,g,cx,cy,rx,ry,n=150,w=(4,22),var=.35,col=BK,a0=0,a1=360,largo=3000):
    """líneas de concentración hacia (cx,cy) dejando libre una elipse"""
    with s.clip(g):
        p=skia.Path()
        for i in range(n):
            a=math.radians(a0+(a1-a0)*(i+s.R.uniform(-.45,.45))/n); k=1+s.R.random()**1.6*var; x0,y0=cx+rx*k*math.cos(a),cy+ry*k*math.sin(a); ww=s.R.uniform(*w)/900
            X,Y=x0+largo*math.cos(a-ww/2),y0+largo*math.sin(a-ww/2); X2,Y2=x0+largo*math.cos(a+ww/2),y0+largo*math.sin(a+ww/2)
            p.addPoly([skia.Point(x0,y0),skia.Point(X,Y),skia.Point(X2,Y2)],True)
        p.setFillType(skia.PathFillType.kWinding); s.c.drawPath(p,skia.Paint(Color=col,AntiAlias=True))
def veloz(s,g,ang=0,n=60,w=(1.5,9),L=(.3,1),col=BK,borde=0):
    """líneas de velocidad paralelas"""
    a=math.radians(ang); d=V(math.cos(a),math.sin(a)); m=V(-d[1],d[0]); x0,y0,x1,y1=(g.bounds if hasattr(g,'bounds') else poly(g).bounds); c=V((x0+x1)/2,(y0+y1)/2); R=math.hypot(x1-x0,y1-y0)
    with s.clip(g):
        for i in range(n):
            o=c+m*s.R.uniform(-.55,.55)*R; l=R*s.R.uniform(*L); st=s.R.uniform(-.6,.6)*R if not borde else -R*.6*borde
            p=o+d*st; q=p+d*l*(1 if not borde else borde); s.ink([tuple(p),tuple((p+q)/2),tuple(q)],s.R.uniform(*w),0 if not borde else 1,0,L=.6,nib=0,col=col)
def estrella(cx,cy,r0,r1,n=14,R=None,ry=1,jit=.25,fase=0):
    R=R or random.Random(1); P=[]
    for i in range(n*2):
        a=math.pi*i/n+fase; r=(r1*(1+R.uniform(-jit,jit)) if i%2==0 else r0*(1+R.uniform(-jit*.4,jit*.4))); P.append((cx+r*math.cos(a),cy+r*ry*math.sin(a),1))
    return P
def polvo(s,x,y,r=40,n=6,flip=False):
    """nubecillas de polvo a lo Oda, con espiral"""
    R=random.Random(int(x*7+y)); C=[]
    for i in range(n): C.append((x+(i-(n-1)/2)*r*.8*(-1 if flip else 1),y-R.uniform(0,.5)*r,r*R.uniform(.55,1)))
    g=unary_union([Point(a,b).buffer(c) for a,b,c in C]+[box(x-n*r*.42,y,x+n*r*.42,y+r*.45)]).buffer(-2).buffer(2); s.fill(g); s.contour(g,5)
    for a,b,c in C: s.ink([(a+c*.62*(1-t/7)*math.cos(t+2),b+c*.62*(1-t/7)*math.sin(t+2)) for t in np.linspace(0,5.4,12)],3,.1,.5)
# ---------------- letras ----------------
def sfx(s,t,x,y,size,font='DelaGothicOne-Regular',rot=0,arco=0,crece=0,jit=.05,relleno='negro',o1=9,o2=7,track=-4,skew=-8,seed=2,sombra=0,esc=1):
    """onomatopeya letra a letra. crece: variación de tamaño; arco: curvatura"""
    R=random.Random(seed); f=skia.Font(face(font),size); g=f.textToGlyphs(t); W=f.getWidths(g); n=len(t); tot=sum(W)+track*(n-1); X=-tot/2; ps=[]
    for i,(gi,wi) in enumerate(zip(g,W)):
        p=f.getPath(gi)
        if p:
            u=(X+wi/2)/(tot/2) if tot else 0; k=(1+crece*u)*(1+R.uniform(-jit,jit)); m=skia.Matrix(); m.preTranslate(X+wi/2,arco*u*u*size*.5+R.uniform(-jit,jit)*size*.6); m.preRotate(arco*u*24+R.uniform(-jit,jit)*70); m.preSkew(skew/60,0); m.preScale(k,k); m.preTranslate(-wi/2,size*.36)
            q=skia.Path(); p.transform(m,q); ps.append(q)
        X+=wi+track
    with s.at(x,y,esc,rot):
        al=skia.Path(); [al.addPath(p) for p in ps]
        if sombra:
            s.c.save(); s.c.translate(sombra,sombra); s.drawp(al,BK,out=o1+o2,outcol=BK); s.c.restore()
        s.drawp(al,None,out=o1+o2,outcol=BK)
        if relleno=='negro': s.drawp(al,BK,out=o1,outcol=WH)
        elif relleno=='blanco': s.drawp(al,WH,out=0)
        elif relleno=='trama':
            s.drawp(al,WH); s.c.drawPath(al,skia.Paint(Shader=s._dots(.45,6.4),AntiAlias=True))
        elif relleno=='rayas':
            s.drawp(al,WH); s.c.save(); s.c.clipPath(al,skia.ClipOp.kIntersect,True); b=al.getBounds(); s.hatch(box(b.left(),b.centerY()-size*.05,b.right(),b.bottom()),-62,9,5,1,.05,.5); s.c.restore()
def encaja(s,t,x,y,w,font,mx=200,col=BK,out=0,outcol=WH,track=0):
    sz=min(mx,100*w/max(1,s.textw(t,100,font)+track*(len(t)-1)*100/mx)); s.text(t,x,y,sz,font,col,out=out,outcol=outcol,track=track*sz/mx); return sz
# ---------------- globos ----------------
FT='ComicRelief-Bold'
def lineas(s,t,size,font,wmax):
    out=[]
    for par in t.split('\n'):
        cur=''
        for p in par.split(' '):
            c=(cur+' '+p).strip()
            if s.textw(c,size,font)>wmax and cur: out.append(cur); cur=p
            else: cur=c
        out.append(cur)
    return out
def globo(s,t,x,y,size=36,wmax=330,cola=None,tipo='normal',font=FT,pad=(1.0,1.0),w=5.6,ancho=26,mayus=True,seed=3,inter=1.13):
    t=t.upper() if mayus else t; L_=lineas(s,t,size,font,wmax); tw=max(s.textw(l,size,font) for l in L_); th=size*inter*len(L_); R=random.Random(seed+len(t))
    if tipo=='grito':
        rx,ry=tw*.60*pad[0]+size*.9,th*.66*pad[1]+size*.8; n=max(11,int((rx+ry)/26)); g=poly(estrella(x,y,1,1,n,R,1,0)) ; P=[]
        for i in range(n*2):
            a=math.pi*i/n+.13; k=(1.30+R.uniform(-.1,.16)) if i%2==0 else 1.0; P.append((x+rx*k*math.cos(a),y+ry*k*math.sin(a),1))
        q=[]
        for i in range(0,len(P),2): # lados cóncavos
            a,b,c=P[i],P[i+1],P[(i+2)%len(P)]; q+=[a,(b[0],b[1])]
        g=poly(q,2)
    else:
        rx,ry=tw*.5*1.26*pad[0]+size*.42,th*.5*1.32*pad[1]+size*.42; e=2.5; P=[]
        for i in range(36):
            a=2*math.pi*i/36; c,d=math.cos(a),math.sin(a); k=1+R.uniform(-.008,.008); P.append((x+rx*k*math.copysign(abs(c)**(2/e),c),y+ry*k*math.copysign(abs(d)**(2/e),d)))
        g=poly(P)
    if cola and tipo!='pienso':
        T=V(*cola); C=V(x,y); d=T-C; d=d/np.hypot(*d); m=V(-d[1],d[0]); 
        q=poly([tuple(C+m*ancho+d*min(rx,ry)*.4)+(1,),tuple(C+d*np.hypot(*(T-C))*.62+m*ancho*.36),tuple(T)+(1,),tuple(C+d*np.hypot(*(T-C))*.60-m*ancho*.5),tuple(C-m*ancho+d*min(rx,ry)*.4)+(1,)]); g=unary_union([g,q])
    s.fill(g); s.contour(g,w,.22)
    if cola and tipo=='pienso':
        T=V(*cola); C=V(x,y); 
        for k,r in((.72,15),(.84,10),(.94,6)): p=C+(T-C)*k; c=Point(*p).buffer(r); s.fill(c); s.contour(c,4)
    for i,l in enumerate(L_): s.text(l,x,y+(i-(len(L_)-1)/2)*size*inter+size*.36,size,font)
    return g
def cartela(s,t,x,y,size=31,wmax=460,font=FT,neg=False,mayus=True,anc='c',w=4.6,pad=18,inter=1.18):
    """recuadro del narrador"""
    t=t.upper() if mayus else t; L_=lineas(s,t,size,font,wmax); tw=max(s.textw(l,size,font) for l in L_); th=size*inter*len(L_); W,H=tw+pad*2,th+pad*1.5
    x0=x-W/2 if anc=='c' else x if anc=='i' else x-W; g=box(x0,y,x0+W,y+H); s.fill(g,BK if neg else WH); s.contour(g,w,.1)
    for i,l in enumerate(L_): s.text(l,x0+W/2,y+pad*.75+size*inter*(i+.5)+size*.34,size,font,WH if neg else BK)
    return x0,y,W,H
# ---------------- cartel de se busca ----------------
def brava(s,x,y,k=1):
    """moneda oficial: la patata brava"""
    with s.at(x,y,k):
        s.ink([(8,-20),(18,-40)],5,.9,.7); g=s.shape([(-24,2),(-18,-20),(6,-26),(26,-12),(28,12),(10,26),(-14,24)],WH,5); q=poly([(-22,-6),(-14,-22),(8,-27),(26,-12),(27,2),(18,6),(12,0),(5,14),(-2,2),(-10,8),(-16,-2)]); s.fill(q,BK)
def papel(w,h,R):
    P=[]
    for (a,b),(c,d) in zip([(0,0),(w,0),(w,h),(0,h)],[(w,0),(w,h),(0,h),(0,0)]):
        n=int(math.hypot(c-a,d-b)/26); nx,ny=(d-b),-(c-a); l=math.hypot(nx,ny); nx/=l;ny/=l
        for i in range(n):
            t=(i+R.uniform(-.2,.2))/n if i else 0; k=R.uniform(-2.5,2.5)-(R.random()<.09)*R.uniform(7,15); P.append((a+(c-a)*t+nx*k,b+(d-b)*t+ny*k,1))
    return Polygon([p[:2] for p in P])
def cartel(s,x,y,sc,rot,dib,nombre,apodo,premio,estado='VIVA O CON AGUJETAS',esc=1,dx=0,dy=0,seed=1,fondo='foco',sombra=True):
    w,h=620,880; R=random.Random(seed)
    with s.at(x,y,sc,rot):
        s.c.translate(-w/2,-h/2); pg=papel(w,h,R)
        if sombra:
            sh=affinity.translate(pg,13,15); s.fill(sh,BK)
        s.fill(pg); 
        with s.clip(pg):
            s.grad(pg,lambda a,b:max(0,.17*(1-min(a,w-a,b,h-b)/52)),5.4)
            for i in range(7): a,b,r=R.uniform(0,w),R.uniform(0,h),R.uniform(6,24); s.tone(Point(a,b).buffer(r),.09,5.4,False)
        s.contour(pg,5,.2)
        encaja(s,'SE BUSCA',w/2,136,w*.83,'Rye-Regular',160)
        F=box(54,164,w-54,h*.668); s.fill(F)
        cx,cy=w/2,(164+h*.668)/2
        if fondo=='foco': foco(s,F,cx,cy,150,150,70,(8,34),.5)
        elif fondo=='trama': s.grad(F,lambda a,b:.55*(1-(b-164)/430))
        elif fondo=='negro': s.fill(F,BK); foco(s,F,cx,cy,170,170,60,(6,26),.6,WH)
        elif fondo=='rayas': s.hatch(F,-45,15,5,.9,.9,0)
        elif fondo=='velocidad': veloz(s,F,0,70,(2,10),(.5,1.2))
        with s.clip(F):
            with s.at(cx+dx,cy+dy,esc): dib(s)
        s.contour(F,11,.12)
        s.text(estado,w/2,h*.668+45,35 if len(estado)<21 else 31,'Rye-Regular',track=2)
        encaja(s,nombre,w/2,h*.668+(141 if set(nombre)&set('ÁÉÍÓÚ') else 137),w*.80,'Rye-Regular',80 if set(nombre)&set('ÁÉÍÓÚ') else 100)
        encaja(s,apodo,w/2,h*.668+182,w*.80,'Rye-Regular',34)
        pw=s.textw(premio,64,'Rye-Regular'); brava(s,w/2-pw/2-24,h*.668+229,.92); s.text(premio,w/2+26,h*.668+252,64,'Rye-Regular')
        s.text('CLUB VOLEIBOL GUADARRAMA · RAZÓN: PABELLÓN MUNICIPAL',w/2,h-17,14,'Rye-Regular')
