"""005: half a million kilos of cloud."""
from ..kit import *
from ..props import *
EP={'voice': 'af_bella', 'speed': 1.08, 'mood': 'wonder', 'seed': 505}
SAY=[('Something over your head could weigh 500,000 kilograms.', 0.28), ("Look up. It's a cloud.", 0.28), ("Take one that's a kilometer on every side. Each cubic meter holds just half a gram of water.", 0.28), ('But there are a billion cubic meters in there. That adds up to 500 tons.', 0.28), ("So why doesn't it fall on you? The same amount of dry air weighs even more. So the cloud floats.", 0.28), ('Half a million kilos, held up by air.', 0.28), ('What else in the sky makes you curious? Tell me in the comments.', 0.45)]
CAP="Something|over your head|could weigh|*500,000|*kilograms|*Look up|It's|*a cloud|Take one|that's|*a kilometer|on every side|Each|cubic meter|holds just|*half a gram|of water|But there are|*a billion|cubic meters|in there|That adds up to|*500 tons|So why|*doesn't it fall|on you?|The same amount|of dry air|weighs|*even more|So the cloud|*floats|Half a|*million kilos|held up|*by air|What else|in the sky|makes you|*curious?|Tell me|in the|*comments"
DARK={0,1,3,5}
WIPE={1:'#8FCBE8',2:'#2F6F9F',3:'#F2C66A',4:'#39508E',5:'#8FCBE8',6:'#3F2A6B'}
from .e020 import person
from .e003 import drop
from .e022 import leaf
def fluff(c,x,y,w,k,look=(0,0),shut=False,mouth='smile',col='#FFFFFF',sd=0,fc=True,grey=True):
    """one big friendly cloud, w wide"""
    (put(c,spline([(-.50,.06),(-.36,-.06),(.0,-.02),(.36,-.06),(.50,.06),(.30,.24),(-.30,.24)])*w,mat(x,y,1),'#C9DCE6',1.6,sd+1,w*.06) if grey else None)
    for i,(a,b,r) in enumerate(((-.33,-.02,.15),(.34,-.02,.15),(-.17,-.13,.17),(.18,-.12,.18),(.0,-.19,.18),(.0,.02,.22))): put(c,ell(a*w,b*w,r*w,r*w),mat(x,y,1),col,1.1,sd+3+i,r*w*.2)
    if fc: face(c,mat(x,y+.0*w,1),w*.24,look,shut,mouth,sd=sd+30,size=.17)
def weight(c,x,y,s,k,sd=0,rot=0,lab='KG'): M=mat(x,y,s,rot); put(c,stroke(spline([(-56,-130),(-50,-210),(50,-210),(56,-130)],False),34),M,'#4C4458',1.6,sd,24); put(c,np.array([(-130,-140),(130,-144),(190,150),(-190,154)],float),M,'#3A3444',2.4,sd+1,50); c.save(); c.concat(M); text(c,lab,0,60,120,'#F2C66A',k,sd+3); c.restore()
def field(c,k,y=1600): ground(c,k,y,[(0,'#7DB35A',8),(150,'#5E9A48',7)],14)
def hook(c,t,k):
    w=at('weigh')-.3; backdrop(c,'#BFE3EE'); field(c,k); g=sm(t,w,w+.4); y=lerp(520,1010,min(1,g))+14*math.sin(t*5); put(c,ell(540,1640,lerp(60,260,g),40),I,'#4A7F3A',.2,9,24)
    if g>0: put(c,stroke(np.array([(540,500),(540,y-190)],float),14),I,'#8E6B3F',1,8,40); weight(c,540,y,1.0,k,60,.06*math.sin(t*3.1)); 
    person(c,540,1500,.62,k,(0,-.8),False,'o' if t>w else 'smile')
def look(c,t,k):
    u=t-sp(1); backdrop(c,'#8FCBE8'); field(c,k,1720); g=pop(clamp(u/.35)); [put(c,stroke(np.array([(540+math.cos(a)*r0,1090+math.sin(a)*r0),(540+math.cos(a)*(r0+80),1090+math.sin(a)*(r0+80))]),18),I,'#FFF6E4',.8,30+i,40) for i,(a,r0) in enumerate([(i*math.tau/16+t*.15,470) for i in range(16)])]; fluff(c,540,1120,820*g,k,(0,.4),.9<u<1.0,'grin')
def box(c,x,y,s,M=I,col='#FFF6E4',sd=5,w=14):
    d=s*.42; A=[(x-s,y+s),(x+s,y+s),(x+s,y-s),(x-s,y-s)]; B=[(a+d*1.0,b-d) for a,b in A]
    for i,(p,q) in enumerate([(B[0],B[1]),(B[1],B[2]),(B[2],B[3]),(B[3],B[0])]+[(A[j],B[j]) for j in range(4)]+[(A[j],A[(j+1)%4]) for j in range(4)]): put(c,stroke(np.array([p,q],float),w),M,col if i>3 else '#C9DCE6',.8,sd+i,60)
