"""006: tardigrades in open space."""
from ..kit import *
from ..props import *
EP={'voice': 'af_heart', 'speed': 1.1, 'mood': 'playful', 'seed': 406}
SAY=[('We sent this animal into open space. No suit. No air.', 0.3), ("It's a tardigrade, about one millimeter long. In 2007, it circled the Earth for 12 days.", 0.25), ('Its trick? Before the trip, it dried out and curled into a ball.', 0.2), ('In that state, its body can slow down to 0.01 percent of normal.', 0.3), ('Shielded from the radiation, 68 percent survived.', 0.3), ('Just add water. A few hours later, it walks off.', 0.4), ('So who should we send next? Tell me in the comments.', 0.45)]
CAP="We sent|this animal|into|*open space|*No suit|*No air|It's a|*tardigrade|about|*one millimeter|long|In 2007|it circled|the Earth|for|*12 days|*Its trick?|Before the trip|it|*dried out|and curled|*into a ball|In that state|its body|can|*slow down|to|*0.01 percent|of normal|*Shielded|from the radiation|*68 percent=68 percent|*survived|*Just add water|A few hours later|it|*walks off|So who should|we|*send next?|Tell me|in the|*comments"
DARK={5}
WIPE={1:'#2E7D7A',2:'#C97B4A',4:'#33407A',5:'#8ED1D6',6:'#2B2350'}
SKIN=('#D9A98C','#C68E72','#EBC8AE'); TUN=('#B98A5E','#9C6F48','#CDA57A')
def bear(c,x,y,s,k,walk=None,look=(0,0),shut=False,rot=0,sd=0,float_=0.,sw=1.,mouth=True,pal=SKIN):
    """a tardigrade from the side, facing right: five plump segments and eight clawed legs"""
    j=np.random.default_rng(k*7+sd); M=mat(x+j.normal(0,.8),y+j.normal(0,.8)-(abs(math.sin(walk))*8*s if walk is not None else 0),s,rot,0,0,1,sw); a,b,h=pal
    def legs(col,off,sg):
        for i in range(4):
            X=-250+i*150+off; w=.32*math.sin((walk or 0)+i*1.6+sg)*(walk is not None)+float_*.4*math.sin(float_*6+i*1.9+sg); L=mat(0,0,1,w,X,90); L.postConcat(M)
            put(c,spline([(X-56,40),(X+56,40),(X+50,170),(X+34,214),(X-34,214),(X-50,170)],n=6),L,col,1.1,i+20+sg,22)
            for q in range(3): put(c,np.array([(X-30+q*24,204),(X-12+q*24,204),(X-10+q*26,252)],float),L,'#5E3A2E',.5,i*3+q+30+sg,30)
    legs(b,44,1.2)
    for i,(X,rx,ry) in enumerate(((-300,120,128),(-170,150,172),(-10,160,186),(150,150,172))): put(c,ell(X,10,rx,ry),M,[a,h][i%2] if i%2 else a,1.3,i+3,24); put(c,ell(X-rx*.1,-ry*.45,rx*.62,ry*.24),M,h,.3,i+8,20)
    legs(a,0,0)
    put(c,spline([(210,-140),(330,-130),(404,-60),(420,20),(384,92),(290,128),(200,110)]),M,a,1.4,14,22); put(c,ell(424,28,52,60),M,b,1.,15,14); put(c,ell(446,30,26,34),M,'#5E3A2E',.4,16,10)
    eye(c,M,330,-40,34,look,shut,17); 
    if mouth: put(c,ell(300,34,30,18),M,'#E58A7C',.2,18,10)
    return M
def tun(c,x,y,s,k,shut=True,sd=0,rot=0):
    """the same animal, dried into a little barrel"""
    j=np.random.default_rng(k+sd); M=mat(x+j.normal(0,.3),y,s,rot); a,b,h=TUN; put(c,spline([(-150,-10),(-130,-110),(-50,-160),(60,-158),(136,-104),(154,0),(120,104),(30,140),(-60,138),(-130,90)]),M,a,2,3+sd,24)
    for i in range(4): X=-92+i*60; put(c,stroke(spline([(X-8,-138+abs(i-1.5)*14),(X+16,0),(X-6,122-abs(i-1.5)*12)],False),12),M,b,.4,5+i+sd,18)
    for i in range(3): put(c,np.array([(-70+i*56,128),(-34+i*56,128),(-50+i*56,160)],float),M,b,.7,10+i+sd,20)
    if shut is not None: eye(c,M,60,-34,30,(0,0),shut,14+sd); eye(c,M,122,-34,22,(0,0),shut,16+sd)
    return M
