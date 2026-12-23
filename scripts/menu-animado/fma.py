"""Empacota limpo/*.png no formato FMA do FancyMenu (zip com frames/N.png + metadata.json). Paleta única para não cintilar."""
import io,json,sys,zipfile
from multiprocessing import Pool
from PIL import Image
N=120; FPS=24
def paleta():
    m=Image.new('RGB',(1920*2,1080*3))
    for i,k in enumerate((0,20,40,60,80,100)): m.paste(Image.open(f'limpo/{k:03d}.png').convert('RGB'),((i%2)*1920,(i//2)*1080))
    m.quantize(256,Image.MEDIANCUT,kmeans=2,dither=0).save('paleta.png')
def quadro(k):
    b=io.BytesIO(); Image.open(f'limpo/{k:03d}.png').convert('RGB').quantize(palette=Image.open('paleta.png'),dither=0).save(b,'PNG',optimize=True); return b.getvalue()
if __name__=='__main__':
    paleta()
    with Pool(5) as p: F=p.map(quadro,range(N))
    with zipfile.ZipFile(sys.argv[1],'w',zipfile.ZIP_STORED) as z:
        z.writestr('metadata.json',json.dumps({'loop_count':0,'frame_time':42,'frame_time_intro':42,'custom_frame_times':{},'custom_frame_times_intro':{}}))
        for i,d in enumerate(F): z.writestr(f'frames/{i}.png',d)
    print(sys.argv[1],sum(map(len,F))//1048576,'MB')
