"""009: GPS needs Einstein."""
from ..kit import *
from ..props import *
EP={'voice': 'af_bella', 'speed': 1.1, 'mood': 'curious', 'seed': 509}
SAY=[('Without Einstein, the map on your phone would be wrong in two minutes.', 0.28), ("Your phone finds itself by listening to clocks. They're on satellites, about 20,000 kilometers up.", 0.28), ('And up there, time runs differently. Seriously.', 0.28), ('The satellites move fast, so their clocks lose 7 microseconds a day. But gravity is weaker, so they gain 45.', 0.28), ('That leaves them 38 microseconds ahead. Ignore it, and your map drifts about 10 kilometers every day.', 0.28), ("So the system corrects for Einstein's relativity. Just so you can find pizza.", 0.28), ('Which gadget is next? Tell me in the comments.', 0.45)]
CAP="Without|*Einstein|the map|*on your phone|would be|*wrong|*in two minutes|Your phone|finds itself|by listening|*to clocks|They're on|*satellites|about|*20,000 kilometers|up|And up there|time runs|*differently|*Seriously|The satellites|*move fast|so their clocks|*lose 7|microseconds a day|But gravity|*is weaker|so they|*gain 45|That leaves them|*38 microseconds|*ahead|Ignore it|and your map|drifts about|*10 kilometers|*every day|So the system|corrects for|*Einstein's|*relativity|Just so you|*can find pizza|Which gadget|is next?|Tell me|in the|*comments"
DARK={0,4,5}
WIPE={1:'#20264A',3:'#5A2E6B',4:'#BFE3EE',5:'#F2C66A',6:'#2B2350'}
from .e015 import clockface
def space(c,k,sd=8,n=28): backdrop(c,'#20264A'); put(c,spline([(-100,300),(400,120),(900,420),(1200,900),(800,1300),(200,1000)]),I,'#2A3160',1.,sd,90); stars(c,k,sd,n,1850)
def einstein(c,x,y,s,k,look=(0,0),mouth='smile',sd=0,shut=False):
    """a friendly old professor: wild white hair, big moustache"""
    M=mat(x,y,s); put(c,spline([(-200,330),(-180,180),(-80,130),(80,130),(180,180),(200,330)],n=8),M,'#8E6B5A',2,sd,40); put(c,np.array([(-44,130),(44,130),(0,220)],float),M,'#FFF6E4',1,sd+1,30)
    for i,a in enumerate(np.linspace(math.pi*.92,math.pi*2.08,13)): put(c,stroke(np.array([(math.cos(a)*90,math.sin(a)*90-20),(math.cos(a)*(205+22*(i%2)),math.sin(a)*(190+22*(i%2))-20)]),46),M,'#F3EBDA',1.1,sd+2+i,24)
    put(c,ell(0,0,128,140),M,'#E9B98C',1.6,sd+20,22); [eye(c,M,sg*46,-20,23,look,shut,sd+21+sg) for sg in (-1,1)]; [put(c,stroke(spline([(sg*20,-62),(sg*48,-76),(sg*80,-58)],False),14),M,'#F3EBDA',.8,sd+25+sg,20) for sg in (-1,1)]; put(c,ell(0,18,20,24),M,'#DFA878',.5,sd+28,9); put(c,ell(0,78,26,16) if mouth=='o' else stroke(spline([(-34,72),(0,92),(34,72)],False),10),M,'#7A2F2F',.2,sd+29,10); [put(c,spline([(0,38),(sg*40,34),(sg*82,62),(sg*40,66),(0,56)]),M,'#F3EBDA',1,sd+30+sg,18) for sg in (-1,1)]
