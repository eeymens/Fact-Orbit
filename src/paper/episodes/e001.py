"""001: Venus, where the year ends before one spin."""
from ..kit import *
from ..props import *
EP={'voice': 'af_bella', 'speed': 1.08, 'mood': 'curious', 'seed': 501}
SAY=[('On Venus, the year ends before the planet finishes one spin.', 0.28), ('One lap around the Sun takes 225 Earth days. One full turn takes 243.', 0.28), ('And it spins backwards. So the Sun rises in the west.', 0.28), ('Now the strange part. Because of that, sunrise comes back after only 117 Earth days.', 0.28), ('So one year on Venus is shorter than two of its days. The calendar would have two squares.', 0.28), ('Which planet is even weirder? Tell me in the comments.', 0.45)]
CAP="On Venus|*the year ends|before the planet|finishes|*one spin|One lap|around the Sun|takes|*225 Earth days|One full turn|takes|*243|And it spins|*backwards|So the Sun|*rises|*in the west|Now|*the strange part|Because of that|*sunrise|comes back|after only|*117|*Earth days|So one year|on Venus|*is shorter|than two|*of its days|The calendar|would have|*two squares|Which planet|is even|*weirder?|Tell me|in the|*comments"
DARK={4}
WIPE={1:'#2B2350',2:'#7A4A8E',3:'#C9713A',4:'#F2D9A0',5:'#2B2350'}
V1,V2,V3='#EBC98A','#D9A860','#F6E2B4'
def venus(c,x,y,r,k,spin=0.,look=(0,0),shut=False,mouth='smile',sd=3,fc=True,flag=False):
    """Venus under its clouds; `spin` in turns, the flag shows it"""
    j=np.random.default_rng(k+sd); X,Y=x+j.normal(0,.6),y+j.normal(0,.6); M=mat(X,Y,1); a=spin*math.tau
    if flag: F=mat(X,Y,1,a); put(c,stroke(np.array([(0,-r*.9),(0,-r*1.62)]),r*.07),F,'#8E4A2A',1.2,sd+1,20); put(c,np.array([(r*.02,-r*1.62),(r*.52,-r*1.46),(r*.02,-r*1.28)]),F,'#D9483B',1.4,sd+2,24)
    put(c,ell(0,0,r,r),M,V1,2.2,sd+3,r*.16); P=path(ell(0,0,r*.99,r*.99)); P.transform(M); c.save(); c.clipPath(P,True)
    for i,(b,h,col) in enumerate(((-.62,.13,V2),(-.22,.12,V3),(.22,.15,V2),(.62,.13,V3))): u=np.linspace(-1.1,1.1,16); s=spin*9; top=np.stack([u,b-h+.05*np.sin(u*4+i+s)],1); bot=np.stack([u,b+h+.05*np.sin(u*3.4+i*2+s)],1); put(c,np.vstack([top,bot[::-1]])*r,M,col,.5,sd+i+4,r*.12)
    c.restore(); (face(c,M,r,look,shut,mouth,sd=sd+60) if fc else None); return M
def night(c,k,sd=8,n=30): backdrop(c,'#2B2350'); put(c,spline([(-100,300),(400,120),(900,420),(1200,900),(800,1300),(200,1000)]),I,'#352C60',1.,sd,90); stars(c,k,sd,n,1850)
def confetti(c,t,seed,n):
    r=np.random.default_rng(seed)
    for i in range(n): x,y,s=r.uniform(0,1080),r.uniform(0,1900),r.uniform(10,20); put(c,xf(np.array([(-1,-.5),(1,-.5),(1,.5),(-1,.5)])*s,1,rot=t*4+i,to=(x+24*math.sin(t*2+i),(y+t*230)%1900)),I,['#D9483B','#FFD23F','#2E9C8F','#7FC4E8'][i%4],.7,i,20)
