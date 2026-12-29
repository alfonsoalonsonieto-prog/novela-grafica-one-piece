"""Renderiza páginas en paralelo a resolución de imprenta y monta el PDF A4.
uso: montar.py render mod:pag[,mod:pag…]   |   montar.py pdf salida.pdf titulo pag,pag,…"""
import os,sys,subprocess,zlib,struct,concurrent.futures as cf
import numpy as np
from PIL import Image
import img2pdf
Image.MAX_IMAGE_PIXELS=None
DPI=450; SC=DPI/254
def pag(j):
    mod,n=j; subprocess.run([sys.executable,mod+'.py',n,str(SC)],check=True,stderr=subprocess.DEVNULL)
    a=(np.asarray(Image.open(f'f_{n}.png').convert('L'),np.uint16)+8)//17; h,w=a.shape; a=np.pad(a.astype(np.uint8),((0,0),(0,w%2))); r=(a[:,0::2]<<4)|a[:,1::2]
    up=r.copy(); up[1:]=r[1:]-r[:-1]
    Z=[zlib.compress(np.concatenate([np.full((h,1),f,np.uint8),m],1).tobytes(),9) for f,m in((0,r),(2,up))]; z=min(Z,key=len)
    ch=lambda t,d: struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)); ppm=round(DPI/.0254)
    open(f'out/{n}.png','wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,4,0,0,0,0))+ch(b'pHYs',struct.pack('>IIB',ppm,ppm,1))+ch(b'IDAT',z)+ch(b'IEND',b'')); return n,(w,h),len(z)//1024
if __name__=='__main__':
    if sys.argv[1]=='render':
        os.makedirs('out',exist_ok=True)
        with cf.ThreadPoolExecutor(4) as ex:
            for r in ex.map(pag,[tuple(x.split(':')) for x in sys.argv[2].split(',')]): print(*r)
    else:
        W,H=img2pdf.mm_to_pt(210),img2pdf.mm_to_pt(297); A=img2pdf.ImgSize.abs
        lay=img2pdf.get_layout_fun((W,H),((A,W),(A,H)),None,img2pdf.FitMode.fill)
        pdf=img2pdf.convert([f'out/{n}.png' for n in sys.argv[4].split(',')],layout_fun=lay,title=sys.argv[3],viewer_fit_window=True); open(sys.argv[2],'wb').write(pdf); print('PDF',len(pdf)//1024,'KB')
