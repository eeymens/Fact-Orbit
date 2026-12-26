"""012: two meters of DNA in a cell."""
from ..kit import *
from ..props import *
EP={'voice': 'af_bella', 'speed': 1.1, 'mood': 'tense', 'seed': 512}
SAY=[('Something two meters long is hiding in almost every cell of your body.', 0.28), ("Relax. It's your DNA.", 0.28), ("It's all packed into the nucleus. And that's only about 6 thousandths of a millimeter wide.", 0.28), ("That's like stuffing 40 kilometers of very thin thread into a tennis ball.", 0.28), ('The trick? Your DNA wraps around proteins called histones, like thread on tiny spools. Then it packs tighter. And tighter.', 0.28), ("And you still can't fold a fitted sheet.", 0.28), ('Which body part is next? Tell me in the comments.', 0.45)]
CAP="Something|*two meters long|is hiding|in almost|*every cell|of your body|*Relax|It's|*your DNA|It's all packed|into|*the nucleus|And that's only|about|*6 thousandths|of a millimeter|*wide|That's like|stuffing|*40 kilometers|of very|*thin thread|into|*a tennis ball|*The trick?|Your DNA|wraps around|proteins called|*histones|like thread|on tiny|*spools|Then it packs|*tighter|And|*tighter|And you still|*can't fold|*a fitted sheet|Which|*body part|is next?|Tell me|in the|*comments"
DARK={3,5}
WIPE={1:'#2E6F6A',2:'#5A2E6B',3:'#BFE3EE',4:'#1F4E6E',5:'#F2D9A0',6:'#3F2A6B'}
from .e003 import heart
BP=['#D9483B','#FFD23F','#57B85A','#7FC4E8']
def cellbg(c,k,col='#7A3B5A',in_='#F0A6B8'): backdrop(c,col)
def helix(c,x0,y0,x1,y1,w,ph,n=22,sd=0,cols=('#E88AA8','#8FC4EE'),lw=26):
    """a strand of DNA between two points"""
    a=np.array([x0,y0],float); b=np.array([x1,y1],float); L=math.hypot(*(b-a)); d=(b-a)/L; m=np.array([-d[1],d[0]]); s=np.linspace(0,1,n*2); T=s*L/(w*2.1)+ph; A=a+s[:,None]*(b-a)+m*np.sin(T)[:,None]*w; B=a+s[:,None]*(b-a)-m*np.sin(T)[:,None]*w
    for i in range(1,len(s)-1,2):
        if abs(math.sin(T[i]))>.25: mid=(A[i]+B[i])/2; put(c,stroke(np.array([A[i],mid]),lw*.5),I,BP[i%4],.5,sd+i,40); put(c,stroke(np.array([mid,B[i]]),lw*.5),I,BP[(i+2)%4],.5,sd+i+50,40)
    put(c,stroke(A,lw),I,cols[0],1.2,sd+120,40); put(c,stroke(B,lw),I,cols[1],1.2,sd+121,40)
def snake(c,q,col,w,sd,look=(.4,0),mouth='smile'): put(c,stroke(q,w),I,col,1.6,sd,40); put(c,ell(*q[-1],w*.85,w*.8),I,col,1.4,sd+1,12); face(c,mat(*q[-1],1),w*1.0,look,False,mouth,sd=sd+2,size=.2)
def hook(c,t,k):
    e=at('every')-.3; g=sm(t,e,e+.6); backdrop(c,'#7A3B5A'); cam(c,lerp(1,.62,g),540,lerp(1180,760,g))
    P=[(540,1200)]+[(540+math.cos(a)*860,1200+math.sin(a)*860) for a in (-.38,.55,1.57,2.6,3.52)]
    for i,(x,y) in enumerate(P if g>0 else P[:1]):
        r=np.random.default_rng(i); a=np.linspace(0,math.tau,12,endpoint=False); put(c,spline(np.stack([x+np.cos(a)*420*(1+.05*np.sin(a*3+i+t*1.5)),y+np.sin(a)*430*(1+.05*np.cos(a*2+i+t*1.3))],1),n=5),I,'#F0A6B8',2.2,20+i,60); put(c,ell(x+10,y+10,250,250),I,'#C96A8E',.8,30+i,26)
        s=np.linspace(0,1,40); L=min(1,.25+t/2.4) if i==0 else 1; th=s*L*13+t*1.6+i; R=60+130*s*L+14*np.sin(s*16+t*3); q=np.stack([x+10+np.cos(th)*R,y+10+np.sin(th)*R],1); snake(c,q,'#8E5BB5',34,40+i*6,(.5*math.cos(t*3),.3),'grin')
    if t<e: (tag(c,'2 METERS',t,at('two')-.1,e,540,1720,(540,1500),'#FFD23F','#6B2417',k,-3,110))
