"""Maniquí articulado: cualquier personaje, cualquier pose, cualquier ropa.
Ángulos en grados: 0 = hacia abajo, + = hacia la derecha del lector, 180 = hacia arriba."""
from poses import *
B_FEM=dict(n=90,L=232,sw=54,hw=27,hy=14,ua=104,fa=100,th=184,sh=196,ka=.86,kl=.92,mu=1.0,perfil=FEM,cue=(34,40),shoe=.86,rod=.88,man=.95,mg=(.92,(40,46,46),.5),sp=(70,74),lp=.36,num=70,hs=.56)
B_MAS=dict(n=98,L=274,sw=82,hw=36,hy=26,ua=128,fa=120,th=198,sh=213,ka=1.18,kl=1.12,mu=1.08,perfil=MAS,cue=(48,60),shoe=1.05,rod=1.05,man=1.1,mg=(1.2,(46,54,54),.46),sp=(72,80),lp=.46,num=90,hs=.56)
NINA=[(15,-.03),(33,.03),(45,.08),(46,.17),(43,.28),(43,.40),(43,.55),(44,.70),(45,.84),(46,.97),(47,1.06)]
def cuerpo_(b,**k):
    d=dict(b); esc=k.pop('esc',None); an=k.pop('an',1)
    if esc:
        for q in('L','ua','fa','th','sh'): d[q]=d[q]*esc
    if an!=1:
        d['perfil']=[(x*an,v) for x,v in d['perfil']]; d['sw']*=an; d['hw']*=an**.8
    d.update(k); return d
CU=dict(claudia=B_FEM,pablo=B_MAS,
  marta=cuerpo_(B_FEM,esc=.80,n=82,an=.98),nuria=cuerpo_(B_FEM,esc=.98,n=90,an=1.04),paula=cuerpo_(B_FEM,esc=1.14,n=92,an=1.04),
  javi=cuerpo_(B_MAS,esc=.93,an=.86,ka=1.0,kl=1.0,n=100,cue=(40,50),mg=(1.05,(46,52,52),.48)),
  hector=cuerpo_(B_MAS,esc=1.06,an=1.62,ka=1.85,kl=1.62,n=102,cue=(96,118),mg=(1.9,(46,54,56),.46),shoe=1.35,rod=1.5,man=1.75,num=130,sp=(74,82)),
  rafa=cuerpo_(B_MAS,esc=.86,an=.98,n=96,ka=1.05,kl=1.02),santi=cuerpo_(B_MAS,esc=.94,an=.80,n=110,ka=.92,kl=.92,cue=(36,44),man=1.0),
  sofia=cuerpo_(B_FEM,esc=.60,perfil=NINA,sw=46,hw=23,n=78,ka=.72,kl=.84,cue=(28,34),shoe=.80,rod=.7,man=.82,mg=(.8,(40,46,46),.5)),
  lucia=cuerpo_(B_FEM,esc=.94),diego=cuerpo_(B_MAS,esc=.97,an=.92))
def _v(a,l): a=math.radians(a); return V(math.sin(a)*l,math.cos(a)*l)
def esqueleto(b,p):
    """p: lean, sd, hd, bend, bi/bd=(ang brazo, ang antebrazo[,esc1,esc2]), pi/pd=(muslo,espinilla[,e1,e2])"""
    N=V(p.get('nx',4),b['n']); P=N+_v(p.get('lean',0),b['L']*p.get('eL',1)); r=lambda a:V(math.cos(math.radians(a)),math.sin(math.radians(a))); sd,hd=r(p.get('sd',0)),r(p.get('hd',0)); up=(N-P)/np.hypot(*(N-P))
    J=dict(N=N,P=P,sd=sd,hd=hd); li,ld=p.get('lejos',(1,1))
    for sg,q,l in((-1,'bi',li),(1,'bd',ld)):
        a=p[q]; S=N+sd*sg*b['sw']*l-up*28; E=S+_v(a[0],b['ua']*(a[2] if len(a)>2 else 1)); M=E+_v(a[1],b['fa']*(a[3] if len(a)>3 else 1)); J[q]=(tuple(S),tuple(E),tuple(M))
    for sg,q in((-1,'pi'),(1,'pd')):
        a=p[q]; H=P+hd*sg*b['hw']-up*b['hy']; K=H+_v(a[0],b['th']*(a[2] if len(a)>2 else 1)); A=K+_v(a[1],b['sh']*(a[3] if len(a)>3 else 1)); J[q]=(tuple(H),tuple(K),tuple(A))
    return J
