"""017: a rainbow is a full circle."""
from ..kit import *
from ..props import *
EP={'voice': 'af_bella', 'speed': 1.08, 'mood': 'playful', 'seed': 517}
SAY=[("You've probably never seen a whole rainbow.", 0.28), ('That arch is only part of it. A rainbow is a full circle. The ground gets in the way.', 0.28), ('Sunlight goes into a raindrop, bounces off the back, and comes out in colors.', 0.28), ('Red comes out at 42 degrees. So look away from the Sun, and every drop at that angle glows red. Together, they make a ring.', 0.28), ('Want to see all of it? Get above the rain. From an airplane, you can sometimes catch the full circle.', 0.28), ('And a circle has no end. So, no pot of gold.', 0.28), ('Which everyday mystery is next? Tell me in the comments.', 0.45)]
CAP="You've probably|never seen|*a whole rainbow|That arch|is only|*part of it|A rainbow is|*a full circle|The ground|gets|*in the way|Sunlight|goes into|*a raindrop|bounces|*off the back|and comes out|*in colors|Red|comes out|*at 42 degrees|So look|*away from|*the Sun|and every drop|at that angle|*glows red|Together|they make|*a ring|Want to see|*all of it?|Get|*above the rain|From|*an airplane|you can|sometimes|*catch|*the full circle|And a circle|has|*no end|So|*no pot|*of gold|Which|everyday|*mystery|is next?|Tell me|in the|*comments"
DARK={0,1,4,5}
WIPE={2:'#2F4E8F',3:'#39406B',4:'#8FCBE8',5:'#F2C66A',6:'#5A3D8A'}
from .e003 import drop
from .e022 import leaf
from .e002 import bolt
RB=['#D9483B','#EE8A3A','#FFD23F','#5FAE5A','#3E8FC4','#6C4FA0']
def ring(c,x,y,r,w,a0=0.,a1=math.tau,lift=1.,only=None):
    """a paper rainbow: six bands, red on the outside"""
    n=max(6,int(64*abs(a1-a0)/math.tau)); a=np.linspace(a0,a1,n); full=abs(a1-a0)>6.2
    for i,col in enumerate(RB):
        if only is not None and i not in only: continue
        R=r-i*w
        if full:                                         # two outlines, so no seam shows
            P=path(snip(ell(x,y,R+w*.58,R+w*.58,n=80),i+5,60)); P.addPath(path(snip(ell(x,y,R-w*.58,R-w*.58,n=80),i+25,60))); P.setFillType(skia.PathFillType.kEvenOdd); piece(c,P,col,lift if i==0 else .5); continue
        L=np.stack([x+np.cos(a)*R,y+np.sin(a)*R],1); put(c,stroke(L,w*1.16),I,col,lift if i==0 else .5,i+5,60)
def rain(c,t,seed,n,y0=500,y1=1900,col='#7FB6DD'):
    r=np.random.default_rng(seed)
    for i in range(n): x,y,s=r.uniform(0,1080),r.uniform(0,1),r.uniform(12,22); Y=y0+(y*(y1-y0)+t*520)%(y1-y0); put(c,stroke(np.array([(x,Y),(x-6,Y+s*2.2)]),7),I,col,.5,i,30)
def land(c,k,sad=False):
    put(c,np.array([(-200,1420),(100,1350),(420,1390),(760,1330),(1300,1400),(1300,1920),(-200,1920)],float),I,'#7DB35A',1.6,7,60); ground(c,k,1500,[(0,'#5E9A48',8),(190,'#467C3A',7)],14)
def hook(c,t,k):
    s=at('seen')-.1; w=at('whole')-.1; backdrop(c,'#BFE3EE'); cam(c,1+.03*t,540,1000); g=sm(t,.0,.8); ring(c,540,1420,470,34,-math.pi,-math.pi+math.pi*max(.06,g)); [cloud(c,x+12*t,y,W_,i+3) for i,(x,y,W_) in enumerate(((120,760,300),(960,700,320)))]; land(c,k)
    if t>w:
        q=pop((t-w)/.25); text(c,'WHOLE?',540,1330,150*q+.1,'#D9483B',k,5)
