"""008: a diamond burns."""
from ..kit import *
from ..props import *
EP={'voice': 'af_heart', 'speed': 1.1, 'mood': 'curious', 'seed': 508}
SAY=[("Diamonds are forever. Except they're not.", 0.28), ('A diamond is pure carbon. The same element that burns in wood.', 0.28), ('It just needs more heat. In air, it catches fire at about 900 degrees Celsius.', 0.28), ('Then every carbon atom grabs some oxygen, and floats away as gas. Mostly carbon dioxide.', 0.28), ("The chemist Lavoisier actually did it. That's some very expensive air.", 0.28), ('So no, not forever. Just really hard to set on fire.', 0.28), ('What should we test next? Tell me in the comments.', 0.45)]
CAP="Diamonds are|*forever|Except|*they're not|A diamond is|*pure carbon|The same element|that burns|*in wood|It just needs|*more heat|In air|it|*catches fire|at about|*900 degrees|*Celsius|Then every|*carbon atom|grabs some|*oxygen|and floats away|*as gas|Mostly|*carbon dioxide|The chemist|*Lavoisier|actually did it|That's some|*very expensive|*air|So no|*not forever|Just really hard|*to set on fire|What should we|*test next?|Tell me|in the|*comments"
DARK={1,4}
WIPE={1:'#F2C66A',2:'#5A2418',3:'#1F4E6E',4:'#F2D9A0',5:'#2B2350',6:'#2E6F6A'}
def gem(c,x,y,s,k,look=(0,0),shut=False,mouth='smile',sd=0,rot=0,burn=0.,fc=True):
    """a cut diamond, seen from the side"""
    j=np.random.default_rng(k+sd); M=mat(x+j.normal(0,.6),y+j.normal(0,.6),s,rot); T=[(-200,-60),(-120,-160),(120,-160),(200,-60),(0,200)]
    put(c,np.array(T,float),M,'#8FD6EA',2.4,sd,60); put(c,np.array([(-120,-160),(120,-160),(60,-60),(-60,-60)],float),M,'#E4F7FC',.5,sd+1,60); put(c,np.array([(-200,-60),(-120,-160),(-60,-60)],float),M,'#BFEAF5',.4,sd+2,60); put(c,np.array([(200,-60),(120,-160),(60,-60)],float),M,'#A9DFEF',.4,sd+3,60); put(c,np.array([(-200,-60),(-60,-60),(0,200)],float),M,'#A9DFEF',.4,sd+4,60); put(c,np.array([(-60,-60),(60,-60),(0,200)],float),M,'#CFF1F9',.4,sd+5,60)
    if fc: F=skia.Matrix(); F.preConcat(M); F.preTranslate(0,-20); face(c,F,190,look,shut,mouth,sd=sd+9)
def flames(c,x,y,w,h,t,sd=0,n=7,cols=('#EE7B3A','#FFB03A','#FFD98A')):
    for l,col in enumerate(cols):
        for i in range(n-l): u=(i-(n-l-1)/2)/max(1,(n-l-1)/2); H=h*(1-.45*u*u)*(1-.28*l)*(1+.16*math.sin(t*11+i*2.1+l)); X=x+u*w*(1-.12*l); q=w/n*1.5; put(c,spline([(X-q,y),(X-q*.9,y-H*.4),(X+q*.25*math.sin(t*9+i),y-H),(X+q*.9,y-H*.4),(X+q,y)]),I,col,1.2 if l==0 else .5,sd+i+l*10,30)