def capsule(c,x,y,s,rot,sd=0,window=None):
    M=mat(x,y,s,rot); put(c,ell(0,0,170,170),M,'#CFC6B4',2,sd+1,30); put(c,ell(-14,-14,140,140),M,'#E9E1D0',.4,sd+2,28); put(c,ell(10,0,84,84),M,'#5B504A',.8,sd+3,20); put(c,ell(10,0,64,64),M,'#8FD0E6',.3,sd+4,18)
    for a in range(8): put(c,ell(math.cos(a*.785)*152,math.sin(a*.785)*152,10,10),M,'#8C8375',.4,sd+5+a,6)
    for sg in (-1,1): put(c,np.array([(sg*160,-40),(sg*400,-70),(sg*410,40),(sg*164,40)],float),M,'#3F6FB6',1.4,sd+20+sg,60); [put(c,stroke(np.array([(sg*(215+i*62),-54),(sg*(219+i*62),36)],float),7),M,'#A9CDEB',.2,sd+24+i,40) for i in range(3)]
    return M
def dark(c,k,sd=8,n=34): backdrop(c,'#2B2350'); put(c,spline([(-100,300),(400,120),(900,420),(1200,900),(800,1300),(200,1000)]),I,'#352C60',1.,sd,90); stars(c,k,sd,n,1850)
def suit(c,x,y,s,rot):
    M=mat(x,y,s,rot); put(c,spline([(-90,-40),(90,-40),(120,120),(100,240),(60,360),(12,360),(0,250),(-12,360),(-60,360),(-100,240),(-120,120)],n=6),M,'#EFE7D6',1.8,3,28)
    for sg in (-1,1): put(c,stroke(np.array([(sg*86,-10),(sg*190,120)],float),62),M,'#EFE7D6',1.2,5+sg,26); put(c,ell(sg*198,136,34,34),M,'#D9483B',.8,8+sg,10); put(c,ell(sg*38,372,44,26),M,'#D9483B',.8,11+sg,10)
    put(c,ell(0,-120,118,112),M,'#EFE7D6',1.4,14,22); put(c,ell(8,-116,82,72),M,'#6FA0C8',.6,15,18); put(c,stroke(np.array([(-24,-150),(20,-160)],float),12),M,'#FFFFFF',.2,16,12); put(c,np.array([(-46,20),(46,20),(46,84),(-46,84)],float),M,'#C9BFA9',.6,17,24)
def hook(c,t,k):
    ns=at('suit')-.12; na=at('air')-.12; dark(c,k); globe(c,900,1930,420,t*6,.3,20,k,step=40); cam(c,1.0+.07*sm(t,0,4),540,1060)
    q=max(0,t-ns); 
    if t>at('No')-.1: g=pop((t-at('No')+.1)/.25); suit(c,215-520*q*q*1.4,1560+160*q,.62*g+.01,-.2-q*1.6)
    q=max(0,t-na)
    if t>at('No',1)-.1:
        g=pop((t-at('No',1)+.1)/.25); M=mat(860+520*q*q*1.4,1420+100*q,1.0*g+.01,.25+q*2); put(c,spline([(-62,-150),(0,-190),(62,-150),(64,150),(0,176),(-64,150)],n=6),M,'#3F9C8F',1.8,31,26); put(c,np.array([(-24,-220),(24,-220),(24,-174),(-24,-174)],float),M,'#CFC6B4',.8,32,20); c.save(); c.concat(M); text(c,'AIR',0,28,62,'#FFF6E4',k); c.restore()
    bear(c,540+10*math.sin(t*1.3),1090+22*math.sin(t*2),.86,k,look=(.2+.6*math.sin(t*2),-.2),shut=1.95<t<2.05,rot=-.14+.06*math.sin(t*1.5),float_=1+.0*t,sd=2)
