"""Eight characters. A holiday short assembled from articulated vector poses."""
from engine import *
import random
navy='#241837'; cream='#FFF6D9'; sun='#FFC54B'; tangerine='#FF782E'
palette=[tangerine,'#4095FF','#42D0AC','#EC6199','#9773F9','#FFCE46','#EB634D','#90C94C']
rng=random.Random(311)
decor=[(rng.randrange(1080),rng.randrange(1040),rng.uniform(0,7),rng.randint(3,10)) for _ in range(115)]
paperbits=[(rng.randrange(1080),rng.uniform(0,1),rng.randrange(7),rng.uniform(-70,70)) for _ in range(106)]
# A theatre facade with twin sliding doors and a luminous hall behind it.
scene=bg('#361D48','#A53340')
d=ImageDraw.Draw(scene)
for j in range(16):
    x=j*76-25
    box(d,x,0,62,1570,30,'#651F3D')
    box(d,x+4,0,16,1570,8,'#882743')
for j in range(3):
    d.arc((-320+j*535,-375,365+j*535,199),0,180,sun,5)
    for k in range(17):
        ang=k*pi/16
        dot(d,22+j*535+340*cos(ang),-90+286*sin(ang),11,cream)
box(d,77,183,926,1462,170,navy)
box(d,91,200,898,1440,150,'#9D4E30',sun,11)
box(d,128,235,824,1396,132,'#D4853F',cream,6)
box(d,148,263,784,1356,111,'#271F40',navy,8)
for x in [63,1017]:
    for y in range(448,1525,87):
        dot(d,x,y,26,'#AC5237');dot(d,x,y,18,sun);dot(d,x-1,y-2,11,cream)
box(d,-6,1513,1094,425,0,'#BE503F')
for j in range(5):
    y=1510+95*j
    box(d,-4,y,1090,65,0,'#872840')
    line(d,[(0,y),(1080,y)],'#FEAA53',9)
    line(d,[(0,y+16),(1080,y+16)],'#D25C46',6)
hall=bg('#201549','#27699C')
d=ImageDraw.Draw(hall)
for j in range(78):
    x=rng.randrange(0,1080)
    y=rng.randrange(300,1440)
    dot(d,x,y,rng.randint(2,6),'#AFD0F2')
for x in range(0,1080,77):
    y=rng.randint(940,1210)
    box(d,x,y,78,1512-y,0,'#211A49')
    for h in range(y+15,1440,35):
        for xx in [x+10,x+43]:
            if rng.random()<.45:box(d,xx,h,14,17,2,'#EA9B4B')
panel=Image.new('RGB',(392,925),'#17505B')
d=ImageDraw.Draw(panel)
for k,c in enumerate(['#3C9694','#122F46','#19938E','#17374F']):
    j=12+14*k
    box(d,j,j,392-2*j,925-2*j,28,None,c,7)
for k in range(7):
    x=76+k*40
    line(d,[(x,104),(x,815)],'#246775',6)
def star(d,x,y,r,c):
    d.polygon([(x+cos(k*pi/4)*(r if k%2==0 else .27*r),y+sin(k*pi/4)*(r if k%2==0 else .27*r)) for k in range(8)],c)
def limb(d,pts,w,c):
    for color,th in [(navy,w+12),(c,w)]:
        rope(d,pts,color,th)
        for u,v in pts[1:-1]:dot(d,u,v,th/2,color)
