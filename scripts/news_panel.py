#!/usr/bin/env python3
"""Desenha o painel de novidades do menu do jogo (news-panel.png) a partir do manifest.json.

O FancyMenu mostra essa imagem direto do GitHub, então o painel fica igual ao do launcher.
Uso: python3 scripts/news_panel.py   (rode depois do generate-manifest.mjs)
Precisa de Pillow e da fonte Poppins instalada.
"""
import json, os, re, textwrap
from PIL import Image, ImageDraw, ImageFont
import moldura

W, H, PAD = 640, 821, 48  # PAD maior: o texto fica por dentro da moldura
CREAM, INK, MUTED, LINE = (0xef, 0xe8, 0xdc), (0x18, 0x24, 0x1f), (0x4b, 0x5a, 0x53), (0xd6, 0xcd, 0xbd)
ORANGE, YELLOW, SAGE = (0xd8, 0x62, 0x14), (0xf2, 0xcf, 0x5b), (0x7f, 0xa8, 0x6e)
FONTS = os.environ.get('POPPINS_DIR', '/usr/share/fonts/truetype/google-fonts').rstrip('/') + '/'
def font(weight, size): return ImageFont.truetype(f'{FONTS}Poppins-{weight}.ttf', size)
MONO = ImageFont.truetype('C:/Windows/Fonts/consola.ttf' if os.name == 'nt' else '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 18)

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
news = json.load(open(os.path.join(root, 'manifest.json'), encoding='utf8'))['news']

img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.text((PAD, 40), 'Novidades', font=font('Bold', 40), fill=INK)
d.line((PAD, 104, W - PAD, 104), fill=LINE, width=2)

def spot(x, y):
    d.ellipse((x, y, x + 20, y + 22), fill=YELLOW)
    d.ellipse((x + 5, y + 5, x + 15, y + 17), fill=SAGE)

y = 124
footer = H - 84
for item in news:
    pic = None
    if item.get('image'):
        local = os.path.join(root, *re.sub(r'^https?://[^/]+/[^/]+/[^/]+/[^/]+/', '', item['image']).split('/'))
        local = local.replace('%20', ' ')
        if os.path.exists(local):
            pic = Image.open(local).convert('RGB')
            pic.thumbnail((W - 2 * PAD, 10_000), Image.LANCZOS)
    summary = textwrap.wrap(item['summary'], 46)[:3]
    need = (pic.height + 16 if pic else 0) + 70 + 26 * len(summary) + 28
    if y + need > footer:
        continue
    if pic:
        mask = Image.new('L', pic.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, pic.width - 1, pic.height - 1), radius=16, fill=255)
        img.paste(pic, (PAD, y), mask)
        y += pic.height + 16
    spot(PAD, y + 3)
    tag_font = font('Medium', 20)
    d.text((PAD + 30, y), item['tag'], font=tag_font, fill=ORANGE)
    d.text((PAD + 30 + d.textlength(item['tag'], font=tag_font) + 14, y + 3), item['date'], font=MONO, fill=MUTED)
    d.text((PAD, y + 30), item['title'], font=font('Medium', 28), fill=INK)
    ty = y + 70
    for line in summary:
        d.text((PAD, ty), line, font=font('Regular', 20), fill=MUTED)
        ty += 26
    y = ty + 14
    d.line((PAD, y, W - PAD, y), fill=LINE, width=2)
    y += 18

d.text((PAD, H - 74), 'Mais novidades no Discord', font=font('Medium', 22), fill=(0x1e, 0x4a, 0x3d))
# 552x708 = 184x236 da GUI em escala 3: um pixel da imagem por pixel da tela
painel = moldura.moldura(184, 236, 'novidades')  # mesma moldura em pixel art do menu
painel.alpha_composite(img.resize((552, 708), Image.LANCZOS))
painel.save(os.path.join(root, 'news-panel.png'))
print('news-panel.png gerado')
