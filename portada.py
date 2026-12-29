from paginas import *
def nube(s,C,base,w=6,ton=.16):
    """cúmulo a lo Oda: C = [(x,y,r)...]"""
    x0,x1=C[0][0]-C[0][2]*.6,C[-1][0]+C[-1][2]*.6; n=max(3,int((x1-x0)/62)); g=unary_union([Point(x,y).buffer(r) for x,y,r in C]+[Point(x0+(x1-x0)*i/n,base+6*math.sin(i*2.3)).buffer(38+9*math.sin(i*1.7)) for i in range(n+1)]+[box(x-r*.8,y,x+r*.8,base+10) for x,y,r in C]).buffer(6).buffer(-9).buffer(3); g=Polygon(g.exterior) if g.geom_type=='Polygon' else g; s.fill(g)
    with s.clip(g):
        s.grad(g,lambda a,b:max(0,ton*(1-(base-b)/170)))
        for x,y,r in C: s.ink([(x+r*.72*math.cos(t),y+r*.72*math.sin(t)) for t in np.linspace(2.2,3.7,8)],3.4,.1,.2); s.ink([(x+r*.5*math.cos(t),y+r*.5*math.sin(t)) for t in np.linspace(2.5,3.6,6)],2.6,.1,.2)
    s.contour(g,w); return g
def monte(s,P,base,w=6,seed=1):
    """pico nevado con sombra negra a un lado; P = [(x,y)...] cresta"""
    R=random.Random(seed); g=Polygon([(P[0][0],base)]+P+[(P[-1][0],base)]).buffer(0); s.fill(g)
    with s.clip(g):
        for i in range(1,len(P)-1):
            (x0,y0),(x,y),(x1,y1)=P[i-1],P[i],P[i+1]
            if y<y0 and y<y1: # cumbre
                h=max(y0,y1)-y; q=[(x,y,1)]; yy=y; xx=x
                for k in range(5): yy+=h*.16; q.append((x+(x1-x)*(yy-y)/max(1,y1-y)*.18+R.uniform(-.06,.1)*h,yy,1)); yy+=h*.06; q.append((x+(x1-x)*(yy-y)/max(1,y1-y)*.42+R.uniform(0,.08)*h,yy-h*.05,1))
                q+= [(x1+60,y1+h*.6,1),(x1+20,y1,1)]; s.fill(poly(q),BK)
                for k in range(5): a=x-h*(.12+.13*k); s.ink([(a,y+h*(.34+.13*k)),(a-h*.05,y+h*(.46+.14*k)),(a+h*.02,y+h*(.6+.13*k))],4,.1,.2)
        s.grad(g,lambda a,b:max(0,.45*(b-base+190)/190))
    s.contour(g,w); return g
def ola(s,x,y,k=1,flip=False,rot=0):
    """ola rizada con espuma"""
    with s.at(x,y,k,rot,flip):
        g=poly([(-620,420,1),(-560,190),(-420,20),(-250,-110),(-60,-170),(110,-140),(205,-50),(196,40),(140,80),(150,18),(110,-38),(34,-48),(-20,6),(-6,90),(80,190),(260,270),(520,300),(700,420,1)]); s.fill(g)
        with s.clip(g):
            for j in range(9):
                t=j/8; P=[(-560+70*t+30,430),(-500+110*t,190+40*t),(-360+140*t,30+70*t),(-210+150*t,-90+80*t),(-50+90*t,-150+86*t)]
                if j<6: P+= [(90+8*t,-126+72*t),(176-34*t,-50+22*t)]
                s.ink(P,7-3*t,.15,.1)
            s.fill(poly([(-6,90),(80,190),(260,270),(560,304),(330,300),(150,262),(30,200),(-40,130),(-60,60),(-40,20)]),BK)
            for j in range(6): s.ink([(-70+10*j,150+34*j),(90+50*j,280+26*j),(330+70*j,340+16*j)],4.4,.1,.1)
        s.contour(g,7)
        E=[(206,40,26),(176,84,34),(128,96,24),(224,-14,20),(214,-70,24),(166,-112,30),(108,-150,26),(40,-176,24),(150,60,18),(236,92,14),(196,130,16),(262,30,10),(150,142,10)]
        for a,b,r in E: q=Point(a,b).buffer(r); s.fill(q)
        q=unary_union([Point(a,b).buffer(r) for a,b,r in E[:9]]).buffer(-2).buffer(2); s.fill(q); s.contour(q,5.4)
        for a,b,r in E[9:]: s.contour(Point(a,b).buffer(r),4)
        for a,b,r in E[:9]: s.ink([(a+r*.6*math.cos(t),b+r*.6*math.sin(t)) for t in np.linspace(.4,2.6,7)],2.8,.1,.1)
