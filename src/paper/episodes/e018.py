"""018: the Moon is leaving, slowly."""
from ..kit import *
from ..props import *
EP={'voice': 'af_heart', 'speed': 1.1, 'mood': 'tense', 'seed': 518}
SAY=[('The Moon is leaving us.', 0.28), ("Don't panic. It's going about as fast as your fingernails grow.", 0.28), ("That's 3.8 centimeters every year.", 0.28), ('We know because Apollo astronauts left mirrors up there. Scientists still shoot lasers at them.', 0.28), ('The light comes back in about 2.5 seconds. Time it, and you get the distance to within a few millimeters.', 0.28), ('Since the first landing in 1969, it has moved about 2 meters.', 0.28), ("So there's still time to say goodbye. What would you tell it? Write it in the comments.", 0.45)]
CAP="The Moon|*is leaving us|Don't|*panic|It's going|about as fast|*as your|*fingernails|*grow|That's|*3.8 centimeters|every year|We know|because|*Apollo|*astronauts|left|*mirrors|up there|Scientists|still shoot|*lasers|at them|The light|comes back|in about|*2.5 seconds|Time it|and you get|*the distance|to within|a few|*millimeters|Since the|*first landing|in|*1969=1969|it has moved|about|*2 meters|So there's|still time|*to say|*goodbye|What would|*you tell it?|Write it|in the|*comments"
DARK={1,2}
WIPE={1:'#F0B8A8',2:'#F2C66A',3:'#20264A',5:'#2C3F77',6:'#1C2147'}
def space(c,k,sd=8,n=30,col='#20264A',in_='#2A3160'): backdrop(c,col); put(c,spline([(-100,300),(400,120),(900,420),(1200,900),(800,1300),(200,1000)]),I,in_,1.,sd,90); stars(c,k,sd,n,1850)
def suitcase(c,M,sd=0): put(c,stroke(spline([(-30,-60),(-24,-92),(24,-92),(30,-60)],False),12),M,'#5E3A2A',1,sd,20); put(c,np.array([(-90,-62),(88,-66),(92,60),(-90,62)],float),M,'#B5653A',1.8,sd+1,40); [put(c,np.array([(x-9,-64),(x+9,-64),(x+9,61),(x-9,61)],float),M,'#8A4526',.5,sd+2+i,40) for i,x in enumerate((-50,50))]
def luna(c,x,y,r,t,k,look=(0,0),shut=False,mouth='smile',case=True,wave=0.,rot=0):
    if wave: a=-1.0+.4*math.sin(t*9); put(c,stroke(np.array([(x-r*.8,y+r*.1),(x-r*1.3,y-r*.1),(x-r*1.3+math.cos(a-1)*r*.4,y-r*.1+math.sin(a-1)*r*.4)]),r*.13),I,'#CFC2A2',1,40,20)
    moon(c,x,y,r,9,rot=rot); face(c,mat(x,y,1,rot),r,look,shut,mouth,sd=20)
    if case: suitcase(c,mat(x+r*1.12,y+r*.62,r/190,.06*math.sin(t*5)),60)
def laser(c,A,B,g0,g1,w=16,col='#59E07A',sd=50): A,B=np.array(A,float),np.array(B,float); (put(c,stroke(np.array([A+(B-A)*g0,A+(B-A)*g1]),w),I,col,.6,sd,60) if g1-g0>.01 else None)
def hook(c,t,k):
    space(c,k,8,30); e=sm(t,.55,2.2); globe(c,150,1840,430,t*8,.3,25,k,step=42); face(c,mat(300,1640,1,-.1),190,(.7,-.7),False,'sad' if t>.6 else 'smile',sd=30); luna(c,lerp(600,690,e),lerp(1130,1010,e)+8*math.sin(t*4),200,t,k,(-.7,.5),.3<t<.4,'flat' if t<.6 else 'sad',True,1.,.05*math.sin(t*5))
