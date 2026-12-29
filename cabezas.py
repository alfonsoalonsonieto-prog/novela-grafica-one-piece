from pen import *
L=limb
# =============== BOCAS (coordenadas normalizadas u,v) ===============
def mapper(mx,my,wl,wr,h,tilt=0,curve=0):
    def f(u,v): return (mx+(u*wr if u>0 else u*wl), my+v*h+tilt*u+curve*u*u)
    return f
def boca(s,k,f,fem=False):
    """f: mapeador (u,v)->(x,y)"""
    P=lambda pts:[tuple(f(*p[:2]))+tuple(p[2:]) for p in pts]
    if k=='sonrisa':
        s.ink(P([(-1,-.1),(-.5,.18),(0,.27),(.5,.16),(1,-.2)]),5,.25,.35)
        s.ink(P([(.93,-.42),(1.07,-.2),(1.02,.02)]),3.6,.2,.2)
        s.ink(P([(-.2,.62),(.05,.67),(.25,.6)]),3,.1,.1)
    elif k=='media':   # sonrisa ladeada
        s.ink(P([(-.75,.22),(-.3,.3),(.35,.2),(1,-.28)]),5.4,.2,.45)
        s.ink(P([(.9,-.52),(1.1,-.3),(1.08,-.02)]),3.8,.2,.2)
        s.ink(P([(-.2,.66),(.05,.7),(.25,.62)]),3,.1,.1)
    elif k in('grin','grinabierta'):
        top=[(-1,-.35,1),(-.55,-.12),(0,-.02),(.55,-.12),(1,-.38,1)]
        bot=[(.88,.12),(.55,.6),(0,.82),(-.55,.6),(-.88,.12)]
        g=poly(P(top+bot)); s.fill(g,WH)
        with s.clip(g):
            s.ink(P([(-1.05,.02),(-.5,.27),(0,.36),(.5,.27),(1.05,0)]),1.8 if fem else 2.8,.6,.6)
            for u in((-.9,.9) if fem else(-.78,-.56,-.33,-.11,.11,.33,.56,.78)):
                s.ink(P([(u*1.02,-.4),(u*.97,.3),(u*.86,.95)]),2.2,.8,.5)
        s.contour(g,5.4,.2)
        s.ink(P([(-1.1,-.6),(-1.03,-.36),(-1.06,-.08)]),3.6,.1,.2); s.ink(P([(1.12,-.64),(1.04,-.38),(1.08,-.1)]),3.6,.1,.2)
        s.ink(P([(-.25,1.06),(0,1.12),(.25,1.06)]),3,.1,.1)
    elif k in('risa','grito'):
        d=1.35 if k=='risa' else 1.9
        w=1 if k=='risa' else .74
        top=[(-w,-.36,1),(-.5*w,-.2),(0,-.13),(.5*w,-.2),(w,-.38,1)] if k=='risa' else [(-w,-.2),(-.5*w,-.44),(0,-.5),(.5*w,-.44),(w,-.22)]
        bot=[(w*.93,.2),(w*.66,d*.78),(0,d),(-w*.66,d*.78),(-w*.93,.2)]
        g=poly(P(top+bot)); s.fill(g,BK)
        with s.clip(g):
            y0=-.62; t=[(-w*1.1,y0),(w*1.1,y0),(w*1.05,.0),(.5*w,.13),(0,.18),(-.5*w,.13),(-w*1.05,.0)]
            if k=='grito': t=[(-w*1.1,-.7),(w*1.1,-.7),(w*.98,-.02),(.5*w,-.12),(0,-.15),(-.5*w,-.12),(-w*.98,-.02)]
            s.shape(P([(*p,1) if i in(0,1,2,6) else p for i,p in enumerate(t)]),WH,3)
            for u in(-.6,-.3,0,.3,.6): s.ink(P([(u*w,-.7),(u*w*.97,.2)]),1.9,.8,.8) if k=='grito' else None
            s.shape(P([(-.62*w,d*1.05),(-.45*w,d*.62),(-.12*w,d*.56),(.04*w,d*.64),(.2*w,d*.56),(.5*w,d*.64),(.64*w,d*1.05)]),WH,3)
            if k=='grito': s.shape(P([(-w,d*1.3),(-w*.62,d*.86),(0,d*.95),(w*.62,d*.86),(w,d*1.3)]),WH,2.4)
        s.contour(g,5.6,.15)
        if k=='risa': s.ink(P([(-1.1,-.62),(-1.03,-.38),(-1.06,-.1)]),3.6,.1,.2); s.ink(P([(1.12,-.64),(1.04,-.38),(1.08,-.1)]),3.6,.1,.2)
    elif k=='gag':     # mandíbula desencajada
        d=3.6; w=.8
        g=poly(P([(-w,-.3,1),(-.4*w,-.5),(.4*w,-.5),(w,-.3,1),(w*1.06,1.2),(w*.92,d*.82),(w*.5,d),(-w*.5,d),(-w*.92,d*.82),(-w*1.06,1.2)])); s.fill(g,BK)
        with s.clip(g):
            s.shape(P([(-w*1.2,-.8,1),(w*1.2,-.8,1),(w*1.1,.32,1),(.5*w,.2),(0,.16),(-.5*w,.2),(-w*1.1,.32,1)]),WH,3)
            for u in(-.7,-.42,-.14,.14,.42,.7): s.ink(P([(u*w,-.7),(u*w*1.02,.3)]),2,.8,.8)
            s.shape(P([(-w*1.2,d*1.1,1),(-w*1.1,d*.8,1),(-.5*w,d*.87),(0,d*.89),(.5*w,d*.87),(w*1.1,d*.8,1),(w*1.2,d*1.1,1)]),WH,3)
            for u in(-.66,-.4,-.13,.13,.4,.66): s.ink(P([(u*w,d*1.05),(u*w*1.04,d*.84)]),2,.8,.8)
            s.shape(P([(-.5*w,d*.84),(-.58*w,d*.56),(-.3*w,d*.42),(0,d*.47),(.3*w,d*.42),(.58*w,d*.56),(.5*w,d*.84),(0,d*.9)]),WH,3.4)
            s.ink(P([(0,d*.5),(.03,d*.66),(0,d*.8)]),2.6,.2,.1)
        s.contour(g,5.8,.15)
    elif k=='tiburon':
        top=[(-1,-.5,1),(0,-.3),(1,-.5,1)];bot=[(1.02,.3),(.6,.8),(0,.92),(-.6,.8),(-1.02,.3)]
        g=poly(P(top+bot)); s.fill(g,WH)
        with s.clip(g):
            z=[(-1.1+i*.2,(.06 if i%2 else .42)-.16*(1-abs(-1.1+i*.2))) for i in range(12)]
            for a,b in zip(z,z[1:]): s.ink(P([a,b]),3,.9,.9)
        s.contour(g,6,.2)
    elif k=='o': g=poly(P([(-.24,.2),(0,-.14),(.24,.2),(0,.62)])); s.fill(g,BK); s.contour(g,4.5)
    elif k=='onda': s.ink(P([(-.6,.2),(-.4,.05),(-.2,.28),(0,.06),(.2,.28),(.4,.05),(.6,.22)]),4.6,.3,.3)
    elif k=='recta': s.ink(P([(-.5,.2),(0,.16),(.55,.2)]),4.8,.3,.3); s.ink(P([(-.15,.62),(.2,.62)]),2.8,.1,.1)
    elif k=='mueca': s.ink(P([(-.6,.42),(-.2,.1),(.2,.1),(.62,.44)]),5,.3,.3); s.ink(P([(-.15,.66),(.2,.66)]),2.8,.1,.1)
    elif k=='tierna':
        s.ink(P([(-.62,.02),(-.3,.24),(0,.3),(.35,.22),(.72,-.06)]),4.8,.2,.25); s.ink(P([(-.16,.62),(.05,.66),(.22,.6)]),2.8,.1,.1)
    elif k=='beso': s.ink(P([(-.1,-.05),(-.3,.12),(-.08,.25),(-.28,.4),(-.05,.55)]),4,.2,.2)