def espuma(s,P,r=30,seed=2):
    R=random.Random(seed); C=[]
    for (a,b),(c,d) in zip(P,P[1:]):
        n=max(1,int(math.hypot(c-a,d-b)/(r*1.05)))
        for i in range(n): t=i/n; C.append((a+(c-a)*t,b+(d-b)*t+R.uniform(-.3,.3)*r,r*R.uniform(.7,1.25)))
    g=unary_union([Point(*c[:2]).buffer(c[2]) for c in C]).buffer(-2).buffer(2); s.fill(g); s.contour(g,5.4)
    for a,b,q in C: s.ink([(a+q*.6*math.cos(t),b+q*.6*math.sin(t)) for t in np.linspace(.5,2.6,7)],2.8,.1,.1)
def logo(s,t,x,y,size,rot=0,arco=0,bola=(),jit=.02,sombra=16,o1=13,o2=11,track=0,seed=1,font='DelaGothicOne-Regular',rayas=True):
    """rótulo del título: letras con volumen, balón en lugar de la O"""
    R=random.Random(seed); f=skia.Font(face(font),size); g=f.textToGlyphs(t); W=list(f.getWidths(g)); 
    for i in bola: W[i]=size*.86
    tot=sum(W)+track*(len(t)-1); X=-tot/2; ps=[]; B=[]
    for i,(gi,wi) in enumerate(zip(g,W)):
        u=(X+wi/2)/(tot/2); k=1+R.uniform(-jit,jit); cy=arco*u*u*size+R.uniform(-jit,jit)*size*.5; q=skia.Path()
        if i in bola: B.append((X+wi/2,cy-size*.0,size*.40)); q.addCircle(X+wi/2,cy,size*.40)
        else:
            p=f.getPath(gi)
            if p: m=skia.Matrix(); m.preTranslate(X+wi/2,cy); m.preRotate(arco*u*60+R.uniform(-jit,jit)*60); m.preScale(k,k*1.06); m.preTranslate(-wi/2,size*.365); p.transform(m,q)
        ps.append(q); X+=wi+track
    with s.at(x,y,1,rot):
        al=skia.Path(); [al.addPath(p) for p in ps]
        S=skia.Paint(Color=WH,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=(o1+o2)*2+18,StrokeJoin=skia.Paint.kRound_Join)
        for d in range(0,sombra+1,3): s.c.save(); s.c.translate(d,d*1.25); s.c.drawPath(al,S); s.c.restore()
        for d in range(sombra,-1,-2): s.c.save(); s.c.translate(d,d*1.25); s.drawp(al,None,out=o1+o2,outcol=BK); s.c.restore()
        s.drawp(al,WH,out=o2*.55,outcol=WH); s.drawp(al,BK,out=0); 
        s.c.save(); s.c.clipPath(al,skia.ClipOp.kIntersect,True); b=al.getBounds()
        for p in ps:
            q=skia.Path(p); s.c.save(); s.c.translate(-size*.022,-size*.028); s.c.drawPath(q,skia.Paint(Color=WH,AntiAlias=True)); s.c.restore()
        if rayas: s.grad(box(b.left()-20,b.top()-20,b.right()+20,b.bottom()+20),lambda a,c:max(0,.42*(c-b.centerY()+size*.02)/(size*.4)),6.4)
        s.c.restore()
        for a,c,r in B: balon(s,a,c,r*1.03,(28,30,14),w=8)
    return tot
def emblema(s,x,y,k=1):
    """balón sobre dos antenas de red cruzadas y pico nevado"""
    with s.at(x,y,k):
        for g_ in(1,-1):
            A,B=(-190*g_,-150),(190*g_,150); q=limb([A,B],[30,30]); s.fill(q)
            for i in range(9):
                if i%2: s.fill(limb([mid(A,B,i/9),mid(A,B,(i+1)/9)],[30,30]).intersection(q),BK)
            s.contour(q,6)
        balon(s,0,0,122,(20,28,8),w=8)