def part(c,t,k):
    f=at('full')-.25; gr=at('ground')-.1; u=t-sp(1); up=sm(t,f,f+.6)*(1-sm(t,gr,gr+.45)*.0); d=sm(t,f,f+.6)-sm(t,gr,gr+.4); backdrop(c,'#BFE3EE'); cam(c,lerp(1.03,.94,sm(t,f,f+.6)),540,1000)
    ring(c,540,1300,430,32); fc=mat(540,1300,1); (face(c,fc,230,(0,.3 if d>.5 else 0),False,'grin' if d>.5 else 'smile',size=.17,ink='#6B2417') if up>.5 else None)
    c.save(); c.translate(0,760*d); put(c,np.array([(-200,1330),(100,1290),(420,1320),(760,1270),(1300,1330),(1300,2700),(-200,2700)],float),I,'#7DB35A',2.6,7,60); ground(c,k,1470,[(0,'#5E9A48',8),(190,'#467C3A',7),(420,'#39682F',7)],14); 
    if t>gr: face(c,mat(540,1600,1),260,(0,-.6),False,'smile',sd=40)
    c.restore()
def bead(c,t,k):
    u=t-sp(2); a=at('goes')-.1; b=at('bounces')-.15; o=at('comes')-.1 if at('comes')>b else at('comes',1)-.1; backdrop(c,'#2F4E8F'); put(c,ell(540,1160,620,620),I,'#3A5C9F',1.1,3,80); X,Y,R=620,1150,330
    put(c,ell(X,Y,R,R),I,'#8FD0EA',2.4,5,60); put(c,ell(X,Y,R*.93,R*.93),I,'#B9E4F2',.5,6,60); sun(c,110,760,150,t,k,(.5,.4),rays=14)
    P0,P1,P2,P3=np.array([200.,860]),np.array([X-R*.62,Y-R*.76]),np.array([X+R*.93,Y+R*.20]),np.array([X-R*.42,Y+R*.88]); beam=lambda A,B,g,w,col,sd: put(c,stroke(np.array([A,A+(B-A)*g]),w),I,col,.9,sd,60) if g>.02 else None
    beam(P0,P1,sm(t,sp(2)-.2,a+.2),34,'#FFF1A8',20); beam(P1,P2,sm(t,a+.2,b+.1),30,'#FFF1A8',21)
    if t>b: put(c,star(*P2,60*pop((t-b)/.25)+.1,8,.5),I,'#FFFFFF',1.2,30,30); beam(P2,P3,sm(t,b+.1,o),30,'#FFF1A8',22)
    g=sm(t,o,o+.45)
    for i,col in enumerate(RB[::-1]): an=math.radians(180-(40+0*i)-(-1)*0)+math.radians(-0)+math.radians(5-i)*-3.4*-1; e=P3+np.array([math.cos(an),math.sin(an)])*760; beam(P3,e,g,26,col,40+i)
    face(c,mat(X+20,Y-20,1),250,(.6,.1) if t>b else (-.6,-.4),False,'o' if b<t<o else 'smile',sd=50,size=.13)
