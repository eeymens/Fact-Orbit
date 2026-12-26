"""013: helium was found on the Sun first."""
from ..kit import *
from ..props import *
EP={'voice': 'af_heart', 'speed': 1.1, 'mood': 'curious', 'seed': 513}
SAY=[('We found helium on the Sun before we found it on Earth.', 0.28), ("In 1868, during a solar eclipse, astronomers split the Sun's light into colors.", 0.28), ('Every element leaves its own pattern of lines. But one bright yellow line matched nothing they knew.', 0.28), ('So they named it after the Greek word for the Sun. Helios. Helium.', 0.28), ('Only in 1895 did a chemist finally find it on Earth.', 0.28), ('So your party balloon is full of something we first met on a star.', 0.28), ('Which element is next? Tell me in the comments.', 0.45)]
CAP="We found|*helium|on the Sun|before|we found it|*on Earth|In|*1868,=1868|during|*a solar eclipse|astronomers split|the Sun's light|*into colors|Every element|leaves its own|*pattern of lines|But one|*bright yellow line|matched|*nothing they knew|So they named it|after|*the Greek word|for the Sun|*Helios|*Helium|Only in|*1895=1895|did a chemist|*finally find it|*on Earth|So your|*party balloon|is full of|something|*we first met|*on a star|Which|*element|is next?|Tell me|in the|*comments"
DARK={3,5}
WIPE={1:'#1C2147',2:'#3A3444',3:'#F2C66A',4:'#2E6F6A',5:'#8FCBE8',6:'#3F2A6B'}
RB=['#D9483B','#EE8A3A','#FFD23F','#5FAE5A','#3E8FC4','#6C4FA0']
from .e016 import bar
def word(): w=[w for w in clock.words if w['word'].lower().strip('.')=='helium'][0]; return w['start'],w['end']
def OVER(c,t,k):
    """the secret stays under the tape until its name comes up"""
    a,b=word()
    if a-.04<=t<at('on')-.03: bar(c,t,a-.04,k,3)
def VOICE(v,sr):
    a,b=word(); i,j=int((a-.02)*sr),int((b+.01)*sr); n=j-i; e=np.minimum(1,np.minimum(np.arange(n),np.arange(n)[::-1])/(sr*.008)); lv=float(np.sqrt(np.mean(v[np.abs(v)>.02]**2))); v=v.copy(); v[i:j]=(np.sin(2*np.pi*1000*np.arange(n)/sr)*e*lv*.85).astype(v.dtype); return v
def crate(c,x,y,s,k,lab='?',sd=0,rot=0,col='#8E5B34'): M=mat(x,y,s,rot); put(c,np.array([(-130,-120),(126,-124),(132,120),(-128,124)],float),M,col,2.2,sd,50); [put(c,np.array([(-128,yy),(128,yy-4),(130,yy+34),(-128,yy+38)],float),M,'#A8703F',.6,sd+1+i,50) for i,yy in enumerate((-122,82))]; c.save(); c.concat(M); text(c,lab,0,56,170,'#FFD23F',k,sd+4); c.restore()
def he(c,x,y,r,k,look=(0,0),mouth='smile',sd=0,shut=False):
    """a helium atom, small and yellow"""
    put(c,ell(x,y,r,r),I,'#FFD23F',2,sd,max(9,r*.17)); face(c,mat(x,y-r*.14,1),r*.95,look,shut,mouth,sd=sd+1); text(c,'He',x,y+r*.76,r*.56,'#6B2417',k,sd+5)
def hook(c,t,k):
    b=at('before')-.15; e=at('Earth')-.35; backdrop(c,'#1C2147'); put(c,spline([(-100,300),(400,120),(900,420),(1200,900),(800,1300),(200,1000)]),I,'#262C5A',1.,8,90); stars(c,k,12,26,1850); g=pop(clamp((t-.2)/.3)) if t>.2 else 0; q=sm(t,b,b+.5); sun(c,lerp(540,330,q),lerp(1260,1060,q),lerp(330,220,q),t,k,(.2,-.6) if t<b else (.6,.5),rays=20,mouth='grin')
    if g>.05: crate(c,lerp(540,330,q),lerp(890,790,q)+10*math.sin(t*5),lerp(1,.6,q)*g,k,'?',60,.05*math.sin(t*4),'#6C4FA0')
    if t>b: h=pop((t-b)/.3); globe(c,790,1500,210*h+.1,t*8,.3,20,k,step=20); face(c,mat(790,1500,1),190*h,(-.6,-.5),False,'o',sd=90)