def sat(c,x,y,s,t,k,h=0.,sd=0,rot=0,look=(0,0),mouth='smile',clock_=True):
    M=mat(x,y,s,rot); put(c,stroke(np.array([(-300,0),(300,0)],float),16),M,'#8C8375',1,sd,50)
    for sg in (-1,1): put(c,np.array([(sg*150,-76),(sg*350,-80),(sg*350,76),(sg*150,80)],float),M,'#3E6FA8',1.6,sd+1+sg,50); [put(c,stroke(np.array([(sg*(150+q*50),-76),(sg*(150+q*50),76)]),6),M,'#8FB9DC',.1,sd+4+q+sg*5,40) for q in range(1,4)]
    put(c,np.array([(-108,-118),(108,-122),(112,116),(-108,120)],float),M,'#E9C46A',2,sd+20,40)
    if clock_: N=skia.Matrix(); N.preConcat(M); put(c,ell(0,0,92,92),M,'#D9483B',1.2,sd+22,18); put(c,ell(0,0,76,76),M,'#FFF6E4',.5,sd+23,18); [put(c,stroke(np.array([(0,0),(math.sin(a)*L,-math.cos(a)*L)]),w),M,'#3A2A3A',.5,sd+24+i,20) for i,(a,L,w) in enumerate(((h*math.tau/12,40,13),(h*math.tau,60,9)))]
def mapp(c,M,k,off=0.,sd=0,w=300,h=540):
    put(c,np.array([(-w,-h),(w,-h-4),(w,h),(-w,h+4)],float),M,'#CFE6C4',.6,sd,60); [put(c,stroke(np.array(q,float)*[w/300,h/540],26),M,col,.4,sd+1+i,50) for i,(q,col) in enumerate((([(-298,-260),(296,-180)],'#FFF6E4'),([(-298,220),(296,120)],'#FFF6E4'),([(-100,-538),(-40,536)],'#FFD98A'),([(170,-538),(140,536)],'#FFF6E4')))]; [put(c,np.array([(x*w/300-48,y*h/540-40),(x*w/300+48,y*h/540-42),(x*w/300+48,y*h/540+40),(x*w/300-48,y*h/540+42)],float),M,col,.8,sd+9+i,40) for i,(x,y,col) in enumerate(((-200,-60,'#F0A6B8'),(40,-60,'#7FC4E8'),(230,0,'#F2C66A'),(-200,380,'#F2C66A'),(50,340,'#F0A6B8'),(40,-390,'#F2A93A')))]
def pin(c,x,y,s,M=I,sd=0,fc=True,k=0,mouth='smile'): N=mat(x,y,s); N.postConcat(M); put(c,spline([(0,0),(-70,-110),(-64,-190),(0,-226),(64,-190),(70,-110)]),N,'#D9483B',2,sd,24); F=skia.Matrix(); F.preConcat(N); F.preTranslate(0,-140); (face(c,F,84,(0,0),False,mouth,sd=sd+2,ink='#FFF6E4') if fc else None)
def handset(c,x,y,s,rot=0,sd=0): M=mat(x,y,s,rot); R=lambda w,h,q: spline([(-w,-h+q),(-w+q*.3,-h+q*.3),(-w+q,-h),(w-q,-h),(w-q*.3,-h+q*.3),(w,-h+q),(w,h-q),(w-q*.3,h-q*.3),(w-q,h),(-w+q,h),(-w+q*.3,h-q*.3),(-w,h-q)],n=4); put(c,R(336,600,70),M,'#1D1A20',3,sd,60); return M
def hook(c,t,k):
    m=at('map')-.25; w=at('wrong')-.15; backdrop(c,'#F2D9A0'); put(c,ell(540,1180,640,640),I,'#F7E4B6',1.1,3,80)
    if t<m:
        q=at('Without')+.15; einstein(c,540,1240,1.55,k,(0,0),'o' if t>q else 'smile',60); g=pop((t-q)/.25) if t>q else 0; [put(c,stroke(np.array([(-270*g,-270*g*s),(270*g,270*g*s)]),56),mat(540,1240,1),'#D9483B',1.8,120+s,50) for s in (-1,1)] if g>.05 else None
    else:
        M=handset(c,540,1230,1,-.03,4); mapp(c,M,k,0,10); d=sm(t,w,w+1.1); pin(c,-60+250*d+(10*math.sin(t*30) if w<t<w+1.1 else 0),60-330*d,1.0,M,40,True,k,'smile' if t<w else 'o'); put(c,ell(-60,64,26,12),M,'#3A2A3A',.2,60,9); [put(c,ell(-60+250*q,64-330*q,9,9),M,'#D9483B',.4,61+i,6) for i,q in enumerate(np.linspace(.08,.9,8)) if q<d]