def atomC(c,x,y,r,k,sd=0,mouth='smile',lab='C',col='#3A3444',ink='#FFF6E4',look=(0,0)): put(c,ell(x,y,r,r),I,col,1.6,sd,max(9,r*.2)); face(c,mat(x,y-r*.12,1),r*.85,look,False,mouth,sd=sd+1,ink=ink); text(c,lab,x,y+r*.78,r*.5,ink,k,sd+5)
def hook(c,t,k):
    e=at('Except')-.05; n=at('not')-.25; backdrop(c,'#3E2A6B'); put(c,ell(540,1190,620,620),I,'#4E3A7B',1.1,3,80); [put(c,star(540+math.cos(a)*(430+20*math.sin(t*4+i)),1180+math.sin(a)*(430+20*math.sin(t*4+i)),38+16*math.sin(t*5+i*2),4,.25),I,'#FFF6E4',.8,20+i,20) for i,a in enumerate(np.linspace(0,math.tau,9,endpoint=False)+t*.2)] if t<n else None
    if t>n: flames(c,540,1660,360,lerp(100,620,sm(t,n,n+.4)),t,40)
    gem(c,540,1200,1.5,k,(0,0) if t<e else (.6,.5),False,'grin' if t<e else 'flat' if t<n else 'o',100,.04*math.sin(t*3)+(0 if t<n else .02*math.sin(t*40)))
def carbon(c,t,k):
    p=at('carbon')-.15; w=at('wood')-.7; u=t-sp(1); backdrop(c,'#F2C66A'); put(c,ell(540,1180,640,640),I,'#F6D587',1.1,3,80)
    if t<w:
        if t<p: gem(c,540,1200,1.5,k,(0,-.1),.4<u<.5,'smile',100)
        else:                                                 # look closer: a tidy lattice of the same atom
            g=pop((t-p)/.3); c.save(); cam(c,g,540,1180); T=[(x,y) for j,y in enumerate((880,1080,1280,1480)) for x in ((200,430,650,880) if j%2==0 else (315,540,765))]
            for i,a in enumerate(T):
                for b in T[i+1:]:
                    if 60<math.hypot(a[0]-b[0],a[1]-b[1])<260 and a[1]!=b[1]: put(c,stroke(np.array([a,b],float),18),I,'#8C6A3A',.6,i,60)
            for i,a in enumerate(T): atomC(c,*a,68,k,30+i*9)
            c.restore()
    else:
        put(c,ell(540,1690,380,46),I,'#C98A3A',.6,5,40); flames(c,540,1600,290,560,t,40)
        for i,(x,y,r) in enumerate(((400,1560,.12),(690,1570,-.14),(540,1500,.02))): M=mat(x,y,1,r); put(c,np.array([(-240,-62),(230,-66),(236,60),(-236,64)],float),M,'#8E5B34',2,80+i*5,50); put(c,ell(234,-2,40,63),M,'#E3B778',.8,81+i*5,16); put(c,ell(234,-2,20,34),M,'#C98A4A',.2,82+i*5,14)
        atomC(c,540,1230,110,k,120,'grin')
def heat(c,t,k):
    f=at('catches')-.1; d=at('900')-.1; m=at('more')-.1; backdrop(c,'#5A2418'); put(c,ell(540,1180,640,640),I,'#6B2E20',1.1,3,80); X=900; lv=lerp(.06,.72,sm(t,m,f)) ; put(c,spline([(X-56,760),(X,690),(X+56,760),(X+56,1500),(X-56,1500)],n=5),I,'#FFF6E4',2,4,50); put(c,ell(X,1580,108,108),I,'#FFF6E4',2,5,20); put(c,ell(X,1580,84,84),I,'#D9483B',.6,6,16); y=lerp(1520,740,lv); put(c,np.array([(X-28,y),(X+28,y),(X+28,1560),(X-28,1560)],float),I,'#D9483B',.5,7,50); [put(c,stroke(np.array([(X+30,1460-i*70),(X+56,1460-i*70)],float),8),I,'#3A2A3A',.2,20+i,30) for i in range(10)]
    if t>m: q=np.array([(100,1720),(130,1650),(220,1640),(220,1720)],float); put(c,np.array([(200,1700),(620,1690),(640,1760),(190,1764)],float),I,'#3B4754',2,8,50); flames(c,410,1700,170,lerp(60,300,sm(t,m,f)),t,40,5,('#3E8FC4','#7FC4E8','#FFF6E4'))
    if t>f: flames(c,410,1420,240,lerp(80,640,sm(t,f,f+.3)),t,140)
    gem(c,410,1230+(6*math.sin(t*44) if t>f-.4 else 0),1.12,k,(0,.4),False,'smile' if t<m else 'flat' if t<f else 'o',100)
    if t>d: tag(c,'900 °C',t,d,sp(3),610,820,(850,960),'#FFD23F','#6B2417',k,-4,110)
