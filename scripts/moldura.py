"""Moldura e botão em pixel art do menu (mesmo visual do pack de interface do servidor).

Tudo é medido em pixels da GUI e desenhado com blocos de U x U pixels da imagem (U = 3: escala 3 da GUI),
então a arte fica com o "pixel" do Minecraft mesmo que o texto por cima seja liso.
"""
import random
from PIL import Image, ImageDraw

U = 3
def hexc(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
INK, VERDE_ESC, VERDE, VERDE_CLARO = hexc('#0c241d'), hexc('#1e4a3d'), hexc('#2a5f4e'), hexc('#3f7a65')
TAN, CREME = hexc('#d6c8a6'), hexc('#ede3cb')
PEDRA = [hexc(c) for c in ('#3b342c', '#6b6255', '#8a8070', '#a89e8c', '#c4bba8')]
LARANJA, LARANJA_ESC = hexc('#f07a2b'), hexc('#a84a12')

class Tela:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.img = Image.new('RGBA', (w * U, h * U), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)
    def ret(self, x0, y0, x1, y1, cor):  # inclusivo, em pixels da GUI; negativos contam do fim
        x0, x1 = (v if v >= 0 else self.w + v for v in (x0, x1))
        y0, y1 = (v if v >= 0 else self.h + v for v in (y0, y1))
        self.d.rectangle((x0 * U, y0 * U, x1 * U + U - 1, y1 * U + U - 1), fill=cor)
    def px(self, x, y, cor): self.ret(x, y, x, y, cor)

PINO = ['.000000000.', '04444443320', '04333332210', '04322221210', '04321111210', '04321111210',
        '04321111210', '04322221110', '03222111110', '02111111100', '.000000000.']
GREGA = ['XXXXXXX', 'X......', 'X.XXX..', 'X.X.X..', 'X.X....', 'X.X....']

def moldura(w, h, semente='moldura'):
    """Pergaminho creme com borda verde, linha bege, gregas e pinos de pedra nos cantos."""
    t = Tela(w, h)
    t.ret(0, 0, -1, -1, INK)
    t.ret(1, 1, -2, -2, VERDE_ESC)
    t.ret(2, 2, -3, -3, VERDE)
    t.ret(2, 2, -3, 2, VERDE_CLARO)
    t.ret(4, 4, -5, -5, VERDE_ESC)
    t.ret(5, 5, -6, -6, INK)
    t.ret(6, 6, -7, -7, CREME)
    rnd = random.Random(semente)  # grão do papel, fixo para o mesmo arquivo sair igual
    for y in range(6, h - 6):
        for x in range(6, w - 6):
            if rnd.random() < 0.06: t.px(x, y, hexc('#e6dbc0') if rnd.random() < 0.7 else hexc('#f4ecd9'))
    t.ret(9, 9, -10, 9, TAN); t.ret(9, -10, -10, -10, TAN); t.ret(9, 9, 9, -10, TAN); t.ret(-10, 9, -10, -10, TAN)
    for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        ox, oy = (12 if sx > 0 else w - 13), (12 if sy > 0 else h - 13)
        for j, linha in enumerate(GREGA):
            for i, c in enumerate(linha):
                if c == 'X': t.px(ox + sx * i, oy + sy * j, TAN)
    for x0, y0 in ((0, 0), (w - 11, 0), (0, h - 11), (w - 11, h - 11)):
        for j, linha in enumerate(PINO):
            for i, c in enumerate(linha):
                if c != '.': t.px(x0 + i, y0 + j, PEDRA[int(c)])
    return t.img

# rosto, luz do rosto, sombra do rosto, cauda (borda), escama da cauda, nadadeira, luz da nadadeira
ESTILOS_BOTAO = {
    'normal':   ('#2a5f4e', '#3f7a65', '#1e4a3d', '#6aa860', '#2c5e38', '#f07a2b', '#ffc94f'),
    'hover':    ('#357a62', '#56977c', '#2a5f4e', '#86c47a', '#3a7444', '#ffb547', '#ffe7a0'),
    'off':      ('#2c3a35', '#34443e', '#222d29', '#5c6a62', '#3a4640', '#6e604c', '#8a7a62'),
    'primario': ('#f07a2b', '#ffa060', '#c45c18', '#6aa860', '#2c5e38', '#f07a2b', '#ffc94f'),
    'primario_hover': ('#ff8f42', '#ffb985', '#d96a1e', '#86c47a', '#3a7444', '#ffb547', '#ffe7a0'),
}
PASSO = 4  # largura de uma escama da borda (GUI): o miolo do nine-slice (200 - 2 * 10) é múltiplo dela

def botao(w, h, primario=False, hover=False, estilo=None, u=U):
    """Botão com borda de cauda de dragão (escamas verdes) e nadadeiras laranja nas pontas; o meio é liso.

    Desenhado direto na resolução final (u pixels por pixel da GUI) para as curvas saírem redondas."""
    if not estilo:
        estilo = ('primario_hover' if hover else 'primario') if primario else ('hover' if hover else 'normal')
    rosto, rosto_luz, rosto_sombra, cauda, escama, nad, nad_luz = (hexc(c) for c in ESTILOS_BOTAO[estilo])
    W, H = w * u, h * u
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x0, x1 = 5 * u, W - 5 * u - 1  # corpo; 5 px de cada lado ficam para as nadadeiras
    r = 4 * u
    # nadadeiras primeiro: ficam por baixo da borda, saindo das pontas como na cauda
    for lado in (1, -1):
        bx = x0 + 2 * u if lado > 0 else x1 - 2 * u
        meio = H / 2
        for dy, comp, larg in ((-0.28, 7, 4.0), (0.28, 7, 4.0)):
            py = meio + dy * H
            ponta = (bx - lado * comp * u, py + (-3 if dy < 0 else 3) * u)  # espinhos abrindo para fora, como chama
            pts = [(bx, py - larg * u), ponta, (bx, py + larg * u)]
            d.polygon(pts, fill=INK)
            dentro = [(bx, py - (larg - 1) * u), (bx - lado * (comp - 1.8) * u, py + (-2.4 if dy < 0 else 2.4) * u), (bx, py + (larg - 1.2) * u)]
            d.polygon(dentro, fill=nad)
            d.line([(bx, py - (larg - 1.6) * u), (bx - lado * (comp - 2.8) * u, py + (-2.0 if dy < 0 else 2.0) * u)], fill=nad_luz, width=u)
    # cauda: contorno, faixa de 3 px com escamas pequenas, depois o rosto liso
    d.rounded_rectangle((x0, 0, x1, H - 1), radius=r, fill=INK)
    d.rounded_rectangle((x0 + u, u, x1 - u, H - 1 - u), radius=r - u, fill=cauda)
    cam = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    c = ImageDraw.Draw(cam)
    # uma fileira de escamas ao longo da faixa: em cima, embaixo e nas pontas, cada uma com sombra e brilho
    def esc(cx, cy):
        c.ellipse((cx - 2.5 * u, cy - 2 * u, cx + 2.5 * u, cy + 2 * u), fill=escama)
        c.ellipse((cx - 2.5 * u + u, cy - 2 * u, cx + 2.5 * u - u, cy + 2 * u - u), fill=cauda)
        c.point([(cx - u + i, cy - u + j) for i in range(u) for j in range(u)], fill=rosto_luz)
    for coluna in range(-1, w // PASSO + 2):
        cx = (coluna * PASSO + PASSO / 2) * u
        esc(cx, 2 * u); esc(cx, H - 2 * u)
    for lado_x in (x0 + 2 * u, x1 - 2 * u):
        for cy in range(4 * u, H - 3 * u, 4 * u): esc(lado_x, cy)
    masc = Image.new('L', (W, H), 0)
    md = ImageDraw.Draw(masc)
    md.rounded_rectangle((x0 + u, u, x1 - u, H - 1 - u), radius=r - u, fill=255)
    md.rounded_rectangle((x0 + 4 * u, 4 * u, x1 - 4 * u, H - 1 - 4 * u), radius=max(u, r - 3 * u), fill=0)
    img.paste(cam, (0, 0), masc)
    d.rounded_rectangle((x0 + 3 * u, 3 * u, x1 - 3 * u, H - 1 - 3 * u), radius=max(u, r - 2 * u), fill=INK)
    d.rounded_rectangle((x0 + 4 * u, 4 * u, x1 - 4 * u, H - 1 - 4 * u), radius=max(u, r - 3 * u), fill=rosto)
    d.line((x0 + 5 * u, 4 * u, x1 - 5 * u, 4 * u), fill=rosto_luz, width=u)
    d.rectangle((x0 + 5 * u, H - 1 - 5 * u, x1 - 5 * u, H - 1 - 4 * u), fill=rosto_sombra)
    return img

if __name__ == '__main__':  # confere tamanhos: um pixel da GUI = U pixels da imagem
    assert moldura(40, 30).size == (40 * U, 30 * U) and botao(200, 26).size == (200 * U, 26 * U)
    print('ok')
