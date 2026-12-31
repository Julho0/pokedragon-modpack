#!/usr/bin/env python3
"""Desenha os botões e o rodapé do menu do jogo (FancyMenu) com a fonte Poppins.

Chamado pelo generate-manifest.mjs: python3 scripts/menu_assets.py <versão do modpack> <versão do Minecraft>
Tudo é desenhado em 3x (escala 3 da GUI), um pixel da imagem por pixel da tela.
"""
import os, sys
import moldura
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

def icon(d, kind, x, y, c, bg=(0, 0, 0, 0)):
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
        d.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), fill=bg)
    elif kind == 'chat':
        d.rounded_rectangle((x + 1, y + 3, x + 29, y + 23), radius=7, outline=c, width=w)
        d.polygon([(x + 7, y + 21), (x + 15, y + 21), (x + 7, y + 30)], fill=c)
        for k in (9, 15, 21):
            d.ellipse((x + k - 2, y + 11, x + k + 2, y + 15), fill=c)
    elif kind == 'exit':
        d.line((x + 18, y + 3, x + 3, y + 3, x + 3, y + 27, x + 18, y + 27), fill=c, width=w, joint='curve')
        d.line((x + 12, y + 15, x + 29, y + 15), fill=c, width=w)
        d.polygon([(x + 30, y + 15), (x + 22, y + 7), (x + 22, y + 23)], fill=c)

def botao(w, h, primary, hover):
    """Botão limpo igual aos do jogo e dos menus do servidor: contorno escuro arredondado, luz em cima e sombra
    embaixo; desenhado em pixel da GUI e ampliado 3x."""
    if primary: cor = ORANGE_HI if hover else ORANGE
    else: cor = GREEN_HI if hover else GREEN
    clarear = lambda c, f: tuple(max(0, min(255, round(v * f if f < 1 else v + (255 - v) * (f - 1)))) for v in c)
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 3, fill=GREEN_DEEP)
    d.rounded_rectangle((1, 1, w - 2, h - 2), 2, fill=clarear(cor, 0.72))  # sombra embaixo
    d.rounded_rectangle((1, 1, w - 2, h - 4), 2, fill=cor)
    d.line((3, 1, w - 4, 1), fill=clarear(cor, 1.35))
    if hover and not primary:  # passando o mouse: borda laranja, como a seleção da hotbar
        d.rounded_rectangle((0, 0, w - 1, h - 1), 3, outline=ORANGE)
    return img.resize((w * S, h * S), Image.NEAREST)

def button(name, label, kind, w, h, primary, hover, out=True):
    H = h * S
    img = botao(w, h, primary, hover)
    d = ImageDraw.Draw(img)
    text = INK if primary else CREAM
    f = font('Bold' if primary else 'Medium', 30 if primary else 27)
    cy = H // 2
    icon(d, kind, 36, cy - 15, (INK if primary else (ORANGE_HI if hover else CREAM + (220,))), img.getpixel((34, cy)))
    d.text((84, cy), label, font=f, fill=text, anchor='lm')
    if not out: return img
    img.save(os.path.join(src, 'lite', ASSETS, f'btn-{name}{"-hover" if hover else ""}.png'))

BUTTONS = [('jogar', 'Jogar no PokeDragon', 'play', 32, True),
           ('um-jogador', 'Um jogador', 'user', 26, False),
           ('opcoes', 'Opções', 'gear', 26, False),
           ('discord', 'Discord', 'chat', 26, False),
           ('sair', 'Sair', 'exit', 26, False)]

def footer(version, mc):
    for layer, mode in [('lite', 'Mobile')]:  # o Normal tem menu próprio (menu-animado), sem rodapé
        img = Image.new('RGBA', (300 * S, 12 * S), (0, 0, 0, 0))
        d, texto, fonte = ImageDraw.Draw(img), f'Modpack {version}  ·  Minecraft {mc}  ·  {mode}', font('Medium', 22)
        d.rounded_rectangle((0, 0, d.textlength(texto, font=fonte) + 24, 35), 9, fill=GREEN_DEEP + (215,))  # o chão do spawn é claro: sem fundo não dá para ler
        d.text((12, 18), texto, font=fonte, fill=CREAM, anchor='lm')
        out = os.path.join(src, layer, ASSETS)
        os.makedirs(out, exist_ok=True)
        img.save(os.path.join(out, 'rodape.png'))
        old = os.path.join(out, 'rodape.txt')
        if os.path.exists(old): os.remove(old)

def paineis():
    pasta = os.path.join(src, 'common', ASSETS)
    # menu de entrada (pokedragon.txt): painel atrás da logo e dos botões
    moldura.moldura(236, 222, 'menu').save(os.path.join(src, 'lite', ASSETS, 'painel-menu.png'))
    # menu de pausa (pausa.txt): pergaminho no meio e as duas faixas grandes (Voltar ao jogo e Desconectar)
    moldura.moldura(260, 124, 'pausa').save(os.path.join(pasta, 'painel-pausa.png'))
    for nome, prim in (('faixa-voltar', True), ('faixa-sair', False)):
        botao(240, 28, prim, False).save(os.path.join(pasta, f'{nome}.png'))
        botao(240, 28, prim, True).save(os.path.join(pasta, f'{nome}-hover.png'))
    logo = Image.open(os.path.join(root, 'discord', 'logo.png')).convert('RGBA')
    logo = logo.crop(logo.getbbox())
    logo.resize((528, round(logo.height * 528 / logo.width)), Image.LANCZOS).save(os.path.join(pasta, 'logo-asas.png'))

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
    paineis()
    footer(version, mc)
    loading()
    assert os.path.exists(os.path.join(src, 'lite', ASSETS, 'rodape.png'))
    print('botões e rodapé do menu gerados')