def barco(s,crew):
    """proa vista de frente y desde abajo"""
    tip=(1050,2140); L=lambda t:(1050-1180*t,2140+190*t**1.25); R_=lambda t:(1050+1180*t,2140+190*t**1.25)
    crew()
    casco=[]
    for sg,F in((-1,L),(1,R_)):
        e=lambda v,t:(1050+sg*(1180*t*(1-.62*v**1.1)+8),F(t)[1]+v*(860-40*t)) # v 0 borda, 1 quilla
        q=Polygon([e(0,t) for t in np.linspace(0,1,14)]+[e(v,1) for v in np.linspace(0,1,14)][1:]+[e(1,t) for t in np.linspace(1,0,10)][1:]+[e(v,0) for v in np.linspace(1,0,10)][1:-1]).buffer(0); casco.append(q); s.tone(q,.34 if sg<0 else .5)
        with s.clip(q):
            for v in np.linspace(.17,.96,11): s.ink([e(v,t) for t in np.linspace(0,1,10)],5.4,.9,.9)
            for i in range(46): v0=s.R.randrange(11); v=.17+.079*v0; t=s.R.uniform(.05,.98); s.ink([e(v,t),e(v+.079,t)],4,.9,.9)
            for i in range(120): v=s.R.uniform(.14,1); t=s.R.uniform(.0,.9); s.ink([e(v,t),e(v+.004,t+.05),e(v,t+s.R.uniform(.06,.16))],2.4,.1,.1)
            b=[e(.0,t) for t in np.linspace(0,1,14)]+[e(.135,t) for t in np.linspace(1,0,14)]; s.fill(Polygon(b),WH)
            b2=[e(.135,t) for t in np.linspace(0,1,14)]+[e(.165,t) for t in np.linspace(1,0,14)]; s.fill(Polygon(b2),BK)
            for t in np.linspace(.08,.98,12): a=e(.068,t); s.dot(a[0],a[1],7)
            s.hatch(Polygon([e(0,0),e(0,.10),e(1,.10),e(1,0)]).buffer(0),-60,8,3.4,.6,.1,.3)
        s.contour(q,8)
        # nombre
        T='CLUB VOLEIBOL' if sg<0 else 'GUADARRAMA'
        p,w=s.textpath(T,100,'Rye-Regular',4); 
        f=lambda x,y,w=w,sg=sg,e=e: e(.315+.105*(y/72),(.70-.50*x/w) if sg<0 else (.20+.50*x/w))
        s.drawp(s.warp(p,f),WH,out=8,outcol=BK)
    # tajamar
    q=poly([(1022,2130,1),(1078,2130,1),(1084,2500),(1066,3000,1),(1034,3000,1),(1016,2500)]); s.fill(q); s.hatch(q,-58,8,3,.9,.2,.3); s.contour(q,7)
    return casco
