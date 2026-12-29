from figura import *
def J_(b): return {'grito':16,'risa':10,'gag':100}.get(b,0)
def rostro(s,F,j,y0=46,dy=70,flequillo=None,sombra=True,w=6.6,lado=1,tono=None):
    J=lambda x,y:(x,y+(j*min(1,max(0,(y-y0)/dy))))
    g=poly([J(*p) for p in F]); s.fill(g,WH)
    if tono: s.tone(g,tono,5.2)
    with s.clip(g):
        if flequillo: s.hatch(poly(flequillo),-72,6.5,2.4,.9,.1,.5)
        if sombra:
            R=[p for p in F if p[0]*lado>40 and 20<p[1]<110]; R=sorted(R,key=lambda p:p[1]); s.feather([J(*p) for p in R],205 if lado>0 else -25,24,6.5,2.4) if len(R)>1 else None
    s.contour(g,w); return g,J
def simF(L): return [(-x,y) for x,y in L[::-1]]+[p for p in L]
def oreja(s,x,y,sc=1,flip=False,rot=0): Pa.oreja(s,x,y,sc,flip,rot)

def marta(s,ojos='redondo',boca_='grin',cejas='alta',gx=.1,gy=0,rub=0,gotas=0,venas=0,ojos2=None,atras=True,**_):
    if atras: # coleta-piña
        P=[(-22,-128),(-62,-150),(-98,-158,1),(-78,-178),(-112,-208,1),(-70,-210),(-84,-250,1),(-40,-232),(-30,-282,1),(0,-240),(30,-286,1),(42,-236),(88,-256,1),(74,-214),(118,-212,1),(82,-180),(104,-158,1),(62,-150),(22,-128)]
        Pa.puas(s,P,[([(-20,-150),(-50,-180),(-76,-196)],[0,7,0]),([(-6,-150),(-16,-200),(-28,-252)],[0,7,0]),([(8,-150),(22,-200),(28,-256)],[0,7,0]),([(20,-150),(52,-184),(84,-200)],[0,7,0])])
        s.shape([(-26,-140),(0,-148),(26,-140),(28,-118),(0,-122),(-28,-118)],WH,5); s.ink([(-10,-144),(-8,-122)],2.6,.5,.5); s.ink([(10,-144),(12,-122)],2.6,.5,.5)
    for g_ in(1,-1): oreja(s,g_*100,10,.86,g_<0,6)
    H=[(0,-124),(56,-110),(88,-60),(96,-4),(92,40),(74,76),(44,102),(14,114),(0,115)]
    g,J=rostro(s,simF(H[1:-1])[::1] if False else [(-x,y) for x,y in H[1:-1]][::1]+[(0,115)]+H[1:-1][::-1]+[(0,-124)],J_(boca_),flequillo=[(-96,-120),(96,-120),(96,-44),(50,-52),(0,-46),(-50,-52),(-96,-44)])
    if ojos in('susto','gagojo'): ojo(s,ojos,-42,-2,46,50,-1,True,gx,gy); ojo(s,ojos,42,-2,46,50,1,True,gx,gy)
    else: ojo(s,ojos,-42,4,54,58,-1,True,gx,gy); ojo(s,ojos2 or ojos,42,4,54,58,1,True,gx,gy)
    ceja(s,cejas,-44,-42,44,-1,True); ceja(s,cejas,44,-42,44,1,True)
    s.ink([(-5,38),(0,44),(6,39)],3.6,.2,.2)
    if rub: rubor(s,-56,52,5,7,15); rubor(s,56,52,5,7,15)
    boca(s,boca_,mapper(0,70,60,60,36),True)
    P=[(-96,10,1),(-104,-30),(-98,-84),(-62,-124),(0,-138),(62,-124),(98,-84),(104,-30),(96,10,1),(90,-34),(80,-58),(66,-34,1),(54,-66),(36,-40,1),(22,-72),(4,-42,1),(-10,-72),(-30,-40,1),(-44,-68),(-62,-36,1),(-78,-60),(-90,-34)]
    Pa.puas(s,P,[([(-80,-76),(-40,-98),(0,-102),(40,-98),(74,-80)],[0,7,10,7,0]),([(-60,-104),(-20,-120),(10,-122)],[0,4,0])])
    if gotas: gota(s,100,-60,13,18)
    if venas: vena(s,62,-90,14)

