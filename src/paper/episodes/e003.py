"""003: one of an octopus's three hearts quits when it swims."""
from ..kit import *
EP={'voice':'af_bella','speed':1.07,'mood':'playful','seed':5}
SAY=[("An octopus has three hearts.",.12),("And one of them quits when it swims.",.3),
("Two hearts push blood through the gills, to pick up oxygen.",.15),("The third one sends it to the rest of the body.",.25),
("But when the octopus swims, that third heart stops.",.35),("Swimming wears it out. So it would rather crawl.",.3),
("Its blood is blue, too. Ours carries oxygen with iron. Theirs uses copper.",.3),("Three hearts, and it still hates cardio.",.35),
("Which animal should we open up next? Tell me in the comments.",.45)]
CAP="An octopus|has|*three hearts|And one of them|*quits|when it|*swims|Two hearts|push blood|through|*the gills|to pick up|*oxygen|The third one|sends it to|the rest|*of the body|But when|the octopus|*swims|that third heart|*stops|Swimming|*wears it out|So it would|rather|*crawl|Its blood|*is blue|too|Ours carries|oxygen with|*iron|Theirs uses|*copper|Three hearts|and it still|*hates cardio|Which animal|should we|open up|*next?|Tell me|in the|*comments"
DARK=set()
WIPE={2:'#8E2F5B',4:'#2A8C98',6:'#3D6FB6',8:'#1F7C8A'}
RED,SKIN,SKIN2,PALE='#D9483B','#E8714A','#C9573A','#F7CDA9'
def heartq(r): a=np.linspace(0,math.tau,44,endpoint=False); return np.stack([16*np.sin(a)**3,-(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a))-2],1)*r/16
def thump(t,f=1.7,ph=0): x=(t*f+ph)%1; return 1+.13*math.exp(-(x/.10)**2)+.08*math.exp(-((x-.22)/.08)**2)
def heart(c,x,y,r,t,k,col=RED,face=True,dead=0,rot=0,ph=0,look=(0,0),sd=1):
    b=1 if dead>.5 else thump(t,ph=ph); M=mat(x,y,1,rot,0,0,b,b)
    put(c,heartq(r),M,col,1.7,sd,max(14,r*.16)); put(c,xf(heartq(r*.2),1,rot=-.5,to=(-r*.5,-r*.45)),M,'#F0907C' if dead<.5 else '#A9A3AE',.3,sd+1,10)
    if face:
        for sg in (-1,1):
            if dead>.5:
                for a in (.8,-.8): put(c,xf(np.array([(-r*.13,-r*.035),(r*.13,-r*.035),(r*.13,r*.035),(-r*.13,r*.035)]),1,rot=a,to=(sg*r*.32,-r*.12)),M,'#2A1C18',.3,sd+4,9)
            else: eye(c,M,sg*r*.32,-r*.12,r*.17,look,seed=sd+5)
        q=[(-r*.2,r*.24),(0,r*.36),(r*.2,r*.24)] if dead<.5 else [(-r*.2,r*.34),(0,r*.22),(r*.2,r*.34)]; put(c,stroke(spline(q,False),r*.07),M,'#2A1C18',.2,sd+8,12)
def arm(c,M,x,y,ang,L,bend,wave,ph,w0,col,sd,side=1,pads=True):
    n=26; p=np.array([x,y],float); out=[p.copy()]
    for i in range(n):
        u=i/n; a=ang+bend*u**1.4+wave*math.sin(u*4.6+ph)*(.25+u); p=p+np.array([math.cos(a),math.sin(a)])*L/n; out.append(p.copy())
    q=np.array(out); u=np.linspace(0,1,n+1); w=w0*(1-u)**.85+w0*.13; put(c,stroke(q,w),M,col,1.5,sd,22,uv=(sd*61%400,sd*97%700))
    if pads:
        g=np.gradient(q,axis=0); g/=np.hypot(*g.T)[:,None]
        for i in range(4,n-2,2): r=w[i]*.20; X=q[i]+side*np.array([-g[i][1],g[i][0]])*w[i]*.25; put(c,ell(X[0],X[1],r,r),M,PALE,.35,sd+i,max(5,r*.6))