def relax(c,t,k):
    d=at('DNA')-.3; backdrop(c,'#2E6F6A'); put(c,ell(540,1190,620,620),I,'#3A807A',1.1,3,80); helix(c,540,700,540,1760,150,t*2,16,20); g=pop((t-d)/.25) if t>d else 0; sg=1
    put(c,ell(540,1210,150,140),I,'#8E5BB5',2,200,20); face(c,mat(540,1210,1),150,(0,-.1),t<d,'grin' if t>d else 'smile',sd=201)
    if g>.05: M=mat(540,1480,g,-.03); put(c,np.array([(-230,-84),(226,-88),(232,80),(-228,84)],float),M,'#FFF6E4',2,210,60); c.save(); c.concat(M); text(c,'HI, I AM YOU',0,28,72,'#D9483B',k,5); c.restore()
def nucleus(c,t,k):
    p=at('packed')-.1; n=at('nucleus')-.2; o=at('only')-.1; six=at('6')-.1; backdrop(c,'#5A2E6B'); q=sm(t,p,n+.3); a=np.linspace(0,math.tau,12,endpoint=False); put(c,spline(np.stack([540+np.cos(a)*470*(1+.03*np.sin(a*3+t)),1180+np.sin(a)*480*(1+.03*np.cos(a*2+t))],1),n=5),I,'#F0A6B8',2.2,20,60); put(c,ell(540,1190,250,250),I,'#C96A8E',1.4,30,26)
    s=np.linspace(0,1,70); th=s*34; R=30+175*np.sqrt(s)*(.9+.1*np.sin(s*50)); cq=np.stack([540+np.cos(th)*R,1190+np.sin(th)*R],1); st=np.stack([-300+1700*s,760+60*np.sin(s*20+t*4)],1); w=np.clip(q*1.7-(1-s)*.7,0,1)[:,None]; put(c,stroke(st*(1-w)+cq*w,22),I,'#8E5BB5',1.2,40,30)
    if t>n+.3: face(c,mat(540,1190,1),170,(0,0),False,'flat' if t<six else 'o',sd=60)
    if t>o: h=sm(t,o,o+.3); put(c,stroke(np.array([(540-250*h,1490),(540+250*h,1490)]),14),I,'#FFD23F',1,70,60); [put(c,stroke(np.array([(540+sg*250*h,1460),(540+sg*250*h,1520)]),14),I,'#FFD23F',1,71+sg,20) for sg in (-1,1)]
    if t>six: tag(c,'0.006 MM',t,six,sp(3),540,1660,(540,1500),'#FFD23F','#6B2417',k,-2,120)
def tennis(c,x,y,r,k,look=(0,0),mouth='smile',sd=0,open_=0.): 
    put(c,ell(x,y,r,r),I,'#CBE04A',2.4,sd,r*.14)
    for sg in (-1,1): a=np.linspace(-.95,.95,16); put(c,stroke(np.stack([x+sg*(r*1.42-np.cos(a)*r*.86),y+np.sin(a)*r*.86],1),r*.08),I,'#FFFFFF',.4,sd+1+sg,30)
    face(c,mat(x,y,1),r*.9,look,False,mouth,sd=sd+5)