def nuria(s,ojos='mimo',boca_='media',cejas='n',gx=.1,gy=.1,rub=0,gotas=0,venas=0,ojos2=None,atras=True,**_):
    # melenita rubia impecable, puntas hacia dentro
    if atras:
        M=[]
        for g_ in(1,-1): M+=[([(g_*60,-90),(g_*112,-50),(g_*128,20),(g_*124,84),(g_*88,134)],[70,64,56,40,0]),([(g_*40,-60),(g_*92,0),(g_*102,70),(g_*66,124)],[70,64,50,0])]
        mechones(s,M,0,6.4,3,fill=WH)
        for g_ in(1,-1): s.hatch(poly([(g_*66,20),(g_*96,20),(g_*98,110),(g_*74,122)]),88,5,3,.9,.3,.3)
    H=[(56,-108),(84,-60),(88,-6),(84,42),(66,84),(38,112),(12,124)]
    g,J=rostro(s,[(-x,y) for x,y in H]+[(0,125)]+H[::-1]+[(0,-122)],J_(boca_),flequillo=[(-96,-120),(96,-120),(96,-30),(60,-34),(0,-52),(-60,-24),(-96,-20)])
    if ojos in('susto','gagojo'): ojo(s,ojos,-40,0,46,50,-1,True,gx,gy); ojo(s,ojos,40,0,46,50,1,True,gx,gy)
    else: ojo(s,ojos,-41,8,54,50,-1,True,gx,gy,.3); ojo(s,ojos2 or ojos,41,8,54,50,1,True,gx,gy,.3)
    ceja(s,cejas,-43,-26,50,-1,True); ceja(s,cejas,43,-26,50,1,True)
    s.ink([(6,18),(9,42),(12,52,1),(0,56)],4,.05,.3); s.dot(-34,72,2.8)
    boca(s,boca_,mapper(0,84,42,42,30),True)
    if rub: rubor(s,-52,50,5,7,15); rubor(s,52,50,5,7,15)
    M=[([(26,-140),(74,-124),(106,-76),(114,-8),(112,56),(86,116)],[20,40,44,38,32,0]),([(20,-112),(60,-96),(88,-54),(94,-8),(88,40)],[14,30,30,20,0]),
       ([(22,-140),(-34,-140),(-88,-108),(-112,-50),(-116,16),(-110,70),(-84,122)],[20,44,50,44,38,30,0]),([(18,-112),(-24,-100),(-64,-66),(-90,-22),(-96,30)],[14,34,34,24,0]),([(16,-104),(-8,-84),(-34,-54),(-62,-30)],[12,24,22,0])]
    mechones(s,M,0,6.4,3.2,fill=WH)
    for p in([(14,-128),(-50,-116),(-96,-60),(-108,10)],[(10,-118),(-40,-104),(-80,-54),(-98,0)],[(34,-128),(78,-104),(104,-50),(108,20)],[(-4,-134),(-64,-122),(-106,-60),(-116,30)]): s.ink(p,2.6,.05,.05,L=.5)
    for g_ in(1,-1): s.hatch(poly([(g_*100,30),(g_*126,20),(g_*122,60),(g_*100,96)]),84,6,2.6,.05,.8,.4)
    d=limb([(-122,-40),(-112,-84),(-70,-130),(0,-150),(70,-130),(112,-84),(120,-40)],[8,13,15,15,15,13,8]); s.fill(d,BK); s.contour(d,3)
    s.ink([(-60,-134),(0,-150),(40,-143)],3,.1,.1,col=WH)
    if gotas: gota(s,104,-50,13,18)
    if venas: vena(s,62,-84,14)

