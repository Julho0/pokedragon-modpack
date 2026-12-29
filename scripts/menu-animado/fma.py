"""Recorta cada camada animada e empacota no formato FMA do FancyMenu (zip com frames/N.png + metadata.json). Paleta única por camada para não cintilar."""
import io,json,zipfile
import numpy as np
from multiprocessing import Pool
from PIL import Image
N=120
# camada: (x, y, largura, altura) na tela de 1920x1080; tudo múltiplo de 3 (escala de GUI 3). O monta.py usa as mesmas caixas
CAMADAS={'rayzinho':(840,69,933,900),'balao':(1737,57,126,195),'ilha':(1674,390,222,327)}
def abre(n,k):
    x,y,w,h=CAMADAS[n]; im=Image.open(f'{n}/{k:03d}.png').convert('RGBA'); a=im.getchannel('A').getbbox()
    assert x<=a[0] and y<=a[1] and a[2]<=x+w and a[3]<=y+h,(n,k,a); return im.crop((x,y,x+w,y+h))
def pre(c): c=c.astype(np.float32); return np.concatenate([c[:,:3]*c[:,3:]/255,c[:,3:]],1)      # cor vezes alfa: pixel transparente é tudo igual
def paleta(n):
    w,h=CAMADAS[n][2:]; m=Image.new('RGBA',(w,h*6))
    for i in range(6): m.paste(abre(n,i*20),(0,h*i))
    p=np.array(m.quantize(255,Image.FASTOCTREE,kmeans=3,dither=0).getpalette('RGBA'),np.uint8).reshape(-1,4)
    return np.concatenate([np.zeros((1,4),np.uint8),p])[:256]
def quadro(a):
    n,k,p=a; q=np.asarray(abre(n,k)); u,i=np.unique(q.reshape(-1,4).view(np.uint32).ravel(),return_inverse=True)
    c,P=pre(u.view(np.uint8).reshape(-1,4)),pre(p); m=np.concatenate([((x[:,None]-P[None])**2).sum(2).argmin(1) for x in np.array_split(c,len(c)//2000+1)])
    im=Image.frombytes('P',(q.shape[1],q.shape[0]),m[i].astype(np.uint8).tobytes()); im.putpalette(p[:,:3].tobytes())
    b=io.BytesIO(); im.save(b,'PNG',optimize=True,transparency=p[:,3].tobytes()); return b.getvalue()
if __name__=='__main__':
    for n in CAMADAS:
        p=paleta(n)
        with Pool(5) as t: F=t.map(quadro,[(n,k,p) for k in range(N)])
        with zipfile.ZipFile(n+'.fma','w',zipfile.ZIP_STORED) as z:
            z.writestr('metadata.json',json.dumps({'loop_count':0,'frame_time':42,'frame_time_intro':42,'custom_frame_times':{},'custom_frame_times_intro':{}}))
            for i,d in enumerate(F): z.writestr(f'frames/{i}.png',d)
        print(n,sum(map(len,F))//1024,'KB')
