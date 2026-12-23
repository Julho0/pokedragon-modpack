"""Anima a arte oficial deformando a imagem (orelhas, cauda, cabeça, pés, respiração). Loop de N quadros."""
import numpy as np, os
from PIL import Image
from multiprocessing import Pool
N=120; X0,Y0=-140,-80; TAU=2*np.pi
def suave(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def gira(x,y,cx,cy,ang):               # mapa inverso: gira -ang em volta de (cx,cy); ang varia por pixel
    c,s=np.cos(-ang),np.sin(-ang); dx,dy=x-cx,y-cy
    return cx+dx*c-dy*s, cy+dx*s+dy*c
def eixo(x,y,x0,y0,x1,y1):             # 0 na raiz, 1 na ponta
    L=np.hypot(x1-x0,y1-y0); return ((x-x0)*(x1-x0)+(y-y0)*(y1-y0))/L/L
NE=16
def estado(t):                         # pálpebra 0..NE, contínua: um fechar longo e gostoso, uma piscada rápida
    q=round(t*N)%N; v=0
    for ini,fecha,dura,abre_ in ((28,8,12,11),(88,4,1,6)):
        k=q-ini; v=max(v,float(suave(0,fecha,k)*(1-suave(fecha+dura,fecha+dura+abre_,k))))
    return round(v*NE)
def quadro(i):
    t=i/N; s=lambda k=1,f=0: np.sin(TAU*(k*t+f))
    im=abre_png(estado(t)); h,w=im.shape[:2]
    y,x=np.mgrid[0:h,0:w].astype(np.float32); x+=X0; y+=Y0; g=np.pi/180
    # respiração: barriga incha, tronco sobe
    r=s(2); y=y+ 7*r*suave(800,560,y); x=400+(x-400)/(1+.014*r*np.exp(-((y-690)/110)**2)*(np.abs(x-400)<330))
    # cauda em camada própria, atrás do corpo: curva mais na ponta, como chicote
    c=(slice(430,None),slice(690,None)); d=suave(0,1.2,np.clip(np.hypot(x[c]-600,y[c]-790)/330,0,1.4))
    tras=np.zeros_like(im); tras[c]=amostra(CAUDA,*gira(x[c],y[c],600,790,g*(6*s(1,-.12)*d+2.5*s(2,-.2)*d*d)))
    # braço com o coco
    m=(x<290)&(y>548)&(y<712); X,Y=gira(x,y,285,590,g*2.6*s(2,-.12)*suave(285,205,x)*suave(712,682,y)); x,y=np.where(m,X,x),np.where(m,Y,y)
    # pés: balançam em ritmos trocados
    for (cx,cy,ax,ay,rr,f) in ((215,835,130,725,190,0),(420,850,418,740,150,.3)):
        p=suave(.1,1,eixo(x,y,cx,cy,ax,ay))*np.exp(-(np.abs((x-cx)*(ay-cy)-(y-cy)*(ax-cx))/np.hypot(ax-cx,ay-cy)/75)**4)*(y>690)
        x,y=gira(x,y,cx,cy,g*6*s(2,f)*p)
    # cabeça
    q=suave(560,455,y); x,y=gira(x,y,380,520,g*2.4*s(1,.05)*q)
    # orelhas e a barbatana de trás, atrasadas em relação à cabeça
    a=eixo(x,y,222,195,95,30); m=(a>0)&(y<215)&(x<245); X,Y=gira(x,y,222,195,g*6*s(2,-.12)*suave(0,.8,a)); x,y=np.where(m,X,x),np.where(m,Y,y)
    a=eixo(x,y,500,195,800,20); m=(a>0)&(y<235)&(x>480); X,Y=gira(x,y,500,195,g*6*s(2,-.2)*suave(0,.8,a)); x,y=np.where(m,X,x),np.where(m,Y,y)
    a=eixo(x,y,580,360,790,480); m=(a>0)&(x>578)&(y>290)&(y<515); X,Y=gira(x,y,580,360,-g*7*s(2,-.25)*suave(0,1,a)); x,y=np.where(m,X,x),np.where(m,Y,y)
    o=amostra(im,x,y); o=o+tras*(1-o[...,3:]/255)
    al=o[...,3:]; o[...,:3]=np.where(al>0,o[...,:3]*255/np.maximum(al,1e-3),0)
    Image.fromarray(np.clip(o+.5,0,255).astype(np.uint8)).save(f'masc/{i:03d}.png',compress_level=1)
def amostra(im,x,y):                   # bilinear, alfa pré-multiplicado
    h,w=im.shape[:2]; u=np.clip(x-X0,0,w-1.001); v=np.clip(y-Y0,0,h-1.001); a,b=u.astype(int),v.astype(int)
    fu,fv=(u-a)[...,None].astype(np.float32),(v-b)[...,None].astype(np.float32)
    return (im[b,a]*(1-fu)+im[b,a+1]*fu)*(1-fv)+(im[b+1,a]*(1-fu)+im[b+1,a+1]*fu)*fv
def abre_png(k,cauda=False):
    a=np.asarray(Image.open(f'rosto/{k:03d}.png').convert('RGBA').crop((0,0,1100,1000))).astype(np.float32); a[...,:3]*=a[...,3:]/255; r=508-Y0
    if cauda: a[:r]=0; a[:,:600-X0]=0
    else: a[r:,625-X0:]=0
    return a
def abre():
    global CAUDA; CAUDA=abre_png(0,True)
if __name__=='__main__':
    os.makedirs('masc',exist_ok=True)
    with Pool(5,abre) as p: p.map(quadro,list(map(int,os.sys.argv[1:])) or range(N))