def paula(s,ojos='mimo',boca_='tierna',cejas='alta',gx=0,gy=0,rub=0,gotas=0,venas=0,ojos2=None,atras=True,**_):
    # pelo afro en nube
    R=random.Random(5); C=[]
    for i in range(17):
        a=math.pi*(.93+1.14*i/16); C.append(Point(150*math.cos(a)*.96,-48+140*math.sin(a)*.98).buffer(43+R.uniform(-5,6)))
    C+=[Point(0,-80).buffer(120)]
    g=unary_union(C); s.fill(g,BK); s.contour(g,6)
    with s.clip(g):
        for i in range(46):
            a=R.uniform(math.pi*.95,math.pi*2.05); d=R.uniform(108,176); x,y=d*math.cos(a),-48+d*math.sin(a)*.95; q=[(x+9*math.cos(t),y+8*math.sin(t)) for t in np.linspace(R.uniform(0,3),R.uniform(4,6),7)]; s.ink(q,2.8,.1,.1,col=WH)
    for g_ in(1,-1): oreja(s,g_*94,14,.86,g_<0,6); s.shape([(g_*96,44),(g_*108,58),(g_*96,72),(g_*84,58)],WH,3.6)
    H=[(54,-110),(80,-62),(84,-6),(80,44),(62,88),(36,116),(12,128)]
    g,J=rostro(s,[(-x,y) for x,y in H]+[(0,129)]+H[::-1]+[(0,-122)],J_(boca_),flequillo=[(-90,-120),(90,-120),(90,-58),(0,-66),(-90,-58)],tono=.13)
    if ojos in('susto','gagojo'): ojo(s,ojos,-38,0,44,50,-1,True,gx,gy); ojo(s,ojos,38,0,44,50,1,True,gx,gy)
    else: ojo(s,ojos,-39,8,52,50,-1,True,gx,gy,.75); ojo(s,ojos2 or ojos,39,8,52,50,1,True,gx,gy,.75)
    ceja(s,cejas,-41,-30,48,-1,True); ceja(s,cejas,41,-30,48,1,True)
    s.ink([(-12,46),(-5,53),(0,55),(6,53),(12,46)],3.8,.3,.3)
    boca(s,boca_,mapper(0,84,40,40,32),True)
    d=limb([(-90,-40),(-74,-84),(0,-104),(74,-84),(90,-40)],[22,24,24,24,22]); s.fill(d); s.contour(d,5); s.ink([(-80,-60),(0,-96),(80,-60)],2.6,.2,.2)
    if gotas: gota(s,100,-40,13,18)
    if venas: vena(s,60,-60,14)

def javi(s,ojos='n',boca_='risa',cejas='alta',gx=.2,gy=0,rub=0,gotas=0,venas=0,ojos2=None,atras=True,**_):
    for g_ in(1,-1): oreja(s,g_*92,12,.96,g_<0,8)
    H=[(54,-104),(80,-58),(83,-4),(80,46),(66,92),(44,126),(20,146)]
    g,J=rostro(s,[(-x,y) for x,y in H]+[(0,150)]+H[::-1]+[(0,-118)],J_(boca_),flequillo=[(-90,-120),(90,-120),(90,-50),(0,-56),(-90,-50)],dy=90)
    if ojos in('susto','gagojo'): ojo(s,ojos,-39,0,44,48,-1,False,gx,gy); ojo(s,ojos,39,0,44,48,1,False,gx,gy)
    else: ojo(s,ojos,-39,4,50,38,-1,False,gx,gy); ojo(s,ojos2 or ojos,39,4,50,38,1,False,gx,gy)
    ceja(s,cejas,-41,-26,50,-1,False); ceja(s,cejas,41,-26,50,1,False)
    s.ink([(8,0),(14,30),(22,48),(16,58,1),(2,60),(-8,56)],4.4,.05,.3)
    boca(s,boca_,mapper(0,96,50,50,36))
    s.ink([(-3,143+J_(boca_)*.9),(0,136+J_(boca_)*.9)],3,.4,.1)
    if rub: rubor(s,-50,46,5,7,15); rubor(s,50,46,5,7,15)
    # rizos
    R=random.Random(3); C=[]
    for i in range(13):
        a=math.pi*(1.0+1.0*i/12); C.append(Point(96*math.cos(a),-58+82*math.sin(a)).buffer(27+R.uniform(-3,5)))
    for x in(-72,-44,-16,14,42,70): C.append(Point(x,-72+R.uniform(-5,5)).buffer(21))
    g=unary_union(C+[poly([(-90,-70),(0,-150),(90,-70),(0,-80)])]); s.fill(g,BK); s.contour(g,6)
    with s.clip(g):
        for i in range(24):
            a=math.pi*(1.03+.94*i/23); d=R.uniform(.72,1.12); x,y=94*d*math.cos(a),-60+84*d*math.sin(a); q=[(x+(12-t*1.6)*math.cos(t*1.5+i),y+(12-t*1.6)*math.sin(t*1.5+i)) for t in np.linspace(0,3.6,9)]; s.ink(q,3,.1,.1,col=WH)
    d=limb([(-90,-44),(-66,-70),(0,-82),(66,-70),(90,-44)],[17,18,18,18,17]); s.fill(d); s.contour(d,5)
    if gotas: gota(s,98,-56,13,18)
    if venas: vena(s,58,-80,14)

