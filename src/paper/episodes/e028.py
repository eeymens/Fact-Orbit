"""028: magnetic north is on the move."""
from ..kit import *
from ..props import *
EP={'voice': 'af_heart', 'speed': 1.1, 'mood': 'tense', 'seed': 528}
SAY=[('North is running away. To Siberia.', 0.28), ('Not the one on your map. The one your compass points to, the magnetic north pole.', 0.28), ('In 1831, explorers found it in northern Canada.', 0.28), ('It used to drift 15 kilometers a year at most. Then it sped up, to more than 50.', 0.28), ("Why? Deep under your feet, there's an ocean of liquid iron. It makes our magnetic field. When the iron moves, north moves too.", 0.28), ("That's why the map your phone uses to find north gets redrawn at least every five years.", 0.28), ('Which invisible force is next? Tell me in the comments.', 0.45)]
CAP="North|is|*running away|*To Siberia|Not the one|*on your map|The one|your compass|*points to|the magnetic|*north pole|In|*1831=1831|explorers|found it in|*northern Canada|It used to drift|*15 kilometers|a year|at most|Then it|*sped up|to more than|*50|*Why?|Deep under|*your feet|there's an ocean|*of liquid iron|It makes our|*magnetic field|When the iron moves|*north moves too|That's why|*the map|your phone|uses|*to find north|gets|*redrawn|at least every|*five years|Which|*invisible force|is next?|Tell me|in the|*comments"
DARK={1,5}
WIPE={1:'#F2D9A0',2:'#1E4F7A',4:'#5A2418',5:'#F2C66A',6:'#2B2350'}
PATH=np.array([(-96.8,70.1),(-96.5,70.8),(-98.6,71.6),(-101,74.5),(-103,77.),(-110,81.),(-133,84.7),(-165,86.4),(164,86.5),(139,85.8)],float)
def pole(c,x,y,s,k,run=0.,look=(.5,0),mouth='smile',sd=0,rot=0,case=True):
    """the magnetic north pole: a round badge with an N, on legs"""
    M=mat(x,y-abs(math.sin(run))*26*s*(run!=0),s,rot); 
    for sg in (-1,1): a=math.sin(run+(0 if sg<0 else math.pi))*.8 if run else 0; h=np.array([sg*50,96]); f=h+np.array([math.sin(a)*104,math.cos(a)*104]); put(c,stroke(np.array([h,f]),26),M,'#7A2F2F',1,sd+sg+2,30); put(c,ell(f[0]+18,f[1]+4,40,20),M,'#3A2A3A',1,sd+sg+5,9)
    put(c,ell(0,0,136,136),M,'#D9483B',2.2,sd+8,20); put(c,ell(0,0,112,112),M,'#EE6A55',.5,sd+9,20); c.save(); c.concat(M); text(c,'N',0,-22,118,'#FFF6E4',k,3); c.restore(); F=skia.Matrix(); F.preConcat(M); F.preTranslate(0,42); face(c,F,140,look,False,mouth,sd=sd+20,size=.13)
    if case: N=skia.Matrix(); N.preConcat(M); N.preTranslate(-170,60); from_18(c,N,sd+40)
def from_18(c,M,sd): from .e018 import suitcase; suitcase(c,M,sd)
def arctic(c,x,y,r,k,lon=-90,lat=72,step=None): return globe(c,x,y,r,lon,0,lat,k,step=step or r*.08)
def on(ll,x,y,r,lon=-90,lat=72): X,Y,Z=ortho(np.array([ll],float),lon,lat); return np.array([x+X[0]*r,y+Y[0]*r])
def sign(c,x,y,s,k,lab,col='#FFD23F',ink='#6B2417',sd=0,w=300): M=mat(x,y,s); put(c,np.array([(-14,0),(14,0),(12,-330),(-12,-330)],float),M,'#8E5B34',1.4,sd,50); put(c,np.array([(-w,-460),(w-60,-466),(w+50,-392),(w-58,-316),(-w,-312)],float),M,col,2,sd+1,60); c.save(); c.concat(M); text(c,lab,-24,-352,100,ink,k,sd+3); c.restore()
def hook(c,t,k):
    s=at('Siberia')-.35; backdrop(c,'#1E4F7A'); [put(c,stroke(np.stack([x:=np.linspace(-60,1140,20),y+50*np.sin(x/170+t*1.4+i)],1),56-10*i),I,col,.8,20+i,60) for i,(y,col) in enumerate(((640,'#2E9C8F'),(730,'#57B89A'),(820,'#8FD6B4')))]; snow(c,t,5,20,140); u=t; ground(c,k,1560,[(0,'#EAF3F6',8),(170,'#CBDFE8',7)],14)
    [put(c,stroke(np.array([(((i*230-t*900)%1500)-200,1640+i%3*70),(((i*230-t*900)%1500)-60,1638+i%3*70)],float),14),I,'#B4CEDA',.4,40+i,40) for i in range(7)]
    if t>s: sign(c,lerp(1500,800,sm(t,s,s+.35)),1620,1.,k,'SIBERIA',sd=60,w=260)
    pole(c,430+20*math.sin(t*3),1370,1.15,k,t*13,(.8,0),'grin',0,.10)