def angle(c,t,k):
    d=at('42')-.1; lk=at('look')-.1; ev=at('every')-.15; tg=at('Together')-.2; u=t-sp(3)
    if t<ev:
        backdrop(c,'#8FB9DC'); sun(c,90,1250,125,t,k,(.6,0),rays=14); rain(c,t,5,16,600,1500,'#5E93C4'); E=np.array([330.,1290.]); ground(c,k,1600,[(0,'#5E9A48',8),(170,'#467C3A',7)],14)
        put(c,ell(330,1500,72,130),I,'#D9483B',1.6,20,24); [put(c,stroke(np.array([(330+s*32,1600),(330+s*34,1690)],float),32),I,'#2B3A67',1,22+s,30) for s in (-1,1)]; put(c,ell(330,1310,84,88),I,'#D79A72',1.6,24,16); put(c,spline([(240,1320),(236,1220),(330,1200),(420,1240),(400,1262),(290,1262),(280,1350)]),I,'#5E3A2A',1.2,25,20); eye(c,I,384,1305,17,(.7,-.3),1.2<u<1.3,30)
        A=E+[60,10]; hz=A+np.array([620,0.]); a42=math.radians(42); up=A+np.array([math.cos(a42),-math.sin(a42)])*lerp(20,790,sm(t,d-.5,d)); [put(c,stroke(np.array([A+[i*48+20,0],A+[i*48+46,0]]),10),I,'#FFF6E4',.7,i+40,30) for i in range(12)]; put(c,stroke(np.array([A+[10,0],up]),20),I,'#D9483B',1.2,60,60)
        if t>d: q=np.linspace(0,-a42*sm(t,d,d+.3),12); put(c,stroke(np.stack([A[0]+np.cos(q)*270,A[1]+np.sin(q)*270],1),18),I,'#FFD23F',1,61,40); text(c,'42°',A[0]+400,A[1]-110,130*pop((t-d)/.25)+.1,'#FFFFFF',k,5); drop(c,A[0]+math.cos(a42)*640,A[1]-math.sin(a42)*640,54,'#D9483B',62)
    else:
        backdrop(c,'#39406B'); X,Y,R=540,1200,400; g=sm(t,tg,tg+.7); n=26
        r=np.random.default_rng(4)
        for i in range(46):
            x,y=r.uniform(30,1050),r.uniform(660,1760); 
            if abs(math.hypot(x-X,y-Y)-R)>70: drop(c,x,y,17,'#6D78A8',i)
        if g>0: ring(c,X,Y,R,30,-math.pi/2,-math.pi/2+math.tau*max(.03,g))
        else:
            for i in range(n):
                a=-math.pi/2+i*math.tau/n; t0=ev+.35+i*.045; drop(c,X+math.cos(a)*R,Y+math.sin(a)*R,34 if t>t0 else 22,'#E8503F' if t>t0 else '#6D78A8',i+60)
        put(c,ell(X,Y+150,64,100),I,'#D9483B',1.4,20,24); put(c,ell(X,Y,72,76),I,'#5E3A2A',1.6,24,16); put(c,ell(X,Y+20,50,46),I,'#6B4632',.4,25,16)
def plane(c,x,y,s,k,rot=0,sd=0):
    M=mat(x,y,s,rot); put(c,np.array([(-250,-20),(-330,-150),(-270,-150),(-170,-40)],float),M,'#D9483B',1.4,sd+2,30); put(c,spline([(-280,-10),(-160,-60),(140,-66),(260,-20),(282,14),(220,44),(-120,46)]),M,'#FFF6E4',2,sd+3,40); [put(c,ell(-120+i*56,-14,16,18),M,'#4A8FBF',.5,sd+4+i,8) for i in range(5)]; put(c,np.array([(-40,16),(70,16),(-60,170),(-130,170)],float),M,'#C9BFA9',1.6,sd+12,40); F=skia.Matrix(); F.preConcat(M); F.preTranslate(214,-2); eye(c,F,0,0,15,(.4,.5),False,sd+20)
def above(c,t,k):
    p=at('airplane')-.35; f=at('full',1)-.2; u=t-sp(4); backdrop(c,'#8FCBE8'); c.save(); 
    for j,(y,col) in enumerate(((1000,'#DDEFF5'),(1250,'#EAF6F9'),(1540,'#F7FBFC'))):
        for i in range(5): x=(i*300+j*140-u*(30+j*26))%1500-200; cloud(c,x,y+40*(i%2),520,i+j*9,col)
    c.restore(); g=sm(t,f-.3,f+.4)
    if t<at('above')+.5: rain(c,t,7,14,1650,1920)
    if g>0: ring(c,560,1360,300,24,-2.2,-2.2+math.tau*max(.04,g)); q=mat(560,1370,.34,-.05); put(c,spline([(-280,-10),(-160,-60),(140,-66),(260,-20),(220,44),(-120,46)]),q,'#A9BFCB',.2,80,40); put(c,np.array([(-40,-150),(30,-150),(80,160),(-60,160)],float),q,'#A9BFCB',.2,81,40)
    x=lerp(-400,520,sm(t,p,p+.8)); plane(c,x+20*math.sin(u*1.3),800+16*math.sin(u*2),.95,k,-.05+.02*math.sin(u*2))
