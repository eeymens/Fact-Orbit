"""027: Saturn is losing its rings."""
from ..kit import *
from ..props import *
EP={'voice':'am_michael','speed':1.10,'mood':'wonder','seed':344}
SAY=[("Saturn is losing its rings.",.3),("They look solid. But they're mostly chunks of water ice.",.15),("Some are like dust. Some are like boulders.",.3),
("Saturn's gravity pulls that ice down, as ring rain.",.15),("It could fill an Olympic pool every half hour.",.3),
("At that rate, it's all gone in 300 million years. Maybe in less than 100.",.35),("And the rings may be new. When the first dinosaurs showed up, Saturn might not have had any.",.4),
("Which space story should I tell next? Ask me in the comments.",.45)]
CAP="Saturn|*is losing|*its rings|They look|*solid|But they're|mostly chunks|*of water ice|Some are|*like dust|Some are|*like boulders|Saturn's gravity|pulls that ice|down|*as ring rain|It could fill|*an Olympic pool|every|*half hour|At that rate|it's all gone in|*300 million|years|Maybe in less|than|*100=*100 million|And the rings|*may be new|When the first|*dinosaurs|showed up|Saturn might|not have|*had any|Which|*space story|should I tell|*next?|Ask me|in the|*comments"
DARK=set()
WIPE={1:'#4A3A78',3:'#C99A4E',4:'#3D8FB0',5:'#232B52',6:'#E8703A',7:'#4A3A78'}
BANDS=['#E9C583','#D9A95F','#F0D7A0','#CF9A52','#E5BE78','#D3A25A','#EBCB8E']
RINGS=[(1.28,1.52,'#A98F6B'),(1.54,1.92,'#E6D2A8'),(1.93,1.98,'#5A4A70'),(2.02,2.28,'#CDB68A')]
def space(c,k,sd=4,av=None,n=26,cols=('#1F2147','#292B5A','#333468')): backdrop(c,cols[0]); put(c,spline([(-100,300),(400,120),(900,420),(1200,900),(800,1300),(200,1000)]),I,cols[1],1.,sd,90); put(c,spline([(300,1200),(900,1000),(1250,1500),(900,2050),(200,1900)]),I,cols[2],1.,sd+1,90); stars(c,k,sd,n,1900,av)
def saturn(c,x,y,r,t,k,tilt=-.30,flat=.30,rings=1.,look=(0,0),shut=False,mouth='smile',fc=True,gone=0.,sd=0,drip=0.):
    """rings: how much of the way round they reach; gone: how far eaten away"""
    j=np.random.default_rng(k*3+sd); M=mat(x+j.normal(0,.7),y+j.normal(0,.7),1,tilt)
    def half(front):
        for i,(a,b,col) in enumerate(RINGS):
            g=clamp(gone*4-(3-i)*.8)
            if g>=1 or rings<=.02: continue
            n=60; th=np.linspace(0,math.pi,n) if front else np.linspace(math.pi,math.tau,n)
            if gone>0: 
                rs=np.random.default_rng(i*7+front); bits=[(u,rs.uniform(0,1)) for u in np.linspace(0,1,13)[:-1]]
            else: bits=[(0,1)]
            for u,h in bits:
                if gone>0 and h<g: continue
                m=th if gone==0 else th[int(u*n):int((u+1/12)*n)+2]
                if len(m)<2: continue
                s=rings; put(c,np.vstack([np.stack([np.cos(m)*r*b*s,np.sin(m)*r*b*flat*s],1),np.stack([np.cos(m)*r*a*s,np.sin(m)*r*a*flat*s],1)[::-1]]),M,col,1.3,i*5+front+sd,max(12,r*.10),uv=(i*90,front*60))
    half(False); put(c,ell(0,0,r,r*.95),M,BANDS[0],2,1+sd,r*.12); B=path(ell(0,0,r*.99,r*.94)); B.transform(M); c.save(); c.clipPath(B,True)
    for i in range(7):
        y0=-r+i*r*.30+ (i%2)*r*.04; h=r*.30; X=np.linspace(-r*1.05,r*1.05,16); q=np.vstack([np.stack([X,y0+flat*r*.32*(1-(X/r)**2)+r*.012*np.sin(X/r*9+i+t*.6)],1),np.stack([X,y0+h+flat*r*.32*(1-(X/r)**2)],1)[::-1]]); put(c,q,M,BANDS[i],.4,i+3+sd,max(14,r*.12),uv=(i*70,i*40))
    c.restore()
    if fc: face(c,mat(x,y,1,tilt*.35),r,look,shut,mouth,sd=60+sd,size=.17,gap=.28,y=-.16)
    half(True); return M
