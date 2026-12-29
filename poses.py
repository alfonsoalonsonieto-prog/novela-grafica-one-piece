"""Poses de acción y bustos con uniforme para las páginas."""
from fondos import *
def b_claudia7(s,num='7',hombros=0,**k):
    Cl.atras34(s,20); equip(s,num,136,33,100); Cl.cara34(s,**k); Cl.delante34(s,20)
def b_claudia7f(s,num='7',**k):
    Cl.atras0(s,14); equip(s,num,136,33,100); Cl.cara0(s,**k); Cl.delante0(s,14)
def b_pablo14(s,**k): equip(s,'14',196,50,116,musc=True,size=140); Pa.cabeza34(s,**k)
def b_pablo14f(s,**k): equip(s,'14',196,50,116,musc=True,size=140); Pa.cabeza0(s,**k)

def cordones(s,x,y,k=1):
    with s.at(x,y,k):
        for g_ in(1,-1): s.ink([(0,0),(g_*18,-16),(g_*27,-2),(g_*12,5),(0,1)],4,.7,.7); s.ink([(0,2),(g_*12,14),(g_*19,24)],3.6,.7,.5)
        s.dot(0,1,4)
def claudia_agachada(s,rot=-13,**cara):
    """rodilla en tierra, atándose las zapatillas (mira a la izquierda)"""
    hs=.56; N=(44,82); P=(152,238); t=Torso(N,P,(1,.42),(1,.30),bend=-22,lejos=(.72,1))
    Hf,Kf,Af=(128,262),(-34,206),(-44,342); Hc,Kc,Ac=(176,262),(104,366),(262,322)
    with s.at(0,0,hs,rot): Cl.atras34(s,90)
    Sf,Ef,Mf=(6,98),(-84,186),(-84,292); brazo(s,Sf,Ef,Mf,.84)
    pierna(s,Hf,Kf,Af,.92,gem=-1,ini=.05); zapatilla(s,Af,0,.92,flip=True); rodillera(s,Hf,Kf,Af,.88)
    zapatilla(s,Ac,-74,.9,flip=True); pierna(s,Hc,Kc,Ac,.92,gem=-1,ini=.05); rodillera(s,Hc,Kc,Ac,.9)
    cuello(s,(16,52),(44,100),(34,42)); 
    g=melt([poly([t.pt(-46,.86),t.pt(54,.86),t.pt(62,1.05),t.pt(44,1.28),t.pt(-40,1.24)]),limb([Hf,mid(Hf,Kf,.2),mid(Hf,Kf,.42)],[66,68,66]),limb([Hc,mid(Hc,Kc,.25),mid(Hc,Kc,.5)],[70,68,64])],4)
    s.fill(g,BK); s.ink([mid(Hc,Kc,.44,16),mid(Hc,Kc,.0,12)],3,.6,.05,col=WH); s.ink([mid(Hf,Kf,.40,-14),mid(Hf,Kf,.1,-10)],3,.6,.05,col=WH); s.ink([(140,300),(156,268),(188,250)],3,.5,.05,col=WH); s.contour(g,6)
    S,E,M=(84,126),(66,226),(-26,300); m=manga(S,E,.94); camiseta(s,t,[m],num=None,texto=None)
    s.ink([t.pt(20,.5),t.pt(-6,.6),t.pt(-20,.58)],3,.5,.05); s.ink([t.pt(34,.66),t.pt(4,.76),t.pt(-14,.72)],3,.5,.05); s.ink([(98,96),(104,122),(100,148)],3.4,.1,.4)
    with s.sin(m): brazo(s,S,E,M,.86)
    puno(s,S,E,.94)
    cordones(s,-66,338,.95)
    mano(s,'coge',Mf[0]+2,Mf[1]-2,168,.86); mano(s,'coge',M[0],M[1],236,.86,flip=True)
    with s.at(0,0,hs,rot): Cl.cara34(s,**cara); Cl.delante34(s,90)