def cube(c,t,k):
    e=at('Each')-.2; h=at('half')-.15; km=at('kilometer')-.15; backdrop(c,'#2F6F9F'); put(c,ell(540,1180,640,640),I,'#3A7DAF',1.1,3,80)
    if t<e:
        fluff(c,540,1220,560,k,(.3*math.sin(t*2),.2),False,'smile'); g=sm(t,sp(2)+.3,km); (box(c,470,1270,330*g) if g>.05 else None)
        for i,(x,y,r) in enumerate(((470,1720,0),(130+800+40,1390,-.0),(100,1000,0))):
            t0=km+i*.16
            if t>t0 and i<2: q=pop((t-t0)/.25); M=mat((470,860)[i],(1700,1610)[i] if i==0 else 850,q); put(c,np.array([(-150,-56),(146,-60),(152,54),(-148,58)],float),M,'#FFD23F',1.6,40+i,50); c.save(); c.concat(M); text(c,'1 KM',0,30,86,'#6B2417',k,i+3); c.restore()
    else:
        q=pop((t-e)/.3); box(c,480,1230,270*q,sd=20,w=18)
        for i in range(9): r=np.random.default_rng(i); x,y=480+r.uniform(-180,240),1200+r.uniform(-240,180); cloud(c,x+10*math.sin(t+i),y,170*q,i+50,'#E6F1F6')
        if t>h: g=pop((t-h)/.25); M=mat(540,1360,g); put(c,np.vstack([ell(-20,60,120,46),]),M,'#C9BFA9',1.8,60,20); put(c,stroke(np.array([(90,56),(330,20)],float),30),M,'#C9BFA9',1.6,61,40); drop(c,520,1380,52*g,'#4AA3DF',62); M2=mat(540,1680,g); put(c,np.array([(-230,-66),(226,-70),(232,64),(-228,68)],float),M2,'#FFD23F',1.6,70,50); c.save(); c.concat(M2); text(c,'0.5 GRAM',0,34,98,'#6B2417',k,8); c.restore()
def billion(c,t,k):
    b=at('billion')-.15; a=at('adds')-.2; f=at('500')-.15; u=t-sp(3)
    if t<a:
        z=lerp(1.7,1,sm(t,sp(3),b+.5)); backdrop(c,'#F2C66A'); put(c,ell(540,1180,640,640),I,'#F6D587',1.1,3,80); c.save(); cam(c,z,540,1190)
        for j in range(8):
            for i in range(8):
                x,y=134+i*116,800+j*112; d=math.hypot(i-3.5,j-3.5)*.09; g=pop(clamp((u-d)/.25))
                if g>.05: put(c,np.array([(-46,-46),(46,-46),(46,46),(-46,46)],float)*1.,mat(x,y,g),'#7FB6DD',1.2,i+j*8,40); put(c,np.array([(-46,-46),(-30,-62),(62,-62),(46,-46)],float),mat(x,y,g),'#BFE3F6',.5,i+j*8+70,40); drop(c,x,y+4,15*g,'#2F6FA8',i+j)
        c.restore()
        if t>b: text(c,f'{int(1e9*sm(t,b,b+.6)):,}',540,1790,130*pop((t-b)/.25)+.1,'#6B2417',k,9)
    else:
        backdrop(c,'#F2C66A'); put(c,ell(540,1180,640,640),I,'#F6D587',1.1,3,80); ground(c,k,1700,[(0,'#C98A3A',7)],9); y=1390; d=clamp((t-f+.3)/.3); sq=16*math.exp(-max(0,t-f)*5)*math.cos((t-f)*22)*(t>f); y+=sq
        put(c,np.array([(130,y),(950,y-6),(1000,1720),(80,1724)],float),I,'#D9483B',2.4,4,90); put(c,np.array([(90,y-44),(990,y-50),(996,y+24),(86,y+28)],float),I,'#3B4754',2,5,90); put(c,np.array([(290,y+66),(790,y+62),(796,y+240),(286,y+244)],float),I,'#FFF6E4',.8,6,70); text(c,f'{int(500*sm(t,f,f+.4))} T',540,y+202,140,'#1D1A20',k,8); fluff(c,540,lerp(700,y-190,d*d),700,k,(0,.6),False,'o' if t>f else 'smile')