def hector(s,ojos='redondoserio',boca_='grin',cejas='seria',gx=0,gy=.2,rub=0,gotas=0,venas=0,ojos2=None,atras=True,**_):
    for g_ in(1,-1): oreja(s,g_*94,2,.8,g_<0,8)
    H=[(50,-96),(76,-60),(82,-10),(98,34),(108,78),(98,122),(62,146),(22,152)]
    g,J=rostro(s,[(-x,y) for x,y in H]+[(0,150)]+H[::-1]+[(0,-104)],J_(boca_),dy=90,w=7)
    ce=[(-52,-24),(0,-14),(52,-24)]
    if ojos in('susto','gagojo'): ojo(s,ojos,-32,0,36,40,-1,False,gx,gy); ojo(s,ojos,32,0,36,40,1,False,gx,gy)
    else: ojo(s,ojos,-32,6,36,36,-1,False,gx,gy); ojo(s,ojos2 or ojos,32,6,36,36,1,False,gx,gy)
    ceja(s,cejas,-36,-24,60,-1,False); ceja(s,cejas,36,-24,60,1,False)
    s.shape([(-14,20),(0,14),(14,20),(24,44),(12,54),(0,50),(-12,54),(-24,44)],WH,4.6)
    boca(s,boca_,mapper(0,92,66,66,40)); s.ink([(-7,140+J_(boca_)),(0,132+J_(boca_)),(7,140+J_(boca_))],3.4,.2,.2)
    # patillas de hacha
    for g_ in(1,-1):
        q=poly([(g_*72,-56,1),(g_*90,-50),(g_*88,0),(g_*101,40),(g_*106,84),(g_*96,108,1),(g_*82,74),(g_*76,30)]); s.fill(q,WH); s.hatch(q,95,5.5,3,.9,.3,.2); s.contour(q,5)
    # cepillo rubio de punta
    R=random.Random(4); top=[]
    n=15
    for i in range(n):
        x=-78+156*i/(n-1); h=-128-20*math.cos((x)/62)+R.uniform(-5,5); top+=[(x*1.08,h,1),(x*1.04+5.5,h+20)]
    P=[(-84,-46,1),(-86,-86)]+top[:-1]+[(86,-86),(84,-46,1),(72,-70),(46,-84),(0,-90),(-46,-84),(-72,-70)]
    g=poly(P,1.5); s.fill(g,WH)
    with s.clip(g):
        for i in range(24): x=-80+7*i; s.ink([(x*.96,-70-10*math.cos(x/60)),(x*1.02,-98),(x*1.06,-126)],2.6,.8,.05)
        s.hatch(poly([(-90,-86),(0,-104),(90,-86),(90,-56),(0,-84),(-90,-56)]),-82,4.6,3,.9,.2,.4)
    s.contour(g,6.4)
    if gotas: gota(s,104,-50,13,18)
    if venas: vena(s,60,-60,14)