def hook(c,t,k):
    y=at('year')-.05; o=at('one')-.1; night(c,k); cam(c,1.0+.04*t/4,540,1000); (confetti(c,t,4,30) if t>y else None); X,Y,r=540,1230,290; venus(c,X,Y,r,k,.012*t,(.2,-.3) if t<o else (.5,-.4),1.6<t<1.7,'smile' if t<o else 'flat')
    if t>y: g=pop((t-y)/.3); M=mat(X,Y-r*.90,g,-.12+.03*math.sin(t*6)); put(c,np.array([(-120,20),(0,-240),(120,20)],float),M,'#D9483B',2,40,40); [put(c,ell(a,b,17,17),M,'#FFD23F',.5,41+i,8) for i,(a,b) in enumerate(((-50,-30),(20,-70),(40,-6),(-8,-140)))]; put(c,ell(0,-248,34,34),M,'#FFF6E4',1.2,46,9)
    if t>o:                                            # how far the turn has come
        g=sm(t,o,o+.6)
        for i in range(34):
            a=-math.pi/2-math.tau*i/34; 
            if i/34<g: put(c,stroke(np.array([(X+math.cos(a)*400,Y+math.sin(a)*400),(X+math.cos(a-.09)*400,Y+math.sin(a-.09)*400)]),24),I,'#FFD23F' if i/34<225/243 else '#5B5085',1.,i,30)
def laps(c,t,k):
    a=at('225')-.1; b=at('One',2)-.1; e=at('243')-.1; night(c,k,14); u=t-sp(1); cx,cy=540,1010; yr=clamp((t-sp(1)-.2)/(a-sp(1)-.0)); sn=yr*225/243 if t<b else lerp(225/243,1,sm(t,b+.2,e+.2))
    q=ell(cx,cy,360,300,n=60)
    for i in range(0,60): put(c,stroke(np.array([q[i],q[i]+(q[(i+1)%60]-q[i])*.55]),10),I,'#F3E2C6' if i/60>yr else '#FFD23F',.6,i,30)
    A=-math.pi/2+ -math.tau*(yr if t<b else 1+.08*sm(t,b+.2,e+.2)); sun(c,cx,cy,118,t,k,(math.cos(A),math.sin(A)),rays=12); venus(c,cx+math.cos(A)*360,cy+math.sin(A)*300,82,k,sn,fc=False,flag=True)
    for i,(nm,v,n,col,y) in enumerate((('YEAR',yr,225,'#FFD23F',1500),('SPIN',sn,243,'#EE7B3A',1650))):
        put(c,np.array([(300,y-50),(960,y-54),(964,y+48),(296,y+50)],float),I,'#46396F',1.2,i+3,70); w=lerp(10,640*n/243,v if i==0 else sn); put(c,np.array([(308,y-40),(308+w,y-42),(308+w,y+38),(308,y+40)],float),I,col,.9,i+5,60); text(c,nm,180,y+26,76,'#FFF6E4',k,i+3)
        if (i==0 and t>a) or (i==1 and t>e): text(c,str(n),308+w-90,y+26,76,'#6B2417',k,i+4)
def back(c,t,k):
    s=at('Sun',1)-.25
    if t<s:
        b=at('backwards')-.1; backdrop(c,'#7A4A8E'); put(c,ell(540,1180,620,620),I,'#8A5A9E',1.1,3,80); u=t-sp(2); d=1 if t<b else -1; sp_=.10*u if t<b else .10*(b-sp(2))-.42*(t-b); venus(c,540,1220,290,k,sp_,(.4*d,-.1),False,'smile' if t<b else 'o',flag=True)
        a0=-2.4 if d>0 else -.74; a=np.linspace(a0,a0+1.7*d,22); R=520; L=np.stack([540+np.cos(a)*R*.86,1220+np.sin(a)*R*.98],1); g=pop((t-(sp(2)+.1 if d>0 else b))/.3); n=min(22,max(3,int(22*g))); put(c,stroke(L[:n],38),I,'#FFD23F' if d<0 else '#C9A6D6',1.4,5,30)
        if n>8: v=L[n-1]-L[n-3]; an=math.atan2(v[1],v[0]); put(c,xf(np.array([(-10,-64),(84,0),(-10,64)],float),1,rot=an,to=tuple(L[n-1])),I,'#FFD23F' if d<0 else '#C9A6D6',1.4,6,40)
    else: plain(c,t,k,sm(t,s+.1,s+1.3)*.30,0,sign=t>at('west')-.1)