def portada(sc=.5):
    s=Lienzo(2100,2970,sc); H=box(0,0,2100,2970)
    # cielo
    s.grad(box(0,0,2100,1500),lambda x,y:.46*max(0,1-y/1450)); foco(s,H,1050,1500,430,560,120,(10,40),.5,WH); foco(s,box(0,0,2100,2100),1050,1500,760,820,90,(3,12),.6)
    nube(s,[(-20,1420,110),(120,1350,130),(270,1300,120),(400,1370,100),(520,1440,70)],1490); nube(s,[(1560,1440,70),(1690,1350,110),(1840,1280,140),(2000,1340,130),(2130,1420,100)],1490)
    monte(s,[(-60,1900),(60,1700),(150,1590),(230,1680),(330,1540),(450,1720),(560,1660),(700,1850),(820,1960)],2320,seed=3); monte(s,[(1240,1960),(1390,1800),(1500,1690),(1590,1760),(1720,1560),(1850,1730),(1940,1650),(2060,1800),(2180,1900)],2320,seed=5)
    # palo y vela
    q=limb([(1050,1040),(1050,2200)],[34,44]); s.tone(q,.5); s.contour(q,7)
    v=poly([(700,1230,1),(1050,1210),(1400,1230,1),(1440,1480),(1420,1760,1),(1240,1700),(1050,1686),(860,1700),(680,1760,1),(660,1480)]); s.fill(v)
    with s.clip(v):
        for g_ in(1,-1):
            for i in range(4): s.ink([(1050+g_*(330-i*36),1238),(1050+g_*(362-i*52),1480),(1050+g_*(340-i*70),1740)],4,.1,.1)
        s.grad(v,lambda x,y:.34*max(0,abs(x-1050)-210)/180)
    s.contour(v,8); y_=limb([(640,1226),(1050,1206),(1460,1226)],[20,30,20]); s.tone(y_,.5); s.contour(y_,6); emblema(s,1050,1470,1.02)
    for g_ in(1,-1): s.ink([(1050+g_*400,1226),(1050+g_*700,2240)],5,.9,.9); s.ink([(1050+g_*370,1750),(1050+g_*560,2230)],5,.9,.9)
    # tripulación en la borda
    def crew():
        X=[(b_santi,110,2130,.60,dict()),(b_nuria,322,2098,.62,dict(ojos='mimo')),(b_paula,560,2068,.62,dict(ojos='mimo')),(b_marta,800,2052,.62,dict(ojos='feliz',boca_='grito')),(b_javi,1300,2040,.60,dict(ojos='feliz',boca_='risa')),(b_hector,1590,2040,.66,dict()),(b_rafa,1900,2100,.62,dict())]
        for f,x,y,k,c in X:
            with s.at(x,y,k): f(s,**c)
    barco(s,crew)
    # mascarón: balón con Sofía
    with s.at(1050,1935,.86): figura(s,'sofia',dict(bi=(-140,-168),bd=(140,168),pi=(-58,14),pd=(58,-14),lean=0),cara=dict(ojos='n',boca_='risa',cejas='alta'),tono=0,sup='blanca',inf='largo',rayas=True,mano_i=('uve',0),mano_d=('uve',0))
    balon(s,1050,2400,176,(24,-28,12),w=11)
    # mar
    ola(s,300,2795,1.02); ola(s,1820,2790,1.06,flip=True); espuma(s,[(560,2900),(760,2840),(930,2890),(1050,2830),(1180,2890),(1340,2836),(1560,2900)],44)
    s.fill(box(0,2925,2100,2970),WH); espuma(s,[(-20,2950),(700,2962),(1400,2956),(2120,2950)],40,seed=9)
    # protagonistas
    with s.at(570,1135,1.17,-4,flip=True): figura(s,'pablo',dict(bi=(-128,-152),bd=(70,150),pi=(-64,56),pd=(26,92),sd=-8,hd=8,lean=6,bend=-8),num='14',cara=dict(ojos='n',boca_='grin',cejas='alta'),mano_i=('abierta',0),mano_d=('puño',0),vendas=True)
    with s.at(1535,1165,1.24,4): figura(s,'claudia',dict(bi=(-126,-150),bd=(62,150),pi=(-60,56),pd=(30,98),sd=-8,hd=8,lean=5,bend=-8),num='7',cara=dict(ojos='n',boca_='risa',cejas='alta'),mano_i=('abierta',0),mano_d=('puño',0),cae=70)
    for a0,r in((200,186),(210,206),(300,186),(296,208)): s.ink([(1050+r*math.cos(math.radians(a0+t)),905+r*math.sin(math.radians(a0+t))) for t in np.linspace(0,40,9)],8,.05,.05)
    balon(s,1050,905,160,(30,30,20),w=11)
    # faldón
    q=Polygon([(330,2768),(1770,2740),(1782,2862),(342,2890)]); 
    for g_,X in((-1,336),(1,1776)): 
        k=Polygon([(X-g_*40,2790),(X+g_*110,2782),(X+g_*70,2836),(X+g_*116,2894),(X-g_*40,2904)]); s.fill(k,BK); s.contour(k,5)
    s.fill(q.buffer(9,join_style=2),WH); s.fill(q,BK)
    with s.at(1056,2838,1,-1.1): s.text('BALONAZOS, BRAVAS Y AMOR EN LA SIERRA',0,0,62,'Bangers-Regular',WH,track=5)
    # título
    logo(s,'COMO CONOCÍ',1050,222,200,rot=-2,arco=.10,bola=(6,),track=2)
    logo(s,'A TU PADRE',1040,520,250,rot=-2,arco=.08,track=2,seed=4,sombra=22,o1=16,o2=13)
    return s
def dedos(s,x,y,k=1,flip=False):
    """cuatro dedos agarrando un borde"""
    with s.at(x,y,k,flip=flip):
        for i,(a,h) in enumerate(((-45,34),(-15,44),(15,42),(43,30))):
            q=cap((a,-16),(a*.97,h),14.5,13); s.fill(q); s.contour(q,5.4); s.ink([(a-8,h+1),(a,h-7),(a+8,h+1),(a+6,h+9)],2.6,.3,.3); s.ink([(a-9,2),(a,5),(a+9,2)],2.4,.3,.3)