# =============== OJOS ===============
def ojo(s,k,cx,cy,w,h,side,fem,gx=0,gy=0,tono=.5):
    """side=+1: comisura externa a la derecha"""
    X=lambda u,v:(cx+u*w*side,cy+v*h)
    P=lambda pts:[X(*p[:2])+tuple(p[2:]) for p in pts]
    if k=='feliz':
        s.ink(P([(-.52,.22),(-.3,-.16),(0,-.3),(.3,-.16),(.54,.24)]),8.5,.35,.35)
        if fem: s.ink(P([(.44,.02),(.62,-.08),(.76,-.22)]),4.6,.9,0); s.ink(P([(.36,-.1),(.52,-.26),(.62,-.42)]),4.6,.9,0)
        return
    if k=='cerrado':
        s.ink(P([(-.52,.02),(-.25,.2),(.05,.26),(.34,.17),(.56,-.04)]),8,.3,.5)
        if fem:
            for a,b,c,d in((.52,.0,.74,.06),(.42,.1,.62,.24),(.28,.19,.42,.38)): s.ink(P([(a,b),(c,d)]),4.4,.9,0)
        return
    if k=='apretado':
        s.ink(P([(-.5,-.3),(.1,0),(.5,.04)]),7,.3,.7); s.ink(P([(-.46,.34),(.1,.08),(.5,.04)]),7,.3,.7); return
    if k in('susto','gagojo'):
        r=.62 if k=='susto' else .78
        g=poly([(cx+r*w*math.cos(a)*1.0,cy-.1*h+r*max(w,h)*(1.08 if k=='susto' else 1.22)*math.sin(a)) for a in np.linspace(0,2*math.pi,18)[:-1]])
        s.shape(None,geom=g,w=5.4,shade=.2); s.dot(cx+gx*w*.3,cy-.06*h+gy*h*.3,s.lw(3.6)+1.4,ry=s.lw(3.6)+2.2)
        return
    if k in('redondo','redondoserio'):   # ojo simple de punto, muy de comedia
        rr=.47; g=poly([(cx+rr*w*math.cos(a),cy+rr*h*1.06*math.sin(a)) for a in np.linspace(0,2*math.pi,20)[:-1]])
        if k=='redondoserio': g=g.difference(poly([(cx-w*side*.7,cy+h*.0,1),(cx+w*side*.8,cy-h*.42,1),(cx+w*side*.8,cy-h,1),(cx-w*side*.7,cy-h,1)]))
        s.fill(g,WH); s.contour(g,4.4,-.35)
        ix,iy=cx+gx*.2*w-side*w*.04,cy+gy*.2*h+.03*h; s.dot(ix,iy,w*.17,ry=h*.21); s.dot(ix-w*.05,iy-h*.08,w*.05,WH,h*.06)
        if fem:
            for a,b,c,d in((.36,-.36,.62,-.52),(.46,-.2,.74,-.28)): s.ink(P([(a,b),(c,d)]),5.4,1,0,L=.9)
        s.ink(P([(-.2,.72),(.1,.75),(.34,.64)]),2.8,.05,.05); return
    if k=='blanco':  # ira cómica
        g=poly(P([(-.52,.02,1),(.56,-.56,1),(.58,-.1),(.36,.3),(0,.4),(-.34,.28)])); s.shape(None,geom=g,w=5.5); return
    det=k=='serio'
    if fem:
        up=[(-.5,.17),(-.37,-.17),(-.07,-.41),(.26,-.39),(.53,-.11)] if not det else [(-.5,.12),(-.34,-.1),(0,-.33),(.32,-.4),(.54,-.2)]
        lo=[(.47,.13),(.29,.38),(0,.46),(-.3,.38)]
    else:
        up=[(-.52,.13),(-.35,-.12),(-.02,-.29),(.32,-.27),(.56,-.03)] if not det else [(-.52,.1),(-.3,-.1),(.05,-.3),(.36,-.36),(.56,-.22)]
        lo=[(.47,.16),(.27,.38),(-.02,.44),(-.32,.34)]
    if k=='mimo': up=[(-.5,.12),(-.34,-.1),(-.04,-.26),(.28,-.2),(.5,.02)]
    g=poly(P(up+lo)); s.fill(g,WH)
    rx=(.295 if fem else .225)*w*(1 if w>45 else 1.15); ry=(.395 if fem else .35)*h
    ix,iy=cx+(gx*.22)*w,cy+(gy*.2-(.05 if fem else .01)*(k=='n'))*h
    with s.clip(g):
        if fem:
            el=poly([(ix+rx*math.cos(a),iy+ry*math.sin(a)) for a in np.linspace(0,2*math.pi,20)[:-1]])
            s.tone(el,tono,5); s.contour(el,4,.1)
            s.fill(poly([(ix+rx*.8*math.cos(a),iy+ry*(.2+.62*math.sin(a))) for a in np.linspace(.15*math.pi,.85*math.pi,8)]+[(ix,iy+ry*.1)]),WH)
            s.dot(ix,iy-.03*h,rx*.55,ry=ry*.6)
            s.dot(ix-rx*.34,iy-ry*.36,rx*.3,WH,ry*.3)
        else:
            el=poly([(ix+rx*math.cos(a),iy+ry*math.sin(a)) for a in np.linspace(0,2*math.pi,20)[:-1]])
            s.tone(el,.17,4.6); s.contour(el,3.8,.1); s.dot(ix,iy,rx*.52,ry=ry*.54); s.dot(ix-rx*.18,iy-ry*.24,rx*.16,WH)
        # sombra del párpado
        q=flat(P(up),False); s.stroke_poly(q+np.array([0,h*.1]),np.full(len(q),s.lw(3.2)))
    if fem:
        s.ink(P(up),10.5,.35,.75,L=.5)
        dy=.24 if k=='mimo' else 0
        for a,b,c,d,e,f in((.46,-.14,.62,-.18,.76,-.34),(.38,-.28,.52,-.42,.6,-.6),(.24,-.42,.32,-.58,.36,-.74)):
            s.ink(P([(a,b+dy),(c,d+dy),(e,f+dy)]),5.6,1,0,L=.9)
        s.ink(P([(-.2,.45),(.06,.5),(.32,.38),(.46,.16)]),3,.05,.3)
        s.ink(P([(-.36,-.5+dy*.8),(-.02,-.7+dy*.8),(.26,-.66+dy*.8)]),2.6,.05,.05)
    else:
        s.ink(P(up),8.6,.4,.7,L=.5); s.ink(P([(-.22,.45),(.04,.48),(.3,.38)]),3,.05,.1)
        dy=.2 if k=='mimo' else 0; s.ink(P([(-.3,-.52+dy),(0,-.68+dy),(.34,-.58+dy)]),2.6,.05,.05)