def nails(c,t,k):
    f=at('fast')-.1; n=at('fingernails')-.1; u=t-sp(1); backdrop(c,'#F0B8A8'); put(c,ell(540,1180,640,640),I,'#F4C8B8',1.1,3,80)
    if t<f: luna(c,540,1190,250,t,k,(.0,-.1),.7<u<.85,'smile',True,0); (text(c,'SHH',540,800,1,'#fff',k) if False else None); return
    g=sm(t,f,f+.35); c.translate(0,900*(1-g)); L=sm(t,n,n+1.2)
    put(c,spline([(130,2000),(150,1620),(230,1500),(800,1490),(930,1640),(940,2000)]),I,'#D79A72',2,5,60)
    for i,(x,y,w) in enumerate(((250,1190,64),(420,1070,70),(600,1060,70),(775,1150,64))):
        put(c,spline([(x-w,1640),(x-w*1.02,y+60),(x-w*.7,y-30),(x,y-62),(x+w*.7,y-30),(x+w*1.02,y+60),(x+w,1640)]),I,'#D79A72',1.8,10+i,30); h=lerp(20,105,L); put(c,spline([(x-w*.6,y+72),(x-w*.62,y-30),(x-w*.5,y-60-h),(x,y-84-h),(x+w*.5,y-60-h),(x+w*.62,y-30),(x+w*.6,y+72),(x,y+92)]),I,'#F6D3CC',1.,20+i,20); put(c,spline([(x-w*.6,y-40),(x-w*.5,y-60-h),(x,y-84-h),(x+w*.5,y-60-h),(x+w*.6,y-40),(x,y-62)]),I,'#FFF6EE',.4,30+i,20); [put(c,stroke(np.array([(x-w*.6,y+190+j*22),(x+w*.6,y+188+j*22)]),6),I,'#B9794F',.1,40+i*3+j,30) for j in range(2)]
def ruler(c,t,k):
    d=at('3.8')-.1; y=at('year')-.15; g=sm(t,d,d+.6); backdrop(c,'#F2C66A'); X0,cm=110,205; put(c,np.array([(40,1330),(1130,1322),(1130,1560),(40,1566)],float),I,'#FFF6E4',2.4,4,90)
    for i in range(48):
        x=X0+i*cm/10
        if x<1090: L=100 if i%10==0 else 72 if i%5==0 else 46; put(c,stroke(np.array([(x,1332),(x,1332+L)]),8),I,'#3A2A3A',.1,i+5,30)
    for i in range(5): text(c,str(i),X0+i*cm,1512,74,'#3A2A3A',k,i+3)
    x=X0+3.8*cm*g; put(c,np.array([(X0,1276),(x+4,1272),(x+4,1318),(X0,1320)],float),I,'#D9483B',1.4,60,70); luna(c,x,1130,130,t,k,(.7,0),False,'smile',False,0,.6*g); suitcase(c,mat(min(960,x+150),1210,.55,.05*math.sin(t*8)),70)
    if t>d+.3: text(c,'3.8 CM',X0+200,1700,130*pop((t-d-.3)/.25)+.1,'#D9483B',k,5)