def rafa(s,ojos='serio',boca_='tiburon',cejas='furia',gx=0,gy=0,rub=0,gotas=0,venas=0,ojos2=None,atras=True,**_):
    boca_='recta' if boca_=='tiburon' else boca_
    for g_ in(1,-1): oreja(s,g_*98,14,.94,g_<0,8)
    H=[(56,-104),(88,-56),(92,0),(90,50),(78,92),(52,122),(20,136)]
    g,J=rostro(s,[(-x,y) for x,y in H]+[(0,138)]+H[::-1]+[(0,-118)],J_(boca_),flequillo=[(-100,-120),(100,-120),(100,-40),(0,-34),(-100,-40)],dy=80)
    if ojos in('susto','gagojo'): ojo(s,ojos,-40,4,46,48,-1,False,gx,gy); ojo(s,ojos,40,4,46,48,1,False,gx,gy)
    else: ojo(s,ojos,-40,10,52,42,-1,False,gx,gy); ojo(s,ojos2 or ojos,40,10,52,42,1,False,gx,gy)
    ceja(s,cejas,-42,-20,60,-1,False); ceja(s,cejas,42,-20,60,1,False)
    for g_ in(1,-1): s.ink([(g_*60,34),(g_*46,40),(g_*30,36)],2.8,.05,.05); s.ink([(g_*76,2),(g_*88,-4)],2.6,.5,.05); s.ink([(g_*76,10),(g_*88,12)],2.6,.5,.05)
    s.shape([(-11,28),(0,20),(11,28),(20,50),(8,58),(-8,58),(-20,50)],WH,4.4)
    boca(s,boca_,mapper(0,108,42,42,26))
    # bigotón
    for g_ in(1,-1):
        q=poly([(0,64,1),(g_*18,56),(g_*44,62),(g_*66,82),(g_*76,104,1),(g_*48,100),(g_*22,92),(0,84,1)]); s.fill(q,BK)
        with s.clip(q):
            for x in(14,28,42): s.ink([(g_*x,62+x*.1),(g_*(x+12),84+x*.2)],2.8,.1,.1,col=WH)
    # gorra
    q=s.shape([(-98,-40),(-102,-84),(-70,-138),(0,-156),(70,-138),(102,-84),(98,-40),(50,-56),(0,-60),(-50,-56)],WH,6.6); s.tone(q,.5); s.contour(q,6.6)
    s.ink([(-32,-150),(-38,-100),(-36,-60)],3,.3,.3); s.ink([(32,-150),(38,-100),(36,-60)],3,.3,.3); s.dot(0,-157,8)
    v=s.shape([(-104,-44),(-60,-62),(0,-68),(60,-62),(104,-44),(118,-22),(70,-34),(0,-40),(-70,-34),(-118,-22)],WH,6)
    with s.clip(v): s.hatch(v,-60,6,2.4,.9,.1,.5)
    s.text('CV',0,-84,40,'Anton-Regular',WH,out=4,outcol=BK)
    if gotas: gota(s,108,-10,13,18)
    if venas: vena(s,84,-150,14)

def santi(s,ojos='mimo',boca_='mueca',cejas='seria',gx=0,gy=-.3,rub=0,gotas=0,venas=0,ojos2=None,atras=True,**_):
    for g_ in(1,-1): oreja(s,g_*82,10,.98,g_<0,8)
    for g_ in(1,-1): # laterales
        q=poly([(g_*66,-74),(g_*84,-70),(g_*104,-60,1),(g_*92,-46),(g_*110,-34,1),(g_*90,-22),(g_*96,-4,1),(g_*76,-10)]); s.fill(q,BK); s.contour(q,4)
    H=[(46,-126),(72,-86),(76,-30),(73,30),(62,86),(40,130),(16,156)]
    g,J=rostro(s,[(-x,y) for x,y in H]+[(0,162)]+H[::-1]+[(0,-140)],J_(boca_),dy=100)
    s.ink([(-34,-112),(-14,-124),(6,-126)],3.4,.1,.1); s.ink([(24,-116),(36,-104)],3.4,.1,.1)
    for y in(-66,-54): s.ink([(-30,y),(0,y-5),(30,y)],2.6,.1,.1)
    if ojos in('susto','gagojo'): ojo(s,ojos,-34,-4,40,46,-1,False,gx,gy); ojo(s,ojos,34,-4,40,46,1,False,gx,gy)
    else: ojo(s,ojos,-34,0,46,36,-1,False,gx,gy); ojo(s,ojos2 or ojos,34,0,46,36,1,False,gx,gy)
    ceja(s,cejas,-36,-28,54,-1,False); ceja(s,cejas,36,-28,54,1,False)
    s.shape([(-7,10),(7,10),(13,56),(18,72),(0,80),(-18,72),(-13,56)],WH,4.4)
    for g_ in(1,-1): # gafas en la punta de la nariz
        q=poly([(g_*13,38),(g_*34,33),(g_*60,36),(g_*62,56),(g_*38,66),(g_*15,60)]); s.fill(q,WH); s.contour(q,5.2,.1); s.ink([(g_*30,56),(g_*44,42)],2.8,.1,.1); s.ink([(g_*61,42),(g_*80,18)],4.4,.8,.8)
    s.ink([(-14,44),(0,40),(14,44)],5,.9,.9)
    boca(s,boca_,mapper(0,102,32,32,24))
    q=poly([(-12,128),(0,122),(12,128),(9,152),(0,176,1),(-9,152)]); s.fill(q,BK); s.ink([(-2,130),(-1,156)],2.6,.1,.1,col=WH)
    for g_ in(1,-1): q=limb([(g_*2,93),(g_*20,92),(g_*40,102),(g_*50,96)],[5,8,5,0]); s.fill(q,BK)
    if gotas: gota(s,94,-70,13,18)
    if venas: vena(s,50,-92,15)

