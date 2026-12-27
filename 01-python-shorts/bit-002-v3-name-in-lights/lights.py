"""Create a personalized 1080x1920 New Year wallpaper. Local rendering only."""
from engine import *
from PIL import ImageChops
from random import Random
import argparse, re
sky=bg('#080D28','#FD7855')
d=ImageDraw.Draw(sky)
rng=Random(2019)
for y in range(0,1320):
    c=blend('#040E25','#13326B',y/820) if y<820 else blend('#13326B','#C96678',((y-820)/500)**1.7)
    line(d,[(0,y),(1080,y)],c,1)
for _ in range(580):
    x=rng.randrange(1080); y=rng.randrange(1100)
    dot(d,x,y,rng.choice([1,1,1,2,3]),blend('#1E4271','#FFF0CD',rng.random()*.8))
for z in range(3):
    x=-20
    while x<1080:
        b=rng.randrange(43,111)
        top=rng.randrange(886+z*88,1140+z*59)
        if 270<x<786:top+=84
        c=['#584777','#242956','#0A1233'][z]
        if rng.random()<.45:
            line(d,[(x+b//2,top-rng.randint(29,92)),(x+b//2,top+4)],c,5)
            box(d,x+10,top-17,b-20,24,2,c)
        box(d,x,top,b,1320-top,2,c)
        for j in range(12,b-9,14):
            for k in range(top+14,1310,22):
                if rng.random()<.38:box(d,x+j,k,6,10,1,rng.choice(['#FFBA6F','#ECC297','#626AA1','#7FA6E9']))
        x+=b-1
# Suspension bridge and sodium streetlights.
for x in [153,927]:
    for side in [-1,1]:
        xx=x+side*21
        box(d,xx-9,1008,18,306,2,'#09112C')
        dot(d,xx,1008,5,'#FF735C')
    for k in range(1034,1235,48):line(d,[(x-27,k),(x+27,k)],'#0A1532',10)
for x in range(1080):
    h=1027+184*(1-((x-540)/387)**2) if 153<x<927 else 1027+min(abs(x-153),abs(x-927))*1.07
    if x%23==0:
        line(d,[(x,h),(x,1263)],'#0A1934',3)
        dot(d,x,h,4,'#F9B779')
    dot(d,x,h,1.5,'#FFD496')
line(d,[(0,1268),(1080,1268)],'#080E27',29)
line(d,[(0,1253),(1080,1253)],'#FFD9B2',3)
for x in range(12,1080,25):dot(d,x,1249,3,'#FFDE95')
water=np.asarray(sky.crop((0,720,1080,1320)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).resize((540,300))).astype(float)
Y,X=np.indices((300,540))
def normalize(name):
    s=' '.join(name.upper().split())
    if not re.fullmatch('[A-Z0-9 ]{1,10}',s):raise ValueError('Enter 1 to 10 English letters or numbers.')
    return s
@lru_cache(24)
def points(name):
    name=normalize(name)
    art=Image.new('L',(920,360))
    txt(ImageDraw.Draw(art),460,164,name,349,255,maxw=864)
    a=np.array(art)
    pitch=12 if len(name)<6 else 9
    rows,cols=np.nonzero(a[::pitch,::pitch]>95)
    x=cols*pitch+80;y=rows*pitch+477
    rand=np.random.default_rng(811)
    return x,y,rand.uniform(0,1,len(x)),rand.uniform(-1,1,len(x))
def visual(name,t=0,phase=1):
    im=sky.copy()
    riv=water[(Y+np.rint(3*np.sin(Y*.23+X*.008+t*5)).astype(int)).clip(0,299),
        (X+np.rint((2+Y*.069)*(np.sin(Y*2.5+t*3)+.8*np.cos(Y*.54+X*.021+t*1.4))).astype(int))%540]
    a=(.77-Y*.0016+.08*np.sin(Y*3.7+t*3))[:,:,None]
    riv=riv*a+np.array([3,10,34])
    im.paste(Image.fromarray(riv.clip(0,255).astype('uint8')).resize((1080,600)),(0,1320))
    d=ImageDraw.Draw(im)
    for k in range(76):
        x=540+410*cos(k*1.3)+20*sin(t*1.4+k);y=1330+k*7.8
        line(d,[(x,y),(x+6+20*(1+sin(k)),y)],'#475480' if k%5 else '#EB996A',2)
    glow=Image.new('RGB',(540,660));g=ImageDraw.Draw(glow)
    xs,ys,delay,jit=points(name)
    q=np.clip(phase*1.32-delay*.32,0,1)
    q=q*q*(3-2*q)
    x=xs+(1-q)*(jit*125+75*np.cos(delay*11+t*3))
    y=ys*q+(1231-120*delay)*(1-q)-205*np.sin(np.pi*q)
    for i,(u,v) in enumerate(zip(x,y)):
        color='#FFA542' if i%5 else '#F45360'
        r=3.75+sin(t*5+delay[i]*76)*1.2
        dot(g,u/2,v/2,5,color)
        if q[i]<.97:line(d,[(u,v),(u-3*jit[i],v+27*(1-q[i]))],color,2)
        dot(d,u,v,r+1.2,color);dot(d,u,v,r,'#FFF3AF')
    for j in range(23):
        theta=j*2*pi/23+t*.12
        x=540+473*cos(theta);y=649+295*sin(theta)
        r=3+sin(t*4+j)*2
        dot(g,x/2,y/2,6,'#54C9FC');dot(d,x,y,r,'#9FFFE4')
        if j%4==0:
            line(d,[(x-r*3,y),(x+r*3,y)],'#86FFE9',2)
            line(d,[(x,y-r*3),(x,y+r*3)],'#86FFE9',2)
    halo=glow.filter(ImageFilter.GaussianBlur(9)).resize((1080,1320))
    im.paste(ImageChops.add(im.crop((0,0,1080,1320)),halo),(0,0))
    return im
def wallpaper(name):
    im=visual(name,1.7)
    d=ImageDraw.Draw(im)
    txt(d,540,235,'H A P P Y   N E W   Y E A R',43,'#FFE8C4',True)
    txt(d,540,1455,'2027',117,'#FFE6AC')
    return im
def export(name,dest):
    with open(dest,'xb') as handle:wallpaper(name).save(handle,format='PNG')
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('name',nargs='?',help='1 to 10 English letters or numbers')
    ap.add_argument('--output',type=Path)
    args=ap.parse_args()
    name=normalize(args.name or input('Name for your sky: '))
    dest=args.output or Path(name.replace(' ','-')+'-2027.png')
    export(name,dest)
    print('Saved',dest.resolve())