def gas(c,t,k):
    g=at('grabs')-.1; fl=at('floats')-.1; m=at('Mostly')-.1; backdrop(c,'#1F4E6E'); put(c,ell(540,1190,620,620),I,'#2A5E80',1.1,3,80); rise=max(0,t-fl)
    for i,(x,y,p) in enumerate(((300,1120,0),(770,1250,.25),(420,1550,.5))):
        q=sm(t,g+p*.6,g+p*.6+.4); Y=y-rise*rise*26*(1+.2*i)-rise*30+12*math.sin(t*2.6+i*2); X=x+20*math.sin(t*1.6+i)
        for sg in (-1,1): ox=X+sg*lerp(560,122,q); put(c,ell(ox,Y,82,82),I,'#E8503F',1.6,30+i*20+sg,15); face(c,mat(ox,Y,1),82,(-sg*.6,0),False,'grin' if q>.9 else 'smile',sd=32+i*20+sg*5)
        atomC(c,X,Y,92,k,100+i*9,'grin' if q>.9 else 'smile')
    if t>m: q=pop((t-m)/.25); M=mat(540,1690,q); put(c,np.array([(-190,-90),(186,-94),(192,88),(-188,92)],float),M,'#FFD23F',2,130,50); c.save(); c.concat(M); text(c,'CO',-24,44,130,'#6B2417',k,5); text(c,'2',92,64,76,'#6B2417',k,6); c.restore()
def lavoisier(c,t,k):
    d=at('did')-.1; e=at('expensive')-.2; u=t-sp(4); backdrop(c,'#F2D9A0'); put(c,ell(540,1120,600,600),I,'#F7E4B6',1.1,3,80); put(c,np.array([(-200,1600),(1300,1590),(1300,2000),(-200,2000)],float),I,'#8E5B34',2,7,90)
    M=mat(300,1290,1.05); put(c,spline([(-190,330),(-170,170),(-70,120),(70,120),(170,170),(190,330)],n=8),M,'#3E4C8C',2,20,40); put(c,np.array([(-44,120),(44,120),(24,240),(-24,240)],float),M,'#FFF6E4',1.2,21,30); [put(c,ell(sg*122,20+i*56,46,42),M,'#F3EBDA',1.2,22+i+sg*6,12) for sg in (-1,1) for i in range(3)]; put(c,ell(0,0,122,136),M,'#E9B98C',1.6,34,22); put(c,spline([(-130,-10),(-120,-120),(0,-170),(120,-120),(130,-10),(70,-84),(-70,-84)]),M,'#F3EBDA',1.2,35,20); face(c,M,150,(.6,.2),False,'o' if t>d else 'smile',sd=40)
    put(c,np.array([(620,1500),(960,1500),(990,1600),(590,1600)],float),I,'#3B4754',1.8,50,50); g=1-.94*sm(t,d+.2,e); (flames(c,790,1500,130,300*(t>d),t,60,5) if d<t<e+.2 else None); (gem(c,790,1390,.55*g,k,(0,.2),False,'o' if t>d else 'smile',100) if g>.1 else None)
    if t<d+.1:                                                # the big burning lens
        put(c,stroke(np.array([(790,1140),(790,1300)],float),18),I,'#FFF1A8',.6,80,40)
    put(c,xf(ell(0,0,150,46),1,rot=.0,to=(790,1090)),I,'#BFE3F6',1.6,81,24); put(c,stroke(np.vstack([ell(790,1090,156,52),ell(790,1090,156,52)[:2]]),16),I,'#C9A24A',1,82,30)
    if t>e-.2:
        q=t-e+.2
        for i in range(5): x,y=790+60*math.sin(i*2+t*2),1420-q*230-i*70; (put(c,ell(x,y,44,38),I,'#FFFFFF',.9,90+i,12) if 700<y<1440 else None)
        h=pop((t-e)/.25) if t>e else 0
        if h>.05: M=mat(800,860,h,.08); put(c,np.array([(-200,-70),(140,-74),(210,0),(144,70),(-198,72)],float),M,'#57B85A',1.8,120,50); c.save(); c.concat(M); text(c,'$$$$$',-20,40,110,'#FFF6E4',k,5); c.restore()