def mirror(c,x,y,s,k,sd=0,gl=0): M=mat(x,y,s); put(c,stroke(np.array([(0,30),(0,110)],float),16),M,'#8C8375',1,sd,30); put(c,np.array([(-130,-90),(120,-110),(130,40),(-120,60)],float),M,'#C9BFA9',1.8,sd+1,40); [put(c,ell(-88+i*58,-58+j*42-i*5,20,18),M,'#BFE3F6' if (i+j)%2 else '#EAF6FC',.4,sd+2+i*3+j,7) for i in range(4) for j in range(3)]; (put(c,star(10,-30,90*gl,4,.2),M,'#FFFFFF',1,sd+30,20) if gl>.05 else None)
def astro(c,x,y,s,t,k):
    M=mat(x,y,s,.04*math.sin(t*4)); put(c,np.array([(-70,-60),(70,-60),(76,90),(-76,90)],float),M,'#D5CDBB',1.4,1,30); [put(c,stroke(np.array([(q*34,80),(q*40,190)],float),50),M,'#F3EBDA',1.4,3+q,30) for q in (-1,1)]; put(c,spline([(-84,-40),(84,-40),(78,100),(-78,100)],n=5),M,'#FFF6E4',1.8,6,30); put(c,stroke(np.array([(70,-10),(150,20),(190,-10 if t%1<2 else 0)],float),40),M,'#FFF6E4',1.4,7,30); put(c,stroke(np.array([(-70,-10),(-120,50),(-110,110)],float),40),M,'#FFF6E4',1.4,8,30); put(c,ell(0,-110,104,100),M,'#FFF6E4',2,9,18); put(c,ell(10,-108,76,66),M,'#3E4C8C',.6,10,16); put(c,ell(-18,-130,20,12,-.5),M,'#8FA5DC',.2,11,6); put(c,np.array([(-40,14),(0,12),(0,42),(-40,44)],float),M,'#D9483B',.4,12,20)
def left(c,t,k):
    m=at('mirrors')-.15; s=at('Scientists')-.25; l=at('lasers')-.1; u=t-sp(3)
    if t<s:
        space(c,k,14,30); globe(c,860,760,110,t*8,.3,20,k,step=16); put(c,np.array([(-200,1520),(150,1480),(500,1500),(820,1460),(1300,1500),(1300,2000),(-200,2000)],float),I,'#CFC2A2',2,6,60); [put(c,ell(x,y,w,w*.3),I,'#B5A883',.5,8+i,16) for i,(x,y,w) in enumerate(((180,1690,90),(900,1660,110),(560,1800,130)))]; a=at('astronauts')-.3; x=lerp(-200,370,sm(t,sp(3)+.2,a+.3)); astro(c,x,1330-abs(math.sin(u*5))*50*(1-sm(t,a,a+.4)),1.,t,k)
        if t>m: g=pop((t-m)/.3); mirror(c,740,1410,1.15*g,k,40,.6+.5*math.sin(t*7))
    else:
        g=sm(t,l,l+.35); space(c,k,18,24); moon(c,700,900,240,9); face(c,mat(690,890,1),230,(-.5,.6),False,'o' if t>l+.3 else 'smile',sd=20); globe(c,200,1960,520,t*4,.3,25,k,step=52); laser(c,(330,1420),(560,1010),0,g,18); mirror(c,560,1000,.42,k,40,g); obs(c,300,1470,1.)
