"""011: Olympus Mons."""
from ..kit import *
from ..props import *
EP={'voice': 'af_heart', 'speed': 1.1, 'mood': 'wonder', 'seed': 511}
SAY=[("Nobody has ever climbed this volcano. And it's more than twice as tall as Everest.", 0.28), ("It's Olympus Mons, on Mars. It's about 22 kilometers high. Everest doesn't even reach 9.", 0.28), ("But here's the funny part. The slope is only a few degrees. It's basically a very long walk.", 0.28), ('Why so big? On Earth, the plates move, so one hot spot makes a whole row of volcanoes.', 0.28), ('Mars has no moving plates. So the lava just kept piling up, in the same place.', 0.28), ('And the first footprints up there? Still up for grabs.', 0.28), ('Where should we go next? Tell me in the comments.', 0.45)]
CAP="Nobody|has ever climbed|*this volcano|And it's more than|*twice as tall|*as Everest|It's|*Olympus Mons|on Mars|It's about|*22 kilometers|high|Everest|doesn't even reach|*9|But here's|the funny part|The slope is only|*a few degrees|It's basically|*a very long walk|*Why so big?|On Earth|*the plates move|so one|*hot spot|makes a|*whole row|of volcanoes|Mars has|*no moving plates|So the lava|just kept|*piling up|in the|*same place|And the first|*footprints|up there?|Still|*up for grabs|Where should|*we go next?|Tell me|in the|*comments"
DARK={0,2,3,4,5}
WIPE={1:'#20264A',2:'#F2C9A0',3:'#1F5F7A',4:'#5A2418',5:'#F0B98A',6:'#2B2350'}
from .e004 import mars
from .e007 import everest
from .e018 import astro,suitcase
def olym(c,x,y,s,k,look=(0,0),mouth='smile',sd=0,fc=True,lava=False,shut=False):
    """the giant: very wide, gentle sides, a cliff at the foot, a dent on top"""
    M=mat(x,y,s); put(c,np.array([(-640,300),(-600,190),(-420,60),(-250,-70),(-120,-150),(-60,-160),(-30,-136),(40,-136),(70,-162),(130,-150),(260,-70),(430,60),(600,190),(640,300)],float),M,'#B5532E',2.6,sd,60)
    for i,(w,y0) in enumerate(((540,170),(380,60),(220,-50))): put(c,stroke(spline([(-w,y0+20),(-w*.5,y0-26),(0,y0+10),(w*.5,y0-30),(w,y0+16)],False),16),M,'#9C4426' if i%2 else '#C9683E',.3,sd+1+i,50)
    put(c,ell(5,-142,78,20),M,'#7A2F1C',.4,sd+6,18); (face(c,mat(x,y+30*s,1),300*s,look,shut,mouth,sd=sd+8,size=.14) if fc else None); return M
def redland(c,k,y=1600): backdrop(c,'#F0B98A'); put(c,ell(540,1180,760,700),I,'#F5CBA3',1.,3,90); ground(c,k,y,[(0,'#C9683E',8),(150,'#A84F2C',7)],14)
def hook(c,t,k):
    w=at('twice')-.3; redland(c,k,1640); olym(c,540,1370 if t<w else lerp(1370,1330,sm(t,w,w+.4)),.82,k,(0,-.4) if t<w else (.4,.6),'grin' if t>w else 'smile',60)
    g=pop(clamp((t-.55)/.25)) if t>.55 else 0
    if g>.05 and t<w: M=mat(540,1130,g); put(c,stroke(np.array([(0,0),(0,-190)],float),14),M,'#8E5B34',1.2,100,40); put(c,np.array([(-240,-330),(236,-336),(242,-190),(-238,-186)],float),M,'#FFF6E4',2,101,60); c.save(); c.concat(M); text(c,'CLIMBERS: 0',0,-236,76,'#D9483B',k,5); c.restore()
    if t>w: d=clamp((t-w)/.2); everest(c,270,lerp(900,1620,d*d),.42,k,True,140,'o')
