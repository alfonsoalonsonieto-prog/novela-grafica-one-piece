"""Comparativa de caras de los dos protagonistas."""
import sys
from poses import *
s=Lienzo(2400,1500,.62); s.fill(box(0,0,2400,1500),WH)
A=[dict(),dict(boca_='sonrisa'),dict(ojos2='feliz',boca_='grin',cejas='alta'),dict(ojos='serio',cejas='seria'),dict(ojos='mimo',boca_='tierna',cejas='pena',rub=1)]
B=[dict(boca_='media'),dict(boca_='grin'),dict(ojos='feliz',boca_='grin',cejas='alta'),dict(ojos='serio',boca_='media',cejas='seria'),dict(ojos='mimo',boca_='tierna',cejas='pena',rub=1)]
for i,k in enumerate(A):
    with s.at(250+i*475,330,1.38): b_claudia7(s,**k)
for i,k in enumerate(B):
    with s.at(250+i*475,1090,1.32): b_pablo14(s,**k)
s.save(sys.argv[1])