def octo(c,x,y,s,t,k,tilt=0,arms=None,wave=.35,spd=3.,look=(0,0),shut=False,half=False,sq=0,mouth='smile',band=False,sd=0,col=SKIN,back=SKIN2,wob=1):
    """eyes at (x,y); arms: 8 x (angle, length, bend), the first four behind"""
    j=np.random.default_rng(k*3+sd); M=mat(x+j.normal(0,.8),y+j.normal(0,.8),s,tilt+j.normal(0,.003),0,0,1-.10*sq,1+.12*sq)
    arms=arms or [(a,L,b) for a,L,b in ((2.75,470,-1.),(2.2,420,.9),(.95,420,-.9),(.4,470,1.),(2.5,520,.8),(1.85,430,-.8),(1.3,430,.8),(.65,520,-.8))]
    for i,(a,L,b) in enumerate(arms):
        bx=(-150+300*(i%4)/3)*.8; f=i>3; arm(c,M,bx,105+(12 if f else -10),a,L,b,wave,-t*spd+i*1.3,92 if f else 80,col if f else back,i*7+sd+1,1 if i%4<2 else -1,f)
        if i==3: pass
    man=spline([(-150,120),(-190,20),(-205,-90),(-240,-230),(-190,-380),(-60,-460),(80,-455),(205,-370),(245,-225),(205,-85),(190,20),(150,120),(0,160)]); put(c,man,M,col,2.0,5+sd,34)
    r=np.random.default_rng(6)
    for i in range(11): X,Y=r.uniform(-165,175),r.uniform(-400,-150); q=r.uniform(14,34); put(c,ell(X,Y,q,q*.85),M,back if i%3 else '#F39A6B',.4,i+9,12)
    for sg in (-1,1):
        put(c,ell(sg*98,-6,80,76),M,'#F08A5E',.9,sg+20,18); eye(c,M,sg*98,-8,54,look,shut,30+sg)
        if half and not shut: put(c,np.array([(sg*98-66,-76),(sg*98+66,-76),(sg*98+62,-10),(sg*98-62,-10)],float),M,col,.6,44+sg,30)
    m={'smile':[(-44,82),(0,104),(44,82)],'flat':[(-40,94),(0,92),(40,94)],'sad':[(-44,108),(0,84),(44,108)]}[mouth]; put(c,stroke(spline(m,False),11),M,'#6B2417',.2,48,14)
    if band: put(c,stroke(spline([(-212,-140),(-100,-120),(0,-114),(100,-120),(214,-140)],False),52),M,'#F6F0DF',.8,49,30); put(c,stroke(spline([(-212,-140),(-100,-120),(0,-114),(100,-120),(214,-140)],False),12),M,'#3D6FB6',.2,50,30)
    return M
def bubble(c,x,y,r,sd): put(c,ell(x,y,r,r),I,'#A9DDDC',.9,sd,max(9,r*.6)); put(c,ell(x,y,r*.72,r*.72),I,'#4FA6AE',.2,sd+1,max(8,r*.5)); put(c,ell(x-r*.3,y-r*.32,r*.2,r*.16),I,'#FFFFFF',.2,sd+2,5)
def bubbles(c,t,seed,n,x0=0,x1=1080,v=150):
    r=np.random.default_rng(seed)
    for i in range(n): x,y,q=r.uniform(x0,x1),r.uniform(0,2100),r.uniform(12,34); bubble(c,x+12*math.sin(t*3+i),(y-t*v*r.uniform(.7,1.3))%2100-80,q,i+3)
def kelp(c,x,y,h,t,sd,col='#2F8F5B'):
    q=np.array([(x+math.sin(u*5+t*1.6+sd)*26*u,y-h*u) for u in np.linspace(0,1,12)]); put(c,stroke(spline(q,False,4),np.linspace(30,8,45)),I,col,1.2,sd,40)
    for i in range(2,11): sg=1 if i%2 else -1; put(c,xf(spline([(0,0),(38,-20),(86,-16),(44,8)],n=5),1,rot=-.5 if sg>0 else math.pi+.5,to=q[i]),I,col,.8,sd+i,20)