def plain(c,t,k,day,n,sign=False,num=None):
    """standing on Venus: the Sun comes up on the left, where the sign says west"""
    A=math.pi+math.pi*day; X,Y=540-math.cos(A)*-1*430*1.0,1400+math.sin(A)*620; X=540+math.cos(A)*430; backdrop(c,'#D98A45' if 0<day<1 else '#8E4F2E'); put(c,ell(540,1300,820,700),I,'#E39B55' if 0<day<1 else '#9C5A36',1.,5,90); sun(c,X,Y,120,t,k,(.3,.3),rays=14); [cloud(c,x+14*t%60,y,w,i+3,'#F0B878' if 0<day<1 else '#A8683F') for i,(x,y,w) in enumerate(((200,700,420),(820,820,480)))]
    q=np.array([(-200,1420),(120,1370),(300,1230),(420,1210),(560,1330),(760,1390),(900,1350),(1300,1420),(1300,1900),(-200,1900)],float); put(c,q,I,'#A8542E',1.4,7,50); ground(c,k,1440,[(0,'#8E4426',8),(180,'#6E331E',7)],12)
    for i,(x,w) in enumerate(((170,'W'),(910,'E'))):
        g=pop((t-at('west')+.1)/.3) if sign and i==0 else 1. if not sign or i==1 else 0; M=mat(x,1640,1.+.12*(sign and i==0 and g>0),.0); put(c,np.array([(-13,0),(13,0),(12,-230),(-12,-230)],float),M,'#5E3A2A',1.4,i+20,50); put(c,np.array([(-96,-350),(92,-356),(98,-190),(-92,-186)],float),M,'#FFD23F' if i==0 and sign else '#F3E2C6',1.8,i+22,50); c.save(); c.concat(M); text(c,w,0,-212,150,'#6B2417',k,i+3); c.restore()
def again(c,t,k):
    s=at('sunrise')-.2; n=at('117')-.1; u=t-sp(3); day=clamp((t-sp(3)+.1)/(n+.3-sp(3)))*1.35; d=day if day<=1 else day-1.08; plain(c,t,k,lerp(.30,1.05,clamp(day)) if day<1 else max(0.,(day-1)*.9),0)
    v=int(117*clamp((t-s)/(n+.5-s))); g=pop((t-s)/.3)
    if t>s: M=mat(540,1010,g,-.04); put(c,np.array([(-190,-150),(186,-156),(194,146),(-186,150)],float),M,'#FFF6E4',2.4,30,60); put(c,np.array([(-190,-150),(186,-156),(188,-88),(-188,-84)],float),M,'#D9483B',.5,31,60); c.save(); c.concat(M); text(c,'EARTH DAY',0,-104,46,'#FFF6E4',k,3); text(c,str(max(1,v)),0,92,164,'#3A2A3A',k,v+3); c.restore()
def cal(c,t,k):
    s=at('shorter')-.1; q=at('calendar')-.2; two=at('squares')-.35; backdrop(c,'#F2D9A0'); put(c,ell(540,1180,640,640),I,'#F7E4B6',1.1,3,80)
    if t<q:
        venus(c,540,1000,190,k,.02*t,(0,.7),False,'o' if t>s else 'smile'); g=sm(t,sp(4)+.2,sp(4)+.9)
        for i,(nm,L,col,y,t0) in enumerate((('1 YEAR',225*3.6,'#EE7B3A',1400,sp(4)+.1),('2 DAYS',234*3.6,'#2E9C8F',1580,s))):
            e=sm(t,t0,t0+.5)
            if e>0: put(c,np.array([(100,y-62),(100+L*e,y-66),(100+L*e,y+58),(100,y+62)],float),I,col,1.6,i+5,70); (text(c,nm,400,y+34,96,'#FFF6E4',k,i+3) if e>.8 else None)
        if t>s+.4: put(c,stroke(np.array([(910,1300),(910,1680)],float),9),I,'#5E1F16',.6,9,40)
    else:
        g=pop((t-q)/.3); M=mat(540,1230,g,-.02); put(c,np.array([(-400,-400),(396,-408),(404,400),(-396,404)],float),M,'#FFFBF0',2.6,5,90); put(c,np.array([(-400,-400),(396,-408),(398,-250),(-399,-244)],float),M,'#D9483B',.6,6,90); c.save(); c.concat(M); text(c,'VENUS',0,-280,120,'#FFF6E4',k,5); c.restore()
        for sg in (-1,1): put(c,stroke(np.array([(sg*200,-450),(sg*200,-350)],float),26),M,'#5E4A3A',1.4,7+sg,30)
        for i in range(2):
            t0=two+i*.22
            if t>t0: h=pop((t-t0)/.22); N=mat(0,0,h,0,0,0); N.postTranslate(-185+i*370,70); N.postConcat(M); put(c,np.array([(-160,-230),(156,-234),(162,230),(-158,232)],float),N,'#F2C66A',1.2,12+i,60); c.save(); c.concat(N); text(c,str(i+1),0,100,300,'#5E1F16',k,i+3); c.restore()