def listen(c,t,k):
    s=at("They're")-.2; h=at('20,000')-.1; space(c,k); globe(c,540,2000,560,t*5,.3,25,k,step=54); g=sm(t,s,s+.5); P=[(200,900),(560,760),(880,940)]
    for i,(x,y) in enumerate(P): Y=lerp(300,y,sm(t,s+i*.1-.6,s+i*.1)); (sat(c,x,Y+10*math.sin(t*2+i),.42,t,k,t*.6+i,100+i*40,(-.15,0,.15)[i]) if t>s-.6 else None)
    M=handset(c,540,1520,.34,0,4); mapp(c,M,k,0,10); face(c,mat(540,1520,1),110,(0,-.7),False,'smile',sd=30)
    for i,(x,y) in enumerate(P):
        u=(t*1.1+i*.3)%1
        if t>s+.3: a=np.array([x,y+60.]); b=np.array([540,1300.]); p=a+(b-a)*u; an=math.atan2(*(b-a)[::-1]); q=np.linspace(an-.5,an+.5,8); put(c,stroke(np.stack([p[0]+np.cos(q)*50,p[1]+np.sin(q)*50],1),14),I,'#FFD23F',.8,220+i,20)
    if t<s:
        for i in range(3): u=(t*.9+i/3)%1; R=170+260*u; q=np.linspace(-math.pi*.8,-math.pi*.2,14); put(c,stroke(np.stack([540+np.cos(q)*R,1460+np.sin(q)*R],1),16*(1-u)+3),I,'#7FC4E8',.7,230+i,30)
        clockface(c,540,880,120,t*.7,k,pop((t-at('clocks')+.15)/.25)) if t>at('clocks')-.15 else None
    if t>h: tag(c,'20,000 KM',t,h,sp(2),270,1230,(230,1000),'#FFD23F','#6B2417',k,-4,84)
def differ(c,t,k):
    d=at('differently')-.3; space(c,k,14); put(c,stroke(np.array([(540,640),(540,1900)],float),10),I,'#46508E',.5,20,50); globe(c,270,1640,170,t*8,.3,20,k,step=22); clockface(c,270,1130,190,t*.5,k); sat(c,810,1640,.55,t,k,0,60,0); clockface(c,810,1130,190,t*.5+(max(0,t-d)*.55),k); face(c,mat(270,1130,1),150,(.7,0),False,'smile',sd=90) if False else None
    if t>at('Seriously')-.1: q=pop((t-at('Seriously')+.1)/.25); text(c,'≠',540,1200,230*q,'#FFD23F',k,5)