def actor(d,i,x,y,s,t,mood='smile',wave=0):
    c=palette[i]
    def P(a,b):return x+a*s,y+b*s
    def D(a,b,r,color):dot(d,*P(a,b),r*s,color)
    def L(coords,w,c):limb(d,[P(*pt) for pt in coords],int(w*s),c)
    # shoulders, hips and planted feet
    for side in [-1,1]:
        L([(0,136),(side*33,174),(side*47,208),(side*65,208)],20,c)
    L([(0,74),(0,142)],39,c)
    for side in [-1,1]:
        v=wave if side==1 or i!=0 else -.2
        if i==0 and t<1.8 and side==(-1 if t<.727 else 1):
            k=min(3,int(t*2.75));tx=288+166*k;ty=1360+20*cos(t*2.75*2*pi)
            limb(d,[P(13*side,101),P(85*side,115),(tx,ty)],33,c);dot(d,tx,ty,32,navy);dot(d,tx,ty,23,cream);continue
        L([(side*13,101),(side*64,121-v*31),(side*(89+9*cos(5*t)),132-105*v)],18,c)
        D(side*(89+9*cos(5*t)),132-105*v,17,navy);D(side*(89+9*cos(5*t)),132-105*v,12,cream)
    # Solid head with a lit rim, cheeks, pupils and separate expressions.
    D(0,0,86,navy);D(0,0,80,blend(c,'#631E30',.28));D(-3,-5,75,c)
    d.arc((*P(-68,-71),*P(65,62)),198,284,'#FFE8B7',max(2,int(5*s)))
    look=0 if mood=='smile' else (-9 if mood=='think' else 1)
    for side in [-1,1]:
        xx=side*29
        blink=1-.94*max(0,cos(t*2.47+i*1.8+.7))**100
        oval(d,*P(xx,-7),22*s,30*s*blink,cream,navy,max(2,int(3*s)))
        if blink>.5:
            D(xx+look,-8+(-10 if mood=='think' else 0),11,navy)
            D(xx+look-3,-13+(-10 if mood=='think' else 0),3.4,'white')
        rope(d,[P(xx-15,-45+side*(8 if mood=='think' else 1)),P(xx+13,-49-side*(8 if mood=='think' else 3))],navy,max(3,int(6*s)))
        oval(d,*P(52*side,23),12*s,6*s,'#FF9566')
    if mood=='oh':oval(d,*P(0,39),13*s,17*s,navy)
    elif mood=='think':rope(d,[P(-14,37),P(18,34)],navy,max(3,int(6*s)))
    else:
        d.chord((*P(-29,2),*P(29,53)),8,172,navy)
        oval(d,*P(0,44),12*s,5*s,'#FE7F82')
    if i in [1,4,6]:
        d.polygon([P(-46,-66),P(10,-148),P(37,-72)],navy)
        d.polygon([P(-37,-71),P(10,-139),P(29,-75)],sun if i!=4 else '#72E8EA')
        D(10,-142,12,cream)
    elif i in [2,5,7]:
        for side in [-1,1]:D(23*side,-77,23,navy);D(23*side,-77,17,cream)
        D(0,-75,12,'#FA4489')
    elif i==3:
        L([(-44,-74),(-49,-106),(-25,-93),(0,-125),(20,-92),(43,-104),(42,-71)],10,sun)
    if i==0:
        # folded scarf
        d.polygon([P(-25,85),P(-67,115),P(-57,124),P(-14,97)],'#F53649')
        rope(d,[P(-29,83),P(26,83)],'#9D163F',int(23*s))
        rope(d,[P(-29,80),P(26,80)],'#FF4657',int(14*s))
def timing(t):
    return [t>=(5.0+(i-1)*.68+.36) for i in range(1,8)]