def obs(c,x,y,s): M=mat(x,y,s,.1); put(c,np.array([(-90,0),(90,0),(94,110),(-94,110)],float),M,'#F3EBDA',1.6,70,40); put(c,spline([(-96,6),(-80,-70),(0,-106),(80,-70),(96,6)],False),M,'#C9BFA9',1.6,71,26); put(c,np.array([(-4,-108),(44,-92),(20,4),(-20,4)],float),M,'#3A3444',.5,72,30)
def watch(c,x,y,r,v,k,g=1.): M=mat(x,y,g); put(c,np.array([(-26,-r*1.2),(26,-r*1.2),(26,-r*.9),(-26,-r*.9)],float),M,'#8C8375',1.2,28,30); put(c,ell(0,0,r,r),M,'#D9483B',2,30,20); put(c,ell(0,0,r*.84,r*.84),M,'#FFF6E4',.5,31,20); a=v/3*math.tau; put(c,np.vstack([[(0,0)],np.stack([np.sin(np.linspace(0,a,20))*r*.74,-np.cos(np.linspace(0,a,20))*r*.74],1)]),M,'#F2C66A',.4,32,60) if a>.2 else None; put(c,stroke(np.array([(0,0),(math.sin(a)*r*.7,-math.cos(a)*r*.7)]),14),M,'#3A2A3A',.7,33,30); c.save(); c.concat(M); text(c,f'{v:.1f} S',0,r*1.5,r*.5,'#FFD23F',k,int(v*10)); c.restore()
def echo(c,t,k):
    z=at('2.5')+.55; d=at('distance')-.1; m=at('millimeters')-.1; u=t-sp(4); q=clamp(u/(z-sp(4))); space(c,k,22,24); A,B=(250,1560),(800,820); moon(c,850,780,150,9); face(c,mat(850,780,1),150,(-.6,.6),False,'smile',sd=20); globe(c,170,1660,190,t*8,.3,20,k,step=22); mirror(c,775,870,.3,k,40,.9 if .42<q<.62 else 0)
    for i in range(18): p=np.array(A)+(np.array(B)-A)*(i/17); put(c,ell(*p,6,6),I,'#6F78A8',.4,i,6)
    if q<1: h=q*2; (laser(c,A,B,max(0,h-.3),min(1,h),22) if h<1 else laser(c,B,A,max(0,h-1.3),min(1,h-1),22,'#A8F0B8'))
    watch(c,800,1440,150,2.5*q,k)
    if t>d: laser(c,A,B,0,sm(t,d,d+.3),12,'#FFD23F',55)
    if t>m: tag(c,'± A FEW MM',t,m,sp(5),440,1040,(520,1200),'#FFF6E4','#6B2417',k,-4,84)
def two(c,t,k):
    y=at('1969')-.1; m=at('moved')-.1; b=at('2')-.15; u=t-sp(5)
    if t<m:
        backdrop(c,'#2C3F77'); space(c,k,26,20,'#2C3F77','#364B88'); put(c,np.array([(-200,1560),(150,1520),(500,1540),(820,1500),(1300,1540),(1300,2000),(-200,2000)],float),I,'#CFC2A2',2,6,60); X,Y=380,1400; e=1-sm(t,sp(5)-.1,sp(5)+1.1); M=mat(X,Y-420*e,1.1); [put(c,stroke(np.array([(q*60,30),(q*150,150)],float),16),M,'#C9A24A',1,1+q,30) for q in (-1,1)]; [put(c,ell(q*150,154,40,12),M,'#C9A24A',1,5+q,12) for q in (-1,1)]; put(c,np.array([(-110,-20),(110,-20),(120,70),(-120,70)],float),M,'#E9C46A',1.8,8,40); put(c,np.array([(-80,-150),(60,-160),(100,-90),(90,-16),(-90,-16),(-104,-90)],float),M,'#D5CDBB',1.6,9,40); [put(c,np.array([(q*46-22,-110),(q*46+22,-110),(q*46,-66)],float),M,'#3A3444',.4,10+q,20) for q in (-1,1)]; (put(c,spline([(-26,70),(26,70),(44,140),(0,230+30*math.sin(t*40)),(-44,140)]),M,'#FFB03A',.8,14,20) if e>.02 else None)
        if t>y: g=pop((t-y)/.25); N=mat(780,1230,g,.05); put(c,np.array([(-190,-130),(186,-136),(194,126),(-186,130)],float),N,'#FFF6E4',2.2,30,60); put(c,np.array([(-190,-130),(186,-136),(188,-76),(-188,-72)],float),N,'#D9483B',.5,31,60); c.save(); c.concat(N); text(c,'1969',0,80,130,'#3A2A3A',k,5); c.restore()
    else:
        g=sm(t,b-.35,b+.35); space(c,k,30,20,'#2C3F77','#364B88'); ground(c,k,1660,[(0,'#CFC2A2',8),(140,'#B5A883',7)],14); x0=170; x1=lerp(260,860,g); put(c,np.array([(x0,1500),(x1,1494),(x1,1580),(x0,1584)],float),I,'#FFD23F',1.6,4,80); [put(c,stroke(np.array([(x,1498),(x,1498+(50 if i%10==0 else 28))],float),7),I,'#6B2417',.1,i+5,20) for i,x in enumerate(np.linspace(x0,860,21)) if x<x1-6]
        M=mat(x0+345,1420,1); s=sm(t,b,b+.3)
        if s>0:                                         # someone lying along the tape, for size
            c.save(); c.translate(0,-500*(1-s)); put(c,spline([(350,1400),(360,1330),(620,1330),(640,1440),(360,1450)],n=5),I,'#D9483B',1.6,40,40); [put(c,stroke(np.array([(620,1360+j*56),(850,1366+j*56)],float),42),I,'#2B3A67',1.2,42+j,30) for j in range(2)]; put(c,ell(262,1390,86,82),I,'#D79A72',1.6,46,16); put(c,spline([(180,1400),(186,1330),(262,1298),(290,1320),(230,1350),(220,1440)]),I,'#5E3A2A',1,47,20); face(c,mat(275,1390,1,-.0),80,(.2,-.5),False,'grin',sd=50); c.restore()
        luna(c,860,960,120,t,k,(-.5,.6),False,'smile',False); text(c,'2 M',540,1790,150*pop((t-b)/.25)+.1,'#6B2417',k,5) if t>b else None
