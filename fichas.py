from fx import *
from poses import b_claudia7,b_claudia7f,b_pablo14,b_pablo14f
import sys
@contextmanager
def vineta(s,pts,w=9,fondo=WH,recto=True):
    g=Polygon([p[:2] for p in pts]) if recto else poly(pts)
    if fondo is not None: s.fill(g,fondo)
    with s.clip(g): yield g
    p=skia.Path(); p.addPoly([skia.Point(*map(float,q[:2])) for q in pts],True); s.c.drawPath(p,skia.Paint(Color=BK,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kMiter_Join))
def rect(x,y,w,h,k=(0,0,0,0)): return [(x,y+k[0]),(x+w,y+k[1]),(x+w,y+h+k[2]),(x,y+h+k[3])]
def ficha(nombre,kana,sub,cart,cuerpo,accion,exprs,datos,cita,num,sc=.6):
    s=Lienzo(2100,2970,sc)
    # banda de título
    B=Polygon([(0,64),(2100,20),(2100,318),(0,372)]); s.fill(B,BK); foco(s,B,700,200,620,150,90,(10,40),.5,WH)
    s.fill(Polygon([(0,384),(2100,330),(2100,338),(0,394)]),BK)
    sz=min(250,250*1190/(s.textw(nombre,250,'DelaGothicOne-Regular')+20)); tw=s.textw(nombre,sz,'DelaGothicOne-Regular'); sfx(s,nombre,90+tw/2,205,sz,rot=-1.4,relleno='blanco',o1=12,o2=10,track=2,jit=.035,skew=-6,sombra=10)
    s.text(kana,2010,120,58,'DelaGothicOne-Regular',WH,'e',out=9,outcol=BK); cartela(s,sub,2020,170,40,900,'ComicRelief-Bold',anc='e')
    # número gigante y figura
    s.c.save(); p,w=s.textpath(num,1500 if len(num)<2 else 1150,'Anton-Regular'); s.c.translate(1530-w/2 if len(num)<2 else 1530-w/2,1690 if len(num)<2 else 1610); s.drawp(p,None,out=11,outcol=BK); s.drawp(p,WH)
    b=p.getBounds(); s.c.clipPath(p,skia.ClipOp.kIntersect,True); s.grad(box(b.left(),b.top(),b.right(),b.bottom()),lambda x,y:.06+.34*(y-b.top())/(b.height()),6.4); s.c.restore()
    el=Point(0,0).buffer(1); s.hatch(affinity.translate(affinity.scale(el,470,34),1530,1880),0,11,4,.1,.1,.3)
    cuerpo(s)
    cart(s)
    with vineta(s,[(80,1652),(1130,1600),(1130,2600),(80,2600)]) as g: accion(s,g)
    for i,(t,f,k,fd) in enumerate(exprs):
        x,y=1170+(i%2)*432,1968+(i//2)*326
        with vineta(s,rect(x,y,412,306)) as g:
            if fd=='foco': foco(s,g,x+206,y+150,150,120,64,(8,30),.4)
            elif fd=='negro': s.fill(g,BK); foco(s,g,x+206,y+150,160,130,50,(6,24),.5,WH)
            elif fd=='trama': s.grad(g,lambda a,b:.5*(1-(b-y)/300))
            elif fd=='rayas': veloz(s,g,-8,60,(2,9),(.5,1.2))
            elif fd=='flor':
                s.grad(g,lambda a,b:.28*(math.hypot(a-x-206,b-y-150)/260)**2)
                for a,b,r in((44,60,13),(360,50,17),(380,230,11),(36,220,15),(330,130,8)): 
                    q=estrella(x+a,y+b,r*.32,r*1.6,4,None,1,0,math.pi/2); s.fill(poly(q)); s.contour(poly(q),3)
            with s.at(x+206+k.pop('dx',26),y+176+k.pop('dy',0),k.pop('sc',.86)): f(s,**k)
        cartela(s,t,x+10,y+10,28,380,anc='i',neg=True,w=0.1,pad=12)
    # datos
    with vineta(s,rect(80,2640,1942,250),9) as g:
        for i,d in enumerate(datos):
            X,Y=120,2694+i*51; q=poly(estrella(X+4,Y-12,6,17,5,None,1,0,-math.pi/2)); s.fill(q,BK); s.text(d,X+38,Y,35,'ComicRelief-Bold',anc='i')
    globo(s,cita,1660,2765,34,480,None,'normal',w=5.6)
    return s
def claudia_ficha(sc=.6):
    def cuerpo(s):
        with s.persp(1500,650,1.6,0,-.00010): claudia_heroe(s,ojos='n',ojos2='feliz',boca_='grin',cejas='alta')
    def accion(s,g):
        s.fill(g,BK); foco(s,g,610,2160,400,440,130,(8,36),.5,WH)
        with s.at(600,2075,1.36): claudia_salto(s,ojos='serio',boca_='media',cejas='seria',gy=-.6,gx=-.3)
        sfx(s,'¡FIIIU!',352,2470,176,'Bangers-Regular',rot=-9,crece=.25,relleno='blanco',track=6,seed=5)
    return ficha('CLAUDIA','クラウディア','La colocadora · dorsal 7',lambda s:cartel(s,520,1010,1.24,-3.2,lambda c:b_claudia(c),'CLAUDIA','«LA COLOCADORA»','7.000.000',esc=1.15,dx=-4,dy=-14),cuerpo,accion,
      [('¡Punto!',b_claudia7f,dict(ojos='feliz',boca_='risa',cejas='alta'),'trama'),('¡Balonazo!',b_claudia7,dict(ojos='gagojo',boca_='gag',cejas='alta',gotas=2,sc=.78,dy=-34),'foco'),('Modo partido',b_claudia7,dict(ojos='serio',boca_='media',cejas='seria',sc=.88),'negro'),('¿Enamorada yo?',b_claudia7,dict(ojos='mimo',boca_='onda',cejas='pena',rub=1,gx=.5,gotas=1),'flor')],
      ['25 años, fisioterapeuta, recién llegada a la sierra.','Melena con mechas, pecas y sonrisa ladeada.','Pendientes de perla con cola de sirena.','Nunca se esconde, ni cuando la recepción sale mala.'],'Primer día en Guadarrama: un balonazo y un robo de botella. Empiezo fuerte.','7',sc)
def pablo_ficha(sc=.6):
    def cuerpo(s):
        with s.persp(1540,590,1.43,0,-.00010): pablo_heroe(s,ojos='feliz',boca_='grin',cejas='alta',gotas=1)
    def accion(s,g):
        s.fill(g); foco(s,g,610,2020,400,380,130,(10,44),.45)
        with s.persp(610,2150,1.24,0,.0004): pablo_bloqueo(s,ojos='serio',boca_='grin',cejas='furia')
        # red en primer término
        for i in range(-2,14): s.ink([(80+i*92,2400),(74+i*93,2620)],5,.9,.9); s.ink([(86+i*92,2400),(80+i*93,2620)],2,.9,.9)
        for y in(2478,2560): s.ink([(60,y),(600,y+7),(1150,y)],5,.9,.9)
        q=Polygon([(60,2362),(1150,2346),(1150,2404),(60,2420)]); s.fill(q); s.contour(q,6); s.ink([(60,2408),(1150,2392)],3,.9,.9)
        sfx(s,'¡BLOOOC!',605,2515,138,rot=-4,crece=.0,arco=-.2,seed=7)
    return ficha('PABLO','パブロ','El central · dorsal 14',lambda s:cartel(s,520,1010,1.24,-3.2,lambda c:b_pablo(c,ojos='n',boca_='media',cejas='n'),'PABLO','«EL MURO»','14.000.000','VIVO O CON ESGUINCE',esc=1.05,dx=8,dy=-6,seed=4,fondo='trama'),cuerpo,accion,
      [('¡Jo, jo, jo!',b_pablo14f,dict(ojos='feliz',boca_='risa',cejas='alta',sc=.76,dy=-10),'trama'),('Metedura de pata',b_pablo14,dict(ojos='gagojo',boca_='gag',cejas='alta',gotas=2,sc=.7,dy=-34),'foco'),('Modo muro',b_pablo14,dict(ojos='serio',boca_='grin',cejas='seria',sc=.80,dy=-8),'rayas'),('¿Otro café?',b_pablo14,dict(ojos='mimo',boca_='tierna',cejas='pena',rub=1,sc=.76,dy=-10),'flor')],
      ['27 años, arquitecto técnico, más de 1,90.','Pelo de punta, cejas rectas y barba recortada.','Cordón negro al cuello y dedos vendados.','Récord de meteduras de pata por minuto.'],'Te prometo que lo mío es bloquear, no hacer pases largos.','14',sc)
def tripulacion(sc=.6):
    s=Lienzo(2100,2970,sc); g=box(0,0,2100,2970)
    # pared de tablones
    for i in range(12):
        x=i*180-20; q=box(x,0,x+180,2970); s.tone(q,[.10,.16,.12,.2][i%4]); s.ink([(x,0),(x+2,1500),(x,2970)],7,.9,.9)
        for k in range(5):
            X=x+25+k*32; s.ink([(X,s.R.uniform(-200,900)),(X+s.R.uniform(-8,8),1500),(X,s.R.uniform(1900,3200))],2.6,.1,.1)
    B=Polygon([(0,60),(2100,20),(2100,300),(0,350)]); s.fill(B,BK); foco(s,B,1050,185,900,150,90,(10,40),.5,WH); sfx(s,'LA TRIPULACIÓN',1050,185,164,rot=-1.2,relleno='blanco',o1=12,o2=10,jit=.03,skew=-6,sombra=10,track=0)
    C=[(b_marta,'MARTA','«LA MURALLA» · LÍBERO','2.240.000','VIVA (Y A CARCAJADAS)',.82,0,44,'foco'),(b_nuria,'NURIA','«LA CAPITANA» · RECEPTORA','9.000.000','NI SE DESPEINA',.80,0,-34,'negro'),(b_paula,'PAULA','«LA TORRE» · CENTRAL','5.500.000','VIVA Y EN PRIMER TIEMPO',.80,0,-6,'rayas'),
       (b_javi,'JAVI','«CINCO MINUTITOS» · COLOCADOR','3.050.000','VIVO, AUNQUE LLEGUE TARDE',.80,0,-40,'trama'),(b_hector,'HÉCTOR','«EL BRAVAS» · OPUESTO','11.000.000','VIVO O CENADO',.78,0,-48,'foco'),(b_sofia,'SOFÍA','«LA EXPLORADORA DEL TRASTERO»','10','VIVA Y MERENDADA',.78,0,-42,'trama'),
       (b_rafa,'RAFA','«EL ESTRATEGA» · ENTRENADOR','4.400.000','VIVO O CON PIZARRA',.76,-26,-46,'velocidad'),(b_santi,'SANTI','«EL RELOJ SUIZO» · ENTRENADOR','8.301.500','VIVO Y PUNTUAL',.76,0,-46,'foco')]
    P=[(375,770,-3),(1050,740,1.5),(1725,775,3),(375,1625,2),(1050,1600,-2),(1725,1630,-1.5),(700,2480,-2),(1400,2470,2.5)]
    for i,((f,n,a,pr,es,e,dx,dy,fd),(x,y,r)) in enumerate(zip(C,P)):
        cartel(s,x,y,.95,r,f,n,a,pr,es,esc=e,dx=dx,dy=dy,seed=20+i,fondo=fd)
        s.dot(x+math.sin(math.radians(r))*400,y-404,13); s.dot(x+math.sin(math.radians(r))*400-4,y-409,4,WH)
    # avisos clavados a los lados
    for x,y,rt,t in((214,2560,-5,'Las recompensas se pagan en patatas bravas'),(1890,2560,4,'Se admiten magdalenas de la plaza')):
        with s.at(x,y,1,rt):
            q=papel(300,330,random.Random(int(x))); q=affinity.translate(q,-150,-165); s.fill(affinity.translate(q,9,10),BK); s.fill(q); s.contour(q,4.4,.2)
            for i,l in enumerate(lineas(s,t.upper(),33,'Rye-Regular',245)): s.text(l,0,(-92 if x<1000 else -72)+i*41,33,'Rye-Regular')
            brava(s,0,128,.72) if x<1000 else [s.shape([(-34,86),(-40,70),(-20,52),(0,46),(20,52),(40,70),(34,86)],WH,5),s.shape([(-32,86,1),(32,86,1),(24,130,1),(-24,130,1)],WH,5)]+[s.ink([(k*13,88),(k*10,128)],3,.6,.6) for k in(-1,0,1)]
            s.dot(0,-150,12); s.dot(-4,-155,4,WH)
    return s
if __name__=='__main__':
    sc=float(sys.argv[2]) if len(sys.argv)>2 else .6
    for n in sys.argv[1].split(','): {'c':claudia_ficha,'p':pablo_ficha,'t':tripulacion}[n](sc).save(f'f_{n}.png')