CAB=dict(claudia=Cl.cabeza34,claudiaf=Cl.cabeza0,pablo=Pa.cabeza34,pablof=Pa.cabeza0,marta=marta,nuria=nuria,paula=paula,javi=javi,hector=hector,rafa=rafa,santi=santi,sofia=sofia)
def pantalon_largo(s,t,pi,pd,k,tono=.62,w=(70,60,44,40),negro=False,raya=False):
    g=[poly([t.pt(-t.pf[-2][0]-1,.90),t.pt(t.pf[-2][0]+1,.90),t.pt(t.pf[-1][0]+4,1.12),t.pt(0,1.30),t.pt(-t.pf[-1][0]-4,1.12)])]
    for H,K,A in(pi,pd): g.append(melt([limb([H,mid(H,K,.4),K],[w[0]*k,w[1]*k*1.12,w[1]*k*.86]),limb([K,mid(K,A,.5),mid(K,A,.99)],[w[1]*k*.86,w[2]*k*1.08,w[3]*k*1.12])],6))
    g=unary_union(g).difference(Polygon([t.pt(-320,1.035),t.pt(320,1.035),t.pt(320,-.6),t.pt(-320,-.6)])); g=melt([g],3)
    if negro: s.fill(g,BK)
    else: s.tone(g,tono)
    c=WH if negro else BK
    with s.clip(g):
        if not negro: s.hatch(g.difference(affinity.translate(g,-13*k*s.flipd,-3)),-52,6.5,2.5,.95,.2,.3)
        for (H,K,A),sg in((pi,-1),(pd,1)):
            if raya: s.fill(limb([mid(H,K,-.2,-sg*28*k),mid(H,K,1,-sg*20*k),mid(K,A,1.05,-sg*17*k)],[7*k]*3),WH)
            s.ink([mid(K,A,-.04,-15*k),mid(K,A,.04,0),mid(K,A,-.02,14*k)],2.8,.1,.1,col=c); s.ink([mid(K,A,.08,-13*k),mid(K,A,.13,4*k)],2.6,.1,.1,col=c); s.ink([mid(K,A,.86,-16*k),mid(K,A,.92,6*k)],2.6,.1,.1,col=c); s.ink([mid(K,A,.80,14*k),mid(K,A,.86,-4*k)],2.6,.1,.1,col=c)
            s.ink([t.pt(0,1.2),mid(H,K,.24,sg*w[1]*k*.1)],2.8,.6,.05,col=c)
    s.contour(g,6); return g