def sea(c,t,k,floor=1500,rays=True):
    backdrop(c,'#1F7C8A')
    if rays:
        for i,(a,b,w) in enumerate(((120,-260,150),(420,60,200),(800,520,130),(1010,900,170))): o=14*math.sin(t*.8+i); put(c,np.array([(a+o,-200),(a+w+o,-200),(b+w*2.2+o,2100),(b+o,2100)],float),I,['#2C8A97','#27838F'][i%2],.8,i,90)
    if floor:
        for x,h,sd in ((90,560,3),(190,380,4),(985,640,5),(900,360,6)): kelp(c,x,floor+60,h,t,sd,['#2F8F5B','#3FA367'][sd%2])
        ground(c,k,floor,[(0,'#D9A860',7),(150,'#B9853F',6)],40)
def hook(c,t,k):
    cam(c,1.0+.06*sm(t,0,sp(1)),540,1000); sea(c,t,k); bubbles(c,t,2,6); t3=at('three')
    octo(c,540,1130,1.12,t,k,look=(0,-1 if t>t3-.1 else 0),shut=.35<t<.47)
    for i,(x,y) in enumerate(((400,745),(670,745),(540,870))):
        g=pop((t-t3+.12-i*.13)/.25)
        if t>t3-.12+i*.13: heart(c,x,y,92*g+.1,t,k,ph=i*.3,sd=60+i*9,rot=[-.12,.12,0][i])
SWIM=[(1.15,520,.35),(1.4,560,.12),(1.72,560,-.12),(2.0,520,-.35),(1.25,600,.22),(1.5,640,.08),(1.64,640,-.08),(1.9,600,-.22)]
def quits(c,t,k):
    u=t-sp(1); q=at('quits'); sea(c,t+3,k,0); cam(c,1.02,540,960); bubbles(c,t,4,9,v=420)
    p=.5+.5*math.sin(u*7); octo(c,380+30*u+18*p,1010-10*p,.80,t,k,tilt=.95,arms=SWIM,wave=.16,spd=9,sq=p,look=(.6,.9) if t>q else (.3,-.8),mouth='flat' if t<q else 'sad')
    # the one that has had enough, with a sign
    if t>q-.35:
        g=clamp((t-q+.35)/.3); fall=max(0,t-q-.75); X=lerp(470,745,sm(g,0,1)); Y=lerp(960,1330,sm(g,0,1))-120*math.sin(math.pi*g)+90*fall*fall+30*fall
        for sg in (-1,1): put(c,stroke(spline([(X+sg*95,Y+10),(X+sg*150,Y-40),(X+sg*112,Y-130)],False),20),I,'#B8392F',.9,sg+5,20)
        heart(c,X,Y,128,t,k,dead=0,look=(0,.8),sd=90,rot=.06*math.sin(t*6))
        g2=pop((t-q)/.2) if t>q else 0
        if g2>0: c.save(); c.translate(X,Y-190); c.rotate(-4+2*math.sin(t*7)); c.scale(g2,g2); put(c,np.array([(-190,-72),(186,-80),(194,66),(-184,74)],float),I,'#FFF6E4',1.8,7,50); letters(c,'I QUIT!',0,34,96,['#D9483B'],4,k); c.restore()
def feather(c,x,y,h,sg,t,sd,col,on):
    """a gill: fringed paper on a stem"""
    q=spline([(x,y),(x+sg*70,y-h*.35),(x+sg*60,y-h*.75),(x-sg*10,y-h)],False,8); n=len(q)
    for i in range(2,n,1):
        u=i/n; L=150*math.sin(math.pi*min(1,u*1.05+.06))**.7+14
        for s2 in (-1,1): a=(-.35+.12*math.sin(t*3+u*5)) if s2>0 else math.pi+.35-.12*math.sin(t*3+u*5); put(c,xf(np.array([(0,-10),(L*.7,-9),(L,0),(L*.7,9),(0,10)]),1,rot=a,to=q[i]),I,col[(i+(s2>0))%len(col)],.7,sd+i,40)
    put(c,stroke(q,18),I,'#F6B9C0',.8,sd,40); return q
