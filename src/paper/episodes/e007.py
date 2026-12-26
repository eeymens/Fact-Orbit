"""007: a teaspoon of neutron star."""
from ..kit import *
from ..props import *
EP={'voice': 'af_bella', 'speed': 1.1, 'mood': 'playful', 'seed': 507}
SAY=[('Never stir this star into your tea. One teaspoon weighs as much as Mount Everest.', 0.28), ("It's a neutron star. It's what's left when a giant star collapses.", 0.28), ('The crush is so strong that electrons get squeezed into protons. And together, they turn into neutrons.', 0.28), ("It holds more mass than the Sun, in a ball about 20 kilometers across. That's the size of a city.", 0.28), ("So if anyone offers you a spoonful, say no. Your cup can't take it.", 0.28), ('What should we put on the scale next? Tell me in the comments.', 0.45)]
CAP="Never stir|*this star|into|*your tea|One teaspoon|weighs|as much as|*Mount Everest|It's|*a neutron star|It's what's left|when a giant star|*collapses|The crush|is so strong|that|*electrons|get squeezed|*into protons|And together|they turn into|*neutrons|It holds|*more mass|*than the Sun|in a ball|about|*20 kilometers|across|That's|*the size of a city|So if anyone|offers you|*a spoonful|say no|Your cup|*can't take it|What should we put|*on the scale|next?|Tell me|in the|*comments"
DARK={0,4}
WIPE={1:'#1C2147',2:'#5A2E6B',3:'#20264A',4:'#F2D9A0',5:'#3F2A6B'}
def nstar(c,x,y,r,t,k,look=(0,0),shut=False,mouth='smile',sd=0,rays=True):
    """a small, very bright, very heavy star"""
    if rays: [put(c,stroke(np.array([(x+math.cos(a)*r*1.18,y+math.sin(a)*r*1.18),(x+math.cos(a)*r*(1.42+.10*(i%2)),y+math.sin(a)*r*(1.42+.10*(i%2)))]),max(4,r*.09)),I,'#BFE3F6',.7,sd+30+i,30) for i,a in enumerate(np.linspace(0,math.tau,14,endpoint=False)+t*.5)]
    put(c,ell(x,y,r,r),I,'#8FC4EE',2,sd,max(8,r*.16)); put(c,ell(x-r*.08,y-r*.08,r*.8,r*.8),I,'#CFE8FA',.5,sd+1,max(8,r*.16)); face(c,mat(x,y,1),r*.95,look,shut,mouth,sd=sd+2)
def cup(c,x,y,s,k,sd=0,tea=True,rot=0,crack=0.):
    M=mat(x,y,s,rot); put(c,stroke(spline([(200,-60),(300,-50),(300,80),(170,110)],False),36),M,'#FFF6E4',1.6,sd,30); put(c,spline([(-220,-110),(220,-110),(190,90),(110,170),(-110,170),(-190,90)],n=6),M,'#FFF6E4',2.4,sd+1,40); put(c,ell(0,-110,220,48),M,'#F3E2C6',.8,sd+2,24); (put(c,ell(0,-104,196,36),M,'#B5653A',.4,sd+3,24) if tea else None); [put(c,ell(-110+i*73,20,24,24),M,'#D9483B',.5,sd+4+i,9) for i in range(4)]
    if crack: put(c,stroke(np.array([(-40,-90),(-10,-30),(-50,20),(0,80),(-30,150)],float)[:max(2,int(5*crack))],12),M,'#3A2A3A',.1,sd+9,40)
def spoon(c,x,y,s,rot,sd=0,load=None): M=mat(x,y,s,rot); put(c,stroke(np.array([(60,0),(420,-60)],float),26),M,'#B9C0C8',1.6,sd,40); put(c,ell(0,10,104,56),M,'#B9C0C8',1.8,sd+1,18); put(c,ell(0,2,84,40),M,'#DCE1E6',.4,sd+2,18); return M
def everest(c,x,y,s,k,fc=True,sd=0,mouth='smile'):
    M=mat(x,y,s); put(c,np.array([(-420,220),(-250,0),(-190,40),(-20,-260),(70,-130),(130,-170),(300,40),(420,220)],float),M,'#6F7FA8',2.4,sd,50); put(c,np.array([(-20,-260),(70,-130),(130,-170),(200,-84),(120,-60),(70,-20),(10,-80),(-50,-20),(-110,-100)],float),M,'#F7FBFC',.8,sd+1,40); (face(c,mat(x,y+70*s,1),220*s,(0,-.3),False,mouth,sd=sd+4,size=.14) if fc else None)
