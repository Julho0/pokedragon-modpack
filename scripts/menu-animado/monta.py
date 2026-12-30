"""Recorta logo/tábuas e gera o layout do menu do Normal a partir do layout do Mobile. Uso: monta.py <pasta modpack>"""
import os,re,shutil,sys,uuid
from PIL import Image
from fma import CAMADAS
P=sys.argv[1]; A=P+'/modpack-source/normal/config/fancymenu/assets/pokedragon/menu-animado'; REF='[source:local]/config/fancymenu/assets/pokedragon/menu-animado/'
# nome: (quadro em pecas/, x, y, largura, altura) na tela de 1920x1080; tudo múltiplo de 3 (escala de GUI 3)
CX={'menu-logo':(0,48,48,768,840),'tabua-jogar':(1,84,444,633,147),'tabua-um-jogador':(3,114,591,573,120),'tabua-opcoes':(5,105,711,591,120),'tabua-discord':(7,90,831,345,120),'tabua-sair':(9,435,831,273,120)}
FRENTE=(840,885,933,195)   # nuvens que passam na frente dos pés do Rayzinho
os.makedirs(A,exist_ok=True)
Image.open('fundo/000.png').convert('RGB').save(A+'/fundo.png',optimize=True)
x,y,w,h=FRENTE; Image.open('frente/000.png').convert('RGBA').crop((x,y,x+w,y+h)).save(A+'/nuvens.png',optimize=True)
for n in CAMADAS: shutil.copy(n+'.fma',A)
for n,(k,x,y,w,h) in CX.items():
    assert not any(v%3 for v in (x,y,w,h)),n
    for suf,kk in (('',k),)+((('-hover',k+1),) if k else ()):
        im=Image.open(f'pecas/{kk:03d}.png').convert('RGBA'); a=im.getchannel('A').getbbox()
        assert x<=a[0] and y<=a[1] and a[2]<=x+w and a[3]<=y+h,(n,suf,a); im.crop((x,y,x+w,y+h)).save(f'{A}/{n}{suf}.png',optimize=True)
s=open(P+'/modpack-source/lite/config/fancymenu/customization/pokedragon.txt',encoding='utf-8').read()
G=lambda k:'{"placeholder":"%s"}'%k
ESC=f'(({G("guiwidth")}/640+{G("guiheight")}/360)-abs({G("guiwidth")}/640-{G("guiheight")}/360))/2'    # menor das duas escalas (logo e tábuas cabem na tela)
COBRE=ESC.replace(')-abs(',')+abs(')   # maior das duas, a mesma do fundo: a cena acompanha o fundo em qualquer janela
calc=lambda e:'{"placeholder":"calc","values":{"decimal":"false","expression":"%s"}}'%e
def poe(b,k,v):
    b2,n=re.subn(rf'^  {k} = .*$',lambda m:f'  {k} = {v}',b,flags=re.M)
    return b2 if n else b.replace('\n}\n',f'\n  {k} = {v}\n}}\n')
def caixa(b,x,y,w,h,ESC=ESC):
    x,y,w,h=x//3,y//3,w//3,h//3
    for k,v in dict(anchor_point='mid-centered',x=x-320,y=y-180,width=w,height=h,stay_on_screen='false',
        advanced_posx=calc(f'{G("guiwidth")}/2+({x-320})*{ESC}'),advanced_posy=calc(f'{G("guiheight")}/2+({y-180})*{ESC}'),
        advanced_width=calc(f'{w}*{ESC}'),advanced_height=calc(f'{h}*{ESC}')).items(): b=poe(b,k,v)
    return b
BOT={'mc_titlescreen_multiplayer_button':'tabua-jogar','mc_titlescreen_singleplayer_button':'tabua-um-jogador','mc_titlescreen_options_button':'tabua-opcoes','fc64e15a':'tabua-discord','mc_titlescreen_quit_button':'tabua-sair'}
vistos=set()
ORDEM=[(n+'.fma',CAMADAS[n]) for n in ('balao','ilha','rayzinho')]+[('nuvens.png',FRENTE)]   # de trás para a frente
def camada(b,arq,c):                   # cópia do bloco da logo com ids próprios (fixos, para o layout não mudar à toa)
    b=re.sub(r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}',lambda m:str(uuid.uuid5(uuid.NAMESPACE_URL,arq+m[0])),b)
    return caixa(poe(b,'source',REF+arq),*c,COBRE)
def bloco(m):
    b=m[0]; i=re.search(r'^  instance_identifier = (.*)$',b,re.M)[1]
    if i.startswith(('6cb8af08','ad90e24e','pokedragon-novidades-link')): vistos.add(i[:8]); return ''      # painel e Novidades
    if i.startswith('94736436'): vistos.add('logo'); return ''.join(camada(b,n,c) for n,c in ORDEM)+caixa(poe(b,'source',REF+'menu-logo.png'),*CX['menu-logo'][1:])
    if i.startswith('293acebf'): vistos.add('rodape'); return ''      # rodapé de versão, some em cima das nuvens
    for k,n in BOT.items():
        if i.startswith(k):
            vistos.add(n); f=REF+n
            for c,v in (('backgroundnormal',f+'.png'),('backgroundhovered',f+'-hover.png'),('background_texture_inactive',f+'.png')): b=poe(b,c,v)
            return caixa(b,*CX[n][1:])
    return b
s=re.sub(r'^(?:vanilla_button|element) \{\n.*?^\}\n\n?',bloco,s,flags=re.S|re.M)
assert len(vistos)>=9,vistos
def fundo(m):
    b=m[0]
    if 'background_type = image' in b:
        for k,v in (('image_path',REF+'fundo.png'),('show_background','true')): b=poe(b,k,v)
    if 'background_type = panorama' in b: b=poe(b,'show_background','false')   # a foto do spawn é só do celular
    if 'background_type = color_fancymenu' in b: b=poe(poe(b,'show_background','true'),'color','#FFC47EFF')   # céu enquanto a cena carrega
    return b
s=re.sub(r'^menu_background \{\n.*?^\}\n',fundo,s,flags=re.S|re.M)
assert re.findall(r'background_type = (\w+)\n  show_background = true',s)==['color_fancymenu','image']
assert s.count('keepaspectratio = false')==1; s=s.replace('keepaspectratio = false','keepaspectratio = true')
D=P+'/modpack-source/normal/config/fancymenu/customization/pokedragon.txt'; open(D,'w',encoding='utf-8',newline='\n').write(s); print('layout ok',len(s))
