from cabezas import *
FINA=('media','sonrisa','tierna','onda','recta','mueca','beso')
def _barba(s,F,J,n=1):
    pass
def trazos_barba(s,edge,ins,sp=5.2,l=11,w=3.2,rows=3,ang=lambda t:95):
    """barba de pocos días recortada: hileras de rayitas que siguen la mandíbula"""
    q=along(flat(edge,False),sp/s.k**s.a); d=np.gradient(q,axis=0); L_=np.hypot(d[:,0],d[:,1]); nx,ny=-d[:,1]/L_*ins,d[:,0]/L_*ins
    for r in range(rows):
        for i in range(len(q)):
            t=i/(len(q)-1); o=2+r*7.2+s.R.uniform(-1.4,1.4); a=math.radians(ang(t)+s.R.uniform(-9,9)); x=q[i,0]+nx[i]*o+(r%2)*2; y=q[i,1]+ny[i]*o; m=l*(1-.14*r)*s.R.uniform(.75,1.1)
            s.ink([(x-math.cos(a)*m/2,y-math.sin(a)*m/2),(x+math.cos(a)*m/2,y+math.sin(a)*m/2)],w,.8,.1,L=.8)
def bigote(s,f,n=9):
    """dos mitades de rayitas inclinadas"""
    for sd in(-1,1):
        for i in range(n):
            u=.1+.72*i/(n-1); top=f(sd*u,-.98+.32*u*u); bot=f(sd*(u+.1),-.52+.42*u*u)
            s.ink([top,((top[0]+bot[0])/2+sd*1.5,(top[1]+bot[1])/2),bot],3.6,.75,.1,L=.8)
def corto(p,ky=.70,kx=.62):
    """recorta el largo de las púas"""
    x,y=p[0],p[1]
    if y<-104: y=-104+(y+104)*ky
    if abs(x)>102: x=math.copysign(102+(abs(x)-102)*kx,x)
    return (x,y)+tuple(p[2:])
def puas(s,P,brillos,w=6.2):
    P=[corto(p) for p in P]; brillos=[([corto(q) for q in p],ws) for p,ws in brillos]
    g=poly(P); s.fill(g,BK); s.contour(g,w,.1)
    with s.clip(g):
        for p,ws in brillos: s.fill(limb(p,ws))
    return g
def oreja(s,x,y,sc=1,flip=False,rot=0):
    with s.at(x,y,sc,rot,flip):
        s.shape([(-14,-22),(2,-33),(19,-26),(22,-2),(12,20),(0,31),(-13,20)],WH,5)
        s.ink([(-4,-17),(7,-22),(13,-10),(8,6),(0,14)],3,.2,.1); s.ink([(-7,-3),(1,-5),(3,5)],2.8,.2,.1)
# ---------------- TRES CUARTOS (mira a la izquierda) ----------------
def cabeza34(s,ojos='n',boca_='grin',cejas='n',gx=-.2,gy=.02,ojos2=None,rub=0,gotas=0,venas=0,sombra=False,**_):
    j={'grito':16,'risa':10,'gag':104}.get(boca_,0)
    J=lambda x,y:(x,y+(j*min(1,max(0,(y-48)/84))))
    oreja(s,102,12,1,rot=6)
    F=[J(*p) for p in [(-78,-70),(-90,-40),(-84,-14),(-92,12),(-90,48),(-80,84),(-62,114),(-40,133),(-12,138),(18,130),(54,106),(80,72),(93,30),(98,-10),(98,-50),(70,-104),(0,-118),(-60,-104)]]
    g=poly(F); s.fill(g,WH)
    with s.clip(g):
        s.hatch(poly([(-100,-120),(104,-120),(100,-52),(70,-66),(20,-60),(-30,-66),(-70,-50),(-100,-40)]),-72,6.5,2.5,.9,.1,.5)
        if sombra: s.hatch(poly([(20,-30),(104,-60),(104,140),(10,150)]),-60,8,2.7,.1,.9)
        s.feather([(94,22),(88,46),J(78,70)],200,26,6.5,2.5)
    edge=[J(*p) for p in [(94,34),(80,72),(54,106),(18,130),(-12,138),(-40,133),(-62,114),(-80,84),(-88,60)]]
    trazos_barba(s,edge,1,rows=3,ang=lambda t:72+46*t)
    s.contour(g,7)
    if boca_!='gag': trazos_barba(s,[J(-34,118),J(-18,122),J(2,118)],-1,5,9,3,2,lambda t:90)
    if rub: rubor(s,-66,46,4,6.5,15); rubor(s,36,48,6,7.5,17)
    if ojos in('susto','gagojo'): ojo(s,ojos,36,2,48,50,1,False,gx,gy); ojo(s,ojos,-46,2,39,50,-1,False,gx,gy)
    else: ojo(s,ojos2 or ojos,34,6,54,44,1,False,gx,gy); ojo(s,ojos,-50,6,39,44,-1,False,gx,gy)
    ceja(s,cejas,34,-25,66,1,False); ceja(s,cejas,-52,-25,46,-1,False)
    s.ink([(-22,-2),(-28,20),(-44,42),(-52,51,1),(-46,58),(-30,58)],4.6,.05,.3); s.ink([(-20,46),(-14,52),(-20,58)],3.4,.1,.2)
    f=mapper(-22,96,52,56,33); bigote(s,mapper(-24,96,50,56,33))
    boca(s,boca_,mapper(-20,98,36,46,30) if boca_ in FINA else f)
    # pelo: degradado lateral + púas
    lado=poly([(84,-66),(104,-70),(112,-40),(108,-14),(94,-6),(90,18),(84,14),(86,-20),(80,-44)]); s.fill(lado,WH); s.hatch(lado,80,4.6,3,.9,.4,.2); s.contour(lado,3)
    P=[(-88,-34,1),(-98,-66),(-118,-78,1),(-96,-90),(-112,-122,1),(-82,-118),(-88,-152,1),(-58,-138),(-52,-176,1),(-26,-150),(-6,-190,1),(16,-154),(44,-184,1),(56,-148),(92,-164,1),(92,-128),(128,-128,1),(114,-98),(140,-82,1),(116,-64),(120,-34),(108,-20,1),(104,-46),(88,-62),(80,-40,1),(66,-74),(50,-56,1),(36,-82),(12,-52,1),(2,-80),(-24,-50,1),(-32,-78),(-58,-44,1),(-66,-70)]
    puas(s,P,[([(-86,-104),(-60,-112),(-34,-100)],[0,5,0]),([(-20,-128),(-8,-150),(-6,-172)],[0,5,0]),([(20,-104),(48,-118),(78,-112)],[0,6,0]),([(38,-140),(46,-156),(46,-170)],[0,4,0]),([(82,-128),(94,-140),(92,-152)],[0,4,0]),([(-70,-128),(-80,-138),(-84,-146)],[0,3.5,0]),([(-14,-96),(6,-108),(24,-124)],[0,4,0]),([(96,-92),(112,-96),(124,-90)],[0,4,0])])
    if gotas: gota(s,96,-70,14,18)
    if gotas>1: gota(s,-112,-40,12,-24)
    if venas: vena(s,64,-86,15)