def compass(c,x,y,r,ang,k,sd=0): put(c,ell(x,y,r,r),I,'#C9A24A',2.4,sd,30); put(c,ell(x,y,r*.86,r*.86),I,'#FFF6E4',.6,sd+1,30); [put(c,stroke(np.array([(x+math.sin(a)*r*.68,y-math.cos(a)*r*.68),(x+math.sin(a)*r*.8,y-math.cos(a)*r*.8)]),9),I,'#3A2A3A',.1,sd+2+i,30) for i,a in enumerate(np.linspace(0,math.tau,16,endpoint=False))]; M=mat(x,y,r/300,ang); put(c,np.array([(0,-200),(40,0),(-40,0)],float),M,'#D9483B',1.4,sd+30,40); put(c,np.array([(0,200),(40,0),(-40,0)],float),M,'#3B4754',1.4,sd+31,40); put(c,ell(0,0,24,24),M,'#C9A24A',.8,sd+32,8)
def twonorths(c,t,k):
    o=at('one',1)-.2; m=at('magnetic')-.15; backdrop(c,'#F2D9A0'); put(c,ell(540,1180,640,640),I,'#F7E4B6',1.1,3,80)
    if t<o:
        x,y,r=540,1260,420; arctic(c,x,y,r,k,-90,40); p=on((0,90),x,y,r,-90,40); put(c,stroke(np.array([p,p-[0,210]]),14),I,'#8E5B34',1.2,60,40); put(c,np.array([p-[0,210],p-[-190,168],p-[0,120]]),I,'#3E4C8C',1.6,61,40); text(c,'MAP',p[0]+66,p[1]-148,52,'#FFF6E4',k,4)
        w=at('Not')+.3
        if t>w: q=pop((t-w)/.25); [put(c,stroke(np.array([(-130*q,-130*q*s),(130*q,130*q*s)]),34),mat(p[0]+60,p[1]-140,1),'#D9483B',1.6,70+s,40) for s in (-1,1)]
    else: a=.55+.5*math.exp(-(t-o)*1.5)*math.cos((t-o)*8); compass(c,430,1400,320,a,k,60); g=pop((t-m)/.25) if t>m else 0; (pole(c,840,860,.92*g,k,0,(-.5,.5),'grin',0,.05*math.sin(t*5),False) if g>.05 else None)
def ship(c,x,y,s,t,sd=0): M=mat(x,y,s,.05*math.sin(t*2.4)); put(c,stroke(np.array([(0,0),(0,-250)],float),16),M,'#5E3A2A',1,sd,40); put(c,spline([(10,-240),(120,-150),(10,-50)],n=8),M,'#FFF6E4',1.6,sd+1,30); put(c,spline([(-10,-210),(-90,-130),(-10,-60)],n=8),M,'#F3E2C6',1.4,sd+2,30); put(c,np.array([(-170,-20),(180,-30),(120,80),(-120,80)],float),M,'#8E5B34',2,sd+3,40); put(c,np.array([(0,-250),(70,-272),(0,-296)],float),M,'#D9483B',1,sd+4,24)
def old(c,t,k):
    f=at('found')-.1; backdrop(c,'#1E4F7A'); stars(c,k,9,14,1000); x,y,r=560,1330,520; arctic(c,x,y,r,k); p=on(PATH[0],x,y,r); g=sm(t,sp(2)+.2,f+.3); s0=on((-50,66),x,y,r); s=s0+(p+np.array([110,60])-s0)*g; ship(c,s[0]+60*(1-g),s[1],.62,t,60)
    if t>f+.2: q=pop((t-f-.2)/.25); pole(c,p[0]-20,p[1]-130*1,.62*q,k,0,(.6,.3),'o' if t<f+.9 else 'smile',0,0,False)
    if t>at('1831')-.1: q=pop((t-at('1831')+.1)/.25); M=mat(200,820,q,-.05); put(c,np.array([(-160,-76),(156,-80),(162,74),(-158,78)],float),M,'#FFF6E4',1.8,130,60); c.save(); c.concat(M); text(c,'1831',0,42,118,'#3A2A3A',k,5); c.restore()