def bye(c,t,k):
    y=at('goodbye')-.15; u=t-sp(6); up=sm(clock.dur-t,0,.3); space(c,k,34,30,'#1C2147','#262C5A'); globe(c,200,1800,400,t*8,.3,25,k,step=40); face(c,mat(300,1640,1,-.1),190,(.7,-.7),False,'smile',sd=30); a=-.9+.35*math.sin(t*8)
    if t>y: H=np.array([520,1500]); P=H+np.array([math.cos(a),math.sin(a)])*150; put(c,stroke(np.array([(440,1640),H,P]),34),I,'#6FA04A',1.2,70,30); put(c,spline([P+[-10,0],P+[60,-50],P+[130,-20+20*math.sin(t*12)],P+[110,50],P+[30,40]]),I,'#FFF6E4',1.2,71,20)
    luna(c,720,1040+8*math.sin(t*3),190,t,k,(-.7,.5),1.0<u<1.1,'smile',True,1.)
    for i,(w,x,yy,s,col) in enumerate((('would',250,860,'♥','#F0A6B8'),('tell',250,1160,'?','#FFD23F'))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; (put(c,ell(x,yy+10*math.sin(t*3+i),110*g,92*g),I,col,1.6,80+i,16),text(c,'BYE' if i==0 else '?',x,yy+(34 if i==0 else 50)+10*math.sin(t*3+i),(84 if i==0 else 150)*g,'#3A2A3A',k,i+3)) if g>.05 else None
SHOTS=[hook,nails,ruler,left,echo,two,bye]
def SOUND():
    n=at('fingernails')-.1; l=at('lasers')-.1; z=at('2.5')+.55
    h=[(.6,'swish',.6),(1.75,'pop',.4),(at('fast')-.1,'swish',.5),(n,'creak',.6),(at('3.8')-.1,'ratchet',.5),(at('3.8')+.2,'ding',.35),(at('mirrors')-.15,'glass',.5),(l,'laser',.5),(sp(4)+.05,'laser',.45)]+[(sp(4)+i*.4,'tick',.4) for i in range(int((z-sp(4))/.4))]
    return h+[(z,'ding',.5),(at('distance')-.1,'swish',.5),(at('millimeters')-.1,'stamp',.6),(sp(5),'rocket',.4),(at('1969')-.1,'stamp',.6),(at('2')-.4,'ratchet',.45),(at('2')+.1,'thud',.6),(at('goodbye')-.15,'swish',.5),(at('would')-.05,'pop',.5),(at('tell')-.05,'pop',.5)]