def orbit(c,t,k):
    y=at('In')-.12
    if t<y:
        u=t-sp(1); backdrop(c,'#2E7D7A'); put(c,ell(540,1130,620,620),I,'#3A918D',1.1,3,80); m=at('one')-.1; g=pop((u+.05)/.3); 
        lens=mat(540,1090,g); H_=mat(540,1090,g,.72); put(c,np.array([(440,-44),(860,-52),(860,52),(440,44)],float),H_,'#8E4A2E',2.4,5,60); put(c,ell(0,0,470,470),lens,'#E9C46A',2.4,6,40); put(c,ell(0,0,420,420),lens,'#F4EBD6',.8,7,38)
        c.save(); P=path(ell(540,1090,418*g,418*g)); c.clipPath(P,True); bear(c,520,1080,.78,k,walk=t*5,look=(.5,.1),shut=1.4<u<1.5,sd=2)
        if t>m:
            q=sm(t,m,m+.5); x0,x1=210,lerp(210,872,q); put(c,np.array([(x0,1330),(x1,1326),(x1,1420),(x0,1424)],float),I,'#FFD23F',1.4,9,70); [put(c,stroke(np.array([(X,1330),(X,1330+(46 if i%5==0 else 26))]),7),I,'#6B2417',.1,i,30) for i,X in enumerate(np.linspace(230,850,11)) if X<x1-6]
        c.restore()
        tag(c,'1 MILLIMETER',t,m+.25,y,540,1665,(540,1420),'#FFF6E4','#1C5F5C',k,-2,82)
    else:
        u=t-y; dark(c,k,14); cx,cy=540,1200; d=at('12')-.05; A=math.tau*(-.3+u*.42); globe(c,cx,cy,270,-20+u*40,.41,10,k,step=28,clouds=True)
        for i in range(40): a=math.tau*i/40; put(c,stroke(np.array([(cx+math.cos(a)*430,cy+math.sin(a)*430),(cx+math.cos(a+.08)*430,cy+math.sin(a+.08)*430)]),10),I,'#F3E2C6',.5,i,30)
        X,Y=cx+math.cos(A)*430,cy+math.sin(A)*430; M=capsule(c,X,Y,.50,A+math.pi/2); c.save(); c.concat(M); c.clipPath(path(ell(10,0,64,64)),True); bear(c,-26,26,.20,k,look=(.4,0),sd=5); c.restore()
        if t>d:
            n=int(clamp((t-d)/.55)*11.99)+1; q=pop((t-d)/.2); M=mat(540,1200,q,-.05); put(c,np.array([(-140,-150),(138,-156),(146,150),(-138,146)],float),M,'#FFF6E4',2.4,3,60); put(c,np.array([(-140,-150),(138,-156),(140,-92),(-140,-86)],float),M,'#D9483B',.5,4,60); c.save(); c.concat(M); text(c,str(n),0,98,170,'#3A2A3A',k,n+3); text(c,'DAY',0,-104,50,'#FFF6E4',k,3); c.restore()
def drying(c,t,k):
    u=t-sp(2); d=at('dried')-.1; b=at('curled')+.05; backdrop(c,'#C97B4A'); put(c,ell(540,1150,600,600),I,'#DB9460',1.1,3,80); ground(c,k,1530,[(0,'#A65B34',8),(180,'#8A4526',7)],12); dry=sm(t,d,d+.55); r=np.random.default_rng(4)
    for i in range(14):                                # the water leaves
        s=d+.1+i*.05; q=t-s
        if 0<q<1.1: x=540+r.uniform(-300,300); y=1200-620*q-60; w=26*(1-q/1.1)+4; put(c,xf(spline([(0,-1.5),(.42,-.72),(.86,.05),(.72,.72),(0,1.),(-.72,.72),(-.86,.05),(-.42,-.72)],n=6)*w,1,to=(x,y)),I,'#7FC4E8',1.1,i,10)
    if t<b: bear(c,540-20*dry,1300+40*dry,lerp(.9,.72,dry),k,look=(.3,-.6) if t<d else (0,.5),shut=.5<u<.6,sw=lerp(1,.78,dry),sd=2,pal=SKIN if dry<.5 else TUN,walk=None)
    else: g=pop((t-b)/.28); tun(c,540,1400,lerp(1.7,1.32,g),k,rot=(1-g)*1.4)
    if t>b+.05 and t<b+.6: [put(c,stroke(np.array([(540+math.cos(a)*270,1390+math.sin(a)*250),(540+math.cos(a)*340,1390+math.sin(a)*320)]),16),I,'#FFD23F',1.,i,20) for i,a in enumerate((-2.6,-2.1,-1.57,-1.04,-.55))]