def drop(c,x,y,r,col,sd,rot=0): put(c,xf(spline([(0,-1.5),(.42,-.72),(.86,.05),(.72,.72),(0,1.),(-.72,.72),(-.86,.05),(-.42,-.72)],n=6)*r,1,rot=rot,to=(x,y)),I,col,1.1,sd,max(8,r*.35)); put(c,ell(x-r*.52,y+r*.42,r*.09,r*.17,.3),I,'#FFFFFF',.15,sd+1,6)
def anatomy(c,t,k):
    t2=sp(3); m=sm(t,t2-.1,t2+.5); cam(c,1.0+.06*m,540,900+60*m); backdrop(c,'#6E2350')
    put(c,spline([(-60,560),(300,470),(780,470),(1140,560),(1180,1500),(860,1850),(220,1850),(-100,1500)]),I,'#8E2F5B',1.4,2,60); put(c,spline([(120,700),(540,600),(960,700),(1010,1400),(760,1720),(320,1720),(70,1400)]),I,'#A63E68',1.2,3,60)
    # tubes, then what runs in them
    L=[]
    for sg,sd in ((-1,1),(1,2)):
        a=np.array([(540+sg*250,1330),(540+sg*262,1230),(540+sg*258,1140)],float); put(c,stroke(spline(a,False),46),I,'#F6B9C0',1.2,sd,30)
        g=feather(c,540+sg*258,1150,430,sg,t,sd*50,['#E58A9C','#F0A6A8','#D9738A'],1); b=np.array([g[-1],(540+sg*180,650),(540+sg*70,700),(540+sg*20,900),(540,1010)],float); put(c,stroke(spline(b,False),40),I,'#7FB4E6' if t>at('oxygen') else '#F6B9C0',1.2,sd+5,30)
        L.append((spline(a,False),g,spline(b,False)))
    if m>0 or 1:
        for i,(ex,ey) in enumerate(((-60,1500),(110,1800),(330,1990),(750,1990),(970,1800),(1140,1500))):
            q=spline([(540,1130),(540+(ex-540)*.25,1330),(540+(ex-540)*.7,1420+abs(i-2.5)*-22+60),(ex,ey)],False); put(c,stroke(q,np.linspace(44,26,len(q))),I,'#7FB4E6' if m>.5 else '#C98A9C',1.1,i+20,40)
            if m>.4:
                for h in range(3): u=((t*.9+h/3+i*.07)%1); X=q[int(u*(len(q)-1))]; drop(c,X[0],X[1],24,'#2F62B8',i*3+h,0)
    for a,g,b in L:
        for h in range(4):
            u=(t*.42+h/4)%1; seg,v=(a,u/.15) if u<.15 else (g,(u-.15)/.45) if u<.6 else (b,(u-.6)/.4); X=seg[int(clamp(v)*(len(seg)-1))]; drop(c,X[0],X[1],25,'#9FB8D9' if u<.35 else '#2F62B8',h+40)
    if t>at('oxygen')-.1 and t<t2+.3:
        r=np.random.default_rng(3)
        for i in range(9): g=pop((t-at('oxygen')+.1-i*.03)/.2); x,y=r.uniform(60,1020),r.uniform(640,1050); put(c,ell(x,y+8*math.sin(t*5+i),26*g+.1,26*g+.1),I,'#FFF6E4',.9,i,10); letters(c,'O',x,y+15+8*math.sin(t*5+i),40*g+1,['#D9483B'],i,k)
    for i,sg in enumerate((-1,1)): heart(c,540+sg*250,1370,150,t,k,ph=i*.12,look=(-sg*.4,-.8 if t<t2 else -.2),sd=60+i*9)
    heart(c,540,1070,170 if m>0 else 120,t,k,col=RED if t>t2-.1 else '#8C3B4E',ph=.5,look=(0,.8*m),sd=80) if t>t2-.1 else heart(c,540,1070,120,0,k,col='#8C3B4E',face=False,sd=80)