def sofia(s,ojos='n',boca_='risa',cejas='alta',gx=0,gy=0,rub=0,gotas=0,venas=0,ojos2=None,atras=True,**_):
    if atras: # dos coletas alborotadas
        for g_ in(1,-1):
            P=[(g_*84,-58),(g_*118,-88),(g_*160,-82),(g_*200,-44,1),(g_*176,-40),(g_*208,4,1),(g_*176,-6),(g_*188,48,1),(g_*158,16),(g_*150,62,1),(g_*132,14),(g_*112,-14),(g_*92,-34)]
            Pa.puas(s,P,[([(g_*104,-56),(g_*140,-62),(g_*170,-36)],[0,7,0]),([(g_*112,-36),(g_*144,-26),(g_*164,14)],[0,6,0])])
            s.shape([(g_*84,-68),(g_*100,-72),(g_*108,-46),(g_*94,-36),(g_*82,-44)],WH,4.6)
    for g_ in(1,-1): oreja(s,g_*98,20,.8,g_<0,6)
    H=[(60,-108),(90,-60),(97,0),(94,44),(76,80),(44,104),(14,113)]
    g,J=rostro(s,[(-x,y) for x,y in H]+[(0,114)]+H[::-1]+[(0,-124)],J_(boca_),flequillo=[(-100,-120),(100,-120),(100,-46),(0,-46),(-100,-46)])
    if ojos in('susto','gagojo'): ojo(s,ojos,-44,4,50,54,-1,True,gx,gy); ojo(s,ojos,44,4,50,54,1,True,gx,gy)
    else: ojo(s,ojos,-45,10,60,62,-1,True,gx,gy); ojo(s,ojos2 or ojos,45,10,60,62,1,True,gx,gy)
    for g_ in(-1,1):
        ceja(s,cejas,g_*46,-36,46,g_,False)
    s.ink([(-4,44),(0,49),(5,44)],3.6,.2,.2)
    Cl.pecas(s,[(-64,50),(-54,57),(-44,50),(-22,53),(-11,47),(11,47),(22,53),(44,50),(54,57),(64,50)])
    f=mapper(0,74,46,46,32); boca(s,boca_,f,True)
    if boca_ in('risa',): s.fill(poly([f(.1,-.12),f(.34,-.14),f(.33,.16),f(.11,.18)]),BK)
    # tirita y manchurrón de polvo
    with s.at(-66,78,1,-28): s.shape([(-15,-6),(15,-6),(17,0),(15,6),(-15,6),(-17,0)],WH,3.4); s.ink([(-5,-6),(-5,6)],2.2,.8,.8); s.ink([(5,-6),(5,6)],2.2,.8,.8)
    P=[(-98,6,1),(-108,-34),(-100,-90),(-62,-128),(0,-142),(20,-168,1),(24,-140),(62,-128),(100,-90),(108,-34),(98,6,1),(92,-30),(80,-56),(62,-30,1),(48,-64),(28,-34,1),(10,-70),(-14,-34,1),(-28,-66),(-52,-32,1),(-66,-62),(-84,-32,1),(-92,-30)]
    Pa.puas(s,P,[([(-84,-80),(-44,-104),(0,-108),(44,-104),(80,-82)],[0,7,10,7,0])])
    if gotas: gota(s,102,-56,13,18)
    if venas: vena(s,60,-92,14)