def uranus(c,x,y,r,t,k): put(c,xf(ell(0,0,r*1.7,r*.34),1,rot=1.35,to=(x,y)),I,'#BFE3EA',1,3,20); put(c,ell(x,y,r,r),I,'#8FD0D9',1.8,4,r*.16); put(c,xf(np.vstack([ell(0,0,r*1.7,r*.34)[0:20]]),1,rot=1.35,to=(x,y)),I,'#DCF1F4',.8,5,20) if False else None; face(c,mat(x,y,1,1.2+.1*math.sin(t*3)),r,(0,-.2),False,'smile')
def mercury(c,x,y,r,t,k): moon(c,x,y,r,31,'#B9A58E','#9A866F'); face(c,mat(x,y,1),r,(.4,-.2),False,'smile')
def jup(c,x,y,r,t,k): put(c,ell(x,y,r,r),I,'#E3B778',1.8,54,r*.16); [put(c,stroke(spline([(x-r*(.9-.25*abs(b)),y+b*r*.5),(x,y+b*r*.5+r*.08),(x+r*(.9-.25*abs(b)),y+b*r*.5)],False),r*.2),I,'#B5703F',.3,55+b,20) for b in (-1,1)]; put(c,ell(x+r*.45,y+r*.52,r*.2,r*.13),I,'#C23A2B',.4,58,8); face(c,mat(x,y-r*.04,1,.0),r,(-.4,-.3),False,'smile')
def ask(c,t,k):
    u=t-sp(5); up=sm(clock.dur-t,0,.3); night(c,k,22); venus(c,540,1250,215,k,.03*u,(.5*math.sin(u*3),-.4),1.4<u<1.5)
    for i,(w,x,y,r,f) in enumerate((('planet',240,870,112,uranus),('even',850,900,92,mercury),('weirder',800,1650,150,jup))):
        t0=at(w,1 if w=='planet' else 0)-.05
        if t>t0: g=pop((t-t0)/.25)*up; (f(c,x,y+14*math.sin(t*2.4+i*2),r*g,t,k) if g>.05 else None)
SHOTS=[hook,laps,back,again,cal,ask]
def SOUND():
    y=at('year')-.05; o=at('one')-.1; a=at('225'); e=at('243'); s=at('Sun',1)-.25; q=at('calendar')-.2; two=at('squares')-.35
    h=[(y,'firework',.4),(o,'ratchet',.4),(sp(1)+.2,'swish',.5),(a,'ding',.3),(e,'ding',.3),(at('backwards')-.1,'creak',.6),(s,'swish',.6),(at('west')-.1,'stamp',.7),(at('sunrise')-.2,'pop',.5),(at('117')-.5,'ratchet',.4),(sp(4)+.1,'swish',.5),(at('shorter')-.1,'swish',.5),(q,'paper',.7),(two,'stamp',.7),(two+.22,'stamp',.7)]
    return h+[(at('planet',1)-.05,'pop',.55),(at('even')-.05,'pop',.55),(at('weirder')-.05,'pop',.55)]
