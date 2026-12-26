"""020: the Greenland shark, older than a country."""
from ..kit import *
from ..props import *
EP={'voice': 'af_heart', 'speed': 1.1, 'mood': 'curious', 'seed': 420}
SAY=[('This shark was already swimming before the United States existed.', 0.3), ("It's a Greenland shark. The biggest one tested was about 392 years old, and at least 272.", 0.3), ('So how do you ask a shark its age? You look it in the eye.', 0.2), ('Some proteins in there formed before it was born. So scientists carbon date them.', 0.3), ("It's never in a hurry. It grows less than a centimeter a year, and tops out under 3 kilometers an hour.", 0.3), ('Females start having babies at around 150. So if your aunt asks, you have time.', 0.35), ('Which deep sea animal is next? Tell me in the comments.', 0.45)]
CAP="This shark|was already|*swimming|before|*the United States|existed|It's a|*Greenland shark|The biggest|one tested|was about|*392 years old=392 years old|and at least|*272|So how do you|ask a shark|*its age?|You look it|*in the eye|Some proteins|in there|formed|*before it was born|So scientists|*carbon date|them|It's never|*in a hurry|It grows|*less than|*a centimeter|a year|and tops out|under|*3 kilometers|*an hour|Females start|having babies|*at around 150|So if|*your aunt|asks|you have|*time|Which|*deep sea animal|is next?|Tell me|in the|*comments"
DARK=set()
WIPE={1:'#5A3F8E',2:'#1F4F6E',4:'#23707A',5:'#6B3F5E',6:'#16324F'}
S1,S2,S3='#7C8794','#616C7B','#A3ACB5'
BODY=[(-470,-10),(-330,-70),(-150,-128),(60,-150),(250,-132),(390,-84),(470,-20),(468,34),(400,80),(250,112),(40,120),(-170,92),(-340,48),(-460,26)]
def shark(c,x,y,s,k,t=0.,look=(0,0),shut=False,rot=0,sd=0,mouth='flat',tail=None,pal=None,flip=1,front=None):
    """a Greenland shark, facing right: long, blunt and unhurried"""
    a,b,h=pal or (S1,S2,S3); j=np.random.default_rng(k*5+sd); M=mat(x+j.normal(0,.7),y+j.normal(0,.7),s,rot,0,0,flip); w=.16*math.sin(t*2.2) if tail is None else tail
    T=mat(0,0,1,w,-440,8); T.postConcat(M); put(c,spline([(-420,-20),(-520,-90),(-640,-230),(-690,-240),(-640,-80),(-600,10),(-650,130),(-610,140),(-500,60),(-420,36)],n=6),T,b,1.3,1+sd,26)
    put(c,np.array([(-20,96),(90,96),(40,214),(-30,236)],float),M,b,1.,2+sd,26); put(c,np.array([(-330,40),(-250,60),(-300,130),(-346,120)],float),M,b,.9,3+sd,24)
    put(c,np.array([(-120,-118),(10,-140),(-60,-214),(-104,-206)],float),M,b,.9,4+sd,26); put(c,np.array([(-350,-60),(-270,-88),(-312,-140),(-346,-130)],float),M,b,.9,5+sd,22)
    put(c,spline(BODY),M,a,2,6+sd,28); put(c,spline([(-430,24),(-170,60),(60,70),(300,62),(440,46),(396,82),(250,110),(40,118),(-170,90)]),M,h,.5,7+sd,28)
    r=np.random.default_rng(5)
    for i in range(16): put(c,ell(r.uniform(-330,280),r.uniform(-90,30),r.uniform(8,22),r.uniform(6,13)),M,[b,h][i%2],.2,8+i,9)
    for i in range(5): put(c,stroke(spline([(196-i*20,-46),(186-i*20,-6),(192-i*20,34)],False),8),M,'#3E4753',.2,30+i,14)
    if front: front(c,M)
    F=mat(0,0,1,.12*math.sin(t*2.2+1),130,70); F.postConcat(M); put(c,spline([(90,50),(196,54),(150,190),(70,270),(40,262),(60,150)],n=6),F,b,1.3,36+sd,24)
    eye(c,M,352,-40,30,look,shut,40+sd)
    m={'flat':[(330,52),(396,46),(446,28)],'smile':[(310,34),(376,62),(446,26)],'o':None}[mouth]
    if m: put(c,stroke(spline(m,False),10),M,'#2E3540',.2,44+sd,16)
    else: put(c,ell(410,44,26,22),M,'#2E3540',.3,44+sd,9)
    return M