def scales(c,t,k):
    m=at('same')-.15; e=at('more')-.35; fl=at('floats')-.1; u=t-sp(4); backdrop(c,'#39508E'); put(c,ell(540,1180,640,640),I,'#465FA3',1.1,3,80)
    if t<m:
        field(c,k,1720); person(c,540,1600,.55,k,(0,-.8),False,'o'); fluff(c,540,1010+20*math.sin(u*5),640,k,(0,.7),False,'smile'); q=pop((t-at("doesn't")+.1)/.25) if t>at("doesn't")-.1 else 0; (text(c,'?',880,1340,240*q,'#FFD23F',k,5) if q>.05 else None); return
    ang=lerp(-.0,.17,sm(t,e,e+.6))+.02*math.sin(t*3); P=np.array([540,1010]); put(c,np.array([(500,1000),(580,1000),(610,1700),(470,1700)],float),I,'#C9A24A',2,4,60); put(c,np.array([(330,1690),(750,1690),(790,1760),(290,1760)],float),I,'#A8843A',2,5,60); A=[P+np.array([sg*350*math.cos(ang),sg*350*math.sin(ang)]) for sg in (-1,1)]; put(c,stroke(np.array(A),34),I,'#E9C46A',2,6,60); put(c,ell(*P,44,44),I,'#D9483B',1.4,7,12)
    rise=sm(t,fl,fl+.8)*230
    for i,a in enumerate(A): b=a+[0,330]; [put(c,stroke(np.array([a,b+[sg*140,0]]),8),I,'#F3E2C6',.6,10+i*2+sg,60) for sg in (-1,1)]; put(c,spline([(b[0]-170,b[1]-6),(b[0]+170,b[1]-6),(b[0]+110,b[1]+62),(b[0]-110,b[1]+62)],n=6),I,'#C9A24A',1.8,16+i,40)
    b=A[0]+[0,330]; fluff(c,b[0]+10,b[1]-70-rise,330,k,(.5,-.2),False,'grin' if t>fl else 'smile'); g=pop((t-at('dry')+.4)/.25) if t>at('dry')-.4 else 0; b=A[1]+[0,330]
    if g>.05: M=mat(b[0],b[1]-126,g); put(c,np.array([(-124,-120),(120,-124),(126,118),(-122,120)],float),M,'#F2A93A',1.8,30,50); c.save(); c.concat(M); text(c,'DRY',0,-14,88,'#6B2417',k,3); text(c,'AIR',0,78,88,'#6B2417',k,4); c.restore()
def held(c,t,k):
    b=at('air',1)-.2 if sum(1 for w in clock.words if w['word'].strip('.,').lower()=='air')>1 else at('air')-.2; backdrop(c,'#8FCBE8'); field(c,k,1720); y=960+16*math.sin(t*3); fluff(c,540,y,760,k,(0,.4),False,'grin'); r=np.random.default_rng(3)
    for i in range(12): x=130+i*75; Y=1560-((t*300+i*137)%430); a=np.linspace(0,1,10); put(c,stroke(np.stack([x+18*np.sin(a*6+t*4+i),Y+a*120],1),13),I,'#FFFFFF' if i%2 else '#D3ECF6',.8,i+20,40); put(c,np.array([(x-24,Y+8),(x,Y-34),(x+24,Y+8)],float),I,'#FFFFFF' if i%2 else '#D3ECF6',.8,i+40,20)
    person(c,540,1640,.42,k,(0,-.7),False,'smile')
def ask(c,t,k):
    u=t-sp(6); up=sm(clock.dur-t,0,.3); backdrop(c,'#3F2A6B'); put(c,ell(540,1180,620,620),I,'#4F3A7B',1.1,3,80); stars(c,k,9,20,1850); fluff(c,540,1290,520,k,(.5*math.sin(u*3),-.4),1.2<u<1.3,'smile')
    def s(c,x,y,g): sun(c,x,y,100*g,t,k,(.3,.3),rays=12)
    def m(c,x,y,g): moon(c,x,y,96*g,31); face(c,mat(x,y,1),96*g,(-.3,.3),False,'smile',sd=33)
    def st(c,x,y,g): M=mat(x,y,g,.2*math.sin(t*2)); put(c,star(0,0,120,5,.5),M,'#FFD23F',1.6,50,30); face(c,M,88,(-.3,-.3),False,'smile',sd=52)
    for i,(w,x,y,f) in enumerate((('else',220,880,s),('sky',860,870,m),('curious',840,1660,st))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; (f(c,x,y+14*math.sin(t*2.4+i*2),g) if g>.05 else None)
SHOTS=[hook,look,cube,billion,scales,held,ask]
def SOUND():
    f=at('500')-.15; fl=at('floats')-.1
    return [(at('weigh')-.3,'creak',.6),(at('500,000')-.1,'thud',.5),(sp(1)+.05,'pop',.7),(at('kilometer')-.15,'stamp',.5),(at('Each')-.2,'pop',.5),(at('half')-.15,'drip' if False else 'ding',.35),(sp(3)+.1,'ratchet',.4),(at('billion')-.15,'ding',.3),(f,'thud',.8),(at('dry')-.4,'pop',.5),(at('more')-.35,'creak',.6),(fl,'swish',.5),(sp(5),'wind',.6)]+[(at(w)-.05,'pop',.55) for w in ('else','sky','curious')]