def frame(t):
    im=scene.copy();d=ImageDraw.Draw(im)
    opening=ease(t,10.78,11.45)
    if opening:
        im.paste(hall.crop((148,575,932,1508)),(148,575))
        for n,(a,b,c) in enumerate([(334,835,sun),(701,837,mint),(510,1010,'#FFA5BE')]):
            p=((t-10.83-n*.33)%1.88)/1.88
            for j in range(35):
                angle=2*pi*j/35
                def tip(u):
                    r=236*(1-(1-u)**3)*(.65+.35*(j%2))
                    return (a+r*cos(angle),b+r*sin(angle)+160*u*u)
                line(d,[tip(max(0,p-.064)),tip(p)],blend(c,'#222356',p*p),4)
    w=round((1-opening)*392)
    if w:
        im.paste(panel.crop((392-w,0,392,925)),(148,583))
        im.paste(panel.crop((0,0,w,925)),(932-w,583))
    for i in [-1,1]:
        x=540+i*(39+opening*391)
        if opening<.89:
            dot(d,x,1035,31,navy);dot(d,x,1032,24,sun);dot(d,x-4,1027,11,cream)
    txt(d,540,354,'CLUB 2027',103,sun,maxw=703)
    for j in range(2):star(d,190+j*698,354,26+7*sin(6*t),cream)
    shake=17*sin(48*t)*max(0,1-2.7*(t-1.8)) if t>1.8 else 0
    box(d,115+shake,456,850,218,53,navy,sun,10)
    count=1+sum(timing(t))
    if t<1.8:
        txt(d,540,512,'PASSWORD',41,cream,True)
        txt(d,540,605,'2027'[:min(4,1+int(t*2.75))]+'|',87,'#71FEE3',True)
    elif t<5.03:
        txt(d,540+shake,517,'TOO SHORT',49,'#FF7983',True)
        txt(d,540+shake,600,'8 characters required',67,cream,maxw=771)
    elif t<10.12:
        txt(d,540,515,'CHARACTERS',42,cream,True)
        for i in range(8):dot(d,255+81*i,605,25,mint if i<count else '#705268')
    elif t<14.52:
        txt(d,540,528,'8 / 8',61,mint,True)
        txt(d,540,608,'WELCOME IN!',69,cream)
    else:
        box(d,355,501,214,125,18,None,'#FF8273',10)
        box(d,571,536,17,53,5,'#FF8273')
        box(d,371,517,14,93,4,'#FF413B' if sin(t*17)>0 else '#734248')
        txt(d,705,571,'1%',93,'#FF8273')
    p=ease(t,4.5,5.35)-ease(t,14.4,15.12)
    X=540-128*p;Y=1030+265*p+12*sin(t*6)
    s=2.04-1.01*p
    mood='smile' if t<1.8 or 3.84<t<14.52 else ('think' if 2.57<t<3.84 else 'oh')
    if 1.8<t<2.45 or 14.52<t<15.22:Y-=100*abs(sin(pi*ramp(t,1.8,2.45) if t<5 else pi*ramp(t,14.52,15.22)))
    if 3.81<t<4.98:
        star(d,803,871,71+13*cos(t*17),sun);star(d,850,794,22,cream)
    if 10.6<t<14.6:Y-=54*abs(sin((t-10.6)*5))
    oval(d,540,1490,354,32,'#16132F')
    # Tiered brass stage under the chorus
    for j,Y0 in enumerate([1055,1292]):
        lift=ease(t,4.45,5.26)-ease(t,14.32,14.71)
        if lift>0:
            sy=1510-(1510-Y0)*lift
            box(d,130,sy,820,1522-sy,12,'#59324A',navy,5)
            box(d,126,sy,828,27,12,'#AA5C31',navy,4)
            line(d,[(136,sy+6),(943,sy+6)],sun,5)
            for jx in range(160,923,69):dot(d,jx,sy+46,7,sun)
    seats=[(674,1295),(270,1075),(535,1075),(803,1075),(263,839),(531,839),(796,839)]
    for i in range(7,0,-1):
        u=t-(5+(i-1)*.68)
        if u<0:continue
        a,b=seats[i-1]
        f=ease(u,0,.36); exitp=ease(t,14.0,14.65)
        a=mix(-160 if i%2 else 1240,a,f)+exitp*(1080 if i%2 else -1080)
        b-=89*sin(f*pi)+9*sin(t*6+i)
        if 10.6<t<14.4:b-=46*abs(sin((t-10.6)*5+i*.36))
        actor(d,i,a,b,.97,t,'smile',.42+.48*sin(7*t+i))
    actor(d,0,X,Y,s,t,mood,(.55+.52*sin(t*13)) if t<1.7 or 3.84<t<5.32 or 10.25<t<14.4 else .12)
    if t<1.85:
        for i,ch in enumerate('2027'):
            x=288+i*166;y=1402+18*(int(t*2.75)==i)
            box(d,x-70,y-42,140,132,27,navy)
            box(d,x-66,y-48,132,108,22,sun if int(t*2.75)==i else cream,navy,6)
            txt(d,x,y+5,ch,71,navy,True)
    if 10.6<t<14.54:
        for j,(x,h,c,v) in enumerate(paperbits):
            u=(t-10.6)/3
            y=(h+u)*1550-1350
            if 200<y<1540:
                xx=x+sin(8*t+j)*42+v*u
                line(d,[(xx,y),(xx+cos(t*10+j)*18,y+19)],palette[c],8)
    return im
fx=[(i/2.75+.03,368,110,.15,.39,0) for i in range(4)]
fx+=[(1.8,157,65,.51,.62,0),(1.92,0,0,.32,.32,0),(3.82,1024,1510,.38,.35,.13),(4.38,550,1620,.46,.26,.4)]
for i in range(7):
    a=5+i*.68
    fx.extend([(a,0,0,.32,.26,.33*(-1)**i),(a+.36,270+i*73,120,.18,.42,.19*(-1)**i)])
fx.extend([(10.15,470,1210,.38,.38,0),(10.76,0,0,.92,.52,0),(10.8,86,49,.86,.49,0),(14.52,250,55,.43,.58,0),(14.55,0,0,.2,.32,0),(15.14,1100,1050,.17,.32,0),(15.72,1100,1050,.17,.32,0),(16.31,1100,1050,.17,.32,0)])
for i in range(4):fx.extend([(11.4+i*.66,0,0,.86,.33,.2*(-1)**i),(11.4+i*.66,169,50,.34,.29,.2*(-1)**i)])
if __name__=='__main__':
    assert [sum(timing(t))+1 for t in [0,5.5,8.2,10.12]]==[1,2,6,8]
    render(frame,17,fx,'0800-Eight-Characters',fps=60)