def ceja(s,k,cx,cy,w,side,fem):
    d={'n':[(-.5,.12),(-.05,-.1),(.55,.02)] if fem else [(-.56,.12),(0,-.03),(.58,.0)],'alta':[(-.5,-.12),(0,-.42),(.55,-.18)],'seria':[(-.52,.46),(0,.12),(.58,-.2)],'pena':[(-.5,-.22),(0,-.12),(.55,.26)],'furia':[(-.6,.62),(0,.22),(.6,-.26)]}[k]
    pts=[(cx+u*w*side,cy+v*w*.5) for u,v in d]
    if fem: s.ink(pts,10.4,.6,.0,L=.62)
    else:
        q=flat(pts,False); n=len(q); t=np.linspace(0,1,n); wd=15*w/60
        f=np.where(t<.62,1,1-(np.maximum(0,t-.62)/.38)**1.6)*(.86+.14*np.minimum(1,t/.1)); s.stroke_poly(q,np.maximum(.4,f*wd))

# =============== EFECTOS ===============
def gota(s,x,y,r=14,rot=20):
    with s.at(x,y,1,rot):
        s.shape([(0,-r*1.7,1),(r*.62,-r*.3),(r*.72,r*.55),(0,r*1.05),(-r*.72,r*.55),(-r*.62,-r*.3)],WH,4.2); s.ink([(r*.32,r*.1),(r*.3,r*.5),(0,r*.72)],2.6,.1,.1)
def vena(s,x,y,r=13):
    for a in range(4):
        with s.at(x,y,1,a*90): s.ink([(r*.28,-r*1.05),(r*.3,-r*.3),(r*1.05,-r*.28)],5,.3,.3)
def rubor(s,x,y,n=5,sp=7,l=15):
    for i in range(n): s.ink([(x+(i-(n-1)/2)*sp+3,y-l/2),(x+(i-(n-1)/2)*sp-4,y+l/2)],2.8,.5,.1)

def mechones(s,L_,tone=.16,wo=6,wi=3,luces=(),fill=None):
    """haz de mechones: líneas finas dentro, contorno grueso fuera"""
    gs=[]
    for sp,ws in L_:
        g=limb(sp,ws); gs.append(g)
        if fill is not None: s.fill(g,fill)
        elif tone: s.tone(g,tone)
        else: s.fill(g,WH)
        s.contour(g,wi)
    U=unary_union(gs).buffer(.6)
    if luces:
        with s.clip(U.buffer(-2)):
            for p,w in luces: s.fill(limb(p,w))
    s.contour(U,wo); return U