def flat(c,t,k):
    u=t-sp(4); st=at('stops'); sea(c,t+9,k,0); bubbles(c,t,14,9,v=300)
    p=.5+.5*math.sin(u*7.5); x=lerp(80,600,sm(u,-.2,1.1))+16*p; g=sm(t,st,st+.3); octo(c,x,900,.80,t,k,tilt=1.35,arms=SWIM,wave=.16,spd=9,sq=p*(1-.7*g),look=(.4,.6) if t<st else (.8,.4),mouth='flat' if t<st else 'sad'); heart(c,x+175,880,96,t,k,col=RED if t<st else '#8F8798',dead=float(t>=st),ph=0,sd=70,rot=.15)
    # the paper strip from the heart monitor
    put(c,np.array([(-60,1370),(1140,1355),(1140,1690),(-60,1700)],float),I,'#FFF6E4',2,3,90)
    for i in range(13): put(c,np.array([(i*90-20,1372),(i*90-16,1372),(i*90-16,1688),(i*90-20,1688)],float),I,'#F0C9B8',.1,i,90)
    for i in range(4): put(c,np.array([(-60,1408+i*80),(1140,1404+i*80),(1140,1408+i*80),(-60,1412+i*80)],float),I,'#F0C9B8',.1,i,200)
    X=np.linspace(-40,1010,150); now=t; v=330.; tt=now-(1010-X)/v
    def ecg(q):
        z=(q*1.7)%1; return 0 if q>st else -120*math.exp(-((z-.1)/.022)**2)+62*math.exp(-((z-.17)/.022)**2)-26*math.exp(-((z-.42)/.05)**2)
    Y=1530+np.array([ecg(q) for q in tt]); put(c,stroke(np.stack([X,Y],1),13),I,RED,1.,5,9); put(c,ell(1010,Y[-1],24,24),I,RED,1.4,6,9)
def crawl(c,t,k):
    u=t-sp(5); ts=at('so'); w=sm(t,ts-.1,ts+.2); walk=max(0,t-ts); cam(c,1.04,540,960,dx=0); sea(c,t+14,k,1520); bubbles(c,t,21,4)
    for x,y,r_,sd in ((160-walk*70,1600,120,3),(900-walk*70,1610,150,4),(1250-walk*70,1590,130,5)): put(c,ell(x,y,r_*1.3,r_*.7),I,'#7C6A8E',1.6,sd,40); put(c,ell(x-20,y-24,r_*.8,r_*.36),I,'#9484A6',.4,sd+1,34)
    st=.28*math.sin(walk*9); A=[(2.6,470,-1.2+st),(2.2,440,-.7-st),(.95,440,.7+st),(.5,470,1.2-st),(2.75,520,-1.5-st),(2.0,440,-.55+st),(1.15,440,.55-st),(.4,520,1.5+st)]
    y=lerp(1250+14*math.sin(u*5),1180-14*abs(math.sin(walk*9)),w); octo(c,520+20*walk,y,1.0,t,k,arms=A,wave=.10 if w>.5 else .05,spd=4,half=w<.5,look=(.7,.1) if w>.5 else (0,.6),mouth='smile' if w>.5 else 'sad',tilt=.04*math.sin(walk*9),sq=-.6*(1-w)*(.5+.5*math.sin(u*9)))
    if w<.9:
        for i in range(4): z=(u*1.3+i*.27)%1; sg=1 if i%2 else -1; drop(c,520+sg*(250+90*z),930-90*math.sin(z*3)+160*z,26*(1-z*.4),'#A9DDDC',i+4,-sg*.6)