def table(c,k,y=1560): put(c,np.array([(-200,y),(1300,y-8),(1300,2000),(-200,2000)],float),I,'#B5703F',2,7,90); put(c,np.array([(-200,y+70),(1300,y+62),(1300,2000),(-200,2000)],float),I,'#9C5A36',1,8,90)
def hook(c,t,k):
    s=at('teaspoon')-.25
    if t<s:
        a=t*5; backdrop(c,'#BFE3EE'); put(c,ell(540,1120,600,600),I,'#D3EDF4',1.1,3,80); table(c,k); cup(c,500,1430,1.15,k,60); x,y=500+60*math.cos(a),1190+14*math.sin(a); nstar(c,x,y,92,t,k,(0,.2),False,'grin',100); spoon(c,x+90,y+70,.9,-.5,140)
    else:
        backdrop(c,'#BFE3EE'); w=at('Everest')-.4; ground(c,k,1740,[(0,'#7DB35A',7)],9); P=np.array([540,1090]); ang=.05*math.sin((t-w)*7)*math.exp(-max(0,t-w)*2.5) if t>w else -.20; put(c,np.array([(505,1080),(575,1080),(600,1740),(480,1740)],float),I,'#C9A24A',2,4,60); A=[P+np.array([sg*330*math.cos(ang),sg*330*math.sin(ang)]) for sg in (-1,1)]; put(c,stroke(np.array(A),36),I,'#E9C46A',2,6,60); put(c,ell(*P,44,44),I,'#D9483B',1.4,7,12)
        for i,a in enumerate(A): q=a+[0,300]; [put(c,stroke(np.array([a,q+[sg*150,0]]),8),I,'#8E6B3F',.6,10+i*2+sg,60) for sg in (-1,1)]; put(c,spline([(q[0]-180,q[1]-6),(q[0]+180,q[1]-6),(q[0]+110,q[1]+62),(q[0]-110,q[1]+62)],n=6),I,'#C9A24A',1.8,16+i,40)
        q=A[0]+[0,300]; spoon(c,q[0]-60,q[1]-52,.42,.0,60); nstar(c,q[0]-60,q[1]-92,46,t,k,(.5,0),False,'grin',100)
        if t>w: q=A[1]+[0,300]; d=clamp((t-w)/.18); everest(c,q[0],q[1]-100-700*(1-d),.42,k,True,140,'o')
def collapse(c,t,k):
    g=at('giant')-.2; x=at('collapses')-.1; backdrop(c,'#1C2147'); put(c,spline([(-100,300),(400,120),(900,420),(1200,900),(800,1300),(200,1000)]),I,'#262C5A',1.,8,90); stars(c,k,12,28,1850)
    if t<g: nstar(c,540,1230,190,t,k,(.3*math.sin(t*3),-.1),False,'smile',100)
    elif t<x+.25: q=sm(t,g,g+.4); s=sm(t,x,x+.25); sun(c,540,1230,lerp(190,400,q)*(1-s)+90*s,t,k,(0,0),rays=22,mouth='o' if t>x-.2 else 'smile',cols=('#C23A2B','#E8603A','#F28A4A'))
    else:
        u=t-x-.25; [put(c,star(540+math.cos(a)*(120+u*900),1230+math.sin(a)*(120+u*900),34,5,.5),I,['#FFD23F','#EE7B3A','#D9483B'][i%3],1,20+i,20) for i,a in enumerate(np.linspace(0,math.tau,16,endpoint=False))]; nstar(c,540,1230,110*pop(clamp(u/.25))+.1,t,k,(0,0),False,'grin',100)
