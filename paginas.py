from gente import *
from fichas import vineta, rect
import sys
def nombre(s,n,ap,x,y,k=1,rot=-4):
    """caja de presentación de personaje"""
    with s.at(x,y,k,rot):
        w=max(s.textw(n,96,'DelaGothicOne-Regular'),s.textw(ap,34,'ComicRelief-Bold'))+56
        q=Polygon([(-8,-10),(w+10,-22),(w,126),(4,140)]); s.fill(affinity.translate(q.buffer(7,join_style=2),0,0),WH); s.fill(q,BK)
        s.text(n,24,82,96,'DelaGothicOne-Regular',WH,'i'); s.text(ap,28,120,32,'ComicRelief-Bold',WH,'i')
def folio(s,n):
    s.text(str(n),130 if n%2==0 else 1970,2934,34,'ComicRelief-Bold')
def vertical(s,ts,x,y,size,paso=.95,font='PottaOne-Regular',dx=0,**k):
    """onomatopeya japonesa en columna"""
    for i,t in enumerate(ts): sfx(s,t,x+dx*i,y+i*size*paso,size,font,**k)
def sombra_suelo(s,x,y,w,h=.13,n=11):
    g=affinity.scale(Point(x,y).buffer(1),w,w*h); s.hatch(g,0,max(5,2*w*h/n),4.2,.1,.1,.35)
def pagina_a(sc=.5):
    s=Lienzo(2100,2970,sc)
    # 1 · el pabellón
    with vineta(s,[(90,90),(2010,90),(2010,930),(90,1010)]) as g:
        c=Cam((-.9,1.2,3.2),yaw=-3,pitch=.5,f=1050,cx=1050,cy=450); pabellon(s,c,redz=18)
        gente=[(1.2,15.6,'javi','saluda',dict(num='5',mano_d=('abierta',0)),dict(ojos='feliz',boca_='risa')),(3.0,17,'pablo','jarras',dict(num='14',mano_i=('puño',30),mano_d=('puño',-30)),dict(ojos='feliz',boca_='grin')),(-.6,16.8,'hector','brazos_arriba',dict(num='11',mano_i=('abierta',0),mano_d=('abierta',0)),dict(boca_='grin'))]
        for x,z,q,p,k,cr in gente:
            X,Y=c(x,0,z); h=1050/(z-3.2)/440; sombra_suelo(s,X,Y,62)
            with s.at(X,Y-h*(800 if q!='hector' else 860),h): figura(s,q,POSE[p],cara=cr,**k)
        banco(s,c,.75,7.6,2.8,'x')
        X,Y=c(1.15,.44,7.6); botella(s,X,Y-50,.82); botella(s,X+58,Y-50,.82,ini=True,pegatina=False); X,Y=c(2.0,.44,7.6); mochila(s,X,Y-76,.9,4)
        sombra_suelo(s,610,858,330,.09); 
        with s.at(500,455,1.0): claudia_agachada(s,ojos='cerrado',boca_='media',cejas='n')
        s.text('♪',330,420,84,'ComicRelief-Bold',out=8,outcol=WH); s.text('♪',262,520,60,'ComicRelief-Bold',out=8,outcol=WH)
    cartela(s,'Un martes de septiembre, 20:30. Mi primer entrenamiento en Guadarrama.',120,120,36,700,anc='i')
    cartela(s,'Yo solo quería atarme las zapatillas.',1985,822,36,560,anc='d')
    # 2 · la calma
    with vineta(s,[(90,1045),(790,1016),(716,1610),(90,1610)]) as g:
        s.grad(g,lambda x,y:.40*(1-(y-1020)/520))
        with s.at(470,1370,1.42,-6): b_claudia7(s,num=None,ojos='feliz',boca_='sonrisa',cejas='alta')
    globo(s,'Parece un club de lo más tranquilo…',285,1150,34,270,(330,1290),'pienso')
    # 3 · el balón al lector
    with vineta(s,[(824,1015),(2010,965),(2010,1610),(750,1610)]) as g:
        s.fill(g); foco(s,g,1500,1290,310,280,170,(8,40),.5)
        with s.at(1000,1310,.30): figura(s,'pablo',dict(POSE['brazos_arriba'],bi=(-52,-150),bd=(140,120),lean=12,pi=(-30,10),pd=(20,60)),num='14',cara=dict(ojos='gagojo',boca_='gag',cejas='alta',gotas=1),mano_i=('puño',0),mano_d=('abierta',0))
        balon(s,1590,1300,268,(28,35,18),w=9)
        for a0,r in((-60,296),(-52,320),(150,298),(160,322)): s.ink([(1590+r*math.cos(math.radians(a0+t)),1300+r*math.sin(math.radians(a0+t))) for t in np.linspace(0,46,9)],8,.05,.05)
        sfx(s,'¡¡FIIIU!!',1410,1492,172,'Bangers-Regular',rot=-8,crece=.4,relleno='blanco',track=6,seed=4)
    globo(s,'¡¡Cuidado, bola!!',1120,1108,56,420,(1025,1262),'grito')
    # 4 · impacto
    with vineta(s,[(90,1645),(2010,1645),(2010,2880),(90,2880)]) as g:
        s.fill(g,BK); foco(s,g,1050,2280,560,400,210,(10,46),.45,WH)
        E_=poly(estrella(1330,2470,330,640,17,random.Random(5),.86,.24,.2),1.5); s.fill(E_); s.contour(E_,10); E2=poly(estrella(1350,2470,230,420,15,random.Random(8),.86,.2),1.5); s.tone(E2,.22); s.contour(E2,6)
        with s.at(900,2310,2.1,-13): b_claudia7f(s,num=None,ojos='gagojo',boca_='gag',cejas='alta',gotas=2)
        balon(s,1330,2570,235,(50,-25,30),w=10,squash=(.80,52))
        sfx(s,'¡¡PAAAM!!',1050,1862,292,rot=-4,crece=.08,arco=-.16,o1=16,o2=14,jit=.06,seed=3,relleno='blanco')
        vertical(s,['バ','ン'],270,2360,250,o1=14,o2=11,relleno='blanco',rot=-8)
    folio(s,6); return s