def drift(c,t,k):
    a=at('15')-.1; f=at('sped')-.1; z=at('50')-.2; backdrop(c,'#1E4F7A'); stars(c,k,9,14,1000); x,y,r=540,1230,560; L=(-90,84); arctic(c,x,y,r,k,*L); pts=np.array([on(p,x,y,r,*L) for p in PATH]); n=np.linspace(0,len(pts)-1,46); Q=np.stack([np.interp(n,range(len(pts)),pts[:,i]) for i in (0,1)],1); v=.42*sm(t,sp(3),f)+.58*sm(t,f,z+.8); m=int(v*45); [put(c,ell(*q,12,12),I,'#D9483B',.8,60+i,7) for i,q in enumerate(Q[:m+1])]; p=Q[m]; fast=t>f and v<.99; pole(c,p[0],p[1]-110,.56,k,t*(16 if fast else 6),(.6,.2),'grin' if fast else 'smile',0,.1*fast,False); text(c,'SIBERIA',*(on((112,71),x,y,r,*L)+[0,-6]),58,'#FFF6E4',k,4); text(c,'CANADA',*(on((-112,66),x,y,r,*L)+[0,-20]),58,'#FFF6E4',k,5)
    if t>a: g=pop((t-a)/.25); V=15 if t<f else int(lerp(15,50,sm(t,f,z+.2))); M=mat(540,1700,g*(1+.06*(t>z)),0); put(c,np.array([(-330,-80),(326,-84),(332,78),(-328,82)],float),M,'#D9483B' if t>f else '#FFD23F',2,130,60); c.save(); c.concat(M); text(c,f'{V}{"+" if t>z else ""} KM/YEAR',0,40,104,'#FFF6E4' if t>f else '#6B2417',k,V); c.restore()
def core(c,t,k):
    o=at('ocean')-.1; f=at('makes')-.1; w=at('When')-.1; x,y=540,1200; tilt=.30*sm(t,w,w+1.2)*math.sin((t-w)*2.6) if t>w else 0; backdrop(c,'#5A2418'); put(c,ell(x,y,650,650),I,'#6B2E20',1.1,3,80)
    if t>f:
        for sg in (-1,1):
            for i,(R,H) in enumerate(((300,440),(430,560),(560,640))): g=sm(t,f+i*.12,f+i*.12+.4); s=np.linspace(0,math.pi*g,26); q=np.stack([sg*np.sin(s)*R,-np.cos(s)*H],1); (put(c,stroke(q,13),mat(x,y,1,tilt*.7),'#7FC4E8',.8,20+i+sg*5,40) if g>.05 else None)
    put(c,ell(x,y,330,330),I,'#3E8FC4',2,40,40); put(c,ell(x,y,310,310),I,'#B5653A',.6,41,40); put(c,ell(x,y,262,262),I,'#C9713A',.5,42,40); L=t>o
    put(c,ell(x,y,200,200),I,'#EE7B3A',.8,43,30)
    if L:
        for i in range(5): a=t*(1.4 if t<w else 2.6)+i*math.tau/5; s=np.linspace(0,1.0,12); R=165-10*(i%2); put(c,stroke(np.stack([x+np.cos(a+s)*R,y+np.sin(a+s)*R],1),32),I,'#FFD23F' if i%2 else '#FFB03A',.7,50+i,30)
    put(c,ell(x,y,104,104),I,'#FFE9A8',1.2,60,18); face(c,mat(x,y,1),110,(.4*math.sin(t*2),0),False,'grin' if t>w else 'smile',sd=61)
    M=mat(x,y,1,tilt); (put(c,np.array([(0,-470),(46,-360),(-46,-360)],float),M,'#D9483B',1.6,70,40),(c.save(),c.concat(M),text(c,'N',0,-490,100,'#FFF6E4',k,3),c.restore())) if t>f+.3 else None
    if not L: person_on(c,x,y-330,k)