def magdalena(s,x,y,k=1):
    with s.at(x,y,k):
        g=s.shape([(-44,4,1),(44,4,1),(32,62,1),(-32,62,1)],WH,5.4)
        for i in range(-3,4): s.ink([(i*12.4,6),(i*9.2,60)],3.4,.7,.7)
        g=s.shape([(-54,2),(-52,-26),(-30,-44),(-8,-62),(14,-60),(32,-44),(52,-24),(54,2),(28,14),(0,10),(-28,14)],WH,5.8); s.tone(g,.24); s.contour(g,5.8)
        for a,b in((-26,-24),(-6,-38),(14,-26),(30,-14),(-14,-10),(6,-12)): s.ink([(a-4,b),(a+5,b-3)],4,.6,.6)
def dedicatoria(sc=.5):
    s=Lienzo(2100,2970,sc); H=box(0,0,2100,2970)
    s.grad(box(0,0,2100,1300),lambda x,y:.50*max(0,1-math.hypot((x-1050)/980,(y-640)/600)**2)); foco(s,box(100,100,2000,1000),1050,760,800,520,100,(8,34),.4,WH)
    # asomados
    with s.persp(640,560,1.42,0,0,-5): b_claudia(s,ojos='n',ojos2='feliz',boca_='grin',cejas='alta')
    with s.persp(1440,505,1.36,0,0,4,flip=True): b_pablo(s,ojos='feliz',boca_='grin',cejas='alta')
    R=random.Random(12); w,h=1640,1890; pg=affinity.translate(papel(w,h,R),230,846); s.fill(affinity.translate(pg,20,24),BK); s.fill(pg)
    with s.clip(pg):
        s.grad(pg,lambda a,b:max(0,.20*(1-min(a-230,230+w-a,b-846,846+h-b)/84)),6)
    s.contour(pg,8,.2)
    encaja(s,'DEDICATORIA',1050,1050,1180,'Rye-Regular',190)
    for g_ in(1,-1): s.ink([(1050+g_*70,1112),(1050+g_*330,1108),(1050+g_*640,1112)],6,.9,.05)
    q=poly(estrella(1050,1111,9,25,5,None,1,0,-math.pi/2)); s.fill(q,BK)
    for x in(420,560,720): dedos(s,x,850,1.0) if x!=560 else None
    for x in(1290,1650): dedos(s,x,850,1.12,flip=True)
    # rincón de recuerdos
    sombra_suelo(s,420,2790,300,.10); botella(s,300,2618,1.75,-4); balon(s,470,2640,142,(24,30,-16),w=8); magdalena(s,650,2712,1.12)
    # Sofía con el rotulador
    sombra_suelo(s,1770,2800,230,.10)
    def lapiz(s,J,t,b):
        x=J['bi'][2][0]-14; q=Polygon([(x-22,-190),(x+22,-190),(x+22,430),(x-22,430)]); s.fill(q); s.tone(box(x+4,-190,x+22,430),.36); s.contour(q,6); s.ink([(x-6,-188),(x-6,428)],3,.9,.9)
        p=Polygon([(x-22,-190),(x,-268),(x+22,-190)]); s.fill(p); s.contour(p,6); s.fill(Polygon([(x-7,-243),(x,-270),(x+7,-243)]),BK); g=Polygon([(x-22,404),(x+22,404),(x+22,452),(x-22,452)]); s.fill(g,BK); s.contour(g,6)
    with s.at(1780,2290,1.02): figura(s,'sofia',dict(bi=(-104,-128),bd=(42,-40),pi=(-9,-7),pd=(11,8),sd=-3,hd=3,lean=0),cara=dict(ojos='n',boca_='risa',cejas='alta'),tono=0,sup='blanca',inf='largo',rayas=True,mano_i=('coge',34),mano_d=('puño',-30),antes=lapiz)
    return s
if __name__=='__main__':
    sc=float(sys.argv[2]) if len(sys.argv)>2 else .5
    for n in (sys.argv[1] if len(sys.argv)>1 else '0,d').split(','): {'0':portada,'d':dedicatoria}[n](sc).save(f'f_{n}.png')