def eclipse(c,t,k):
    e=at('eclipse')-.7; s=at('split')-.2; o=at('colors')-.5; backdrop(c,'#1C2147'); stars(c,k,9,20,1850); X,Y=540,1010
    if t<s:
        for i,a in enumerate(np.linspace(0,math.tau,18,endpoint=False)): L=330+50*math.sin(i*3+t*2); put(c,np.array([(X+math.cos(a-.13)*215,Y+math.sin(a-.13)*215),(X+math.cos(a)*L,Y+math.sin(a)*L),(X+math.cos(a+.13)*215,Y+math.sin(a+.13)*215)]),I,'#F3EBDA',.5,20+i,40) if t>e+.3 else None
        sun(c,X,Y,210,t,k,(0,0),rays=18 if t<e+.3 else 0 or 1,mouth='smile'); q=sm(t,sp(1)+.3,e+.45); moon(c,lerp(1300,X,q),lerp(760,Y,q),216,31,'#4C4458','#3E3849'); (face(c,mat(X,Y,1),216,(0,.3),False,'smile',sd=60,ink='#CFC2A2') if q>.98 else None)
        ground(c,k,1700,[(0,'#2E3A6B',8)],9)
        for x,sg in ((250,1),(800,-1)): M=mat(x,1640,1); put(c,stroke(np.array([(-60,150),(0,0),(60,150)],float),16),M,'#8E5B34',1,70+sg,40); N=mat(x,1620,1,-1.05 if sg>0 else -2.09); put(c,np.array([(-110,-26),(70,-34),(70,34),(-110,26)],float),N,'#C9A24A',1.8,75+sg,40); put(c,np.array([(66,-44),(170,-48),(170,48),(66,44)],float),N,'#D9483B',1.6,77+sg,40)
        if t>at('1868')-.1: tag(c,'1868',t,at('1868')-.1,s,540,1480,(540,1240),'#FFF6E4','#6B2417',k,-3,100)
    else:                                                     # white light in, a fan of colours out
        g=sm(t,s,s+.4); sun(c,130,900,150,t,k,(.5,.3),rays=14); put(c,stroke(np.array([(250,960),(250+230*g,960+130*g)]),30),I,'#FFF6E4',1,20,50); h=sm(t,o,o+.5)
        for i,col in enumerate(RB): a=.10+i*.105; p=np.array([610,1140+i*12.]); put(c,stroke(np.array([p,p+np.array([math.cos(a),math.sin(a)])*620*h+[1,0]]),40),I,col,.8,30+i,50)
        put(c,np.array([(540,860),(740,1330),(340,1330)],float),I,'#BFE3F6',2.4,40,50); put(c,np.array([(540,910),(690,1300),(390,1300)],float),I,'#E4F4FB',.5,41,50); face(c,mat(540,1190,1),190,(.4,.2),False,'grin' if t>o else 'smile',sd=42)
PAT={'H':(.18,.42,.86),'Na':(.52,.56),'Fe':(.1,.24,.31,.46,.7,.78,.9),'?':(.585,)}
def strip(c,y,lab,k,g,sd,lines,on=1.,hot=False):
    M=mat(600,y,g); put(c,np.array([(-370,-84),(410,-88),(412,84),(-368,88)],float),M,'#1D1A20',1.8,sd,70)
    for i in range(12): put(c,np.array([(-350+i*62,-66),(-288+i*62,-66),(-288+i*62,66),(-350+i*62,66)],float),M,['#7A2F2F','#8E4A2A','#94662E','#8E802E','#5E7F38','#3E7A4A','#2E7A6B','#2E6A85','#33568E','#40478E','#503F88','#5A3A7A'][i],.1,sd+1+i,50)
    for i,l in enumerate(lines): x=-350+l*744 if not hot else -60; put(c,np.array([(x-9,-74),(x+9,-74),(x+9,74),(x-9,74)],float)*([1.5,1.15] if hot else 1)+([30,0] if hot else 0),M,'#FFE45A' if hot else ['#FF8A7A','#FFD98A','#BFF0C8','#BFD8FF'][int(l*3.99)],1.6 if hot else .8,sd+20+i,40)
    put(c,ell(-450,0,76,76),M,'#FFF6E4' if not hot else '#6C4FA0',1.8,sd+30,14); c.save(); c.concat(M); text(c,lab,-450,34,96,'#3A2A3A' if not hot else '#FFD23F',k,sd+3); c.restore()