def slow(c,t,k):
    s=at('slow')-.1; z=at('0.01')-.05; backdrop(c,'#9C5A3A' if False else '#7A4A6E'); put(c,ell(540,1010,520,520),I,'#8C5A80',1.1,3,80); ground(c,k,1560,[(0,'#5C3654',8),(170,'#482A44',7)],12); g=sm(t,s,z+.35); cx,cy=540,1130; a=lerp(math.tau*.985,math.pi+.02,g)+.02*math.sin(t*30)*(1-g)
    put(c,np.vstack([polar(cx,cy,lambda q:390,30,math.pi,math.tau),[(cx+390,cy+46),(cx-390,cy+46)]]),I,'#FFF6E4',2.4,4,40)
    for i,col in enumerate(('#7FC4E8','#8FC77A','#FFD23F','#EE7B3A','#D9483B')): a0,a1=math.pi+i*math.pi/5+.02,math.pi+(i+1)*math.pi/5-.02; put(c,np.vstack([polar(cx,cy,lambda q:352,8,a0,a1),polar(cx,cy,lambda q:240,8,a0,a1)[::-1]]),I,col,.5,i+5,40)
    put(c,stroke(np.array([(cx-math.cos(a)*50,cy-math.sin(a)*50),(cx+math.cos(a)*320,cy+math.sin(a)*320)]),[30,8]),I,'#3A2A3A',1.6,11,40); put(c,ell(cx,cy,42,42),I,'#D9483B',1.2,12,12)
    text(c,'0%',cx-270,cy+120,70,'#FFF6E4',k,3); text(c,'100%',cx+250,cy+120,70,'#FFF6E4',k,4)
    tun(c,540,1570,1.1,3); 
    if t>z:
        for i in range(3): q=((t-z)*.7+i*.33)%1; text(c,'z',720+q*110,1470-q*190,(60+50*q),'#F3E2C6',k,i+3)