def heights(c,t,k):
    m=at('Mars')+.45; h=at('22')-.15; e=at('Everest',1)-.2; n=at('9')-.15; backdrop(c,'#20264A'); put(c,spline([(-100,300),(400,120),(900,420),(1200,900),(800,1300),(200,1000)]),I,'#2A3160',1.,8,90); stars(c,k,12,24,1100)
    if t<m: mars(c,540,1200,330,t,k,(.2,-.2),False,'smile'); g=pop((t-at('Olympus')+.1)/.25) if t>at('Olympus')-.1 else 0; (put(c,ell(420,1080,74*g,62*g),I,'#9C4426',1.2,60,14),put(c,ell(420,1080,30*g,24*g),I,'#7A2F1C',.4,61,10),tag(c,'HERE!',t,at('Olympus')-.1,m,250,860,(410,1060),'#FFD23F','#6B2417',k,-5,90)) if g>.05 else None; return
    ground(c,k,1700,[(0,'#A84F2C',7)],9); G=1700; H=820*sm(t,h-.35,h+.2); x=1000; put(c,np.array([(x-34,G),(x+34,G),(x+34,G-840),(x-34,G-844)],float),I,'#FFD23F',1.6,20,90); [put(c,stroke(np.array([(x-34,G-i*820/22),(x-34+(44 if i%5==0 else 24),G-i*820/22)]),6),I,'#6B2417',.1,21+i,20) for i in range(23)]
    c.save(); c.translate(0,820-H); M=mat(430,G,1); put(c,np.array([(-560,60),(-500,-120),(-330,-420),(-160,-700),(-60,-800),(-20,-820),(10,-796),(60,-796),(90,-820),(140,-790),(260,-640),(400,-380),(500,-140),(540,60)],float),M,'#B5532E',2.6,50,60); put(c,ell(36,-800,60,16),M,'#7A2F1C',.4,51,18); face(c,mat(460,G-430,1),260,(.2,.4),False,'grin' if t>h else 'smile',sd=52,size=.14); c.restore()
    if t>h: text(c,'22 KM',470,G-160,130*pop((t-h)/.25)+.1,'#FFF6E4',k,5)
    if t>e: d=pop((t-e)/.3); q=820*8.85/22; everest(c,820,G-220*q/480,q/480*min(d,1.05)+.01,k,True,140,'sad' if t>n else 'smile'); (tag(c,'8.8 KM',t,n,sp(2),800,1260,(820,G-q),'#FFF6E4','#6B2417',k,4,74) if t>n else None)
def walker(c,x,y,s,t,k,sd=0,rot=0):
    M=mat(x,y,s,rot); [put(c,stroke(np.array([(0,70),(math.sin(t*6+q)*60,170)]),30),M,'#2B3A67',1.2,sd+int(q),30) for q in (0,math.pi)]; put(c,spline([(-56,80),(-50,-40),(0,-70),(50,-40),(56,80)],n=8),M,'#2E9C8F',1.6,sd+5,30); put(c,np.array([(-50,-40),(-100,-30),(-104,50),(-50,60)],float),M,'#D9483B',1.4,sd+6,30); put(c,ell(6,-116,60,62),M,'#D79A72',1.5,sd+7,14); put(c,spline([(-60,-120),(-40,-176),(20,-186),(70,-150),(20,-140),(-20,-130),(-30,-90)]),M,'#5E3A2A',1,sd+8,20); eye(c,M,34,-118,14,(.4,0),False,sd+9); put(c,stroke(np.array([(80,-40),(100,150)],float),10),M,'#8E5B34',1,sd+12,30); put(c,stroke(np.array([(30,-10),(84,10)],float),22),M,'#2E9C8F',1,sd+13,20)
def slope(c,t,k):
    d=at('few')-.15; w=at('basically')-.1; backdrop(c,'#F2C9A0'); put(c,ell(540,1100,760,640),I,'#F7DAB8',1.,3,90); u=t-sp(2); a=.09; Y=lambda x: 1560-(x-0)*a
    put(c,np.array([(-200,Y(-200)),(1300,Y(1300)),(1300,2100),(-200,2100)],float),I,'#C9683E',2.4,20,70); put(c,np.array([(-200,Y(-200)+120),(1300,Y(1300)+120),(1300,2100),(-200,2100)],float),I,'#A84F2C',1.2,21,70); [put(c,ell(((i*260-u*(60 if t<w else 190))%1500)-200,Y(((i*260-u*(60 if t<w else 190))%1500)-200)+60,40,16),I,'#8E3F22',.4,30+i,12) for i in range(6)]
    X=lerp(-100,430,sm(t,sp(2),sp(2)+1.2)); walker(c,X,Y(X)-185,1.05,t*(1 if t<w else 1.4),k,40,-.06)
    if d<t<w+.2: q=pop((t-d)/.25); put(c,stroke(np.array([(120,1700),(960,1700)],float),12),I,'#FFF6E4',.8,60,60); put(c,stroke(np.array([(120,1700),(960,1700-840*a)],float),12),I,'#FFF6E4',.8,61,60); M=mat(700,1800,q); put(c,np.array([(-220,-66),(216,-70),(222,64),(-218,68)],float),M,'#FFD23F',1.8,62,50); c.save(); c.concat(M); text(c,'A FEW °',0,36,100,'#6B2417',k,5); c.restore()
    if t>w+.2:
        M=mat(830,1240,pop((t-w-.2)/.25)); put(c,stroke(np.array([(0,0),(0,240)],float),16),M,'#8E5B34',1.2,70,40); put(c,np.array([(-190,-140),(130,-144),(210,-60),(132,24),(-188,28)],float),M,'#FFF6E4',2,71,60); c.save(); c.concat(M); text(c,'TOP: FAR',-10,-34,66,'#D9483B',k,5); c.restore()