def lines(c,t,k):
    b=at('bright')-.35; n=at('nothing')-.1; backdrop(c,'#3A3444'); put(c,ell(540,1180,640,640),I,'#463F52',1.1,3,80)
    for i,(lab,t0) in enumerate((('H',sp(2)+.05),('Na',at('leaves')-.1),('Fe',at('pattern')-.1))):
        if t>t0: strip(c,840+i*220,lab,k,pop((t-t0)/.25)+.01,60+i*40,PAT[lab])
    if t>b: g=pop((t-b)/.25); strip(c,1530,'?',k,g*(1+.02*math.sin(t*9)),200,PAT['?'],hot=True)
    if t>n: [text(c,'NO',930,870+i*220,100*pop((t-n-i*.14)/.2)+.1,'#D9483B',k,5+i) for i in range(3) if t>n+i*.14]
def naming(c,t,k):
    h=at('Helios')-.15; e=at('Helium',1)-.15; g_=at('Greek')-.1; backdrop(c,'#F2C66A'); put(c,ell(540,1180,640,640),I,'#F6D587',1.1,3,80)
    for x in (130,950):
        put(c,np.array([(x-70,1000),(x+70,1000),(x+70,1760),(x-70,1760)],float),I,'#FFF6E4',2.2,int(x),60); [put(c,stroke(np.array([(x-40+i*27,1030),(x-40+i*27,1730)]),7),I,'#D8CDB4',.1,int(x)+1+i,60) for i in range(4)]; [put(c,np.array([(x-104,yy),(x+104,yy-4),(x+104,yy+52),(x-104,yy+56)],float),I,'#F3E2C6',1.8,int(x)+7+i,50) for i,yy in enumerate((950,1750))]
    if t<e: sun(c,540,1170,220,t,k,(0,.1),rays=18,mouth='grin' if t>h else 'smile')
    else: g=pop((t-e)/.3); [put(c,stroke(np.array([(540+math.cos(a)*290,1170+math.sin(a)*290),(540+math.cos(a)*350,1170+math.sin(a)*350)]),20),I,'#EE7B3A',.8,40+i,40) for i,a in enumerate(np.linspace(0,math.tau,14,endpoint=False)+t*.4)]; he(c,540,1170,240*g+.1,k,(0,0),'grin',60)
    if t>h: g=pop((t-h)/.25); M=mat(540,1590,g,-.02); put(c,np.array([(-250,-84),(246,-88),(252,80),(-248,84)],float),M,'#FFF6E4',2,80,60); c.save(); c.concat(M); text(c,'HELIOS' if t<e else 'HELIUM',0,40,120,'#D9483B',k,5); c.restore()
def flask(c,x,y,s,k,col='#CFE8FA',sd=0): M=mat(x,y,s); put(c,np.array([(-50,-260),(50,-260),(50,-90),(190,170),(170,210),(-170,210),(-190,170),(-50,-90)],float),M,'#E4F4FB',2,sd,50); put(c,np.array([(-110,40),(110,40),(172,176),(160,196),(-160,196),(-172,176)],float),M,'#8FD6C4',.6,sd+1,50); put(c,np.array([(-66,-284),(66,-288),(66,-252),(-66,-248)],float),M,'#BFD8E4',1.2,sd+2,40)
def chemist(c,x,y,s,k,look=(0,0),mouth='smile',sd=0,shut=False):
    M=mat(x,y,s); put(c,spline([(-200,330),(-180,180),(-80,130),(80,130),(180,180),(200,330)],n=8),M,'#FFF6E4',2,sd,40); put(c,np.array([(-40,130),(40,130),(0,240)],float),M,'#3E4C8C',1,sd+1,30); put(c,ell(0,0,126,140),M,'#E9B98C',1.6,sd+2,22); put(c,spline([(-128,10),(-120,120),(-50,190),(0,206),(50,190),(120,120),(128,10),(90,60),(40,48),(-40,48),(-90,60)]),M,'#8E5B34',1.2,sd+3,20); put(c,spline([(-130,-20),(-116,-120),(0,-160),(116,-120),(130,-20),(70,-96),(-70,-96)]),M,'#8E5B34',1.2,sd+4,20); face(c,mat(x,y-26*s,s),150,look,shut,mouth,sd=sd+5)
def found(c,t,k):
    y=at('1895')-.1; f=at('finally')-.1; backdrop(c,'#2E6F6A'); put(c,ell(540,1180,640,640),I,'#3A807A',1.1,3,80); put(c,np.array([(-200,1640),(1300,1630),(1300,2000),(-200,2000)],float),I,'#8E5B34',2,7,90); chemist(c,290,1330,1.0,k,(.6,.1),'grin' if t>f else 'smile',20); flask(c,770,1450,.95,k,sd=60)
    [put(c,ell(770+60*math.sin(i*2.1),1560-((t*160+i*50)%190),12+i%3*4,12+i%3*4),I,'#D7F2EA',.4,70+i,7) for i in range(6)]
    if t>f: g=pop((t-f)/.3); he(c,770,980+12*math.sin(t*3),130*g+.1,k,(-.5,.3),'grin',90); [put(c,star(770+math.cos(a)*210,980+math.sin(a)*210,26,4,.3),I,'#FFF6E4',.8,100+i,20) for i,a in enumerate(np.linspace(0,math.tau,7,endpoint=False)+t)]
    elif t>y: tag(c,'1895',t,y,f,770,960,(770,1180),'#FFD23F','#6B2417',k,3,120)