def crush(c,t,k):
    s=at('squeezed')-.1; g=at('together')-.1; n=at('neutrons')-.15; backdrop(c,'#5A2E6B'); put(c,ell(540,1190,620,620),I,'#6A3E7B',1.1,3,80); q=sm(t,s,g+.4); r=np.random.default_rng(5)
    for sg in (-1,1): x=540+sg*lerp(560,440,q); put(c,np.array([(x,700),(x+sg*400,690),(x+sg*400,1700),(x,1690)],float),I,'#8E4A2A',2.4,10+sg,80); [put(c,np.array([(x+sg*60,860+i*250),(x+sg*140,820+i*250),(x+sg*140,900+i*250)],float),I,'#FFD23F',1,14+i+sg*5,30) for i in range(3)]
    for i in range(3):
        y=880+i*310; xp=540+20*math.sin(t*3+i); xe=lerp(300 if i%2 else 790,xp,q)
        if t<n: put(c,ell(xp,y,104,104),I,'#E8503F',1.8,30+i*9,16); text(c,'+',xp+0,y+88,90,'#FFF6E4',k,5) if False else None; face(c,mat(xp,y,1),104,(.4 if xe>xp else -.4,0),False,'o' if t>s else 'smile',sd=31+i*9); (put(c,ell(xe,y,56,56),I,'#7FC4E8',1.6,34+i*9,12),face(c,mat(xe,y,1),56,(0,0),False,'o' if t>s else 'smile',sd=35+i*9,size=.2)) if q<.98 else None
        else: h=pop((t-n-i*.08)/.25) if t>n+i*.08 else .3; put(c,ell(xp,y,118*h,118*h),I,'#8FC4EE',1.8,60+i*9,16); face(c,mat(xp,y,1),118*h,(0,0),False,'grin',sd=61+i*9)
def city(c,t,k):
    m=at('than')-.4; b=at('ball')-.2; z=at('size')-.25; backdrop(c,'#20264A'); put(c,spline([(-100,300),(400,120),(900,420),(1200,900),(800,1300),(200,1000)]),I,'#2A3160',1.,8,90); stars(c,k,16,26,1850)
    if t<b:
        P=np.array([540,1010]); g=sm(t,m,m+.4); ang=-.22*g; put(c,np.array([(505,1000),(575,1000),(600,1720),(480,1720)],float),I,'#C9A24A',2,4,60); A=[P+np.array([sg*330*math.cos(ang),sg*330*math.sin(ang)]) for sg in (-1,1)]; put(c,stroke(np.array(A),36),I,'#E9C46A',2,6,60); put(c,ell(*P,44,44),I,'#D9483B',1.4,7,12)
        for i,a in enumerate(A): q=a+[0,330]; [put(c,stroke(np.array([a,q+[sg*150,0]]),8),I,'#F3E2C6',.6,10+i*2+sg,60) for sg in (-1,1)]; put(c,spline([(q[0]-180,q[1]-6),(q[0]+180,q[1]-6),(q[0]+110,q[1]+62),(q[0]-110,q[1]+62)],n=6),I,'#C9A24A',1.8,16+i,40); nstar(c,q[0],q[1]-70,54,t,k,(.5,.1),False,'grin',100) if i==0 else sun(c,q[0],q[1]-140,118,t,k,(-.5,.2),rays=12,mouth='o' if t>m else 'smile')
    else:
        r=np.random.default_rng(6); put(c,np.array([(-200,1640),(1300,1630),(1300,2000),(-200,2000)],float),I,'#3A3444',1.6,20,90)
        for i in range(13): x=40+i*82; h=r.uniform(120,330); put(c,np.array([(x-38,1660),(x-38,1660-h),(x+36,1656-h),(x+36,1660)],float),I,['#5B6A9A','#7A5A8E','#46708E','#8E6B5A'][i%4],1.4,30+i,50); [put(c,np.array([(x-20+a*22,1650-h+30+b*46),(x-6+a*22,1650-h+30+b*46),(x-6+a*22,1650-h+54+b*46),(x-20+a*22,1650-h+54+b*46)],float),I,'#FFD98A',.1,60+i*9+a+b*2,30) for a in range(2) for b in range(int(h/70))]
        g=pop(clamp((t-b)/.3)); nstar(c,540,1080,250*g+.1,t,k,(0,.6 if t>z else 0),False,'grin' if t>z else 'smile',100,False); d=at('20')-.1
        if t>d: q=sm(t,d,d+.35); put(c,stroke(np.array([(540-250*q,1376),(540+250*q,1376)]),14),I,'#FFD23F',1,90,60); [put(c,stroke(np.array([(540+sg*250*q,1350),(540+sg*250*q,1402)]),14),I,'#FFD23F',1,91+sg,20) for sg in (-1,1)]; tag(c,'20 KM',t,d+.1,sp(4),540,1460,(540,1380),'#FFD23F','#6B2417',k,-2,84)
