#!/usr/bin/env python3
"""Desenha os botões e o rodapé do menu do jogo (FancyMenu) com a fonte Poppins.

Chamado pelo generate-manifest.mjs: python3 scripts/menu_assets.py <versão do modpack> <versão do Minecraft>
Tudo é desenhado em 3x (escala 3 da GUI), um pixel da imagem por pixel da tela.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

S = 3
FONTS = os.environ.get('POPPINS_DIR', '/usr/share/fonts/truetype/google-fonts')
def font(weight, size): return ImageFont.truetype(os.path.join(FONTS, f'Poppins-{weight}.ttf'), size)
CREAM, INK = (0xef, 0xe8, 0xdc), (0x1b, 0x13, 0x0c)
ORANGE, ORANGE_HI, ORANGE_DEEP = (0xf0, 0x7a, 0x2b), (0xff, 0x92, 0x4a), (0xa8, 0x4a, 0x12)
GREEN, GREEN_HI, GREEN_DEEP = (0x1e, 0x4a, 0x3d), (0x2a, 0x5f, 0x4e), (0x0c, 0x24, 0x1d)

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(root, 'modpack-source')
ASSETS = 'config/fancymenu/assets/pokedragon'

def icon(d, kind, x, y, c):
    # ícones de linha num quadrado de 30 px, traço de 4 px
    w = 4
    if kind == 'play':
        d.polygon([(x + 7, y + 3), (x + 27, y + 15), (x + 7, y + 27)], fill=c)
    elif kind == 'user':
        d.ellipse((x + 9, y + 1, x + 21, y + 13), outline=c, width=w)
        d.rounded_rectangle((x + 3, y + 17, x + 27, y + 31), radius=7, outline=c, width=w)
    elif kind == 'gear':
        cx, cy = x + 15, y + 15
        for a, b in [((cx - 3, y), (cx + 3, y + 30)), ((x, cy - 3), (x + 30, cy + 3))]:
            d.rectangle(a + b, fill=c)
        for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
            d.line((cx + dx * 4, cy + dy * 4, cx + dx * 11, cy + dy * 11), fill=c, width=6)
        d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=c)
        d.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), fill=(0, 0, 0, 0))
    elif kind == 'chat':
        d.rounded_rectangle((x + 1, y + 3, x + 29, y + 23), radius=7, outline=c, width=w)
        d.polygon([(x + 7, y + 21), (x + 15, y + 21), (x + 7, y + 30)], fill=c)
        for k in (9, 15, 21):
            d.ellipse((x + k - 2, y + 11, x + k + 2, y + 15), fill=c)
    elif kind == 'exit':
        d.line((x + 18, y + 3, x + 3, y + 3, x + 3, y + 27, x + 18, y + 27), fill=c, width=w, joint='curve')
        d.line((x + 12, y + 15, x + 29, y + 15), fill=c, width=w)
        d.polygon([(x + 30, y + 15), (x + 22, y + 7), (x + 22, y + 23)], fill=c)

def button(name, label, kind, w, h, primary, hover):
    W, H = w * S, h * S
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    r = 4 * S
    if primary:
        face, deep, text = (ORANGE_HI if hover else ORANGE), ORANGE_DEEP, INK
    else:
        face, deep, text = (GREEN_HI if hover else GREEN) + (235,), GREEN_DEEP + (235,), CREAM
    # base mais escura 4 px abaixo dá a profundidade de botão de jogo
    d.rounded_rectangle((0, 4, W - 1, H - 1), radius=r, fill=deep)
    d.rounded_rectangle((0, 0, W - 1, H - 5), radius=r, fill=face)
    if primary:
        d.line((r, 2, W - r, 2), fill=(255, 220, 190, 150), width=2)
    else:
        d.rounded_rectangle((0, 0, W - 1, H - 5), radius=r, outline=(ORANGE if hover else CREAM + (40,)), width=3 if hover else 2)
    f = font('Bold' if primary else 'Medium', 30 if primary else 27)
    cy = (H - 4) // 2
    icon(d, kind, 26, cy - 15, (INK if primary else (ORANGE if hover else CREAM + (200,))))
    d.text((74, cy), label, font=f, fill=text, anchor='lm')
    img.save(os.path.join(src, 'common', ASSETS, f'btn-{name}{"-hover" if hover else ""}.png'))

BUTTONS = [('jogar', 'Jogar no PokeDragon', 'play', 32, True),
           ('um-jogador', 'Um jogador', 'user', 26, False),
           ('opcoes', 'Opções', 'gear', 26, False),
           ('discord', 'Discord', 'chat', 26, False),
           ('sair', 'Sair', 'exit', 26, False)]

def footer(version, mc):
    for layer, mode in [('normal', 'Normal'), ('lite', 'Mobile')]:
        img = Image.new('RGBA', (300 * S, 12 * S), (0, 0, 0, 0))
        ImageDraw.Draw(img).text((0, 18), f'Modpack {version}  ·  Minecraft {mc}  ·  {mode}',
                                 font=font('Regular', 22), fill=CREAM + (170,), anchor='lm')
        out = os.path.join(src, layer, ASSETS)
        os.makedirs(out, exist_ok=True)
        img.save(os.path.join(out, 'rodape.png'))
        old = os.path.join(out, 'rodape.txt')
        if os.path.exists(old): os.remove(old)

def loading():
    # texto da tela de carregamento (Drippy), só no Normal: no Mobile o Drippy não entra para abrir mais rápido
    img = Image.new('RGBA', (240 * S, 12 * S), (0, 0, 0, 0))
    ImageDraw.Draw(img).text((120 * S, 18), 'Carregando o PokeDragon', font=font('Medium', 24), fill=CREAM + (200,), anchor='mm')
    out = os.path.join(src, 'normal', ASSETS)
    os.makedirs(out, exist_ok=True)
    img.save(os.path.join(out, 'carregando.png'))

if __name__ == '__main__':
    version, mc = sys.argv[1], sys.argv[2]
    for name, label, kind, h, primary in BUTTONS:
        for hover in (False, True):
            button(name, label, kind, 200, h, primary, hover)
    footer(version, mc)
    loading()
    assert os.path.exists(os.path.join(src, 'lite', ASSETS, 'rodape.png'))
    print('botões e rodapé do menu gerados')
