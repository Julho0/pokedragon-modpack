#!/usr/bin/env python3
"""Gera em modpack-source/lite/mods versões menores dos mods, só para o download do celular. Precisa de ffmpeg, Pillow e numpy.

Só os mods cuja licença deixa distribuir versão modificada (MPL, GPL, CC0) e o nosso. O que muda: PNG e JSON sem perda,
sons recomprimidos, só os idiomas de LINGUA, sem as construções do mundo (quem usa é o servidor), sem biblioteca repetida
e sem os .map do simulador de batalha (só servem a programador: 7 MB no download e 69 MB no celular).
Rodar de novo quando um desses mods for atualizado em common/mods:  python scripts/enxugar-lite.py
"""
import io, json, os, re, subprocess, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'modpack-source')
MODS = ['Cobblemon-fabric-', 'cobblemon-cards-fabric-', 'e19-icones-do-mapa-', 'knowlogy-fabric-', 'cobblemon_knowlogy-fabric-',
        'toms_storage_fabric-', 'appleskin-fabric-']
LINGUA = re.compile(r'assets/[^/]+/lang/(?!(pt_br|pt_pt|en_us|es_es|es_mx)\.)[^/]+\.json$')
REPETIDA = re.compile(r'META-INF/jars/(fabric-language-kotlin|cloth-config-fabric|icu4j)-.*\.jar$')  # o modpack já traz as duas primeiras mais novas, e o Minecraft traz o icu4j 73.2


def ogg(d, *opcoes):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', '-', '-map', '0:a', '-map_metadata', '-1', '-c:a', 'libvorbis', *opcoes, '-f', 'ogg', '-'], input=d, capture_output=True)
    return r.stdout if r.returncode == 0 and r.stdout else d


def png(d):
    """Mesmos pixels, em paleta quando cabem em 256 cores."""
    im = Image.open(io.BytesIO(d))
    if im.mode not in ('RGB', 'RGBA', 'P') or getattr(im, 'n_frames', 1) > 1:
        return d
    a = np.asarray(im.convert('RGBA'))
    menor = d
    cores, onde = np.unique(a.reshape(-1, 4), axis=0, return_inverse=True)
    opcoes = [Image.fromarray(a) if a[..., 3].min() < 255 else Image.fromarray(a[..., :3])]
    if len(cores) <= 256:
        ordem = np.argsort(cores[:, 3], kind='stable')  # transparentes primeiro: a lista de transparência fica curta
        p = Image.fromarray(np.argsort(ordem)[onde.reshape(-1)].astype(np.uint8).reshape(a.shape[:2]), 'L')
        p = p.convert('L'); p.putpalette(cores[ordem][:, :3].tobytes())
        alfa = bytes(x for x in cores[ordem][:, 3] if x < 255)
        opcoes.append((p, alfa))
    for o in opcoes:
        s = io.BytesIO()
        if isinstance(o, tuple):
            o[0].save(s, 'PNG', optimize=True, **({'transparency': o[1]} if o[1] else {}))
        else:
            o.save(s, 'PNG', optimize=True)
        s = s.getvalue()
        if len(s) < len(menor) and np.array_equal(np.asarray(Image.open(io.BytesIO(s)).convert('RGBA')), a):
            menor = s
    return menor


TEXTO = re.compile(rb'("(?:[^"\\]|\\.)*")|\s+', re.S)


def jsonzinho(d):
    """Tira só os espaços entre os valores; arquivo fora do padrão (com comentário, por exemplo) fica como está."""
    try:
        antes = json.loads(d)
    except ValueError:
        return d
    novo = TEXTO.sub(lambda m: m.group(1) or b'', d)
    return novo if json.loads(novo) == antes else d


def sem_map(d):
    s = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(d)) as z, zipfile.ZipFile(s, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as w:
        for i in z.infolist():
            if not i.filename.endswith('.map'):
                w.writestr(i, z.read(i), zipfile.ZIP_STORED if i.is_dir() else zipfile.ZIP_DEFLATED, 9)
    return s.getvalue()


def troca(nome, d):
    if nome.endswith('.ogg'):
        if '/cobblemon-cards/sounds/music/' in nome:
            return ogg(d, '-t', '1', '-af', 'volume=0', '-q:a', '0')  # músicas dos discos: mudas, como as do Minecraft
        n = ogg(d, '-q:a', '0')
        return n if len(n) < len(d) else d
    if nome.endswith('.png'):
        return png(d)
    if nome.endswith(('.json', '.mcmeta')) and nome != 'fabric.mod.json':
        return jsonzinho(d)
    if nome == 'data/cobblemon/showdown.zip':
        return sem_map(d)
    if nome == 'fabric.mod.json':
        j = json.loads(d, strict=False)
        if 'jars' in j:
            j['jars'] = [x for x in j['jars'] if not REPETIDA.match(x['file'])]
        return json.dumps(j, ensure_ascii=False).encode()
    return d


def fora(nome):
    return LINGUA.match(nome) or REPETIDA.match(nome) or re.match(r'data/[^/]+/structures?/.*\.nbt$', nome)


def enxugar(entrada, saida):
    with zipfile.ZipFile(entrada) as z, ThreadPoolExecutor(os.cpu_count()) as grupo:
        itens = [i for i in z.infolist() if not i.is_dir() and not fora(i.filename)]
        novos = list(grupo.map(lambda x: troca(*x), [(i.filename, z.read(i)) for i in itens]))
    with zipfile.ZipFile(saida, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as w:
        for i, d in zip(itens, novos):
            w.writestr(zipfile.ZipInfo(i.filename, (1980, 1, 1, 0, 0, 0)), d, zipfile.ZIP_DEFLATED, 9)


if __name__ == '__main__':
    assert jsonzinho(b'{ "a b" : [ 1, "x \\" y" ] }') == b'{"a b":[1,"x \\" y"]}'
    assert jsonzinho(b'{ /* oi */ }') == b'{ /* oi */ }'
    common, lite = os.path.join(RAIZ, 'common', 'mods'), os.path.join(RAIZ, 'lite', 'mods')
    for m in MODS:
        nome, = [n for n in os.listdir(common) if n.startswith(m)]
        for velho in os.listdir(lite):
            if velho.startswith(m):
                os.remove(os.path.join(lite, velho))
        enxugar(os.path.join(common, nome), os.path.join(lite, nome))
        print(nome, *(round(os.path.getsize(os.path.join(p, nome)) / 1e6, 1) for p in (common, lite)), flush=True)
    nosso = os.path.join(lite, 'pokedragon-1.0.0.jar')  # vem de mod-pokedragon/build/celular; aqui só encolhe
    antes = os.path.getsize(nosso)
    enxugar(nosso, nosso + '.novo')
    os.replace(nosso + '.novo', nosso)
    print('pokedragon', round(antes / 1e6, 1), round(os.path.getsize(nosso) / 1e6, 1))