def onring(x,y,r,tilt,flat,R,a): X,Y=math.cos(a)*r*R,math.sin(a)*r*R*flat; return x+X*math.cos(tilt)-Y*math.sin(tilt),y+X*math.sin(tilt)+Y*math.cos(tilt)
def chunk(c,x,y,s,rot,sd,k=0,fc=False,look=(0,0),mouth='smile'):
    r=np.random.default_rng(sd); q=np.array([(math.cos(a)*s*r.uniform(.78,1.1),math.sin(a)*s*r.uniform(.78,1.1)) for a in np.linspace(0,math.tau,9)[:-1]]); M=mat(x,y,1,rot); put(c,q,M,'#CFE6F2',1.3 if s>14 else .8,sd,max(8,s*.5)); 
    if s>22: put(c,q*[.62,.55]+[-s*.14,-s*.18],M,'#FFFFFF',.4,sd+1,max(8,s*.4)); put(c,(q*.34)+[s*.34,s*.36],M,'#A9CCE0',.2,sd+2,max(7,s*.3))
    if fc: face(c,mat(x,y,1),s,look,False,mouth,sd=sd+30,size=.18)
def hook(c,t,k):
    l=at('losing')-.05; q=at('rings')-.05; space(c,k,4); cam(c,1.0+.05*sm(t,0,sp(1)),540,1150); sad=t>q; saturn(c,540,1160,225,t,k,look=(0,-.3) if t<l else (.8*math.sin(t*5),.5),mouth='smile' if t<l else 'o' if t<q+.2 else 'sad')
    if t>l:
        r=np.random.default_rng(5)
        for i in range(26):
            f=t-l-i*.055
            if f>0: a=r.uniform(.1,3.0); X,Y=onring(540,1160,225,-.30,.30,r.uniform(1.6,2.3),a); chunk(c,X+f*r.uniform(-60,60),Y+520*f*f+40*f,r.uniform(12,30),f*4+i,i+5)
def solid(c,t,k):
    """from far away a floor you could walk on; from close by, a crowd of ice"""
    u=t-sp(1); ch=at('chunks')-.25; z=sm(t,ch,ch+.55); space(c,k,9,n=14)
    if z<1:
        c.save(); cam(c,lerp(1.,2.3,z),540,1200); 
        for i,(a,b,col) in enumerate(RINGS): put(c,np.vstack([polar(540,2350,lambda q:a*760,40,math.pi*1.1,math.pi*1.9),polar(540,2350,lambda q:b*760,40,math.pi*1.1,math.pi*1.9)[::-1]]),I,col,1.6,i+3,60)
        c.restore()
        kn=at('solid')-.05                              # an astronaut's boot tries the floor
        if t<ch+.2: y=lerp(700,1000,sm(t,sp(1)+.1,kn))-60*abs(math.sin((t-kn)*12))*math.exp(-max(0,t-kn)*6)*(t>kn); astro(c,540,y-60,.9,k,look=(0,.7))
    if z>0:
        r=np.random.default_rng(8); g=pop((t-ch-.1)/.4)
        for i in sorted(range(44),key=lambda i:i%3): d=i%3; X=(r.uniform(-200,1280)+u*(20+34*d))%1400-160; Y=r.uniform(610,1880); s=[r.uniform(16,34),r.uniform(36,66),r.uniform(76,120)][d]; chunk(c,X,Y,s*max(g,.01),t*(.3 if i%2 else -.4)+i,i+5,k,fc=d==2 and i%2==0,look=(.6*math.sin(t+i),-.2))