def pablo_corre(s,rot=6,**cara):
    """carrera desesperada hacia la izquierda, mano por delante"""
    hs=.56; N=(10,98); P=(92,348); t=Torso(N,P,(1,.10),(1,.22),bend=-16,perfil=MAS,lejos=(.92,1))
    Hf,Kf,Af=(70,376),(-96,424),(-86,592); Hc,Kc,Ac=(124,380),(150,560),(330,560)
    zapatilla(s,Ac,-104,1.08,flip=True); pierna(s,Hc,Kc,Ac,1.12,gem=-1); rodillera(s,Hc,Kc,Ac,1.05)
    S2,E2,M2=(94,136),(196,216),(276,112); brazo(s,S2,E2,M2,1.2,1.08); mano(s,'puño',M2[0],M2[1],24,1.2)
    zapatilla(s,Af,14,1.12,flip=True); pierna(s,Hf,Kf,Af,1.14,gem=-1); rodillera(s,Hf,Kf,Af,1.08)
    cuello(s,(4,62),(10,116),(48,60)); pantalon(s,t,Hf,Kf,Hc,Kc,1.12,largo=.48,w=(74,82))
    S1,E1,M1=(-68,132),(-178,204),(-268,118)
    m2=manga(S2,E2,1.2,.46,(46,54,56)); m1=manga(S1,E1,1.2,.46,(46,54,56)); camiseta(s,t,[m1,m2],num='14',vnum=.52,size=88,franja=False,texto='GUADARRAMA',xn=-6); puno(s,S2,E2,1.2,.46,56)
    s.ink([t.pt(-56,.72),t.pt(-26,.84),t.pt(0,.82)],3.2,.5,.05); s.ink([t.pt(60,.62),t.pt(30,.74),t.pt(10,.74)],3.2,.5,.05)
    with s.sin(m1): brazo(s,S1,E1,M1,1.2,1.08)
    puno(s,S1,E1,1.2,.46,56); mano(s,'abierta',M1[0],M1[1],-46,1.35,flip=True,vendas=True)
    with s.at(0,0,hs,rot): Pa.cabeza34(s,**cara)
def javi_agacha(s,**cara):
    """Javi esquiva: encogido, manos a la cabeza"""
    hs=.56; N=(0,92); P=(30,300); t=Torso(N,P,(1,.12),(1,-.1),bend=-14,perfil=[(x*.86,v) for x,v in MAS])
    Hl,Kl,Al=(4,322),(-106,404),(-52,560); Hr,Kr,Ar=(62,320),(136,424),(92,566)
    pierna(s,Hr,Kr,Ar,1.0,gem=1); zapatilla(s,Ar,2,.98); rodillera(s,Hr,Kr,Ar,.95); pierna(s,Hl,Kl,Al,1.0,gem=-1); zapatilla(s,Al,-2,.98,flip=True); rodillera(s,Hl,Kl,Al,.95)
    cuello(s,(0,58),(0,106),(40,50)); pantalon(s,t,Hl,Kl,Hr,Kr,1.0,largo=.5,w=(72,78))
    A=[((-62,120),(-150,60),(-84,-40),16,False),((66,126),(156,64),(88,-36),-16,True)]
    ms=[manga(S,E,1.05,.5,(44,50,50)) for S,E,M,r,f in A]; camiseta(s,t,ms,num='5',vnum=.56,size=80,franja=False,texto='GUADARRAMA')
    for (S,E,M,r,f),m in zip(A,ms):
        with s.sin(m): brazo(s,S,E,M,1.0,1.0)
        puno(s,S,E,1.05,.5,50)
    with s.at(0,0,hs,4): javi(s,**cara)
    for S,E,M,r,f in A: mano(s,'relajada',M[0],M[1],r+(30 if not f else -30),1.0,flip=not f)
if __name__=='__main__':
    s=Lienzo(2100,1500,.9)
    with s.at(430,220,1.5): claudia_agachada(s,ojos='mimo',boca_='media',cejas='n',gy=.6,gx=-.2)
    with s.at(1080,220,1.4): pablo_corre(s,ojos='gagojo',boca_='gag',cejas='pena',gotas=2)
    with s.at(1750,220,1.4): javi_agacha(s,ojos='cerrado',boca_='o',cejas='alta',gotas=1)
    with s.at(300,1160,.6): b_claudia7(s,ojos='serio',boca_='media',cejas='alta')
    with s.at(640,1160,.6): b_claudia7f(s,ojos='gagojo',boca_='gag',cejas='alta',gotas=2)
    with s.at(1000,1160,.6): b_pablo14(s,ojos='feliz',boca_='grin',cejas='pena',gotas=1)
    with s.at(1400,1160,.6): b_pablo14f(s,ojos='susto',boca_='onda',cejas='pena',gotas=1)
    s.save('t.png')
