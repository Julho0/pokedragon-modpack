#!/usr/bin/env python3
"""Desenha o painel de novidades do menu do jogo (news-panel.png) a partir do manifest.json.

O FancyMenu mostra essa imagem direto do GitHub, então o painel fica igual ao do launcher.
Uso: python3 scripts/news_panel.py   (rode depois do generate-manifest.mjs)
Precisa de Pillow e da fonte Poppins instalada.
"""
import json, os, re, textwrap
from PIL import Image, ImageDraw, ImageFont

W, H, PAD = 640, 880, 32
CREAM, INK, MUTED, LINE = (0xef, 0xe8, 0xdc), (0x18, 0x24, 0x1f), (0x4b, 0x5a, 0x53), (0xd6, 0xcd, 0xbd)
ORANGE, YELLOW, SAGE = (0xd8, 0x62, 0x14), (0xf2, 0xcf, 0x5b), (0x7f, 0xa8, 0x6e)
FONTS = '/usr/share/fonts/truetype/google-fonts/'
def font(weight, size): return ImageFont.truetype(f'{FONTS}Poppins-{weight}.ttf', size)
MONO = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 18)

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
news = json.load(open(os.path.join(root, 'manifest.json'), encoding='utf8'))['news']

img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rounded_rectangle((0, 0, W - 1, H - 1), radius=28, fill=CREAM + (244,))
d.text((PAD, 28), 'Novidades', font=font('Bold', 40), fill=INK)
d.line((PAD, 96, W - PAD, 96), fill=LINE, width=2)

def spot(x, y):
    d.ellipse((x, y, x + 20, y + 22), fill=YELLOW)
    d.ellipse((x + 5, y + 5, x + 15, y + 17), fill=SAGE)

y = 116
footer = H - 70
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
        break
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

d.text((PAD, H - 56), 'Mais novidades no Discord', font=font('Medium', 22), fill=(0x1e, 0x4a, 0x3d))
# 552x756 = 184x252 da GUI em escala 3: um pixel da imagem por pixel da tela
img.resize((552, 756), Image.LANCZOS).save(os.path.join(root, 'news-panel.png'))
print('news-panel.png gerado')