def astro(c,x,y,s,k,look=(0,0),mouth='smile',arm=0.,sd=0):
    M=mat(x,y,s); W_='#F1EEE4'
    for sg in (-1,1): put(c,stroke(np.array([(sg*46,120),(sg*56,250)],float),70),M,W_,1.4,sd+sg+2,26); put(c,np.array([(sg*56-44,236),(sg*56+44,236),(sg*56+50,288),(sg*56-50,288)],float),M,'#5A6B7E',1.2,sd+sg+5,24); put(c,stroke(spline([(sg*90,-10),(sg*160,40-arm*90),(sg*186,96-arm*220)],False),54),M,W_,1.4,sd+sg+8,24); put(c,ell(sg*188,104-arm*232,34,34),M,'#D9483B',1.,sd+sg+11,12)
    put(c,np.array([(-120,-60),(120,-60),(120,90),(-120,90)],float),M,'#8F98A3',1.4,sd+14,40); put(c,spline([(-96,-50),(96,-50),(106,60),(90,150),(-90,150),(-106,60)]),M,W_,1.8,sd+15,30); put(c,np.array([(-46,20),(46,20),(46,76),(-46,76)],float),M,'#3D6FB6',.7,sd+16,24); [put(c,ell(-24+i*24,48,8,8),M,['#D9483B','#FFD23F','#8FD07A'][i],.3,i,6) for i in range(3)]
    put(c,ell(0,-150,136,130),M,W_,2,sd+17,26); put(c,ell(0,-146,106,96),M,'#2B3A66',.8,sd+18,22); put(c,ell(0,-138,84,76),M,'#E9B48C',.6,sd+19,20); face(c,mat(x,y-138*s,1),96*s,look,mouth=mouth,sd=sd+30,size=.18); put(c,np.array([(-70,-196),(-24,-222),(-30,-206),(-64,-182)],float),M,'#FFFFFF',.2,sd+20,16)
def sizes(c,t,k):
    d=at('dust')-.15; b=at('boulders')-.2; u=t-sp(2); backdrop(c,'#3A2F63'); put(c,ell(540,1160,600,600),I,'#4A3A78',1.2,3,80); g=sm(t,b-.25,b+.1)
    if g<1: 
        c.save(); c.translate(-1200*g,0); r=np.random.default_rng(3); n=int(clamp((t-d+.2)/.5)*70)
        for i in range(n): X,Y=540+r.normal(0,150),1130+r.normal(0,120); q=r.uniform(3,9); put(c,ell(X+10*math.sin(t*3+i),Y+8*math.cos(t*2+i),q,q),I,'#E6F2F8',.6,i,5)
        put(c,np.array([(350,1530),(430,1330),(500,1350),(450,1560)],float),I,'#E9B48C',1.8,4,40); put(c,spline([(300,1700),(330,1520),(430,1500),(560,1560),(620,1700),(560,1990),(320,1990)]),I,'#E9B48C',1.8,5,40); put(c,spline([(424,1340),(464,1322),(496,1352),(480,1392),(434,1384)]),I,'#F7D9C0',.6,6,14); c.restore()
    if g>0: c.save(); c.translate(1200*(1-g),0); y=1080-40*abs(math.sin((t-b)*10))*math.exp(-max(0,t-b)*5); ground(c,k,1500,[(0,'#2C2350',5)],35); chunk(c,600,y+60,370,.1,14,k,True,(-.8,.6),'smile'); astro(c,170,1330,.55,k,(.9,-.6),'o',arm=1.); c.restore()
