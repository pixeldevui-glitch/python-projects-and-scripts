"""A single cubic sculpture. All motion is in the orthographic camera."""
from engine import *
import random
SEED=2027
digits={'2':[31,1,1,31,16,16,31],'0':[14,17,17,17,17,17,14],
        '6':[15,16,16,30,17,17,14],'7':[31,1,2,4,8,8,8]}
def cells(s,y):
    return [i*6+j-11 for i,ch in enumerate(s) for j in range(5) if digits[ch][y]&(16>>j)]
def build(seed):
    rng=random.Random(seed)
    points=[]
    for y in range(7):
        a,b=cells('2026',y),cells('2027',y)
        rng.shuffle(a);rng.shuffle(b)
        for i in range(max(len(a),len(b))):
            points.append((a[i%len(a)],y-3,b[i%len(b)]))
    return tuple(points)
cubes=build(SEED)
def test():
    for seed in [SEED,42,73]:
        p=build(seed)
        assert len(p)==len(set(p))
        for axis,year in [(0,'2026'),(2,'2027')]:
            for y in range(7):
                assert {v[axis] for v in p if v[1]==y-3}==set(cells(year,y))
    print(len(cubes),'unique fixed cubes. Both orthographic silhouettes passed.')
night='#100F29'
sky=bg('#070C20','#261542')
d=ImageDraw.Draw(sky)
rng=random.Random(12)
for i in range(300):
    dot(d,rng.randrange(1080),rng.randrange(146,1520),rng.random()*1.8,rng.choice(['#433562','#2A3156','#3D3158']))
for a in range(198,0,-1):
    oval(d,540,920,2.95*a,3.2*a,blend('#352368','#14112F',a/198))
for r in [450,480,501]:
    oval(d,540,920,r,r,None,'#453369',2)
for j in range(96):
    u=2*pi*j/96
    line(d,[(540+r*cos(u),920+r*sin(u)) for r in [484,501 if j%4==0 else 490]],'#5A5186',3)
def frame(t):
    im=sky.copy();d=ImageDraw.Draw(im)
    # yaw through the sculpture, then a closer, pitched replay
    q=ease(t,1.65,5.1)-ease(t,7.1,9.55)+ease(t,9.92,12.1)-ease(t,13.28,15)
    a=q*pi/2; tilt=.48*sin(pi*q)*(1 if t<7 else -.72)
    C,S=cos(a),sin(a);ct,st=cos(tilt),sin(tilt)
    k=37.8-10*sin(pi*q)+1.25*sin(2*pi*t/15)
    def project(pt):
        x,y,z=pt
        return (525+k*(C*x+S*z),905+k*(ct*y+st*(C*z-S*x)))
    def depth(pt):
        x,y,z=pt
        return (C*z-S*x)*ct-y*st
    v=.46
    offsets=[(x*v,y*v,z*v) for x in [-1,1] for y in [-1,1] for z in [-1,1]]
    dp=[project(p) for p in offsets]
    for p in sorted(cubes,key=depth):
        x,y=project(p)
        pts=[(x+u-525,y+b-905) for u,b in dp]
        brightness=(p[1]+3)/6
        faces=[([0,1,3,2],blend('#FFFAAB','#FA8D37',brightness)),([1,3,7,5],blend('#B5FFF5','#31ADFC',brightness)),([0,1,5,4] if st>0 else [2,3,7,6],'#FFE2EF' if st>0 else '#AB76F9')]
        for ix,(ids,color) in enumerate(faces):
            if [S,C,abs(st)][ix]<.001:continue
            face=[pts[i] for i in ids]
            d.polygon(face,color,outline=night,width=1)
            line(d,face[:2],'#FFFCED',2)
    title,tag=next((s,c) for stop,s,c in [(5.11,'What year is it?',mint),(7.1,'Both are real.',gold),(9.58,'Watch the edges.',mint),(12.1,'Just turn 90°.',mint),(13.3,'Happy New Year!',gold),(15.1,'What year is it?',mint)] if t<stop)
    txt(d,516,300,title,89,tag,maxw=888)
    txt(d,517,410,str(len(cubes))+' cubes. None move.' if t<7.1 or t>=13.3 else 'Only the camera moves.',45,paper)
    # angle scale and traveling indicator
    for j in range(31):
        h=24 if j%5==0 else 10
        line(d,[(204+21*j,1447-h),(204+21*j,1447)],'#9589C9',3)
    col=blend('#75FFF2','#FFC244',q)
    dot(d,204+630*q,1437,16,col)
    txt(d,519,1514,f'{round(q*90):02d}°',51,col,True)
    return im
fx=[]
for ta,tb in [(1.65,5.1),(7.1,9.55),(9.92,12.1),(13.28,15)]:
    fx.append((ta,0,0,tb-ta,.12,0))
    for n in range(1,14):
        fx.append((ta+(tb-ta)*acos(1-n/7)/pi,600,110,.075,.2,(n-7)/16))
    if tb<15:fx.extend([(tb,170,50,.24,.44,0),(tb+.05,1290,990,.24,.24,.1)])
fx.append((0,740,180,.3,.27,0))
if __name__=='__main__':
    test()
    render(frame,15,fx,'1300-Two-Years-One-Sculpture')