def blood(c,t,k):
    u=t-sp(6); to=at('ours')-.12; tt=at('theirs')-.12; o=sm(t,to,to+.3); backdrop(c,'#3D6FB6'); cam(c,1.0,540,960)
    put(c,ell(540,1150,640,640),I,'#4B7DC4',1.2,3,70); put(c,ell(540,1150,500,500),I,'#5A8BD0',1.2,4,60)
    X=lerp(540,815,o); s=lerp(1.,.62,o); b=1+.05*math.sin(u*8)*math.exp(-u*1.5); 
    r=330*s*pop(u/.25+.15)*b; drop(c,X,1130,r,'#2458A8',9); M=mat(X,1190,s*1.0); [eye(c,M,sg*90,0,46,(0,-.3),2.0<u<2.1,sg+40) for sg in (-1,1)]; put(c,stroke(spline([(-46,90),(0,116),(46,90)],False),13),M,'#14305E',.2,48,14)
    if o>0:
        x1=lerp(-700,540,o); e=torn(np.stack([np.linspace(-80,2000,14),np.zeros(14)],1),7,8); E=np.stack([x1+e[:,1]*1.4,e[:,0]],1)
        for d,col in ((12,'#F4E9D6'),(0,'#B5382F')): put_=np.vstack([E+[d,0],[(-900,2000),(-900,-80)]]); piece(c,path(put_),col,2.2 if d else .2,edge=False)
        x=x1-275; drop(c,x,1130,205,'#7E1D1D',12); M=mat(x,1170,.62); [eye(c,M,sg*90,0,46,(.8,-.1),3.4<u<3.5,sg+50) for sg in (-1,1)]; put(c,stroke(spline([(-46,90),(0,116),(46,90)],False),13),M,'#3A0E0E',.2,58,14)
    ti=at('iron'); tc=at('copper')
    if t>ti-.1:                                     # a nail and a coin
        g=pop((t-ti+.1)/.25); M=mat(275,1530,1.15*g,-.6); put(c,np.array([(-120,-14),(110,-12),(160,0),(110,12),(-120,14)],float),M,'#8F98A3',1.4,3,30); put(c,np.array([(-150,-44),(-118,-46),(-116,46),(-148,44)],float),M,'#A9B2BC',1.,4,30)
    if t>tc-.1:
        g=pop((t-tc+.1)/.25); put(c,ell(815,1530,122*g,122*g),I,'#A85A2C',1.8,5,24); put(c,ell(813,1527,98*g,98*g),I,'#CC7A42',.5,6,22); letters(c,'Cu',813,1566,112*g+1,['#8A4520'],4,k)
def cardio(c,t,k):
    u=t-sp(7); h=at('hates'); cam(c,1.02+.05*u/3,540,1050); backdrop(c,'#E3B04B'); put(c,ell(560,1060,560,560),I,'#EBC067',1.2,3,70); ground(c,k,1660,[(0,'#7A4A8C',5),(120,'#623A73',5)],50)
    run=1-sm(t,h-.35,h-.1)
    for sg in (0,1): put(c,stroke(np.array([(860+sg*70,1600),(960+sg*50,980)],float),34),I,'#4A5866',1.2,sg+3,60)
    put(c,np.array([(790,930),(1040,890),(1050,1010),(800,1050)],float),I,'#36424E',2,5,50); put(c,np.array([(815,950),(1010,918),(1015,985),(822,1015)],float),I,'#8FD9B4',.4,6,40); letters(c,'0:07',915,993,58,['#1F4A3A'],3,k)
    put(c,np.array([(70,1560),(950,1560),(980,1600),(970,1690),(60,1690),(40,1600)],float),I,'#36424E',2,7,70); put(c,np.array([(80,1548),(930,1548),(940,1582),(70,1582)],float),I,'#1E262E',.8,8,60)
    for i in range(8): x=90+((i*115-t*520*run)%900); put(c,np.array([(x,1551),(x+34,1551),(x+30,1578),(x-4,1578)],float),I,'#55626F',.2,i,20)
    if t<h-.2:
        st=.5*math.sin(t*22); A=[(2.4,400,-.6+st),(2.0,400,-.4-st),(1.2,400,.4+st),(.8,400,.6-st),(2.6,420,-.8-st),(1.8,400,-.3+st),(1.35,400,.3-st),(.6,420,.8+st)]
        octo(c,460,1180-18*abs(math.sin(t*22)),.86,t,k,arms=A,wave=.1,spd=9,look=(.7,-.2),mouth='flat',band=True,tilt=.08)
    else:
        q=pop((t-h+.2)/.25); A=[(2.9,430,-.3),(2.6,400,-.6),(.6,400,.6),(.3,430,.3),(3.05,520,-.45),(2.5,430,-.9),(.7,430,.9),(.1,520,.45)]
        octo(c,460,lerp(1180,1420,q),.86,t,k,arms=A,wave=.06,spd=1.5,shut=u%1.1<.35,half=True,look=(0,.7),mouth='sad',band=True,tilt=-.10*q,sq=-1.4*q-.25*math.sin(t*9))
        for i in range(3): a=t*3.6+i*math.tau/3; heart(c,470+290*math.cos(a),900+70*math.sin(a),58,t,k,ph=i*.3,sd=60+i*9)