def ball(c,t,k):
    s=at('stuffing')-.1; f=at('40')-.1; b=at('tennis')-.3; backdrop(c,'#BFE3EE'); put(c,ell(540,1180,640,640),I,'#D3EDF4',1.1,3,80); ground(c,k,1740,[(0,'#7DB35A',7)],9); v=sm(t,s,sp(4)-.2); r=np.random.default_rng(3); X,Y=430,1430; tennis(c,X,Y,290*(1+.03*math.sin(t*9)),k,(.5,-.5),'o',60)
    q=np.linspace(0,1,60); L=np.stack([X+60+q*420+90*np.sin(q*14-t*9)*q,Y-70-q*640+60*np.cos(q*11-t*7)*q],1); put(c,stroke(L,13),I,'#D9483B',1,80,30); sx,sy=L[-1]; sx,sy=880,760; put(c,np.array([(sx-120,sy-120),(sx+120,sy-124),(sx+120,sy-84),(sx-120,sy-80)],float),I,'#C99A5B',2,90,40); put(c,np.array([(sx-120,sy+84),(sx+120,sy+80),(sx+120,sy+120),(sx-120,sy+124)],float),I,'#C99A5B',2,91,40); w=lerp(104,40,v); put(c,np.array([(sx-w,sy-82),(sx+w,sy-82),(sx+w,sy+82),(sx-w,sy+82)],float),I,'#D9483B',1.4,92,30); [put(c,stroke(np.array([(sx-w,sy-60+i*30),(sx+w,sy-54+i*30)]),5),I,'#B0352B',.1,93+i,30) for i in range(5)]
    if t>f: v2=int(40*sm(t,f,f+.6)); M=mat(720,1690,pop((t-f)/.25)+.01,-.03); put(c,np.array([(-230,-84),(226,-88),(232,80),(-228,84)],float),M,'#FFD23F',2,130,60); c.save(); c.concat(M); text(c,f'{v2} KM',0,46,130,'#6B2417',k,5); c.restore()
def spool(c,x,y,r,t,k,g=1.,sd=0,fc=True): 
    [put(c,ell(x+dx*g,y+dy*g,r*.56*g,r*.56*g),I,col,1.4,sd+i,16) for i,(dx,dy,col) in enumerate(((-r*.4,-r*.4,'#F2A93A'),(r*.4,-r*.4,'#EE7B3A'),(-r*.4,r*.4,'#EE7B3A'),(r*.4,r*.4,'#F2A93A')))]; (face(c,mat(x,y,1),r*1.0,(0,0),False,'smile',sd=sd+5) if fc else None)
def trick(c,t,k):
    w=at('wraps')-.2; h=at('histones')-.15; s=at('spools')-.2; a=at('tighter')-.2; b=at('tighter',1)-.2; backdrop(c,'#1F4E6E'); put(c,ell(540,1190,620,620),I,'#2A5E80',1.1,3,80)
    if t<w-.1: helix(c,-60,1500,1140,880,120,t*2,20,20); return
    if t<s:                                                   # one spool, thread going round it twice
        u=sm(t,w,w+1.4); spool(c,540,1180,230,t,k,pop(clamp((t-w+.1)/.25)),60,t>h); q=np.linspace(0,1,80); th=math.pi+q*u*math.tau*1.8; R=330+26*np.sin(q*70); L=np.stack([540+np.cos(th)*R,1180+np.sin(th)*R*.92+q*40],1); put(c,stroke(np.vstack([[(-60,1160),(100,1168)],L]),40),I,'#8E5BB5',1.8,80,30); (tag(c,'HISTONES',t,h,s,540,1690,(540,1400),'#FFD23F','#6B2417',k,-2,110) if t>h else None); return
    p1=sm(t,a,a+.4); p2=sm(t,b,b+.4); n=9; S=lerp(1,.62,p1)*lerp(1,.62,p2); P=[]
    for i in range(n): r0,cc=i//3,i%3; x=(cc-1)*300*(1 if r0%2==0 else -1); P.append((540+x*S,1190+(r0-1)*300*S))
    P=np.array(P); put(c,stroke(spline(np.vstack([[(-120,P[0][1])],P,[(1200,P[-1][1])]]),False,6),30),I,'#8E5BB5',1,20,30)
    for i,(x,y) in enumerate(P): jj=8*math.sin(t*40+i)*(1-abs(2*p2-1))*(0<p2<1); spool(c,x+jj,y,94*lerp(1,.86,p1)*lerp(1,.86,p2),t,k,pop(clamp((t-s-i*.03)/.2))+.01,60+i*8,i%2==0); put(c,stroke(np.vstack([ell(x+jj,y,112*lerp(1,.8,p1)*lerp(1,.8,p2),104*lerp(1,.8,p1)*lerp(1,.8,p2))]),20),I,'#8E5BB5',1,150+i,30)
    if t>a: [put(c,np.array([(-20,-60),(20,-60),(20,10),(56,10),(0,70),(-56,10),(-20,10)],float),mat(540+math.cos(q)*lerp(520,430,p2),1190+math.sin(q)*lerp(560,470,p2),1.1,q+math.pi/2),'#FFD23F',1.4,180+i,30) for i,q in enumerate(np.linspace(0,math.tau,4,endpoint=False)+math.pi/4)]