def figura(s,quien,pose,num=None,cara=None,sup='equip',inf='corto',tono=.5,tinf=.62,rod=True,pies=None,mano_i=('relajada',0),mano_d=('relajada',0),delante=('bi','bd'),pdelante='pi',hrot=0,frontal=False,hs=None,manga_=None,cae=40,texto='GUADARRAMA',antes=None,encima=None,vendas=False,fuera=None,raya=False,rayas=False,capa=None):
    b=CU[quien]; J=esqueleto(b,pose); hs=hs or b['hs']; t=Torso(tuple(J['N']),tuple(J['P']),J['sd'],J['hd'],bend=pose.get('bend',0),perfil=b['perfil'],lejos=pose.get('lejos',(1,1))); cara=cara or {}
    ka,mu=b['ka'],b['mu']; km,wm,lm=b['mg']; lm=manga_ or lm; larga=lm>.99
    es_cl=quien=='claudia'
    if es_cl:
        with s.at(0,0,hs,hrot): (Cl.atras0 if frontal else Cl.atras34)(s,cae)
    if capa: capa(s,J,t,b,0)
    if antes: antes(s,J,t,b)
    MI={'bi':mano_i,'bd':mano_d}
    def man(q):
        S,E,M=J[q]; tp,r=MI[q][:2]
        if tp is None: return
        f=MI[q][2] if len(MI[q])>2 else (q=='bi'); a=180-math.degrees(math.atan2(M[0]-E[0],M[1]-E[1])); mano(s,tp,M[0],M[1],a+r,b['man'],flip=f,vendas=vendas)
    def m_larga(q):
        S,E,M=J[q]; w=wm; g=melt([limb([mid(S,E,-.1),mid(S,E,.5),E],[w[0]*km,w[1]*km*.96,w[1]*km*.80]),limb([E,mid(E,M,.5),mid(E,M,.97)],[w[1]*km*.80,w[1]*km*.76,w[1]*km*.62])],5); return g
    def pliegue(q):
        S,E,M=J[q]
        for u in(-.06,.06): s.ink([mid(E,M,u,-14*km),mid(E,M,u+.05,8*km)],2.8,.1,.1)
        p=limb([mid(E,M,.90),mid(E,M,.98)],[wm[1]*km*.62,wm[1]*km*.60]); s.fill(p); s.contour(p,3)
    # brazos por detrás
    tr=[q for q in('bi','bd') if q not in delante]
    for q in tr:
        if larga: man(q)
        else: brazo(s,*J[q],ka,mu); man(q)
    # piernas
    order=['pd','pi'] if pdelante=='pi' else ['pi','pd']
    for q in order:
        H,K,A=J[q]; pf=(pies or {}).get(q); f=q=='pi'
        rr,fl,tp=(pf if pf else (0,f,'lado'))
        if inf=='corto':
            pierna(s,H,K,A,b['kl'],gem=-1 if q=='pi' else 1); zapatilla(s,A,rr,b['shoe'],flip=fl,tipo=tp)
            if rod: rodillera(s,H,K,A,b['rod'])
        else: zapatilla(s,A,rr,b['shoe'],flip=fl,tipo=tp)
    c0=(2,60); N=J['N']; cuello(s,c0,(N[0],N[1]+16),b['cue'])
    if inf=='corto': pantalon(s,t,J['pi'][0],J['pi'][1],J['pd'][0],J['pd'][1],b['kl'],largo=b['lp'],w=b['sp'])
    else: pantalon_largo(s,t,J['pi'],J['pd'],b['kl'],tinf,negro=inf=='largon',raya=raya)
    ms=[m_larga(q) if larga else manga(J[q][0],J[q][1],km,lm,wm) for q in('bi','bd')]
    G=camiseta(s,t,ms if all(q in tr for q in('bi','bd')) else ms,tono=tono,num=num,vnum=.52,size=b['num'],franja=sup=='equip' and quien not in('pablo','hector','javi','diego'),texto=texto if num else None,liso=WH if sup in('blanca','polo') and not tono else None,cuello=sup!='polo')
    if rayas:
        with s.clip(G):
            for v in np.arange(.08,1.2,.16): s.fill(limb([t.pt(-200,v),t.pt(0,v+.02),t.pt(200,v)],[b['L']*.08]*3),BK)
        s.contour(G,6)
    k_=b['perfil'][5][0]/FEM[5][0]
    s.ink([t.pt(-38*k_,.74),t.pt(-18*k_,.82),t.pt(-4,.80)],3,.5,.05); s.ink([t.pt(40*k_,.64),t.pt(20*k_,.74),t.pt(6,.74)],3,.5,.05)
    if sup=='polo':
        for g_ in(1,-1): s.shape([(*t.pt(g_*b['cue'][0]*.52,-.10),1),t.pt(g_*b['cue'][0]*.82,.02),(*t.pt(g_*b['cue'][0]*.5,.16),1),(*t.pt(g_*2,.15),1),t.pt(g_*b['cue'][0]*.42,.0)],WH,4.6)
        s.ink([t.pt(0,.15),t.pt(1,.36)],3.4,.8,.5)
        s.ink([t.pt(-b['cue'][0]*.6,.0),t.pt(-10,.28),t.pt(0,.38)],3,.8,.8); s.ink([t.pt(b['cue'][0]*.6,.0),t.pt(12,.28),t.pt(2,.38)],3,.8,.8); X=t.pt(1,.42); s.shape(None,geom=Point(*X).buffer(11),w=4); s.dot(X[0],X[1],4)
    if not larga:
        for q in tr: puno(s,J[q][0],J[q][1],km,lm,wm[-1])
        for q in delante:
            m=ms[0 if q=='bi' else 1]
            with s.sin(m): brazo(s,*J[q],ka,mu)
            puno(s,J[q][0],J[q][1],km,lm,wm[-1])
    else:
        for i,q in enumerate(('bi','bd')):
            if q in delante:
                m=ms[i]; 
                s.tone(m,tono) if tono else s.fill(m)
                with s.clip(m): s.hatch(m.difference(affinity.translate(m,-10*km*s.flipd,-3)),-52,6.5,2.5,.95,.2,.3)
                hueco=Polygon(t.geom().buffer(-1)) if t.geom().geom_type=='Polygon' else t.geom()
                with s.sin(Point(*J[q][0]).buffer(wm[0]*km*.55)): s.contour(m,6)
            pliegue(q)
    if capa: capa(s,J,t,b,1)
    if encima: encima(s,J,t,b)
    with s.at(0,0,hs,hrot):
        if es_cl: (Cl.cara0 if frontal else Cl.cara34)(s,**cara); (Cl.delante0 if frontal else Cl.delante34)(s,cae)
        else: CAB[quien+('f' if frontal and quien=='pablo' else '')](s,**cara)
    for q in delante: man(q)
    if fuera: fuera(s,J,t,b)
    return J