def sea(c,t,k,top='#23707A',mid='#1F5F70',low='#184A60',n=26,sd=3):
    backdrop(c,top)
    for i,(y,col) in enumerate(((760,mid),(1240,low))): x=np.linspace(-240,1320,40); q=np.stack([x,y+26*np.sin(x/170+i*2+t*.5)],1); piece(c,path(np.vstack([q,[(1320,2300),(-240,2300)]])),col,1.,edge=False)
    r=np.random.default_rng(sd)
    for i in range(n): x,y,q=r.uniform(0,1080),r.uniform(560,1900),r.uniform(4,9); put(c,ell((x+20*math.sin(t+i))%1080,(y+t*34)%1360+560,q,q),I,'#A9D3DA',.4,i,6)
def fish(c,x,y,s,col,sd,flip=1): M=mat(x,y,s,0,0,0,flip); put(c,np.array([(-60,0),(-112,-42),(-100,0),(-112,42)],float),M,col,.8,sd,20); put(c,spline([(-70,0),(-20,-42),(50,-34),(84,0),(50,34),(-20,42)]),M,col,1.2,sd+1,16); put(c,ell(48,-8,12,12),M,'#F8EEDC',.3,sd+2,7); put(c,ell(51,-8,6,7),M,'#1B110E',.1,sd+3,5)
def hook(c,t,k):
    un=at('United')-.1; cam(c,1.0+.05*sm(t,0,4),540,1000); sea(c,t,k); g=sm(t,-.6,3.2); shark(c,lerp(300,560,g),1130+12*math.sin(t*1.6),1.0,k,t,look=(.3,.1) if t<un else (.3,.9),shut=1.7<t<1.82,mouth='flat' if t<un else 'smile')
    fish(c,900-t*160,860,.8,'#F2A33A',60,-1); fish(c,1080-t*160,920,.6,'#EE7B3A',66,-1)
    if t>un:                                           # the newcomer
        g=pop((t-un)/.35); y=lerp(2100,1640,g); M=mat(560,y,1.25,-.03+.02*math.sin(t*5)); put(c,stroke(np.array([(-250,-160),(-250,420)],float),20),M,'#C99A5B',1.4,3,60)
        for i in range(7): h=300/7; put(c,np.array([(-240,-150+i*h),(240,-154+i*h),(240,-150+(i+1)*h),(-240,-146+(i+1)*h)],float),M,['#C8322F','#F7F1E3'][i%2],.6,i+4,60)
        put(c,np.array([(-240,-150),(-10,-152),(-10,22),(-240,24)],float),M,'#2F4A8A',.7,14,50)
        for i in range(6): put(c,star(-200+(i%3)*76,-104+(i//3)*80,24,5,.42)+[0,0],M,'#FFFFFF',.4,15+i,10)
        put(c,np.array([(-60,60),(236,54),(242,186),(-54,190)],float),M,'#FFD23F',1.6,30,50); c.save(); c.concat(M); text(c,'1776',92,166,116,'#2F4A8A',k,6); c.restore()
def age(c,t,k):
    a=at('and')-.15; backdrop(c,'#5A3F8E'); put(c,ell(540,1150,640,640),I,'#6A4DA0',1.1,3,80); y=at('392')-.05
    if t<a:                                            # that is a lot of candles
        sea_=0; shark(c,470,1010,.86,k,t,look=(.4,.8),mouth='smile' if t>y else 'flat',shut=6.2<t<6.3); ground(c,k,1720,[(0,'#3F2A6B',7)],9)
        for i,(yy,w,col) in enumerate(((1700,400,'#F3E2C6'),(1590,330,'#E58AA0'))): put(c,np.array([(540-w,yy-110),(540+w,yy-116),(540+w-6,yy+16),(540-w+6,yy+18)],float),I,col,2,i+3,60); x=np.linspace(540-w,540+w,40); q=np.stack([x,yy-70+16*np.sin(x/22)],1); put(c,np.vstack([[(540-w,yy-118)],q,[(540+w,yy-122)]]),I,['#E9A9B6','#FFF6E4'][i],.8,i+6,14)
        n=int(clamp((t-sp(1)-.2)/3.2)*40)
        for i in range(n):
            x=232+(i%20)*32.4 if i<20 else 160+(i-20)*40; y0=1480 if i<20 else 1586; 
            if i>=20 and 200<x<880: continue
            put(c,stroke(np.array([(x,y0-70),(x,y0)],float),13),I,['#7FC4E8','#FFD23F','#8FC77A','#D9483B'][i%4],.7,i,30); f=1+.25*math.sin(t*20+i*2); put(c,xf(spline([(0,-1.6),(.6,-.3),(.5,.7),(0,1),(-.5,.7),(-.6,-.3)],n=5)*13,1,f,to=(x,y0-88)),I,'#FFD23F',.5,i+1,8)
        tag(c,'392 YEARS',t,y,a,540,1830,(540,1700),'#FFD23F','#6B2417',k,-2,92)
    else:                                              # the careful number still wins
        u=t-a; L=at('272')-.1; g=sm(t,a,a+.6); g2=sm(t,a+.25,a+.8); ground(c,k,1700,[(0,'#3F2A6B',7)],9); h=2.6
        put(c,np.array([(190,1720),(194,1720-272*h*g),(450,1712-272*h*g),(454,1720)],float),I,'#7C8794',2,3,60); put(c,np.array([(630,1720),(634,1720-250*h*g2),(886,1714-250*h*g2),(890,1720)],float),I,'#C8322F',2,4,60)
        shark(c,330,1720-272*h*g-84,.42,k,t,look=(.6,.6),mouth='smile'); 
        if t>L: q=pop((t-L)/.25); text(c,'272',322,1500,150*q+1,'#FFF6E4',k,4)
        if g2>.7: q=pop((g2-.7)/.3); text(c,'250',760,1500,150*q+1,'#FFF6E4',k,5); text(c,'USA',760,1635,96*q+1,'#FFF6E4',k,3)
        if g>.7: q=pop((g-.7)/.3); text(c,'SHARK',322,1635,84*q+1,'#FFF6E4',k,5)
def askage(c,t,k):
    e=at('look')-.1; z=sm(t,e,e+1.0); y=1150; ex,ey=430+352*.95,y-40*.95; cam(c,lerp(1.,3.1,z*z),lerp(540,ex,z),lerp(960,ey,z)); sea(c,t,k,'#1F4F6E','#1B4460','#163852'); shark(c,430,y,.95,k,t,look=(-.1,.8) if t<e else (.2,0),mouth='flat',shut=sp(2)+.9<t<sp(2)+1.0)
    m=1-sm(t,e,e+.3)
    if m>0:                                            # a reporter asks
        M=mat(880,1610+(1-m)*400,1.,-.35); put(c,np.array([(-30,-40),(30,-40),(24,300),(-24,300)],float),M,'#3B4754',1.6,3,40); put(c,ell(0,-90,72,84),M,'#1D1A20',1.8,4,16); [put(c,stroke(np.array([(-60,-120+i*34),(60,-124+i*34)],float),6),M,'#5E6A78',.2,5+i,20) for i in range(3)]; put(c,np.array([(-52,-10),(52,-10),(46,40),(-46,40)],float),M,'#D9483B',.8,9,30)
        a_=at('age')-.05; g=pop((t-a_)/.25)
        if t>a_: text(c,'?',250,900,260*g*m+1,'#FFD23F',k,4)
def protein(c,t,k):
    b=at('born')-.75; d=at('carbon')-.1; u=t-sp(3); cam(c,1.0+.10*sm(u,0,4.5),540,1120); backdrop(c,'#1F4F6E'); cy=1170; put(c,ell(540,cy,500,490),I,'#616C7B',1.6,3,60); put(c,ell(540,cy,440,430),I,'#F3EBDA',1.2,4,50); put(c,ell(540,cy,330,325),I,'#3E6FA0',.9,5,40); put(c,ell(540,cy,240,236),I,'#16202E',.6,6,34)
    cols=['#CDE7EE','#A9D3DF','#85BDCF','#62A4BD']; n=4
    for i in range(n):                                 # the lens grew from the middle outwards
        R=212-i*48; g=pop((t-sp(3)-.1-i*.12)/.3) if t<sp(3)+2 else 1; put(c,ell(540,cy,R*g+1,R*g+1),I,cols[::-1][i],.7,10+i,22)
    if t>b:
        g=pop((t-b)/.3); f=1+.10*math.sin(t*7); put(c,star(540,cy,130*g*f,12,.72),I,'#FFD23F',1.,20,20); shark(c,548,cy+2,.105*g+.01,k,t,look=(.2,0),mouth='smile',sd=9)
    tag(c,'BEFORE BIRTH',t,b+.1,d,540,1690,(540,cy+60),'#FFD23F','#6B2417',k,-2,76)
    if t>d:
        g=pop((t-d)/.3); M=mat(760,1470,g,.70); put(c,np.array([(150,-34),(460,-40),(460,40),(150,34)],float),M,'#8E4A2E',2.2,30,50); H_=mat(760,1470,g); put(c,stroke(np.vstack([ell(0,0,170,170),ell(0,0,170,170)[:2]]),40),H_,'#E9C46A',2.2,31,24)
        text(c,'C',760,1520,190*g,'#FFFFFF',k,4)
def slow(c,t,k):
    g=at('grows')-.15; s=at('tops')-.25; u=t-sp(4); sea(c,t,k); x=lerp(420,520,u/6)
    if t<g:
        for i in range(5): q=(u*1.5-i*.16)*1500; fish(c,q-200,780+i*150+30*math.sin(i*3),.8,['#F2A33A','#EE7B3A','#FFD23F'][i%3],60+i*4)
    shark(c,x,1180,.92,k,t*.7,look=(.5,-.2) if t<g else (-.4,.6) if t<s else (.5,0),shut=(1.0<u<1.35),mouth='flat')
    if g<t<s:                                          # one year of growing
        q=pop((t-g)/.3); M=mat(540,1590,q); put(c,np.array([(-420,-64),(420,-70),(420,66),(-420,70)],float),M,'#FFD23F',2,5,70); [put(c,stroke(np.array([(-396+i*39.6,-64),(-396+i*39.6,-64+(58 if i%5==0 else 32))],float),7),M,'#6B2417',.1,i,20) for i in range(21)]
        l=at('less')-.05
        if t>l: w=33*sm(t,l,l+.4); put(c,np.array([(-396,-104),(-396+w,-104),(-396+w,-64),(-396,-64)],float),M,'#D9483B',1.,9,20); q=pop((t-l-.2)/.25) if t>l+.2 else 0; (text(c,'1 YEAR',290,1450,88*q,'#FFF6E4',k,5) if q>.05 else None)
    if t>s:
        q=pop((t-s)/.3); M=mat(800,1540,q,.03*math.sin(t*3)); put(c,stroke(np.array([(0,120),(0,560)],float),26),M,'#8C8375',1.4,3,60); put(c,ell(0,0,170,170),M,'#D9342B',2,4,24); put(c,ell(0,0,128,128),M,'#FFF6E4',.6,5,22); c.save(); c.concat(M); text(c,'3',0,30,170,'#1D1A20',k,3); text(c,'KM/H',0,88,52,'#1D1A20',k,4); c.restore()
        fish(c,(u-4.2)*900-100,860,.9,'#F2A33A',70)
def person(c,x,y,s,k,look=(0,0),shut=False,mouth='smile',sd=0):
    """an aunt: bun, glasses, questions"""
    j=np.random.default_rng(k+sd); M=mat(x+j.normal(0,.6),y,s); put(c,spline([(-190,520),(-170,190),(-90,90),(90,90),(170,190),(190,520)],n=8),M,'#2E9C8F',2,1+sd,40); [put(c,ell(-110+i*55,250+60*(i%2),16,16),M,'#F3E2C6',.4,2+i,8) for i in range(5)]
    put(c,ell(0,-190,78,74),M,'#8C8375',1.4,8,16); put(c,ell(0,-20,150,158),M,'#8C8375',1.2,9,24); put(c,ell(0,10,122,132),M,'#E9B98C',1.4,10,22); put(c,spline([(-124,-10),(-90,-112),(0,-132),(90,-112),(124,-10),(60,-70),(-60,-66)]),M,'#A29A8C',.7,11,20)
    for sg in (-1,1): eye(c,M,sg*48,0,26,look,shut,12+sg*3); put(c,np.vstack([ell(sg*48,0,44,42),ell(sg*48,0,35,33)[::-1]]),M,'#7A2F4A',.8,18+sg,12)
    put(c,ell(0,82,22,18) if mouth=='o' else stroke(spline([(-40,66),(0,90),(40,66)],False),10),M,'#7A2F2F',.3,22,10); [put(c,ell(sg*84,50,20,13),M,'#E58A7C',.2,24+sg,8) for sg in (-1,1)]; return M
def babies(c,t,k):
    a=at('aunt')-.35; f=at('150')-.05; tm=at('time')-.05; ab=at('asks')-.05
    if t<a:
        u=t-sp(5); sea(c,t,k,'#6B3F5E','#5E3654','#4F2C49'); shark(c,430,1020,.9,k,t,look=(.0,.9),mouth='smile',shut=1.2<u<1.3); b=at('babies')-.1
        for i in range(4):
            if t>b+i*.12: g=pop((t-b-i*.12)/.3); shark(c,250+i*215,1420+40*math.sin(t*2.4+i*1.5)+(i%2)*90,.27*g,k,t*2.4+i,look=(.3,-.7),mouth='smile',sd=i,pal=('#94A0AD','#76828F','#BCC4CC'))
        tag(c,'AGE 150',t,f,a,760,1700,(560,1110),'#FFD23F','#6B2417',k,3,100)
    else:
        backdrop(c,'#B5523C'); put(c,ell(540,1200,640,640),I,'#C4654A',1.1,3,80); ground(c,k,1700,[(0,'#7A3B30',7)],9); g=sm(t,a,a+.35); person(c,lerp(-300,300,g),1210,1.05,k,look=(.8,-.1),mouth='o' if ab<t<ab+.7 else 'smile',shut=t>tm and t<tm+.12)
        M=mat(lerp(1500,790,g),1330,.62); shark(c,lerp(1500,800,g),1330,.60,k,t,look=(.9,-.3),mouth='smile' if t>tm else 'flat',flip=-1,shut=t>tm+.25 and t<tm+.55)
        if t>ab: q=pop((t-ab)/.25)*sm(tm+.1-t,0,.12); (text(c,'?',560,870,240*q,'#FFF6E4',k,3) if q>.05 else None)
        if t>tm: q=pop((t-tm)/.25); M=mat(800,940,q); put(c,ell(0,0,130,130),M,'#FFF6E4',1.8,5,22); put(c,stroke(np.array([(0,0),(0,-84)],float),14),M,'#1D1A20',.5,6,20); put(c,stroke(np.array([(0,0),(math.cos(t*6)*62,math.sin(t*6)*62)]),12),M,'#D9483B',.6,7,20); put(c,ell(0,0,14,14),M,'#1D1A20',.4,8,8)
def angler(c,M,t):
    put(c,np.array([(-150,0),(-236,-70),(-216,0),(-236,70)],float),M,'#5B4A86',1,3,26); put(c,spline([(-170,0),(-90,-120),(60,-130),(160,-40),(150,60),(60,130),(-90,110)]),M,'#7A66AA',1.8,4,24); put(c,np.array([(20,30),(168,-4),(160,70),(60,112)],float),M,'#1D1A20',.4,5,24)
    for i in range(5): put(c,np.array([(34+i*27,30-i*7),(56+i*27,24-i*7),(48+i*26,62-i*6)],float),M,'#FFF6E4',.5,6+i,14)
    put(c,stroke(spline([(40,-124),(80,-220),(170,-230),(196,-170)],False),9),M,'#5B4A86',.9,12,18); put(c,ell(198,-150,30+3*math.sin(t*6),30),M,'#FFE27A',1.2,13,9); eye(c,M,60,-50,30,(.6,-.4),False,14)
def jelly(c,M,t):
    for i in range(5): put(c,stroke(spline([(-70+i*35,20),(-84+i*36+16*math.sin(t*4+i),100),(-60+i*34-14*math.sin(t*4+i),180),(-76+i*36+12*math.sin(t*4+i),250)],False),14),M,'#E58AA0',.8,i+3,20)
    put(c,spline([(-120,30),(-112,-60),(-50,-120),(50,-120),(112,-60),(120,30),(60,16),(0,34),(-60,16)]),M,'#F0A6B8',1.7,9,20); eye(c,M,-34,-36,20,(0,.2),False,10); eye(c,M,34,-36,20,(0,.2),False,14)
def squid(c,M,t):
    for i in range(6): put(c,stroke(spline([(-60+i*24,60),(-78+i*32+12*math.sin(t*4+i),150),(-66+i*28,220)],False),[18,7]),M,'#D9573F',.9,i+3,20)
    put(c,spline([(0,-220),(80,-90),(74,60),(0,90),(-74,60),(-80,-90)]),M,'#E8703A',1.7,10,22); put(c,np.array([(0,-240),(120,-130),(0,-110),(-120,-130)],float),M,'#D9573F',1.,11,26); eye(c,M,-34,20,24,(0,-.4),False,12); eye(c,M,34,20,24,(0,-.4),False,16)
def ask(c,t,k):
    u=t-sp(6); up=sm(clock.dur-t,0,.3); sea(c,t,k,'#16324F','#132B46','#0F223A'); shark(c,480,1240,.66,k,t,look=(.4*math.sin(u*3),-.7),mouth='smile',shut=1.7<u<1.8)
    for i,(w,x,y,f,z) in enumerate((('deep',250,880,angler,.85),('animal',850,850,jelly,.85),('next',700,1590,squid,.8))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; M=mat(x,y+16*math.sin(t*2.4+i*2),max(.01,g*z),.06*math.sin(t*2+i)); f(c,M,t)
SHOTS=[hook,age,askage,protein,slow,babies,ask]
def SOUND():
    un=at('United')-.1; a=at('and')-.15; e=at('look')-.1; b=at('born')-.75; d=at('carbon')-.1; g=at('grows')-.15; s=at('tops')-.25
    h=[(0,'bubbles',.5),(un,'swish',.7),(un+.2,'thud',.6)]+[(sp(1)+.3+i*.28,'tick',.35) for i in range(11)]+[(at('392')-.05,'pop',.5),(a,'ratchet',.4),(at('272')-.1,'stamp',.7),(at('age')-.05,'pop',.5),(e,'swish',.6)]
    h+=[(sp(3)+.1+i*.12,'pop',.35) for i in range(4)]+[(b,'ding',.35),(d,'clink',.5),(sp(4),'swish',.6),(sp(4)+.35,'swish',.5),(g,'pop',.5),(at('less'),'tick',.6),(s,'thud',.6)]
    h+=[(at('babies')-.1+i*.12,'pop',.4) for i in range(4)]+[(at('150')-.05,'pop',.5),(at('aunt')-.35,'swish',.7),(at('asks')-.05,'pop',.5)]+[(at('time')-.05+i*.25,'tick',.6) for i in range(3)]
    return h+[(at(w)-.05,'pop',.55) for w in ('deep','animal','next')]