def mini(c,x,y,s,sd,hot=0.):
    M=mat(x,y,s); put(c,np.array([(-130,0),(-70,-110),(-34,-170),(34,-170),(70,-110),(130,0)],float),M,'#6E5A4A' if not hot else '#8E5B3E',1.8,sd,40); (put(c,spline([(-34,-172),(34,-172),(50,-90),(20,-110),(6,-50),(-18,-104),(-46,-90)]),M,'#EE7B3A',.8,sd+1,20) if hot else put(c,ell(-50,-60,30,18),M,'#5E9A48',.5,sd+2,10))
def plume(c,x,y0,y1,t,sd=0): 
    for i,(w,col) in enumerate(((120,'#D9483B'),(80,'#EE7B3A'),(44,'#FFB03A'))): ys=np.linspace(y0,y1,10); l=x-w*(1-.35*np.linspace(0,1,10))+14*np.sin(ys/70+t*5+i); r=x+w*(1-.35*np.linspace(0,1,10))+14*np.sin(ys/70+t*5+i+1); put(c,np.vstack([np.stack([l,ys],1),np.stack([r,ys],1)[::-1]]),I,col,1. if i==0 else .4,sd+i,40)
def plates(c,t,k):
    m=at('plates')-.2; backdrop(c,'#8FCBE8'); put(c,np.array([(-200,1180),(1300,1172),(1300,1400),(-200,1400)],float),I,'#3E8FC4',1.2,4,80); d=max(0,t-m)*150; put(c,np.array([(-200,1500),(1300,1500),(1300,2100),(-200,2100)],float),I,'#8E3F22',1,5,80); plume(c,700,2000,1500,t,10); q=np.stack([np.linspace(-240,1320,30),1360+14*np.sin((np.linspace(-240,1320,30)+d)/90)],1); put(c,np.vstack([q,[(1320,1520),(-240,1520)]]),I,'#7A5A46',2,14,60); [put(c,stroke(np.array([(((i*170-d)%1530)-220,1440),(((i*170-d)%1530)-130,1440)]),12),I,'#5E4434',.2,15+i,30) for i in range(9)]
    for i in range(4):
        x=700-d+i*165; born=i*165
        if d>=born-1 or i==0: g=clamp((d-born)/90+(.6 if i==0 else 0)); (mini(c,x,1372,g*(1.0-.0*i),30+i*4,1. if 700-x<80 else 0.) if g>.05 else None)
    if t>m: tag(c,'PLATE',t,m,sp(4),230,1690,(230,1500),'#FFF6E4','#6B2417',k,-3,84); u=(t*1.4)%1; put(c,np.array([(470,1590),(330,1590),(330,1550),(240,1614),(330,1678),(330,1638),(470,1638)],float)+[-40*u,-80],I,'#FFD23F',1.4,60,40)
def pile(c,t,k):
    l=at('lava')-.1; n=at('no')-.2 if any(w['word']=='no' for w in clock.words) else sp(4)+.4; backdrop(c,'#F0B98A'); put(c,ell(540,1000,760,600),I,'#F5CBA3',1.,3,90); put(c,np.array([(-200,1500),(1300,1500),(1300,2100),(-200,2100)],float),I,'#8E3F22',1,5,80); plume(c,540,2000,1500,t,10); put(c,np.array([(-240,1380),(1320,1372),(1320,1520),(-240,1520)],float),I,'#A84F2C',2,14,60); g=sm(t,l,sp(5)-.2)*7+1
    for i in range(int(g)+1):
        f=clamp(g-i)
        if f<=0: continue
        w=560-i*62; y=1384-i*78; put(c,spline([(540-w*f,y+20),(540-w*.7*f,y-60*f),(540,y-84*f),(540+w*.7*f,y-60*f),(540+w*f,y+20)],n=8),I,['#B5532E','#C9683E'][i%2] if f>=1 or i<int(g) else '#EE7B3A',1.8,30+i,50)
    if t<l: tag(c,'NOT MOVING',t,sp(4)+.7,l,540,1660,(540,1520),'#FFF6E4','#6B2417',k,-2,84)
    top=1384-(g-1)*78-90; [put(c,ell(540+math.sin(i*2.4)*90*((t*1.3+i*.2)%1),top-240*math.sin(((t*1.3+i*.2)%1)*math.pi*.8),20,20),I,['#EE7B3A','#FFB03A'][i%2],1,60+i,9) for i in range(6)] if t>l else None
    if t>l+.6: face(c,mat(540,1250,1),200,(0,-.4),False,'grin',sd=80)
