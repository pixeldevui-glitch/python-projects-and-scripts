"""Overlay selected lines of this very project's Python files. Use python code_window.py."""
from pathlib import Path
import json,subprocess as sp,sys,tempfile,re
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
root=Path(__file__).resolve().parent
cfg=json.loads((root/'window.json').read_text())
@lru_cache(None)
def face(n):
    for v in ('consolab.ttf','DejaVuSansMono-Bold.ttf','Menlo.ttc'):
        try:return ImageFont.truetype(v,n)
        except OSError:pass
    raise OSError('Install Consolas Bold or DejaVu Sans Mono Bold')
@lru_cache(None)
def source(filename):
    return (root/filename).read_text(encoding='utf-8-sig').splitlines()
def card(beat,active):
    _,filename,nums=beat
    lines=[source(filename)[i-1] for i in nums]
    indent=min(len(l)-len(l.lstrip()) for l in lines)
    strips=[s[indent:] for s in lines]
    im=Image.new('RGBA',(944,182))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((2,6,942,181),25,(3,6,16,120))
    d.rounded_rectangle((1,1,940,174),24,'#0D1423','#5B687D',2)
    d.rounded_rectangle((4,4,937,55),21,'#1C2639')
    d.rectangle((4,31,937,55),'#1C2639')
    for i,c in enumerate(['#FF6A69','#FFCC54','#46E6A5']):
        x=34+29*i;d.ellipse((x-9,21,x+9,39),c)
    d.text((132,30),filename,font=face(28),fill='#E6EFFF',anchor='lm')
    d.text((874,30),'Made with Python',font=face(27),fill='#67F1C4',anchor='rm')
    n=37
    while max(face(n).getlength(s) for s in strips)>810:n-=1
    if n<26:raise ValueError('Shorten the selection or pick a shorter code line: '+str(strips))
    f=face(n)
    for i,(num,s) in enumerate(zip(nums,strips)):
        y=86+54*i
        if active==i:
            d.rounded_rectangle((13,y-24,925,y+24),9,'#173945')
            d.rounded_rectangle((12,y-21,17,y+21),2,'#68F0C8')
        d.text((74,y),str(num),font=face(26),fill='#8AB7CC' if active==i else '#92A1BE',anchor='rm')
        x=95
        for token in re.findall(r"""'[^']*'|"[^"]*"|[a-zA-Z_]\w*|\d+(?:\.\d+)?|.""",s):
            fill='#F6F8FF'
            if token in ['for','def','if','else','in','elif','return','as','from','import']:fill='#FFA9E9'
            elif token[0] in "'\"" or token[0].isdigit():fill='#FFD47E'
            elif token in '=-+*/><%':fill='#65EBD2'
            elif token in ['ease','build','timing','visual','points','frame','project','sorted','depth','range','sum','wallpaper','normalize','txt','Image','open','export','cos','sin','enumerate','clip','round']:fill='#84DEFF'
            d.text((x,y),token,font=f,fill=fill,anchor='lm')
            x+=f.getlength(token)
    return im
def compose(base,output):
    if output.exists():raise FileExistsError(output)
    if not base.exists():sp.run([sys.executable,str(root/'render.py')],cwd=root,check=True)
    marks=cfg['marks'];length=cfg['seconds']
    assert marks[0][0]==0 and all(a[0]<b[0] for a,b in zip(marks,marks[1:]))
    with tempfile.TemporaryDirectory(dir=root) as w:
        p=Path(w)
        # Lightweight, timed RGBA panels. Keep the base audio bitstream intact.
        index=[]
        for j,b in enumerate(marks):
            dur=marks[j+1][0]-b[0] if j+1<len(marks) else length-b[0]
            for k in range(2):
                name='clip%02d.png'%(j*2+k)
                card(b,k).save(p/name)
                index+=['file '+name,'duration %.4f'%(dur*.5)]
        index.append('file '+name)
        (p/'cuts.txt').write_text('\n'.join(index)+'\n')
        # Only the upper 84 decorative pixels and background below y=1600 change.
        # Main art stays at native scale. Panel sits under the controls.
        graph=('[0:v]split[top][foot];[top]crop=1080:1516:0:84[main];'
            '[foot]crop=1080:320:0:1600,scale=1080:404,setsar=1[tail];'
            '[main][tail]vstack[shot];[1:v]format=yuva420p[code];'
            '[shot][code]overlay=56:1464:eof_action=repeat:repeatlast=1,setsar=1[v]')
        cmd=['ffmpeg','-v','error','-threads','3','-i',str(base),'-f','concat','-safe','1','-i',str(p/'cuts.txt'),
            '-filter_complex_threads','2','-filter_complex',graph,'-map','[v]','-map','0:a:0','-c:a','copy',
            '-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-colorspace','bt709','-color_trc','bt709',
            '-color_primaries','bt709','-pix_fmt','yuv420p','-movflags','+faststart','-t',str(length),str(p/'output.mp4')]
        sp.run(cmd,check=True)
        (p/'output.mp4').rename(output)
if __name__=='__main__':
    base=root/cfg['base']
    compose(base,root/cfg['final'])