def person_on(c,x,y,k): from .e020 import person; person(c,x,y-112,.22,k,(0,.8),False,'o')
def phone(c,t,k):
    p=at('phone')-.2; r=at('redrawn')-.2; v=at('five')-.15; backdrop(c,'#F2C66A'); put(c,ell(540,1180,640,640),I,'#F6D587',1.1,3,80); R=lambda w,h,q: spline([(-w,-h+q),(-w+q*.3,-h+q*.3),(-w+q,-h),(w-q,-h),(w-q*.3,-h+q*.3),(w,-h+q),(w,h-q),(w-q*.3,h-q*.3),(w-q,h),(-w+q,h),(-w+q*.3,h-q*.3),(-w,h-q)],n=4); M=mat(540,1240,1,-.03); put(c,R(320,580,70),M,'#1D1A20',3,4,60); put(c,R(286,540,50),M,'#CFE6C4',.6,5,60)
    dr=sm(t,r,r+.8); [put(c,stroke(spline(np.array(q,float)+np.array([16*math.sin(i+dr*6),12*math.cos(i*2+dr*6)]),False),24),M,col,.5,10+i,40) for i,(q,col) in enumerate((([(-270,-300),(-60,-220),(120,-340),(270,-260)],'#FFF6E4'),([(-200,500),(-120,180),(60,60),(270,40)],'#FFF6E4'),([(-270,60),(-60,-20),(40,-220),(20,-500)],'#FFD98A'),([(-270,340),(40,300),(270,420)],'#7FC4E8')))]
    a=.35 if t<r else lerp(.35,-.25,dr); N=skia.Matrix(); N.preConcat(M); N.preTranslate(0,60); N.preRotate(math.degrees(a)); put(c,ell(0,0,150,150),N,'#FFFFFF',1.8,30,20); put(c,np.array([(0,-116),(60,70),(0,30),(-60,70)],float),N,'#3E6FD9',1.2,31,40); c.save(); c.concat(N); text(c,'N',0,-172,70,'#D9483B',k,3); c.restore()
    if t>r and t<r+1.0: u=(t-r); X,Y=540+230*math.sin(u*9),1240-300+u*620; put(c,np.array([(0,0),(34,-46),(230,-240),(270,-200),(70,-10)],float),mat(X,Y,1),'#FFB03A',2,40,40); put(c,np.array([(0,0),(34,-46),(70,-10)],float),mat(X,Y,1),'#3A2A3A',.8,41,20)
    if t>v: g=pop((t-v)/.25); K=mat(800,1660,g,.05); put(c,np.array([(-190,-130),(186,-136),(194,126),(-186,130)],float),K,'#FFF6E4',2.2,50,60); put(c,np.array([(-190,-130),(186,-136),(188,-76),(-188,-72)],float),K,'#D9483B',.5,51,60); c.save(); c.concat(K); text(c,'5 YEARS',0,64,88,'#3A2A3A',k,5); c.restore()
def ask(c,t,k):
    u=t-sp(6); up=sm(clock.dur-t,0,.3); backdrop(c,'#2B2350'); put(c,ell(540,1180,620,620),I,'#3A3068',1.1,3,80); stars(c,k,9,16,1850); pole(c,540,1290,1.25,k,0,(.5*math.sin(u*3),-.4),'smile',0,.03*math.sin(t*3),False)
    def ap(c,x,y,g): M=mat(x,y,g); put(c,spline([(0,-70),(70,-96),(110,-20),(70,90),(0,80),(-70,90),(-110,-20),(-70,-96)]),M,'#D9483B',1.8,60,24); put(c,stroke(np.array([(0,-66),(14,-130)],float),14),M,'#5E3A2A',1,61,20); put(c,spline([(14,-110),(60,-140),(90,-110),(50,-90)]),M,'#5E9A48',1,62,14); face(c,M,110,(.3,-.2),False,'smile',sd=63)
    def mg(c,x,y,g): M=mat(x,y,g,.4); put(c,stroke(spline([(-70,100),(-74,-20),(0,-96),(74,-20),(70,100)],False),52),M,'#D9483B',1.8,70,24); [put(c,np.array([(sg*70-28,60),(sg*70+28,60),(sg*70+28,112),(sg*70-28,112)],float),M,'#E3E7EB',.8,71+sg,30) for sg in (-1,1)]
    def wn(c,x,y,g): [put(c,stroke(spline(np.array([(-130,-50+i*50),(40,-50+i*50),(100,-80+i*50),(60,-112+i*50)],float),False),22),mat(x,y,g),'#BFE3F6',1.2,80+i,30) for i in range(3)]
    for i,(w,x,y,f) in enumerate((('Which',220,900,ap),('invisible',860,900,mg),('force',850,1660,wn))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; (f(c,x,y+14*math.sin(t*2.4+i*2),g) if g>.05 else None)
SHOTS=[hook,twonorths,old,drift,core,phone,ask]
def SOUND():
    f=at('sped')-.1; o=at('ocean')-.1; r=at('redrawn')-.2
    return [(i*.24,'tick',.5) for i in range(1,11)]+[(at('Siberia')-.35,'swish',.6),(at('Not')+.3,'stamp',.5),(at('one',1)-.2,'creak',.4),(at('magnetic')-.15,'pop',.6),(sp(2)+.1,'sea',.5),(at('1831')-.1,'stamp',.5),(at('found')+.1,'pop',.6),(at('15')-.1,'pop',.5),(f,'ratchet',.6),(at('50')-.2,'ding',.35),(o,'bubbles',.6),(at('makes')-.1,'zap',.35),(at('When')-.1,'creak',.5),(r,'swish',.5),(at('five')-.15,'stamp',.6)]+[(at(w)-.05,'pop',.55) for w in ('Which','invisible','force')]