# ---------------- repertorio de poses ----------------
POSE=dict(
 firme=dict(bi=(-16,-4),bd=(16,6),pi=(-6,-5),pd=(8,6),sd=2,hd=-3,lean=-1),
 jarras=dict(bi=(-42,42),bd=(42,-42),pi=(-9,-9),pd=(11,8),sd=-2,hd=3,lean=0),
 cruzados=dict(bi=(-16,84,1,1.32),bd=(14,-100,1,1.22),pi=(-10,-8),pd=(10,8),sd=0,hd=0,lean=0),
 puño=dict(bi=(-34,-160),bd=(40,-30),pi=(-12,-6),pd=(14,14),sd=-10,hd=5,lean=3),
 brazos_arriba=dict(bi=(-140,-172),bd=(140,172),pi=(-14,-4),pd=(14,4),sd=0,hd=0,lean=0),
 saluda=dict(bi=(-20,-6),bd=(128,172),pi=(-6,-5),pd=(10,6),sd=-6,hd=4,lean=-2),
 salta=dict(bi=(-138,-168),bd=(132,170),pi=(-52,34),pd=(38,96),sd=-4,hd=6,lean=2),
 libreta=dict(bi=(-20,64,1,.8),bd=(26,-70,1,.8),pi=(-6,-5),pd=(8,6),sd=2,hd=-2,lean=0),
 corre=dict(bi=(-56,-150),bd=(50,-10),pi=(-66,12),pd=(28,96),sd=6,hd=12,lean=16,bend=-14),
)
if __name__=='__main__':
    s=Lienzo(2600,1900,.72)
    X=[('marta','salta',dict(ojos='feliz',boca_='grito',cejas='alta'),dict(num='1',tono=.0,mano_i=('uve',0),mano_d=('abierta',0))),
       ('nuria','jarras',dict(ojos='mimo',boca_='media'),dict(num='4',mano_i=('puño',40),mano_d=('puño',-40))),
       ('paula','cruzados',dict(ojos='mimo',boca_='media'),dict(num='9',mano_i=('plana',-30),mano_d=(None,0),delante=('bd','bi'))),
       ('javi','saluda',dict(ojos='feliz',boca_='risa',cejas='alta'),dict(num='5',mano_d=('abierta',0))),
       ('hector','puño',dict(ojos='n',boca_='grin',cejas='furia'),dict(num='11',mano_i=('puño',0),mano_d=('puño',0))),
       ('rafa','cruzados',dict(),dict(sup='polo',inf='largo',tono=.0,mano_i=('plana',-30),mano_d=(None,0),delante=('bd','bi'),raya=True)),
       ('santi','firme',dict(),dict(sup='polo',inf='largon',tono=.55)),
       ('sofia','brazos_arriba',dict(ojos='n',boca_='risa',cejas='alta'),dict(tono=0,sup='blanca',inf='largo',rayas=True,mano_i=('abierta',0),mano_d=('abierta',0)))]
    for i,(q,p,c,k) in enumerate(X):
        with s.at(200+(i%4)*640+(60 if i<4 else 0),190+(i//4)*950,.9 if q!='hector' else .84): figura(s,q,POSE[p],cara=c,**k)
    s.save('t.png')
