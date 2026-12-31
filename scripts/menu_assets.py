#!/usr/bin/env python3
"""Desenha as imagens do FancyMenu com a fonte Poppins. Só o Normal e o Ultra têm FancyMenu; o menu do Lite é o InicioTela, no mod.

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

def paineis():
    pasta = os.path.join(src, 'normal', ASSETS)
    # menu de pausa (pausa.txt): pergaminho no meio e as duas faixas grandes (Voltar ao jogo e Desconectar)
    moldura.moldura(260, 124, 'pausa').save(os.path.join(pasta, 'painel-pausa.png'))
    for nome, prim in (('faixa-voltar', True), ('faixa-sair', False)):
        botao(240, 28, prim, False).save(os.path.join(pasta, f'{nome}.png'))
        botao(240, 28, prim, True).save(os.path.join(pasta, f'{nome}-hover.png'))
    logo = Image.open(os.path.join(root, 'discord', 'logo.png')).convert('RGBA')
    logo = logo.crop(logo.getbbox())
    logo.resize((528, round(logo.height * 528 / logo.width)), Image.LANCZOS).save(os.path.join(pasta, 'logo-asas.png'))

def loading():
    # texto da tela de carregamento (Drippy), do Normal
    img = Image.new('RGBA', (240 * S, 12 * S), (0, 0, 0, 0))
    ImageDraw.Draw(img).text((120 * S, 18), 'Carregando o PokeDragon', font=font('Medium', 24), fill=CREAM + (200,), anchor='mm')
    out = os.path.join(src, 'normal', ASSETS)
    os.makedirs(out, exist_ok=True)
    img.save(os.path.join(out, 'carregando.png'))

if __name__ == '__main__':
    paineis()
    loading()
    print('imagens do FancyMenu geradas')