def shield(c,t,k):
    u=t-sp(4); n=at('68')-.05; sv=at('survived')-.05; dark(c,k,18,20)
    if t<n:
        sun(c,120,700,150,t,k,(.8,.5),rays=12,mouth='flat'); g=pop((u+.1)/.3); M=mat(520,1180,g,-.62)
        for i in range(5):                             # what comes in and what is turned away
            o=np.array([250+i*30,790-i*22]); d=np.array([.62,.78]); f=((t*1.6+i*.21)%1); p=o+d*(330*f)+[i*52-60,-(i*40)+40]; put(c,stroke(np.array([p,p+d*90]),18),I,'#FFD23F',1.,i,30)
        put(c,np.vstack([polar(0,0,lambda q:360,24,math.pi,math.tau),polar(0,0,lambda q:262,24,math.pi,math.tau)[::-1]]),M,'#CFC6B4',2.4,4,50); put(c,np.vstack([polar(0,0,lambda q:336,24,math.pi+.05,math.tau-.05),polar(0,0,lambda q:300,24,math.pi+.05,math.tau-.05)[::-1]]),M,'#8C8375',.4,5,50)
        tun(c,590,1340,1.0,k,sd=3)
    else:
        w=int(clamp((t-n)/.7)*68.99); r=np.random.default_rng(9); awake=set(r.permutation(100)[:68][:w].tolist()); j=np.random.default_rng(k)
        for i in range(100):
            X,Y=126+(i%10)*92,800+(i//10)*92; on=i in awake; up=0
            if on: up=abs(math.sin(t*9+i*1.3))*12*(t>sv); put(c,spline([(-34,8),(-28,-22),(0,-32),(28,-24),(38,2),(28,24),(-26,26)],n=4)+[X,Y-up],I,SKIN[0] if i%2 else SKIN[2],1.,i,16); put(c,ell(X+14,Y-8-up,9,9),I,'#1B110E',.2,i+1,6); [put(c,stroke(np.array([(X+q,Y+20-up),(X+q,Y+36-up)],float),11),I,SKIN[1],.4,i+q,14) for q in (-20,0,20)]
            else: put(c,spline([(-24,0),(-18,-22),(6,-26),(24,-10),(22,14),(0,24),(-20,18)],n=4)+[X,Y+4],I,'#5B4A6E',.8,i,16)
def water(c,t,k):
    u=t-sp(5); h=at('water')-.02; w=at('walks')-.25; few=at('few'); backdrop(c,'#8ED1D6'); put(c,ell(540,1150,620,620),I,'#A4DCDD',1.1,3,80); 
    for i,(x,y,s) in enumerate(((90,1500,210),(300,1540,150),(860,1530,200),(1010,1500,250))): grass(c,x,y,s,i+4,k,['#5F9A48','#7DB05A','#4C8440'])
    ground(c,k,1530,[(0,'#5F9A48',8),(170,'#4C8440',7)],12); q=clamp((t-h+.35)/.35)
    if t<h: put(c,xf(spline([(0,-1.5),(.42,-.72),(.86,.05),(.72,.72),(0,1.),(-.72,.72),(-.86,.05),(-.42,-.72)],n=6)*110,1,to=(540,lerp(680,1240,q*q) if t>h-.35 else 680+10*math.sin(t*8))),I,'#3E8FC4',1.8,4,20)
    full=sm(t,few+.1,few+.75)
    if t>h:
        g=pop((t-h)/.3); put(c,ell(540,1520,lerp(60,430,g),lerp(12,66,g)),I,'#3E8FC4',1.2,5,24); put(c,ell(520,1512,lerp(40,330,g),lerp(8,44,g)),I,'#7FC4E8',.3,6,22)
        if t<h+.45:
            for i in range(9): a=-math.pi*(i+.5)/9; d=(t-h)*760; put(c,ell(540+math.cos(a)*d,1440+math.sin(a)*d+900*(t-h)**2,20,24),I,'#7FC4E8',1,i,9)
    if full<.5: tun(c,540,1430,1.15*(1+.25*full),k,shut=t<few+.05,rot=.05*math.sin(t*20)*(t>few-.2))
    else:
        g=pop((full-.5)*2); m=max(0,t-w); bear(c,540+m*720,1410,.80*lerp(.8,1,g),k,walk=t*9 if m>0 else None,look=(.7,.1),shut=few+.9<t<few+1.0,sw=lerp(.7,1,g),sd=2)
        for i in range(int(m*6)): put(c,ell(560+i*92-120,1610+8*(i%2),26,12),I,'#3C6E34',.3,i,10)
def ask(c,t,k):
    from . import e016
    u=t-sp(6); up=sm(clock.dur-t,0,.3); dark(c,k,22); globe(c,540,2080,520,t*6,.3,20,k,step=44)
    bear(c,520+12*math.sin(t*1.3),1270+18*math.sin(t*2),.62,k,look=(.6*math.sin(u*3),-.6),shut=1.5<u<1.6,rot=-.1+.05*math.sin(t*1.5),float_=1.,sd=2)
    for i,(w,x,y,f) in enumerate((('who',220,880,e016.snail),('send',800,900,e016.flamingo),('next',800,1640,e016.narwhal))):
        t0=at(w)-.05
        if t<=t0: continue
        g=pop((t-t0)/.25)*up; yy=y+14*math.sin(t*2.4+i*2); 
        if g<.05: continue
        M=skia.Matrix(); M.preTranslate(x,yy); M.preRotate(6*math.sin(t*2+i)); M.preScale(g*(.8,.62,.8)[i],g*(.8,.62,.8)[i]); f(c,M); R=(210,235,0)[i]*g
        if R: hx,hy=(x+122*g,yy-20*g) if i==0 else (x+74*g,yy-150*g); P=path(ell(hx,hy,(120,84)[i]*g,(120,84)[i]*g)); c.drawPath(P,skia.Paint(Color=skia.Color4f(.75,.90,1,.26),AntiAlias=True)); c.drawPath(P,skia.Paint(Color=skia.Color4f(1,1,1,.75),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=7))
SHOTS=[hook,orbit,drying,slow,shield,water,ask]
def SOUND():
    d=at('dried')-.1; b=at('curled')+.05; n=at('68')-.05; h=at('water'); f=at('few'); w=at('walks')-.25
    x=[(0,'hum',.45),(at('suit')-.1,'swish',.6),(at('air')-.1,'swish',.6),(sp(1),'pop',.5),(at('one')-.1,'ratchet',.35),(at('In')-.12,'swish',.6),(at('12')-.05,'ratchet',.4),(d,'flame',.4),(b,'squish',.7),(b+.1,'pop',.6)]
    x+=[(at('slow')-.1,'creak',.5),(at('0.01')+.3,'tick',.6)]+[(sp(4)+i*.28,'tick',.4) for i in range(5)]+[(n,'ratchet',.4),(at('survived')-.05,'ding',.35),(h,'bubbles',.7),(h,'squish',.6),(f+.4,'pop',.7)]+[(w+i*.18,'squish',.3) for i in range(6)]
    return x+[(at(w_)-.05,'pop',.55) for w_ in ('who','send','next')]