def foot(c,x,y,s,rot,sd,col='#8E3F22'): M=mat(x,y,s,rot); put(c,spline([(-40,-90),(0,-110),(40,-90),(44,0),(30,40),(-30,40),(-44,0)]),M,col,.3,sd,24); put(c,spline([(-34,64),(34,64),(36,120),(0,140),(-36,120)]),M,col,.3,sd+1,20); [put(c,stroke(np.array([(-26,-70+i*34),(26,-70+i*34)],float),9),M,'#A84F2C',.1,sd+2+i,30) for i in range(3)]
def grabs(c,t,k):
    f=at('footprints')-.1; s=at('Still')-.1; redland(c,k,1160); [put(c,ell(x,y,w,w*.26),I,'#A84F2C',.3,20+i,14) for i,(x,y,w) in enumerate(((160,1330,90),(900,1300,120),(820,1780,140),(140,1720,110)))]
    for i in range(4):
        t0=f+i*.17
        if t>t0: foot(c,430+(i%2)*170,1640-i*130,(1.1-.12*i)*pop((t-t0)/.2)+.01,.06*(1 if i%2 else -1),40+i*6)
    if t>s: g=pop((t-s)/.25); M=mat(540,1080,g); put(c,stroke(np.array([(0,40),(0,-330)],float),16),M,'#C9BFA9',1.2,70,40); put(c,np.array([(8,-330),(260,-316+10*math.sin(t*8)),(250,-170+10*math.sin(t*8+1)),(8,-180)],float),M,'#FFD23F',2,71,40); c.save(); c.concat(M); text(c,'YOU?',134,-218,86,'#6B2417',k,5); c.restore()
def ask(c,t,k):
    u=t-sp(6); up=sm(clock.dur-t,0,.3); backdrop(c,'#2B2350'); put(c,ell(540,1180,620,620),I,'#3A3068',1.1,3,80); stars(c,k,9,22,1850); astro(c,540,1330,1.25,t,k)
    def a(c,x,y,g): put(c,xf(ell(0,0,190*g,40*g),1,rot=-.2,to=(x,y)),I,'#D9B27A',1,70,20); put(c,ell(x,y,100*g,100*g),I,'#E3B778',1.8,71,18); face(c,mat(x,y,1),100*g,(.3,.3),False,'smile',sd=72)
    def b(c,x,y,g): moon(c,x,y,100*g,31); face(c,mat(x,y,1),100*g,(-.3,.3),False,'smile',sd=33)
    def d(c,x,y,g): put(c,ell(x,y,104*g,104*g),I,'#3E6FD9',1.8,81,18); put(c,stroke(np.array([(x-90*g,y+30*g),(x+92*g,y+20*g)]),20*g+1),I,'#6F97EA',.4,82,30); face(c,mat(x,y-10*g,1),104*g,(-.3,-.3),False,'smile',sd=83)
    for i,(w,x,y,f) in enumerate((('Where',240,900,a),('go',860,890,b),('next',850,1660,d))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; (f(c,x,y+14*math.sin(t*2.4+i*2),g) if g>.05 else None)
SHOTS=[hook,heights,slope,plates,pile,grabs,ask]
def SOUND():
    f=at('footprints')-.1; l=at('lava')-.1
    return [(.55,'stamp',.6),(at('twice')-.1,'thud',.6),(at('Olympus')-.1,'pop',.5),(at('22')-.5,'ratchet',.5),(at('Everest',1)-.2,'pop',.5),(at('9')-.15,'creak',.4),(sp(2)+.4,'thud',.25),(sp(2)+.9,'thud',.25),(at('few')-.15,'ding',.35),(at('basically')+.1,'stamp',.5),(at('plates')-.2,'creak',.6),(at('row')-.2,'pop',.5),(sp(4)+.7,'stamp',.5),(l,'bubbles',.6),(l+1.,'boom',.4)]+[(f+i*.17,'thud',.35) for i in range(4)]+[(at('Still')-.1,'swish',.6)]+[(at(w)-.05,'pop',.55) for w in ('Where','go','next')]