def sheet(c,t,k):
    f=at('fold')-.2; u=t-sp(5); backdrop(c,'#F2D9A0'); put(c,ell(540,1180,640,640),I,'#F7E4B6',1.1,3,80); a=np.linspace(0,math.tau,16,endpoint=False); r=np.random.default_rng(int(t*5)); R=310+60*np.sin(a*4+t*6)+r.uniform(-26,26,16); put(c,spline(np.stack([540+np.cos(a)*R*1.15,1330+np.sin(a)*R*.86],1),n=4),I,'#FFFBF0',2.6,20,40)
    for i in range(6): q=a[i*2]+.3; put(c,stroke(spline([(540+math.cos(q)*60,1330+math.sin(q)*50),(540+math.cos(q+.3)*170,1330+math.sin(q+.3)*130),(540+math.cos(q)*290,1330+math.sin(q)*210)],False),10),I,'#D8CDB4',.2,30+i,40)
    face(c,mat(540,1330,1),260,(.5*math.sin(t*8),.2),False,'grin',sd=50)
    for sg in (-1,1): x=540+sg*(390+20*math.sin(t*12)); put(c,stroke(np.array([(x+sg*260,1700),(x,1400)],float),66),I,'#2E9C8F',1.8,60+sg,40); put(c,ell(x-sg*10,1384,60,56),I,'#D79A72',1.8,63+sg,14)
    if t>f: q=pop((t-f)/.25); text(c,'?!',850,900,220*q+.1,'#D9483B',k,5)
def ask(c,t,k):
    u=t-sp(6); up=sm(clock.dur-t,0,.3); backdrop(c,'#3F2A6B'); put(c,ell(540,1180,620,620),I,'#4F3A7B',1.1,3,80); helix(c,170,1500,910,1160,90,t*2,14,20,lw=20); put(c,ell(540,1330,150,140),I,'#8E5BB5',2,200,20); face(c,mat(540,1330,1),150,(.5*math.sin(u*3),-.4),1.2<u<1.3,'smile',sd=201)
    def a(c,x,y,g): heart(c,x,y,100*g,t,k)
    def b(c,x,y,g): M=mat(x,y,g); put(c,spline([(-120,30),(-110,-50),(-50,-94),(20,-100),(90,-70),(122,0),(100,60),(30,70),(20,104),(-20,104),(-40,70)]),M,'#F0A6B8',1.8,70,24); [put(c,stroke(spline(np.array(q,float),False),10),M,'#D0728E',.2,71+i,20) for i,q in enumerate(([(-80,-40),(-40,-60),(-20,-30)],[(10,-70),(40,-50),(80,-50)],[(-70,30),(-30,40),(0,20)]))]; face(c,M,130,(-.3,.3),False,'smile',sd=76)
    def d(c,x,y,g): M=mat(x,y,g,.5); put(c,stroke(np.array([(0,-90),(0,90)],float),50),M,'#FFF6E4',1.8,80,30); [put(c,ell(sg*30,yy,38,36),M,'#FFF6E4',1.4,81+i,12) for i,(sg,yy) in enumerate(((-1,-104),(1,-104),(-1,104),(1,104)))]; face(c,mat(x,y,1),90*g,(-.3,-.3),False,'smile',sd=86)
    for i,(w,x,y,f) in enumerate((('Which',230,900,a),('part',860,890,b),('next',850,1680,d))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; (f(c,x,y+14*math.sin(t*2.4+i*2),g) if g>.05 else None)
SHOTS=[hook,relax,nucleus,ball,trick,sheet,ask]
def SOUND():
    a=at('tighter')-.2; b=at('tighter',1)-.2; w=at('wraps')-.2
    return [(.05,'squish',.5),(1.4,'squish',.4),(at('two')-.1,'stamp',.5),(at('every')-.3,'swish',.5),(sp(1)+.05,'pop',.6),(at('DNA')-.3,'ding',.45),(at('packed')-.1,'swish',.5),(at('nucleus'),'squish',.5),(at('6')-.1,'ding',.3),(at('stuffing')-.1,'ratchet',.5),(at('40')-.1,'stamp',.5),(at('tennis')-.2,'thud',.5),(w,'pop',.5),(w+.2,'swish',.4),(at('histones')-.15,'stamp',.5),(at('spools')-.2,'pop',.6),(a,'squish',.6),(b,'squish',.7),(sp(5)+.1,'paper',.8),(sp(5)+.8,'paper',.7),(at('fold')-.2,'pop',.5)]+[(at(q)-.05,'pop',.55) for q in ('Which','part','next')]
