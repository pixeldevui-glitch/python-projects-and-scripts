"""Visualize two real name inputs. The end frame is the exported PNG."""
from lights import *
names=['MAYA','JOHN']
def frame(t):
    if t>=12.05:return saved.copy()
    name=names[t>=5.48]
    phase=1-ease(t,4.47,5.48) if t<5.48 else ease(t,5.48,7.66)
    if t<1.0:phase=.53+.47*ease(t,0,1)
    im=visual(name,t,phase)
    d=ImageDraw.Draw(im)
    s='Your name in lights?' if t<3.8 else ('Change four letters.' if t<7.7 else 'Make a wallpaper.')
    txt(d,520,239,s,73,'#FFE7B8',maxw=872)
    box(d,126,1389,798,143,58,'#08162E','#63EDD1',5)
    if t<8.65:
        n=int(4*(1-ramp(t,3.97,4.84))) if t<5.48 else min(4,int((t-5.48)*5.4)+1)
        txt(d,530,1460,'name = "'+name[:n]+'"',58,mint,True)
    else:
        txt(d,525,1460,'Save PNG' if t<10.08 else 'JOHN-2027.png',59,mint,True)
        p=ease(t,8.65,10)
        x=911-139*p;y=1770-301*p
        if 10<t<10.55:oval(d,x,y,194*(t-10),194*(t-10),None,mint,5)
        pts=[(x+a,y+b) for a,b in [(0,0),(22,111),(46,88),(77,139),(102,122),(74,75),(116,68),(0,0)]]
        d.polygon(pts,paper);line(d,pts,ink,7)
    if t>11.16:im=Image.blend(im,saved,ease(t,11.16,12.05))
    return im
fx=[(0,0,0,1.1,.33,.1),(.85,750,1190,.37,.23,-.12),(4.52,0,0,1.1,.36,0),(5.49,200,980,1.8,.18,-.22),(5.5,0,0,2.2,.31,.22),(7.65,980,1310,.31,.24,.15),(10.01,1110,125,.14,.42,0),(10.1,586,980,.3,.26,0),(11.2,0,0,.84,.26,0)]
for i in range(4):
    for start in [4,5.49]:fx.append((start+.196*i,460,94,.11,.32,0))
if __name__=='__main__':
    assert normalize(' john ')=='JOHN'
    assert len(points('MAYA')[0])!=len(points('JOHN')[0])
    for invalid in ['', 'A'*11,'../abc']:
        try:normalize(invalid)
        except ValueError:pass
        else:raise AssertionError(invalid)
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        f=Path(tmp)/'JOHN-2027.png'
        export('JOHN',f)
        saved=Image.open(f).convert('RGB')
        assert saved.size==(1080,1920)
        assert ImageChops.difference(saved,wallpaper('JOHN')).getbbox() is None
    print('Validated names and PNG round-trip')
    render(frame,14,fx,'1900-Name-in-Lights')