def rates(c,t,k):
    l=at('lose')-.15; g=at('gravity')-.2; n=at('gain')-.15; space(c,k,22) if t<g else (backdrop(c,'#5A2E6B'),put(c,ell(540,1180,640,640),I,'#6A3E7B',1.1,3,80)); 
    if t<g:
        r=np.random.default_rng(6); u=t-sp(3); [put(c,stroke(np.array([(X:=(r.uniform(0,1500)-u*r.uniform(1500,2400))%1500-250,Y:=r.uniform(600,1850)),(X+r.uniform(70,240),Y)]),9),I,['#F3E2C6','#7F78B8'][i%2],.5,i,50) for i in range(26)]; sat(c,540+14*math.sin(t*5),1140,1.15,t,k,t*.35,100,.06)
        if t>l: q=pop((t-l)/.25); M=mat(540,1580,q,-.03); put(c,np.array([(-300,-96),(296,-100),(302,92),(-298,96)],float),M,'#D9483B',2,130,60); c.save(); c.concat(M); text(c,'-7 µS',0,52,150,'#FFF6E4',k,5); c.restore()
    else:
        put(c,ell(540,2060,620,620),I,'#3E8FC4',2,30,60); globe(c,540,2060,600,t*5,.3,25,k,step=56); 
        for i in range(5):                                     # gravity's pull thins out with height
            y=1390-i*150; w=62-i*12; a=.5+.5*math.sin(t*5+i); [put(c,np.array([(x-w,y-w*.5),(x,y+w*.2),(x+w,y-w*.5),(x+w,y),(x,y+w*.7),(x-w,y)],float),I,'#F2A93A',.8,40+i*3+j,30) for j,x in enumerate((180,900))]
        sat(c,540,980+12*math.sin(t*2),1.0,t,k,t*.9,100,0)
        if t>n: q=pop((t-n)/.25); M=mat(540,1330,q,.03); put(c,np.array([(-320,-96),(316,-100),(322,92),(-318,96)],float),M,'#57B85A',2,130,60); c.save(); c.concat(M); text(c,'+45 µS',0,52,150,'#FFF6E4',k,5); c.restore()
def net(c,t,k):
    a=at('38')-.15; i_=at('Ignore')-.15; z=at('10')-.15; backdrop(c,'#BFE3EE'); put(c,ell(540,1180,640,640),I,'#D3EDF4',1.1,3,80)
    if t<i_:
        clockface(c,540,1130,300,t*.35,k); q=pop((t-a)/.25) if t>a else 0
        if q>.05: M=mat(540,1610,q,-.02); put(c,np.array([(-330,-100),(326,-104),(332,96),(-328,100)],float),M,'#57B85A',2,130,60); c.save(); c.concat(M); text(c,'+38 µS',0,52,150,'#FFF6E4',k,5); c.restore()
    else:
        M=mat(540,1230,1,-.02); mapp(c,M,k,0,10,440,540); d=sm(t,i_+.4,z+.5); put(c,ell(-300,330,30,14),M,'#3A2A3A',.2,60,9); put(c,stroke(np.array([(-300,326),(-300+560*d+1,326-560*d)]),16),M,'#D9483B',.8,61,40); pin(c,-300+560*d,326-560*d,.95,M,70,True,k,'o'); put(c,ell(-300,326,1,1),M,'#fff',0,62) if False else None
        if t>z: tag(c,'10 KM / DAY',t,z,sp(5),620,1690,(560,1300),'#FFD23F','#6B2417',k,-3,100)
def pizza(c,x,y,s,k,sd=0,rot=0,fc=True):
    M=mat(x,y,s,rot); put(c,np.array([(-190,-150),(190,-150),(0,230)],float),M,'#FFD98A',2.2,sd,50); put(c,stroke(spline([(-206,-150),(-100,-186),(0,-194),(100,-186),(206,-150)],False),64),M,'#D79A4A',1.8,sd+1,30); [put(c,ell(a,b,38,38),M,'#D9483B',.7,sd+2+i,12) for i,(a,b) in enumerate(((-96,-66),(100,-74),(0,96)))]; [put(c,ell(a,b,14,10,.5),M,'#5E9A48',.5,sd+6+i,7) for i,(a,b) in enumerate(((-30,-110),(46,20),(-50,30)))]; (face(c,M,150,(0,0),False,'grin',sd=sd+10) if fc else None)
