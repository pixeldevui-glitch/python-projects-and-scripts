"""Small deterministic animation toolkit for PixelDev UI. Units are design pixels."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from math import *
from pathlib import Path
from functools import lru_cache
import subprocess, tempfile, sys, wave
import numpy as np
ROOT=Path(__file__).resolve().parent
W,H=1080,1920
FPS=30
ink='#142039'
paper='#FFF5E2'
mint='#66FFE1'
gold='#FFBF35'
coral='#FF663C'
def ramp(t,a,b): return max(0,min(1,(t-a)/(b-a)))
def ease(t,a,b):
    x=ramp(t,a,b)
    return x*x*(3-2*x)
def mix(a,b,p): return a+(b-a)*p
def rgb(c):return tuple(bytes.fromhex(c[1:]))
def blend(c,d,p):return tuple(round(mix(i,j,p)) for i,j in zip(rgb(c),rgb(d)))
@lru_cache(None)
def font(size,mono=False):
    for name in (['consolab.ttf','DejaVuSansMono-Bold.ttf','Menlo.ttc'] if mono else ['arialbd.ttf','DejaVuSans-Bold.ttf','Arial Bold.ttf']):
        try:return ImageFont.truetype(name,size)
        except OSError:pass
    raise RuntimeError('Install Arial and Consolas or DejaVu Sans Bold and Mono Bold.')
def txt(d,x,y,s,size,c=ink,mono=False,maxw=915):
    while size>16 and font(size,mono).getlength(s)>maxw:size-=1
    d.text((x,y),s,font=font(size,mono),fill=c,anchor='mm')
def box(d,x,y,w,h,r,c,o=None,l=3):
    d.rounded_rectangle((x,y,x+w,y+h),r,c,o,l)
def oval(d,x,y,a,b,c,o=None,l=3):
    d.ellipse((x-a,y-b,x+a,y+b),c,o,l)
def line(d,pts,c,w=6):
    d.line(pts,c,w,joint='curve')
def dot(d,x,y,r,c):oval(d,x,y,r,r,c)
def rope(d,pts,c,w):
    line(d,pts,c,w)
    for x,y in [pts[0],pts[-1]]:dot(d,x,y,w/2,c)
def bg(a,b):
    im=Image.new('RGB',(1,H))
    im.putdata([blend(a,b,i/H) for i in range(H)])
    return im.resize((W,H))
def badge(d,s,c=ink):
    txt(d,540,162,s,33,c,True)
def effects(events,length,out):
    # One-shot mechanical pops, noise bursts and UI sweeps. No backing track.
    sr=48000
    sound=np.zeros((int(sr*length),2))
    gen=np.random.default_rng(901)
    for start,f,end,dur,volume,pan in events:
        n=int(start*sr)
        t=np.arange(min(int(sr*dur),len(sound)-n))/sr
        u=t/dur
        z=np.sin(2*pi*(f*t+(end-f)*t*u/2)) if f else gen.normal(0,.35,len(t))
        z*=np.minimum(1,t*230)*(1-u)**2*volume
        sound[n:n+len(z)]+=z[:,None]*np.array([1-pan,1+pan])
    with wave.open(str(out),'wb') as file:
        file.setparams((2,2,sr,0,'NONE','NONE'))
        file.writeframes((np.tanh(sound*1.25)*29000).astype('<i2').tobytes())
def render(frame,length,events,name,fps=30):
    global FPS
    FPS=fps
    if '--preview' in sys.argv:
        a=Image.new('RGB',(1620,480))
        for j,t in enumerate([.23,.23*length,.43*length,.61*length,.79*length,length-.65]):
            a.paste(frame(t).resize((270,480),Image.Resampling.LANCZOS),(j*270,0))
        a.save(ROOT/(name+'-check.png'))
        return
    target=ROOT/(name+'.mp4')
    if target.exists():raise FileExistsError('Move the existing export before rendering: '+str(target))
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        wav=Path(tmp)/'fx.wav'
        out=Path(tmp)/'render.mp4'
        effects(events,length,wav)
        cmd=['ffmpeg','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-i',str(wav),'-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','3','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
            for i in range(length*FPS):
                p.stdin.write(frame(i/FPS).tobytes())
            p.stdin.close()
            if p.wait():raise RuntimeError('Encoding failed')
        out.rename(target)
    print('Rendered',target)