def hard(c,t,k):
    s=at('really')-.2; u=t-sp(5); backdrop(c,'#2B2350'); put(c,ell(540,1190,620,620),I,'#3A3068',1.1,3,80); gem(c,560,1200,1.4,k,(-.6,.3) if t>s else (0,0),1.0<u<1.1,'grin' if t>s else 'flat',100)
    if t>s: q=sm(t,s,s+.3); x=lerp(-200,210,q); f=1 if t<at('fire')-.1 else 0; put(c,stroke(np.array([(x-190,1560),(x+20,1380)],float),24),I,'#E3B778',1.4,40,40); put(c,ell(x+26,1372,26,26),I,'#D9483B' if f else '#3A2A3A',1,41,9); (flames(c,x+30,1370,34,130,t,50,3) if f else [put(c,ell(x+30+16*math.sin(t*4+i),1330-i*50-((t*90)%50),16+i*3,15+i*3),I,'#8C86A8',.7,60+i,9) for i in range(4)])
def ask(c,t,k):
    u=t-sp(6); up=sm(clock.dur-t,0,.3); backdrop(c,'#2E6F6A'); put(c,ell(540,1180,620,620),I,'#3A807A',1.1,3,80); gem(c,540,1310,1.05,k,(.5*math.sin(u*3),-.4),1.2<u<1.3,'smile',100)
    def a(c,x,y,g): M=mat(x,y,g,-.1); put(c,np.array([(-130,-50),(110,-60),(140,-20),(140,64),(-124,70)],float),M,'#FFD23F',2,60,40); put(c,np.array([(-130,-50),(110,-60),(140,-20),(-100,-10)],float),M,'#FFE48A',.5,61,40); F=skia.Matrix(); F.preConcat(M); F.preTranslate(0,34); face(c,F,110,(.3,.2),False,'smile',sd=62)
    def b(c,x,y,g): M=mat(x,y,g,.1); put(c,spline([(-110,90),(-120,-20),(-60,-100),(50,-110),(118,-30),(110,90)],n=6),M,'#7FC4E8',1.8,70,30); [put(c,ell(a_,b_,14,14),M,'#CFE8FA',.3,71+i,8) for i,(a_,b_) in enumerate(((-60,40),(60,-50),(70,50)))]; face(c,M,120,(-.3,.2),False,'smile',sd=76)
    def d(c,x,y,g): M=mat(x,y,g); put(c,stroke(spline([(-110,40),(-60,-60),(0,40),(60,-60),(110,40)],False),40),M,'#E88AA8',1.8,80,20); [eye(c,M,sg*26+100,16,16,(.3,0),False,82+sg) for sg in (-1,1)]
    for i,(w,x,y,f) in enumerate((('should',230,900,a),('test',850,900,b),('next',850,1660,d))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; (f(c,x,y+14*math.sin(t*2.4+i*2),g) if g>.05 else None)
SHOTS=[hook,carbon,heat,gas,lavoisier,hard,ask]
def SOUND():
    n=at('not')-.25; f=at('catches')-.1; g=at('grabs')-.1; e=at('expensive')-.2
    return [(.15,'ding',.4),(n,'flame',.8),(at('carbon')-.15,'pop',.6),(at('wood')-.7,'crackle',.7),(at('more')-.1,'flame',.4),(f,'flame',.9),(at('900')-.1,'ding',.3),(g,'clunk',.4),(g+.3,'clunk',.35),(at('floats')-.1,'swish',.4),(at('Mostly')-.1,'stamp',.6),(at('did')-.1,'flame',.6),(e,'cash' if False else 'ding',.5),(at('really')-.2,'swish',.5),(at('really')+.1,'flame',.4),(at('fire',1)-.1,'wind',.4)]+[(at(w)-.05,'pop',.55) for w in ('should','test','next')]