def fix(c,t,k):
    e=at("Einstein's")-.4; p=at('Just')-.1; z=at('pizza')-.35; backdrop(c,'#F2C66A'); put(c,ell(540,1180,640,640),I,'#F6D587',1.1,3,80)
    if t<p:
        u=sm(t,e,e+.35); clockface(c,540-190*u,1130,250,t*.35,k); (einstein(c,lerp(1500,770,u),1330,1.05,k,(-.6,-.2),'smile',60) if u>0 else None); r=at('relativity')-.1; (tag(c,'-38 µS',t,r,p,350,1610,(350,1390),'#D9483B','#FFF6E4',k,-3,120) if t>r else None)
    else: M=handset(c,540,1230,1,.02,4); mapp(c,M,k,0,10); d=sm(t,p+.1,z+.2); pin(c,-160+200*d,330-330*d,.8,M,40,True,k,'grin'); g=pop((t-z)/.25) if t>z else 0; (pizza(c,640,980,.95*g,k,80,.15*math.sin(t*4)) if g>.05 else None)
def ask(c,t,k):
    u=t-sp(6); up=sm(clock.dur-t,0,.3); backdrop(c,'#2B2350'); put(c,ell(540,1180,620,620),I,'#3A3068',1.1,3,80); stars(c,k,9,16,1850); einstein(c,540,1330,1.1,k,(.5*math.sin(u*3),-.4),'smile',60,1.0<u<1.1)
    def a(c,x,y,g): M=mat(x,y,g,-.1); put(c,np.array([(-120,-80),(120,-84),(124,80),(-118,84)],float),M,'#D9483B',2,100,40); put(c,ell(0,4,56,56),M,'#3A2A3A',1,101,14); put(c,ell(0,4,32,32),M,'#7FC4E8',.5,102,12); put(c,np.array([(-90,-110),(-30,-112),(-30,-80),(-90,-80)],float),M,'#8C8375',1,103,30)
    def b(c,x,y,g): M=mat(x,y,g,.1); put(c,stroke(spline([(-104,30),(-96,-70),(0,-120),(96,-70),(104,30)],False),26),M,'#57B85A',1.6,110,24); [put(c,ell(sg*104,50,36,58),M,'#3A2A3A',1.4,112+sg,14) for sg in (-1,1)]
    def d(c,x,y,g): M=mat(x,y,g); put(c,np.array([(-120,-90),(120,-94),(124,90),(-118,94)],float),M,'#F3EBDA',2,120,40); put(c,np.array([(-96,-66),(50,-68),(52,64),(-94,68)],float),M,'#3E4C8C',.6,121,40); [put(c,ell(88,-46+i*46,16,16),M,'#D9483B',.6,122+i,8) for i in range(3)]; put(c,stroke(spline([(-70,44),(-50,14),(-20,30),(10,0)],False),12),M,'#FFD98A',.4,126,14)
    for i,(w,x,y,f) in enumerate((('Which',220,900,a),('gadget',860,900,b),('next',860,1680,d))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; (f(c,x,y+14*math.sin(t*2.4+i*2),g) if g>.05 else None)
SHOTS=[hook,listen,differ,rates,net,fix,ask]
def SOUND():
    w=at('wrong')-.15; s=at("They're")-.2
    return [(at('Without')+.15,'stamp',.7),(at('map')-.25,'pop',.5),(w,'ratchet',.4),(w+1.1,'beep',.3)]+[(sp(1)+.3+i*.5,'tick',.4) for i in range(5)]+[(s,'swish',.5),(s+.5,'beep',.25),(s+1.2,'beep',.25),(at('20,000')-.1,'ding',.3)]+[(sp(2)+.2+i*.42,'tick',.4) for i in range(7)]+[(at('Seriously')-.1,'pop',.6),(sp(3)+.1,'wind',.5),(at('lose')-.15,'stamp',.6),(at('gravity')-.2,'swish',.5),(at('gain')-.15,'stamp',.6),(at('38')-.15,'ding',.4),(at('Ignore')-.15,'swish',.4),(at('10')-.15,'stamp',.5),(at("Einstein's")-.4,'swish',.6),(at('relativity')-.1,'ding',.35),(at('pizza')-.35,'pop',.7)]+[(at(w_)-.05,'pop',.55) for w_ in ('Which','gadget','next')]