def ask(c,t,k):
    u=t-sp(8); left=clock.dur-t; cam(c,1.0+.03*u/3,540,1000); sea(c,t+30,k); bubbles(c,t,2,5); up=sm(left,.0,.3)
    A=[(2.75,470,-1.),(2.2,420,.9),(.95,420,-.9),(.4,470,1.),(lerp(2.5,3.6,up),560,lerp(.8,1.0,up)),(1.85,430,-.8),(1.3,430,.8),(lerp(.65,-.46,up),560,lerp(-.8,-1.,up))]
    octo(c,540,1240,.98,t,k,arms=A,wave=.12+.23*(1-up),look=(.7*math.sin(u*2.4),-.6),shut=1.7<u<1.8)
    for i,(x,y,w,col,ro) in enumerate(((150,870,'animal','#D9483B',-7),(930,870,'open','#E3B04B',7),(540,700,'next','#7A4A8C',2))):
        t0=at(w)-.05; g=pop((t-t0)/.25)*up
        if t>t0 and g>0: c.save(); c.translate(x,y+10*math.sin(t*4+i)); c.rotate(ro+2*math.sin(t*5+i)); c.scale(g,g); put(c,np.array([(-112,-140),(108,-146),(116,136),(-106,142)],float),I,'#FFF6E4',2,i+3,50); put(c,np.array([(-92,-120),(90,-126),(96,116),(-88,122)],float),I,col,.4,i+4,50); letters(c,'?',0,78,220,['#FFF6E4'],i+2,k); c.restore()
SHOTS=[hook,quits,anatomy,anatomy,flat,crawl,blood,cardio,ask]
def SOUND():
    t3=at('three'); q=at('quits'); st=at('stops'); b=1/1.7
    h=[(0,'bubbles',.5)]+[(t3-.1+i*.13,'pop',.7) for i in range(3)]+[(sp(1)-.03,'swish',.7),(q-.3,'pop',.6),(q,'stamp',.6)]
    h+=[(sp(2)+i*b,'heart',.8) for i in range(int((sp(4)-sp(2))/b))]+[(at('oxygen')-.05,'ding',.25)]
    h+=[(sp(4)+i*b,'beep',.28) for i in range(int((st-sp(4))/b)+1)]+[(st,'flat',.30)]
    h+=[(sp(5)-.03,'swish',.5),(at('crawl')-.1,'squish',.4),(at('crawl')+.25,'squish',.35),(sp(6)+.05,'pop',.7),(at('ours')-.12,'paper',.8),(at('iron')-.05,'clink',.5),(at('copper')-.05,'clink',.5)]
    return h+[(sp(7)+i*.143,'thud',.3) for i in range(int((at('hates')-.3-sp(7))/.143))]+[(at('hates')-.1,'thud',1.),(at('hates')-.05,'squish',.6)]+[(at(w)-.05,'pop',.55) for w in ('animal','open','next')]+[(sp(8)+1,'bubbles',.3)]