def pagina_b(sc=.5):
    s=Lienzo(2100,2970,sc)
    with vineta(s,[(90,90),(1270,90),(1190,850),(90,900)]) as g:
        s.fill(g); veloz(s,box(90,90,1290,900),0,90,(2,13),(.4,1.1)); sombra_suelo(s,760,868,380,.05)
        with s.at(830,262,.98): pablo_corre(s,ojos='gagojo',boca_='gag',cejas='pena',gotas=2)
        polvo(s,1130,790,46,5); polvo(s,1010,826,34,4)
    globo(s,'¡¡Ostras, perdona!! ¿Estás bien?',416,644,46,400,None,'grito')
    with vineta(s,[(1306,90),(2010,90),(2010,815),(1228,848)]) as g:
        s.grad(g,lambda x,y:.05+.4*(y-90)/760)
        foco(s,g,1650,540,300,270,90,(6,26),.4,WH)
        with s.at(1650,560,1.10,-7): b_javi(s,ojos='feliz',boca_='grito',cejas='alta',gotas=1)
        sfx(s,'¡JUA,',1408,470,84,'Bangers-Regular',rot=-14,relleno='blanco',track=1); sfx(s,'JUA,',1386,600,84,'Bangers-Regular',rot=-6,relleno='blanco',track=1); sfx(s,'JUA!',1900,520,84,'Bangers-Regular',rot=12,relleno='blanco',track=1)
    globo(s,'Te juro que iba dirigida a Javi, ¡pero se ha apartado como un cobarde!',1636,212,37,560,(1230,330))
    # presentación de Pablo
    with vineta(s,[(90,936),(1040,892),(1040,2150),(90,2150)]) as g:
        s.fill(g); c=Cam((0,.25,9),yaw=8,pitch=24,f=760,cx=560,cy=1500); pabellon(s,c,gradas=False,puerta=False,suelo=False); s.fill(g,skia.Color(255,255,255,165)); foco(s,g,600,1480,330,520,150,(8,42),.55)
        with s.persp(610,1200,1.46,0,-.00030): pablo_heroe(s,ojos='feliz',boca_='grin',cejas='alta',gotas=1)
        vertical(s,['ド','ン','!!'],218,1060,206,paso=.92,o1=13,o2=9,rot=-6)
        sfx(s,'¡¡DOOON!!',565,2042,146,rot=-4,crece=.08,relleno='blanco',o1=14,o2=12,sombra=10)
    nombre(s,'PABLO','«EL MURO» · CENTRAL',655,1700,.80)
    with vineta(s,[(1076,890),(2010,850),(2010,1500),(1076,1500)]) as g:
        s.grad(g,lambda x,y:.34*max(0,1-(y-880)/420))
        with s.at(1650,1200,1.36): b_claudia7(s,ojos='serio',boca_='media',cejas='alta')
    globo(s,'No pasa nada, sigo entera.',1270,1030,43,300,(1440,1230))
    with vineta(s,[(1076,1536),(2010,1536),(2010,2150),(1076,2150)]) as g:
        s.fill(g); s.grad(box(1076,1950,2010,2150),lambda x,y:.4*(y-1950)/200)
        with s.at(1330,1930,.98): b_claudia7f(s,ojos='feliz',boca_='sonrisa',cejas='alta')
        with s.at(1820,2010,.80): b_pablo14(s,ojos='susto',boca_='onda',cejas='pena',gotas=2)
    globo(s,'Aunque si todos vuestros saques van con esa precisión…',1300,1640,34,420,(1330,1760))
    globo(s,'…vais a necesitar mucho seguro de responsabilidad civil.',1762,1692,34,400,(1480,1880))
    with vineta(s,[(90,2186),(1180,2186),(1120,2880),(90,2880)]) as g:
        s.fill(g); foco(s,g,430,2560,330,300,110,(8,30),.5)
        with s.at(420,2590,1.18): b_pablo14f(s,ojos='feliz',boca_='risa',cejas='alta')
        sfx(s,'¡JO, JO, JO!',330,2270,88,'Bangers-Regular',rot=-5,relleno='blanco',track=2)
    globo(s,'Soy Pablo, central. Y te prometo que lo mío es bloquear, no hacer pases largos.',880,2400,37,370,(600,2560))
    with vineta(s,[(1216,2186),(2010,2186),(2010,2880),(1156,2880)]) as g:
        s.fill(g); foco(s,g,1716,2560,250,270,130,(10,44),.4)
        E,M=(2000,2950),(1774,2672); brazo(s,(2200,3010),E,M,2.6,sombra=1,w=8); botella(s,1716,2580,2.7,-8,pegatina=False)
        with s.at(1716,2580,2.7,-8):
            s.text('P.S. 14',0,-14,14.5,'PermanentMarker-Regular',WH,out=2.4,outcol=BK)
            for i,y in enumerate((16,31,46)): q=cap((27,y+3),(-13+i*3,y),8.4,7.6); s.fill(q); s.contour(q,4.6)
            q=cap((27,34),(4,-1),9.4,7.4); s.fill(q); s.contour(q,4.6); q=melt([cap((27,20),(30,48),12,12)],2); s.fill(q); s.ink([(38,12),(43,32),(40,56)],5,.4,.4)
    cartela(s,'Primer día en Guadarrama: un balonazo…',1244,2212,36,500,anc='i'); cartela(s,'…y el robo de una botella. Empiezo fuerte.',1196,2742,36,400,anc='i')
    folio(s,7); return s
if __name__=='__main__':
    sc=float(sys.argv[2]) if len(sys.argv)>2 else .5
    for n in sys.argv[1].split(','): globals()['pagina_'+n](sc).save(f'f_{n}.png')
