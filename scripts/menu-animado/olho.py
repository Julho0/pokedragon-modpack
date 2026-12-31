"""Logo nova com o olho de dragão vivo no menu inicial do Normal/Ultra e do Mobile. Rode depois do monta.py.
Uso: olho.py <pasta modpack> <pasta servidor-pokedragon/resourcepack>"""
import io,json,re,sys,uuid,zipfile
from PIL import Image
P,R=sys.argv[1:]; sys.path.insert(0,R)
import logos as L
C=P+'/modpack-source/%s/config/fancymenu/'; REF='[source:local]/config/fancymenu/assets/pokedragon/'
LOGO=L.cheia(*L.LOGO); PASSO=L.VOLTA/L.QUADROS
def menor(im,w): return im.convert('RGBa').resize((w,round(im.height*w/im.width)),Image.LANCZOS).convert('RGBA')
def faz(parada,x,y,w,saida):
    """Grava a logo na imagem parada e o olho.fma do lado; devolve a caixa do olho dentro da imagem (múltiplos de 3)."""
    e=w/LOGO.width; a,b,c,d=L.OLHO; cx=int((x+a*e)//3*3); cy=int((y+b*e)//3*3); lado=int(-(-(c-a)*e//3)*3+3); im=parada.copy(); im.alpha_composite(menor(LOGO,w),(x,y)); im.save(saida+'.png',optimize=True)
    base=im.crop((cx,cy,cx+lado,cy+lado)); assert base.getchannel('A').getextrema()[0]==255,'o olho vazou da letra'
    with zipfile.ZipFile(saida+'-olho.fma','w',zipfile.ZIP_STORED) as z:
        z.writestr('metadata.json',json.dumps({'loop_count':0,'frame_time':round(PASSO),'frame_time_intro':round(PASSO),'custom_frame_times':{},'custom_frame_times_intro':{}}))
        for i,q in enumerate(L.quadros(lado,((cx-x)/e,(cy-y)/e,(cx-x+lado)/e,(cy-y+lado)/e))):
            c=base.copy(); c.alpha_composite(q); b=io.BytesIO(); c.convert('RGB').save(b,'PNG',optimize=True); z.writestr(f'frames/{i}.png',b.getvalue())
    return cx//3,cy//3,lado//3
def poe(b,k,v):
    b,n=re.subn(rf'^  {k} = .*$',lambda m:f'  {k} = {v}',b,flags=re.M); assert n==1,k; return b
def camada(arq,logo,ox,oy,l,esc=None):
    cru=open(arq,encoding='utf-8',newline='').read(); fim='\r\n' if '\r\n' in cru else '\n'; s=cru.replace('\r\n','\n'); s=re.sub(r'element \{\n(?:(?!^\}).*\n)*?  source = [^\n]*-olho\.fma\n(?:(?!^\}).*\n)*\}\n\n?','',s,flags=re.M)
    m=[m for m in re.finditer(r'^element \{\n.*?^\}\n\n?',s,re.S|re.M) if f'source = {REF}{logo}.png\n' in m[0]]; assert len(m)==1; m=m[0]; b=m[0]
    b=re.sub(r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}',lambda i:str(uuid.uuid5(uuid.NAMESPACE_URL,'olho'+i[0])),b)
    x,y=(int(re.search(rf'^  {k} = (-?\d+)$',b,re.M)[1]) for k in 'xy')
    for k,v in dict(x=x+ox,y=y+oy,width=l,height=l,source=f'{REF}{logo}-olho.fma').items(): b=poe(b,k,v)
    if esc:
        for k,de,para in (('advanced_posx',f'({x})*',f'({x+ox})*'),('advanced_posy',f'({y})*',f'({y+oy})*'),('advanced_width','"256*',f'"{l}*'),('advanced_height','"280*',f'"{l}*')):
            v=re.search(rf'^  {k} = (.*)$',b,re.M)[1]; assert v.count(de)==1,(k,de); b=poe(b,k,v.replace(de,para))
    open(arq,'w',encoding='utf-8',newline=fim).write(s[:m.end()]+b+s[m.end():]); print(arq[-60:],x+ox,y+oy,l)
# Normal e Ultra: a placa pendurada; as cordas e a lanterna continuam as da imagem que já estava lá
A=C%'normal'+'assets/pokedragon/menu-animado/menu-logo'; v=Image.open(A+'.png').convert('RGBA'); corda=v.crop((0,385,768,415)); base=Image.new('RGBA',v.size)
for y in range(330,390,30):
    for x in (0,450): base.alpha_composite(corda.crop((x,0,x+(300 if x==0 else 150),30)),(x,y))
base.paste(v.crop((0,372,768,840)),(0,372)); h=menor(LOGO,764).height
camada(C%'normal'+'customization/pokedragon.txt','menu-animado/menu-logo',*faz(base,2,378-h,764,A),esc=1)
A=C%'common'+'assets/pokedragon/logo-asas'; h=menor(LOGO,528).height
camada(C%'lite'+'customization/pokedragon.txt','logo-asas',*faz(Image.new('RGBA',(528,245)),0,(245-h)//2,528,A))