def nopot(c,t,k):
    e=at('end')-.1; p=at('pot')-.15; x=at('gold')-.1; u=t-sp(5); backdrop(c,'#F2C66A'); put(c,ell(540,1180,640,640),I,'#F6D587',1.1,3,80); ring(c,540,1200,400,30); a=-math.pi/2+u*2.4
    if t<p: put(c,ell(540+math.cos(a)*325,1200+math.sin(a)*325,46,46),I,'#FFF6E4',1.6,30,12); face(c,mat(540+math.cos(a)*325,1200+math.sin(a)*325,1),46,(.6*math.cos(a+1.5),.6*math.sin(a+1.5)),False,'o',sd=40,size=.2)
    else:
        g=pop((t-p)/.25); M=mat(540,1230,g*.95); [put(c,ell(x_,y_,40,40),M,'#FFD23F',1,30+i,9) for i,(x_,y_) in enumerate(((-90,-80),(-30,-110),(40,-108),(96,-78),(0,-70)))]; put(c,spline([(-150,-60),(-170,60),(-90,150),(90,150),(170,60),(150,-60)]),M,'#3A3444',2,40,30); put(c,np.array([(-176,-86),(176,-90),(172,-40),(-172,-38)],float),M,'#4C4458',1.2,41,40); face(c,M,150,(0,-.2),False,'sad' if t>x else 'smile',sd=50,size=.13)
        if t>x: h=pop((t-x)/.25); [put(c,stroke(np.array([(-190*h,-190*h*s),(190*h,190*h*s)]),46),mat(540,1220,1),'#D9483B',1.6,60+s,40) for s in (-1,1)]
def ask(c,t,k):
    u=t-sp(6); up=sm(clock.dur-t,0,.3); backdrop(c,'#5A3D8A'); put(c,ell(540,1180,620,620),I,'#6A4C9C',1.1,3,80); ring(c,540,1290,250,24); face(c,mat(540,1290,1),130,(.5*math.sin(u*3),-.4),1.2<u<1.3,'smile',ink='#F3E2C6')
    def b(c,x,y,s): bolt(c,x,y,s,k,(0,.3))
    def l(c,x,y,s): leaf(c,x,y,110*s,.3*math.sin(t*2),'#7DB35A',5)
    def m(c,x,y,s): moon(c,x,y,92*s,31); face(c,mat(x,y,1),92*s,(-.3,-.3),False,'smile',sd=33)
    for i,(w,x,y,f,s) in enumerate((('everyday',210,900,b,.36),('mystery',880,880,m,1.),('next',850,1640,l,1.))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; (f(c,x,y+14*math.sin(t*2.4+i*2),s*g) if g>.05 else None)
SHOTS=[hook,part,bead,angle,above,nopot,ask]
def SOUND():
    f=at('full')-.25; gr=at('ground')-.1; a=at('goes'); b=at('bounces')-.15; o=at('comes',0)-.1; ev=at('every')-.15; tg=at('Together')-.2
    h=[(.0,'swish',.5),(at('whole')-.1,'pop',.6),(f,'swish',.6),(gr,'thud',.6),(sp(2),'swish',.4),(a,'zap',.35),(b,'ding',.4),(o,'glass',.35),(at('42')-.1,'ding',.35)]+[(ev+.35+i*.09,'pop',.18) for i in range(13)]
    return h+[(tg,'swish',.6),(at('airplane')-.35,'plane',.5),(at('full',1)-.3,'swish',.5),(at('pot')-.15,'pop',.6),(at('gold')-.1,'stamp',.7)]+[(at(w)-.05,'pop',.55) for w in ('everyday','mystery','next')]