def balloon(c,x,y,s,col,t,k,sd=0,fc=True,look=(0,0),mouth='smile'):
    a=.06*math.sin(t*2+sd); M=mat(x,y,s,a); put(c,stroke(spline([(0,190),(24*math.sin(t*3),300),(-20*math.sin(t*3),420),(0,560)],False),7),M,'#FFF6E4',.5,sd,30); put(c,np.array([(-26,206),(26,206),(0,168)],float),M,col,1,sd+1,20); put(c,spline([(0,190),(-120,90),(-156,-40),(-110,-160),(0,-206),(110,-160),(156,-40),(120,90)]),M,col,2.2,sd+2,40); put(c,ell(-70,-104,24,40,.5),M,'#FFFFFF',.2,sd+3,14); (face(c,M,170,look,False,mouth,sd=sd+4) if fc else None)
def party(c,t,k):
    s=at('star')-.35; f=at('full')-.1; backdrop(c,'#8FCBE8'); put(c,ell(540,1180,640,640),I,'#A5D6EC',1.1,3,80); [balloon(c,x,y+16*math.sin(t*2+i),.62,col,t,k,20+i*8,True,(.3 if x<540 else -.3,0)) for i,(x,y,col) in enumerate(((190,1130,'#57B85A'),(890,1100,'#F2A93A')))]; Y=1130+14*math.sin(t*2.2); balloon(c,540,Y,1.15,'#D9483B',t,k,60,t<f,(0,-.2),'grin')
    if t>f: [he(c,540+92*math.cos(i*math.tau/5+t*1.4)*(i>0),Y-20+100*math.sin(i*math.tau/5+t*1.4)*(i>0),52*pop((t-f-i*.05)/.2)+.1,k,(0,0),'grin',90+i*8) for i in range(5) if t>f+i*.05]
    if t>s: g=sm(t,s,s+.4); sun(c,lerp(1300,870,g),700,120,t,k,(-.6,.5),rays=14,mouth='grin')
def ask(c,t,k):
    u=t-sp(6); up=sm(clock.dur-t,0,.3); backdrop(c,'#3F2A6B'); put(c,ell(540,1180,620,620),I,'#4F3A7B',1.1,3,80); he(c,540,1300,220,k,(.5*math.sin(u*3),-.4),'smile',60,1.2<u<1.3)
    for i,(w,x,y,lab,col,ink) in enumerate((('Which',220,900,'Au','#F2A93A','#6B2417'),('element',860,900,'O','#E8503F','#FFF6E4'),('next',860,1660,'Ne','#57B85A','#FFF6E4'))):
        t0=at(w)-.05
        if t>t0:
            g=pop((t-t0)/.25)*up
            if g>.05: Y=y+14*math.sin(t*2.4+i*2); put(c,ell(x,Y,112*g,112*g),I,col,1.8,70+i*9,18); face(c,mat(x,Y-16*g,1),106*g,((-.3,.3)[x<540],.2),False,'smile',sd=71+i*9); text(c,lab,x,Y+86*g,62*g,ink,k,5+i)
SHOTS=[hook,eclipse,lines,naming,found,party,ask]
def SOUND():
    n=at('nothing')-.1; b=at('bright')-.35
    return [(.2,'pop',.5),(word()[0]-.05,'paper',.6),(at('on')-.05,'swish',.5),(at('before')-.15,'swish',.4),(at('1868')-.1,'stamp',.5),(at('eclipse')-.5,'deep',.5),(at('split')-.2,'zap',.35),(at('colors')-.5,'glass',.5),(sp(2)+.05,'clunk',.4),(at('leaves')-.1,'clunk',.4),(at('pattern')-.1,'clunk',.4),(b,'ding',.5)]+[(n+i*.14,'stamp',.45) for i in range(3)]+[(at('Helios')-.15,'pop',.5),(at('Helium',1)-.15,'ding',.5),(at('1895')-.1,'stamp',.5),(sp(4)+.1,'bubbles',.5),(at('finally')-.1,'pop',.7),(at('full')-.1,'pop',.5),(sp(5)+.1,'squish',.3),(at('star')-.35,'swish',.5)]+[(at(q)-.05,'pop',.55) for q in ('Which','element','next')]