def nope(c,t,k):
    n=at('say')-.15; b=at('cup')-.3; u=t-sp(4); backdrop(c,'#F2D9A0'); put(c,ell(540,1120,600,600),I,'#F7E4B6',1.1,3,80); table(c,k)
    if t<b:
        g=sm(t,sp(4)+.1,sp(4)+.6); x=lerp(1500,600,g)-(0 if t<n else 0); cup(c,300,1450,.85,k,60); spoon(c,x,1080,1.1,-.12,140); nstar(c,x,1010,86,t,k,(-.5,.3),False,'grin',100); (tag(c,'NO!',t,n,b,310,1130,(310,1300),'#D9483B','#FFF6E4',k,-6,130) if t>n else None)
    else:
        q=t-b; f=clamp((q-.1)/.3); y=lerp(860,1400,f*f); w=f>=1; shake=8*math.sin(t*50)*math.exp(-max(0,q-.4)*4)*w; cup(c,540+shake,1430+10*w,1.15,k,60,True,.03*w,clamp((q-.4)/.3) if w else 0); y=min(1330,y); nstar(c,540,y-20,84,t,k,(0,.5),False,'o' if w else 'grin',100)
        if w: [put(c,ell(540+sg*(230+i*50)*min(1,(q-.4)*5),1260-120*math.sin(min(1,(q-.4)*2.2)*math.pi)+i*30,18,26),I,'#B5653A',.9,200+i+sg*5,9) for sg in (-1,1) for i in range(3)]
def ask(c,t,k):
    u=t-sp(5); up=sm(clock.dur-t,0,.3); backdrop(c,'#3F2A6B'); put(c,ell(540,1180,620,620),I,'#4F3A7B',1.1,3,80); stars(c,k,9,20,1850); y=1500; put(c,np.array([(250,y),(830,y-6),(880,1720),(200,1724)],float),I,'#D9483B',2.4,4,90); put(c,np.array([(210,y-40),(870,y-46),(876,y+20),(206,y+24)],float),I,'#3B4754',2,5,90); put(c,ell(540,1612,130,78),I,'#FFF6E4',1,6,22); text(c,'?',540,1660,130,'#D9483B',k,3); nstar(c,540,1330,130,t,k,(.5*math.sin(u*3),-.4),1.3<u<1.4,'smile',100)
    def e(c,x,y,g): everest(c,x,y,.40*g,k,True,140)
    def m(c,x,y,g): moon(c,x,y,110*g,31); face(c,mat(x,y,1),110*g,(-.3,.3),False,'smile',sd=33)
    def h(c,x,y,g): globe(c,x,y,110*g,t*10,.3,20,k,step=16)
    for i,(w,x,yy,f) in enumerate((('put',230,900,e),('scale',850,880,m),('next',870,1240,h))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; (f(c,x,yy+14*math.sin(t*2.4+i*2),g) if g>.05 else None)
SHOTS=[hook,collapse,crush,city,nope,ask]
def SOUND():
    x=at('collapses')-.1; n=at('neutrons')-.15; b=at('cup')-.3
    return [(i*.42+.1,'glass',.3) for i in range(4)]+[(at('teaspoon')-.25,'clink',.5),(at('Everest')-.25,'thud',.9),(at('giant')-.2,'swish',.4),(x,'crash',.5),(x+.25,'boom',.5),(at('squeezed')-.1,'creak',.7),(n,'pop',.6),(n+.08,'pop',.5),(n+.16,'pop',.5),(at('than')-.4,'creak',.5),(at('ball')-.2,'swish',.5),(at('20')-.1,'ding',.35),(sp(4)+.1,'swish',.5),(at('say')-.15,'stamp',.7),(b+.38,'thud',.9),(b+.4,'glass',.6)]+[(at(w)-.05,'pop',.55) for w in ('put','scale','next')]