# ---------------- FRENTE ----------------
def cabeza0(s,ojos='n',boca_='sonrisa',cejas='n',gx=0,gy=.02,ojos2=None,rub=0,gotas=0,venas=0,**_):
    j={'grito':16,'risa':10,'gag':104}.get(boca_,0)
    J=lambda x,y:(x,y+(j*min(1,max(0,(y-48)/84))))
    oreja(s,102,10,1,rot=6); oreja(s,-102,10,1,True,6)
    F=[J(*p) for p in [(-92,-50),(-95,0),(-92,44),(-80,84),(-54,116),(-22,136),(0,139),(22,136),(54,116),(80,84),(92,44),(95,0),(92,-50),(60,-108),(0,-120),(-60,-108)]]
    g=poly(F); s.fill(g,WH)
    with s.clip(g):
        s.hatch(poly([(-100,-120),(100,-120),(100,-46),(60,-62),(0,-56),(-60,-62),(-100,-46)]),-72,6.5,2.5,.9,.1,.5)
        s.feather([(94,20),(90,46),J(80,72)],200,24,6.5,2.5)
    trazos_barba(s,[J(*p) for p in [(92,44),(80,84),(54,116),(22,136),(0,139),(-22,136),(-54,116),(-80,84),(-92,44)]],1,rows=3,ang=lambda t:70+40*t)
    s.contour(g,7)
    if boca_!='gag': trazos_barba(s,[J(-16,122),J(0,125),J(16,122)],-1,5,9,3,2,lambda t:90)
    if rub: rubor(s,-54,48,6,7,16); rubor(s,54,48,6,7,16)
    if ojos in('susto','gagojo'): ojo(s,ojos,-43,2,46,50,-1,False,gx,gy); ojo(s,ojos,43,2,46,50,1,False,gx,gy)
    else: ojo(s,ojos,-43,6,52,44,-1,False,gx,gy); ojo(s,ojos2 or ojos,43,6,52,44,1,False,gx,gy)
    ceja(s,cejas,-46,-25,62,-1,False); ceja(s,cejas,46,-25,62,1,False)
    s.ink([(12,-4),(16,18),(20,40),(22,50,1),(8,58),(-8,56)],4.4,.05,.3); s.ink([(-18,46),(-23,53),(-16,58)],3.4,.1,.2)
    f=mapper(0,97,54,54,33); bigote(s,f); boca(s,boca_,mapper(0,99,40,40,30) if boca_ in FINA else f)
    for g_ in(1,-1):
        lado=poly([(g_*84,-60),(g_*102,-66),(g_*110,-36),(g_*106,-14),(g_*98,-6),(g_*94,16),(g_*88,12),(g_*90,-20),(g_*82,-42)]); s.fill(lado,WH); s.hatch(lado,90,4.6,3,.9,.4,.2); s.contour(lado,3)
    P=[(-92,-30,1),(-102,-60),(-126,-72,1),(-106,-88),(-122,-118,1),(-92,-120),(-98,-152,1),(-66,-140),(-60,-178,1),(-32,-154),(-12,-192,1),(12,-156),(40,-186,1),(52,-150),(86,-166,1),(86,-130),(120,-130,1),(106,-98),(130,-80,1),(106,-64),(102,-46),(92,-30,1),(82,-62),(62,-50,1),(50,-80),(26,-52,1),(14,-82),(-10,-52,1),(-20,-82),(-46,-50,1),(-54,-78),(-78,-46,1),(-84,-60)]
    puas(s,P,[([(-90,-104),(-64,-114),(-38,-102)],[0,5,0]),([(-26,-130),(-14,-152),(-12,-174)],[0,5,0]),([(16,-106),(44,-120),(74,-114)],[0,6,0]),([(34,-142),(42,-158),(41,-172)],[0,4,0]),([(76,-130),(88,-142),(86,-154)],[0,4,0]),([(-78,-130),(-90,-140),(-95,-146)],[0,3.5,0])])
    if gotas: gota(s,100,-66,14,18)
    if venas: vena(s,60,-84,15)