def rain(c,t,k):
    """gravity, a hand of its own, combs the ice down in lines"""
    u=t-sp(3); d=at('down')-.3; space(c,k,14,n=14); cam(c,1.0+.05*u/3,540,900); 
    R=1100; put(c,ell(540,1780+240,R,860),I,BANDS[0],2.2,3,90)
    for i in range(4): put(c,ell(540,1780+300+i*95,R*(1-.02*i),860),I,BANDS[(i*2+1)%7],.6,i+4,90)
    for i,(a,col) in enumerate(((560,'#A98F6B'),(640,'#E6D2A8'),(740,'#CDB68A'))): x=np.linspace(-240,1320,40); y=a+70+((x-540)/900)**2*150; put(c,np.vstack([np.stack([x,y],1),np.stack([x,y+[66,86,56][i]],1)[::-1]]),I,col,1.4,i+9,60)
    rr=np.random.default_rng(4)
    for i in range(70):
        x0=rr.uniform(20,1060); v=rr.uniform(.7,1.2); s0=d+rr.uniform(0,.5)*(1 if i<40 else 2.4); f=t-s0
        if f<0: continue
        f=(f*v)%1.35; Y=840+f*f*430+f*120; q=rr.uniform(9,20); 
        if Y<1290: put(c,np.array([(x0-3,Y-60-90*f),(x0+3,Y-60-90*f),(x0+4,Y),(x0-4,Y)],float),I,'#9CCBE4',.3,i,60); chunk(c,x0,Y,q,i,i+5)
    face(c,mat(540,1560,1),330,(.4*math.sin(t*3),-1),(k//3)%17==0,'o' if t>d+.2 else 'smile',sd=70,size=.17,y=-.05)
def pool(c,t,k):
    u=t-sp(4); f=sm(t,sp(4)+.2,at('half')+.3); cam(c,1.0,540,960); backdrop(c,'#3D8FB0'); put(c,ell(540,1000,640,640),I,'#4F9EBD',1.2,3,80); x0,x1,y0,y1=110,970,1180,1600
    put(c,np.array([(x0-60,y0-50),(x1+60,y0-50),(x1+60,y1+70),(x0-60,y1+70)],float),I,'#F1EEE4',2.4,3,90); put(c,np.array([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],float),I,'#2B6F95',.4,4,90); yy=lerp(y1-10,y0+34,f); x=np.linspace(x0+3,x1-3,30); put(c,np.vstack([np.stack([x,yy+9*np.sin(x/46+t*6)],1),[(x1-3,y1-4),(x0+3,y1-4)]]),I,'#7FC4E8',.6,5,40)
    for i in range(1,6): X=x0+i*(x1-x0)/6; [put(c,np.array([(X-5,yy+30+h*52),(X+5,yy+30+h*52),(X+5,yy+58+h*52),(X-5,yy+58+h*52)],float),I,['#D9483B','#FFF6E4'][h%2],.3,i,16) for h in range(9) if yy+58+h*52<y1-6]
    r=np.random.default_rng(6)
    for i in range(46): f2=(t*1.3*r.uniform(.8,1.2)+r.uniform(0,1))%1; X=r.uniform(x0+30,x1-30); Y=lerp(540,yy,f2*f2); chunk(c,X,Y,r.uniform(12,26),f2*5+i,i+5)
    for i in range(7): X=r.uniform(x0+60,x1-60); chunk(c,X+10*math.sin(t*2+i),yy+4*math.sin(t*6+i),r.uniform(22,38),.2*math.sin(t*3+i),i+60) if f>.25 else None
    if f>.4: Xd=540+160*math.sin(u*1.4); duck(c,Xd,yy-30,1.0,k,math.cos(u*1.4)>0)
    h=at('half')-.1
    if t>h: g=pop((t-h)/.25); M=mat(860,820,g); put(c,ell(0,0,140,140),M,'#FFF6E4',2,7,24); put(c,np.array([(0,0)]+[(math.cos(a)*116,math.sin(a)*116) for a in np.linspace(-math.pi/2,-math.pi/2+math.pi*sm(t,h+.1,h+.7)+.02,16)]),M,'#D9483B',.4,8,30); put(c,stroke(np.array([(0,0),(0,-100)],float),12),M,'#2A1C18',.5,9,30); a=-math.pi/2+math.pi*sm(t,h+.1,h+.7); put(c,stroke(np.array([(0,0),(math.cos(a)*100,math.sin(a)*100)]),12),M,'#2A1C18',.6,10,30)
def duck(c,x,y,s,k,right=True): M=mat(x,y,s,0,0,0,1 if right else -1,1); put(c,spline([(-110,-20),(-70,-50),(0,-40),(60,-46),(96,0),(60,50),(-50,54),(-100,24)]),M,'#FFD23F',1.6,1,22); put(c,ell(60,-86,52,50),M,'#FFD23F',1.2,2,14); put(c,np.array([(100,-96),(150,-84),(104,-66)],float),M,'#E8703A',.8,3,16); eye(c,M,72,-96,14,(.4,0),False,5); put(c,spline([(-50,-20),(20,-24),(10,20),(-40,18)]),M,'#F2B632',.6,4,16)
def gone(c,t,k):
    u=t-sp(5); a=at('300')-.2; b=at('100')-.05; g=sm(t,sp(5)+.4,b+.3); space(c,k,24); cam(c,1.0,540,960); saturn(c,540,1080,215,t,k,gone=max(.001,g*1.0) if g<.995 else 1.,rings=1. if g<.995 else 0,look=(.7*math.sin(t*2.5),.5) if g<.99 else (0,.6),mouth='flat' if g<.99 else 'sad',shut=(k%29)<2)
    # a long paper bar that runs out
    x0,x1=120,960; put(c,np.array([(x0-24,1590),(x1+24,1584),(x1+20,1716),(x0-20,1722)],float),I,'#FFF6E4',2,3,80); f=lerp(1,1/3.,sm(t,b-.1,b+.3)); 
    put(c,np.array([(x0,1612),(x0+(x1-x0)*f,1610),(x0+(x1-x0)*f,1694),(x0,1698)],float),I,'#FFD23F' if t<b else '#D9483B',.8,4,70)
    for i in range(1,3): X=x0+(x1-x0)*i/3; put(c,np.array([(X-3,1600),(X+3,1600),(X+3,1708),(X-3,1708)],float),I,'#5E1F16',.1,i,50)
    for i,n in enumerate(('0','100','200','300')): text(c,n,x0+(x1-x0)*i/3,1788,56,'#A9B2D9',k,i+2)
def dino(c,x,y,s,k,t,look=(0,-1),sd=0):
    """an early, small, two-legged one"""
    j=np.random.default_rng(k*3+sd); M=mat(x+j.normal(0,.7),y+j.normal(0,.7),s); col,c2='#6FA04A','#4E7F3A'; sw=.05*math.sin(t*4+sd)
    put(c,stroke(spline([(-60,-210),(-220,-250+30*math.sin(t*3)),(-400,-330+60*math.sin(t*3+.6)),(-520,-300+80*math.sin(t*3+1))],False),np.linspace(120,14,25)),M,col,1.6,1,30)
    for n,(a,l) in enumerate(((-40,c2),(40,col))): put(c,stroke(spline([(a-10,-200),(a+50,-110),(a-20,-40),(a+4,0)],False),np.linspace(100,34,25)),M,l,1.4,2+n,24); put(c,np.array([(a-20,-16),(a+90,-14),(a+96,6),(a-20,8)],float),M,l,1.,4+n,20)
    put(c,spline([(-90,-280),(40,-330),(150,-330),(190,-240),(110,-160),(-60,-150)]),M,col,1.8,6,28); put(c,stroke(spline([(130,-260),(210,-360),(220,-450)],False),np.linspace(110,74,17)),M,col,1.5,7,24); put(c,stroke(spline([(150,-220),(210,-190),(240,-220)],False),24),M,c2,1.,8,16)
    H=M_(M,220,-470,sw-.22); put(c,spline([(-70,-40),(0,-86),(90,-70),(190,-24),(196,14),(90,34),(-20,44),(-74,14)]),H,col,1.8,9,24); put(c,stroke(spline([(60,18),(130,12),(188,0)],False),7),H,'#2A3A1C',.2,10,16); eye(c,H,30,-46,34,look,(k+sd)%37<2,12+sd); put(c,ell(168,-16,6,5),H,'#2A3A1C',.1,16,6)
    for i in range(4): put(c,ell(-30+i*46,-296+(i%2)*14,20,12),M,c2,.3,17+i,10)
def M_(M,x,y,rot=0): A=skia.Matrix(); A.preConcat(M); A.preTranslate(x,y); A.preRotate(math.degrees(rot)); return A
def new(c,t,k):
    u=t-sp(6); d=at('dinosaurs')-.35; n=at('any')-.5; 
    if t<d: 
        space(c,k,30); cam(c,1.0+.05*u,540,1100); saturn(c,540,1130,225,t,k,look=(0,-.2),mouth='grin'); g=pop((t-at('new')+.05)/.22)
        if t>at('new')-.05:
            c.save(); c.translate(830,820); c.rotate(12+3*math.sin(t*6)); c.scale(g,g); put(c,star(0,0,190,12,.78),I,'#D9483B',2,3,30); text(c,'NEW',0,42,120,'#FFF6E4',k,3); c.restore()
        return
    cam(c,1.0+.04*(t-d)/3,540,1030); backdrop(c,'#4A3A78'); put(c,ell(700,760,420,420),I,'#5C4A8E',1.2,3,80); stars(c,k,7,18,1000,(700,760,260)); saturn(c,700,760,120,t,k,fc=True,rings=1-sm(t,n,n+.35) if t<n+.35 else 0,look=(-.6,.6),sd=100)
    for i,(x,h,w,col) in enumerate(((170,360,420,'#6E4A6E'),(860,260,520,'#7E5470'))): put(c,np.array([(x-w,1330),(x-60,1330-h),(x+60,1330-h+10),(x+w,1330)],float),I,col,1.4,i+3,60)
    ground(c,k,1300,[(0,'#C9562E',7),(260,'#A63F23',7)],20); 
    for x in (80,1000): put(c,stroke(spline([(x,1500),(x+10,1300),(x-6,1130)],False),36),I,'#7A4A2A',1.3,int(x),40); [put(c,xf(spline([(0,-14),(90,-46),(190,0),(90,20)],n=5),1,rot=a+.05*math.sin(t*2+a),to=(x-6,1130)),I,['#4E8A5A','#5FA06A'][i%2],1.,i,20) for i,a in enumerate((-.3,.5,-1.2,-2.0,-2.8,2.7))]
    g=sm(t,d,d+.35); dino(c,lerp(-500,430,g),1640,1.05,k,t,(.7,-.9)); dino(c,lerp(1500,880,sm(t,d+.25,d+.6)),1760,.55,k,t+1,(-.2,-1),50)
def ask(c,t,k):
    u=t-sp(7); left=clock.dur-t; up=sm(left,0,.3); space(c,k,40); saturn(c,540,1160,215,t,k,look=(.7*math.sin(u*2.4),-.5),shut=1.3<u<1.4,mouth='grin')
    for i,(w,R,ph,col) in enumerate((('space',2.42,2.6,'#D9483B'),('story',2.42,.5,'#7FC4E8'),('next',2.42,-1.5,'#FFD23F'))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; X,Y=((170,860),(910,1450),(850,800))[i]; text(c,'?',X,Y+70*g+12*math.sin(t*4+i),230*g+1,col,k,i+3)
    astro(c,190+16*math.sin(t*1.5),1500+20*math.sin(t*2),.62,k,(.5,-.6),arm=.7+.3*math.sin(t*7),sd=5)
SHOTS=[hook,solid,sizes,rain,pool,gone,new,ask]
def SOUND():
    l=at('losing'); d=at('down')-.3; h=[(0,'deep',.5),(l,'creak',.4),(l+.1,'crackle',.5),(at('solid')-.05,'thud',.8),(at('chunks')-.2,'swish',.6),(at('dust')-.2,'sugar',.4),(at('boulders')-.15,'thud',1.),(d,'rain',.7),(sp(4)+.1,'rain',.5),(sp(4)+.3,'bubbles',.4),(at('half')-.1,'ratchet',.4),(sp(5)+.4,'crackle',.5),(at('100')-.1,'swish',.5),(at('new')-.05,'stamp',.6),(at('dinosaurs')-.3,'thud',.6),(at('any')-.5,'pop',.6)]
    return h+[(at(w)-.05,'pop',.55) for w in ('space','story','next')]
