"""010: a banana is a berry, a strawberry is not."""
from ..kit import *
from ..props import *
EP={'voice':'af_heart','speed':1.09,'mood':'playful','seed':109}
SAY=[("A banana is a berry. A strawberry is not.",.3),("To a botanist, a berry has to grow from the ovary of one flower.",.3),
("Bananas pass. So do tomatoes, grapes, and even pumpkins.",.3),("But the red part of a strawberry is just the swollen base of the flower.",.25),
("And those dots? Each one is its own tiny fruit, with a seed inside.",.25),("So a strawberry is a whole crowd of fruits, pretending to be one.",.35),
("Which food should I investigate next? Accuse one in the comments.",.45)]
CAP="A banana|is|*a berry|A strawberry|*is not|To a botanist|a berry|has to grow|from|*the ovary|of|*one flower|*Bananas|pass|So do|*tomatoes|*grapes|and even|*pumpkins|But the|*red part|of a strawberry|is just the|*swollen base|of the flower|And those|*dots?|Each one|is its own|*tiny fruit|with|*a seed inside|So a strawberry|is|*a whole crowd|of fruits|pretending|*to be one|Which food|should I|*investigate|*next?|Accuse one|in the|*comments"
DARK={2,6}
WIPE={1:'#5FA06A',2:'#E9B44C',3:'#7FB4D9',4:'#B8323A',5:'#3D3557',6:'#C9A86A'}
def leaf5(c,M,x,y,r,col='#4E9A4B',sd=5,n=6,wob=0):
    for i in range(n): a=math.pi*(i+.5)/n+math.pi+ (i-n/2)*.10; put(c,xf(spline([(0,-r*.16),(r*.55,-r*.2),(r,0),(r*.55,r*.2),(0,r*.16)],n=5),1,rot=-(math.pi-(a-math.pi))*1+wob*math.sin(i),to=(x,y)),M,[col,'#5FAE55'][i%2],.8,sd+i,16)
def banana(c,x,y,s,k,rot=0,look=(0,0),shut=False,mouth='smile',sd=0,wob=0,med=0):
    j=np.random.default_rng(k*3+sd); M=mat(x+j.normal(0,.7),y+j.normal(0,.7),s,rot+wob)
    q=spline([(-70,-330),(-30,-335),(6,-250),(70,-110),(96,40),(60,190),(-40,300),(-150,340),(-178,316),(-90,230),(-60,110),(-78,-20),(-98,-170),(-86,-270)])+[30,0]
    put(c,q,M,'#F4CB3D',2,1+sd,26); put(c,spline([(-60,-240),(-20,-120),(18,30),(-10,170),(-90,280),(-40,250),(42,160),(66,30),(34,-110),(-24,-240)])+[30,0],M,'#FBE07A',.4,2+sd,26); put(c,np.array([(-74,-322),(-26,-330),(-18,-392),(-60,-398)],float)+[30,0],M,'#7A5A2A',.8,3+sd,18); put(c,ell(-134,326,30,17,-.3),M,'#5A3E22',.6,4+sd,12)
    for a,b,r_ in ((58,110,10),(76,20,7),(30,-160,8),(-20,240,9)): put(c,ell(a+20,b,r_,r_*1.5,.4),M,'#C98F2A',.1,5+sd,7)
    F_=mat(0,0,1); face(c,M_(M,20,-20),150,look,shut,mouth,sd=40+sd,size=.19,gap=.25)
    if med: G=M_(M,48,150,med); put(c,np.array([(-34,-90),(0,-90),(8,0),(-14,6)],float),G,'#3D6FB6',.8,7,20); put(c,np.array([(34,-90),(0,-90),(-8,0),(14,6)],float),G,'#D9483B',.8,8,20); put(c,star(0,40,72,12,.86),G,'#FFF6E4',1.4,9,12); put(c,ell(0,40,46,46),G,'#5FAE55',.5,10,12); put(c,stroke(np.array([(-22,40),(-5,58),(26,20)],float),13),G,'#FFF6E4',.3,11,12)
def M_(M,x,y,s=1.,rot=0): A=skia.Matrix(); A.preConcat(M); A.preTranslate(x,y); A.preRotate(math.degrees(rot)); A.preScale(max(s,.001),max(s,.001)); return A
SB=[(0,-215),(120,-240),(225,-175),(232,-40),(150,130),(60,250),(0,290),(-60,250),(-150,130),(-232,-40),(-225,-175),(-120,-240)]
def strawb(c,x,y,s,k,rot=0,look=(0,0),shut=False,mouth='smile',sd=0,col='#D8393B',facey=True,dots=True,leaves=True,sq=0,dotr=1.):
    j=np.random.default_rng(k*3+sd+1); M=mat(x+j.normal(0,.7),y+j.normal(0,.7),s,rot,0,0,1+.08*sq,1-.10*sq); put(c,spline(SB),M,col,2,1+sd,30); put(c,spline([(-150,-190),(-70,-205),(-120,-60),(-90,90),(-140,60),(-205,-60),(-205,-150)]),M,'#E85A55',.3,2+sd,26)
    if dots:
        for i in range(-3,4):
            for h in range(6):
                X,Y=i*62+(31 if h%2 else 0),-150+h*66
                if path(spline(SB)*.86).contains(float(X),float(Y)) and not (facey and abs(X)<105 and -75<Y<95): put(c,ell(X,Y,9*dotr,14*dotr),M,'#F6D27A',.4,i*7+h+9+sd,7)
    if leaves: leaf5(c,M,0,-205,165,sd=60+sd); put(c,stroke(spline([(0,-210),(8,-270),(38,-315)],False),20),M,'#4E9A4B',.8,70+sd,20)
    if facey: face(c,M,190,look,shut,mouth,sd=40+sd,size=.16,gap=.25,y=-.05)
    return M
def tomato(c,x,y,s,k,look=(0,0),sd=0,**f): M=mat(x,y,s); put(c,spline([(0,-150),(120,-170),(205,-60),(180,90),(80,165),(-80,165),(-180,90),(-205,-60),(-120,-170)]),M,'#DB4437',2,1+sd,30); put(c,ell(-95,-60,40,58,.4),M,'#EB6A5A',.3,2+sd,20); [put(c,xf(spline([(0,-15),(60,-18),(112,0),(60,18),(0,15)],n=4),1,rot=a,to=(0,-142)),M,'#4E9A4B',.8,3+i,18) for i,a in enumerate((.3,1.3,2.0,2.9,-1.4))]; face(c,M,185,look,sd=40+sd,size=.16,**f)
def grapes(c,x,y,s,k,look=(0,0),sd=0,**f):
    M=mat(x,y,s); put(c,stroke(spline([(0,-190),(4,-250),(34,-290)],False),20),M,'#7A5A2A',.8,1+sd,20); n=0
    for h,row in enumerate((4,5,4,3,2,1)):
        for i in range(row): put(c,ell((i-(row-1)/2)*84,-150+h*74,48,50),M,['#7C4A9C','#8E5BB0','#6B3D8A'][(i+h)%3],1.3,n+2+sd,14); n+=1
    put(c,spline([(10,-200),(80,-280),(170,-260),(150,-190),(70,-170)]),M,'#5FAE55',1,30+sd,18); face(c,M,190,look,sd=40+sd,size=.17,y=-.1,**f)
def pumpkin(c,x,y,s,k,look=(0,0),sd=0,**f):
    M=mat(x,y,s)
    for i,(a,w,col) in enumerate(((-150,120,'#D97A2B'),(150,120,'#D97A2B'),(-82,130,'#E68A35'),(82,130,'#E68A35'),(0,130,'#F09A45'))): put(c,ell(a,0,w,170),M,col,1.3,i+1+sd,28)
    put(c,stroke(spline([(0,-150),(6,-200),(44,-236)],False),34),M,'#4E7A3A',1.2,8+sd,20); face(c,M,215,look,sd=40+sd,size=.15,**f)
def hook(c,t,k):
    b=at('berry')-.05; n=at('not')-.05; q=at('strawberry')-.1; backdrop(c,'#E98A7A'); put(c,np.array([(540,-200),(1300,-200),(1300,2200),(470,2200)],float),I,'#7DB87A',2.2,3,120); cam(c,1.0+.04*sm(t,0,sp(1)),540,1100)
    for sg,X,col in ((-1,265,'#F2A595'),(1,815,'#95C991')): put(c,ell(X,1130,250,250),I,col,1.2,sg+5,50)
    banana(c,265,1130+(-60*abs(math.sin((t-b)*9))*math.exp(-(t-b)*3) if t>b else 0),1.12,k,look=(0,-.3) if t<q else (.9,0),wob=.05*math.sin(t*6),mouth='grin' if t>b else 'smile',med=pop((t-b)/.25) if t>b else 0,shut=.5<t<.6)
    g=pop((t+.0)/.3); sad=t>n; strawb(c,815,1150+(20*sm(t,n,n+.3)),.92,k,look=(-.9,0) if not sad else (0,.7),mouth='smile' if not sad else 'sad',sq=.5*math.exp(-(t-n)*8)*math.cos((t-n)*30) if sad else 0,rot=.05*math.sin(t*5+1)*(not sad))
    if sad: g=1+1.6*(1-clamp((t-n)/.10)); c.save(); c.translate(815,1290); c.rotate(-14); c.scale(g,g); put(c,np.array([(-190,-70),(190,-76),(196,70),(-186,76)],float),I,'#FFF6E4',1.8,4,60); put(c,np.array([(-174,-56),(174,-60),(178,56),(-170,60)],float),I,'#8E1F2A',.3,5,60); text(c,'NOPE',0,40,112,'#FFF6E4',k,2); c.restore()
def petal(c,M,x,y,L,w,rot,col,sd,lift=1.2): put(c,xf(spline([(0,-w*.18),(L*.45,-w*.5),(L*.9,-w*.34),(L,0),(L*.9,w*.34),(L*.45,w*.5),(0,w*.18)],n=5),1,rot=rot,to=(x,y)),M,col,lift,sd,24)
def flower(c,t,k):
    """a flower cut in half: the ovary swells into a berry"""
    u=t-sp(1); ov=at('ovary')-.1; on=at('one')-.05; gr=sm(t,at('grow')-.1,ov+.2)*.35+.65*sm(t,ov+.2,on+.6); cam(c,1.0+.12*sm(u,.2,2.4),540,1120); backdrop(c,'#4C8C5C'); put(c,ell(540,1080,600,600),I,'#5FA06A',1.2,3,80); put(c,ell(540,1080,420,420),I,'#74B27E',1.1,4,70)
    sway=.03*math.sin(t*2.4); M=mat(540,1500,1,sway); put(c,stroke(spline([(0,900),(-14,400),(0,-160)],False),50),M,'#3B7A3F',1.4,5,50); drop_=sm(t,on,on+.7)
    for i,(a,L) in enumerate(((-2.75,430),(-.39,430),(-2.3,470),(-.84,470),(-1.95,440),(-1.19,440))): f=drop_*(700+i*90); petal(c,M_(M,f*.25*(1 if i%2 else -1),f,1,drop_*(1 if i%2 else -1)*.8),0,-190,L,230,a,['#F7D3DC','#F2BDCB'][i%2],i+6)
    for i in (-2,-1,1,2): q=spline([(i*22,-250),(i*52,-420),(i*84,-560)],False); put(c,stroke(q+[0,drop_*900],12),M,'#F6E7B0',.7,i+20,30); put(c,ell(i*84,-570+drop_*900,24,36,i*.2),M,'#E9A93A',.8,i+30,14)
    r=lerp(72,215,gr); red=gr>.62
    for i in (-1,1): petal(c,M,0,-150,190,90,-math.pi/2+i*1.25,'#4E9A4B',i+40,.9)
    put(c,stroke(np.array([(0,-200-r),(0,-640+drop_*500)],float),22),M,'#9CC46A',.6,42,30) if drop_<.8 else None
    put(c,ell(0,-190-r*.55,r,r*1.05),M,'#DB4437' if red else '#8FBF4A',1.8,43,24); put(c,ell(0,-190-r*.55,r*.82,r*.86),M,'#EE7A62' if red else '#B9D97A',.5,44,24)
    for i in range(6): a=i*math.pi/3+.3; put(c,ell(math.cos(a)*r*.46,-190-r*.55+math.sin(a)*r*.48,r*.10,r*.15,a+1.57),M,'#FBEBC0',.5,i+50,7)
    tag(c,'OVARY',t,ov,sp(2),262,1010,(470,1230),'#FFD23F','#6B2417',k,-5,84)
def club(c,t,k):
    """the berry club: who gets in"""
    u=t-sp(2); backdrop(c,'#E9B44C'); ground(c,k,1560,[(0,'#B5533C',5),(160,'#8E3B2E',5)],50); put(c,np.array([(250,620),(830,610),(836,1580),(246,1580)],float),I,'#5E2A3A',2.4,3,80); put(c,np.array([(300,672),(784,666),(788,1580),(296,1580)],float),I,'#2A1420',.6,4,80)
    c.save(); c.translate(540,625); c.rotate(-2); put(c,np.array([(-330,-84),(326,-92),(338,80),(-322,90)],float),I,'#FFF6E4',2.2,5,70); text(c,'BERRY CLUB',0,38,112,['#D9483B','#3B7A3F'],k,3); c.restore()
    r=np.random.default_rng(k//3)
    for i in range(16): X=230+i*42; put(c,ell(X,727+3*math.sin(i),13,13),I,'#FFD23F' if (i+k//3)%2 else '#F6E3B0',.7,i,7)
    T=[(at('bananas')-.1,'b'),(at('tomatoes')-.1,'t'),(at('grapes')-.1,'g'),(at('pumpkins')-.1,'p')]
    for i,(t0,w) in enumerate(T):
        if t<t0: continue
        nx=T[i+1][0] if i<3 else 99; g=sm(t,t0,t0+.28); out=sm(t,nx-.02,nx+.2); x=lerp(-300,540,g); y=1300-70*abs(math.sin((t-t0)*11))*(1-sm(t,t0+.28,t0+.7)); s=lerp(1.,.55,out); 
        if out>=1: continue
        c.save(); P_=np.array([(300,672),(784,666),(788,1580),(296,1580)],float); c.translate(x,lerp(y,1200,out)); c.scale(s,s)
        {'b':lambda:banana(c,0,20,.95,k,look=(0,-.4),mouth='grin'),'t':lambda:tomato(c,0,70,1.15,k,(0,-.4),mouth='grin'),'g':lambda:grapes(c,0,10,1.1,k,(0,-.4),mouth='grin'),'p':lambda:pumpkin(c,0,60,1.2,k,(0,-.4),mouth='grin')}[w](); c.restore()
        if g>=1 and out==0: v=pop((t-t0-.3)/.2) if t>t0+.3 else 0; M=mat(860,1010,v+.001); (put(c,ell(0,0,96,96),M,'#4E9A4B',1.8,3,20),put(c,stroke(np.array([(-46,4),(-12,40),(52,-36)],float),28),M,'#FFF6E4',.6,4,20))
    for sg in (-1,1): X=540+sg*440; put(c,np.array([(X-16,1300),(X+16,1300),(X+16,1660),(X-16,1660)],float),I,'#C9912E',1.4,8,50); put(c,ell(X,1290,34,34),I,'#F4CB3D',1.4,9,12); put(c,ell(X,1668,70,22),I,'#C9912E',1.2,10,20)
def swell(c,t,k):
    """the base of the flower gets fat and red"""
    u=t-sp(3); a=at('red')-.1; b=at('swollen')-.05; g=lerp(.16,.50,sm(t,a,a+.35))+.50*sm(t,b,b+.5); cam(c,1.0+.05*u/4,540,1120); backdrop(c,'#7FB4D9'); cloud(c,170,760,380,3); cloud(c,930,1010,320,5); ground(c,k,1640,[(0,'#6FA04A',8),(140,'#5A8A3C',7)],60)
    M=mat(540,1080,1,.03*math.sin(t*2.2)); put(c,stroke(spline([(0,-600),(90,-480),(60,-250),(0,-160)],False),34),M,'#4E9A4B',1.3,5,40); fall=sm(t,b,b+.7)
    for i in range(5): a_=math.pi*(i+.5)/5; f=fall*(500+i*110); petal(c,M_(M,f*.3*(i-2)*.5,f,1,fall*(i-2)*.5),0,-150,330,220,a_+.0,['#FFFFFF','#F3EEE6'][i%2],i+6,1.4) if fall<1 else None
    pulse=1+.03*math.sin(t*16)*math.exp(-max(0,t-b)*2); s=g*1.45*pulse; col='#EFE3A0' if t<a+.1 else '#D8393B'
    A=M_(M,0,-160,s); put(c,spline(SB)+[0,215],A,col,2/ max(.5,s),1,30)
    if t>a+.1: put(c,spline([(-150,-190),(-70,-205),(-120,-60),(-90,90),(-140,60),(-205,-60),(-205,-150)])+[0,215],A,'#E85A55',.3,2,26)
    for i in range(-3,4):
        for h in range(6):
            X,Y=i*62+(31 if h%2 else 0),-150+h*66
            if path(spline(SB)*.86).contains(float(X),float(Y)): put(c,ell(X,Y+215,9,14),A,'#F6D27A' if t>a+.1 else '#A9B24A',.4,i*7+h+9,7)
    leaf5(c,M,0,-150,190,sd=60)
    tag(c,'FLOWER BASE',t,b+.05,sp(4),540,1690,(540,1330),'#FFF6E4','#B8323A',k,2,80)
def seed_(c,x,y,s,rot,k,sd,look=(0,0),op=0.,fc=True,shut=False):
    M=mat(x,y,s,rot); q=spline([(0,-150),(70,-90),(104,20),(70,120),(0,150),(-70,120),(-104,20),(-70,-90)]); put(c,q,M,'#E9B94F',1.8,sd,20); put(c,q*[.8,.84],M,'#F6D27A',.4,sd+1,20)
    if op>0: put(c,ell(0,30,64*op,82*op),M,'#8A5A2A',.2,sd+2,14); put(c,spline([(0,-40),(26,0),(32,40),(0,74),(-32,40),(-26,0)])*[op,op]+[0,14*op],M,'#FFF6E4',1.2*op,sd+3,12); put(c,ell(-64+(-54)*op,30,64*abs(math.cos(op*2.4))+3,82),M,'#D9A53C',1.6*op,sd+4,14)
    elif fc: face(c,M,130,look,shut,sd=sd+20,size=.2,gap=.27)
def dots(c,t,k):
    u=t-sp(4); d=at('dots')-.1; tf=at('tiny')-.1; si=at('inside')-.35; z=sm(t,tf-.1,tf+.4); cam(c,lerp(1.,1.75,z),540,lerp(960,1090,z)); backdrop(c,'#D8393B'); r=np.random.default_rng(4)
    for i in range(5): put(c,ell(r.uniform(0,1080),r.uniform(500,1900),r.uniform(120,260),r.uniform(90,200)),I,'#DF4A48',.3,i,50)
    n=0
    for h in range(-1,6):
        for i in range(-1,4):
            X,Y=i*330+(165 if h%2 else 0)+45,660+h*300; mid=(h==1 and i==1); n+=1; g=1+(.16*math.sin((t-d)*13+n)*math.exp(-(t-d)*2.2) if t>d else 0)
            if mid: X,Y=540,1110
            if 960+(Y-lerp(960,1090,z))*lerp(1.,1.75,z)<690: continue
            put(c,ell(X,Y+18,128*.72*(1.5 if mid else 1),170*.72*(1.5 if mid else 1)),I,'#A8252B',.1,n,24); seed_(c,X,Y,(.62 if not mid else .95)*g,.10*math.sin(n*2.1),k,n*4,look=((540-X)/500,(1110-Y)/500) if z>.3 and not mid else (.5*math.sin(t*3+n),-.2),op=pop((t-si)/.3) if mid and t>si else 0,fc=t>d,shut=(k+n*5)%31<2)
def crowd(c,t,k):
    u=t-sp(5); cr=at('crowd')-.15; pr=at('pretending')-.1; m=sm(t,pr,pr+.4); backdrop(c,'#3D3557'); put(c,ell(540,1100,600,600),I,'#4A4168',1.2,3,80); put(c,np.array([(420,520),(660,520),(1010,1800),(70,1800)],float),I,'#5B5085',.6,4,120); ground(c,k,1680,[(0,'#2C2743',6)],35)
    # the coat, open then shut
    X,Y=540,1190; j=np.random.default_rng(k); P2=spline(SB)*1.55+[X,Y]; put(c,P2,I,'#8E1F2A',2,1,34); c.save(); c.clipPath(path(P2*1.0),True); n=0; gg=lambda n: pop((t-cr-.012*n)/.25) if t>cr-.0 else 0
    for h in range(9):
        for i in range(-4,5):
            x,y=X+i*98+(49 if h%2 else 0),Y-350+h*92; n+=1; g=max(.62*(t<cr+.012*n),gg(n)) if True else 1
            seed_(c,x,y+(10*math.sin(t*9+n) if t>cr else 0),.36*max(g,.01),.12*math.sin(n*1.7+t*4),k,n*4,look=(.6*math.sin(n),-.3),fc=t>cr,shut=(k+n*7)%37<2)
    c.restore()
    if m>0:
        for sg in (-1,1):                              # two halves of a trench coat swing in
            d=lerp(760,0,pop((t-pr)/.35)); q=np.array([(0,-215),(230,-205),(400,-90),(440,520),(10,520)],float)*[sg,1]+[X+sg*d,Y]; put(c,q,I,'#B98E5A',2.2,sg+5,50); put(c,np.array([(0,-215),(190,-215),(120,0),(6,90)],float)*[sg,1]+[X+sg*d,Y],I,'#CFA673',1.2,sg+9,40)
            for i in range(3): put(c,ell(X+sg*(60+d),Y+180+i*110,24,24),I,'#5E4326',.8,i+3,10)
        hy=lerp(-500,0,pop((t-pr-.15)/.3)); face(c,mat(X,Y-285,1),230,(.8*math.sin(u*5),0),(k//2)%19==0,'flat',sd=80,size=.19,y=-.05) if m>.8 else None
        M=mat(X,Y-440+hy,1.25,-.06); put(c,ell(0,30,290,52),M,'#4A3A2C',2,3,40); put(c,spline([(-160,20),(-140,-120),(-50,-160),(0,-130),(50,-160),(140,-120),(160,20)]),M,'#5E4B3A',1.6,4,34); put(c,stroke(np.array([(-158,0),(158,0)],float),44),M,'#D9483B',.5,5,50)
def suspect(c,x,y,s,w,k,sd,t,look):
    M=mat(x,y,s,.03*math.sin(t*4+sd))
    if w=='cucumber': put(c,spline([(-86,-330),(0,-380),(86,-330),(100,0),(86,330),(0,376),(-86,330),(-100,0)]),M,'#4E8A3E',2,1+sd,34); [put(c,stroke(np.array([(a,-300),(a*1.1,300)],float),12),M,'#6FA85A',.2,3+i,60) for i,a in enumerate((-50,50))]; face(c,M_(M,0,-130),150,look,mouth='flat',size=.2,sd=20+sd)
    if w=='corn':
        put(c,spline([(0,-390),(84,-290),(104,0),(80,280),(-80,280),(-104,0),(-84,-290)]),M,'#F4CB3D',2,1+sd,30)
        for h in range(9):
            for i in (-1,0,1): (put(c,ell(i*56+(20 if h%2 else -8),-300+h*62,24,26),M,'#FBE07A',.5,h*3+i,9) if not (-230<-300+h*62<-30) else None)
        for sg in (-1,1): put(c,spline([(sg*20,360),(sg*150,200),(sg*150,-40),(sg*70,120)]),M,'#5FAE55',1.4,5+sg+sd,28)
        face(c,M_(M,0,-130),150,look,mouth='sad',size=.2,sd=20+sd)
    if w=='avocado': put(c,spline([(0,-330),(100,-270),(150,-60),(190,140),(120,300),(0,340),(-120,300),(-190,140),(-150,-60),(-100,-270)]),M,'#3E5F34',2,1+sd,34); put(c,spline([(0,-290),(78,-240),(120,-40),(152,140),(96,262),(0,296),(-96,262),(-152,140),(-120,-40),(-78,-240)]),M,'#D6DE8A',.5,2+sd,34); put(c,ell(0,150,86,92),M,'#8A5A34',1.4,3+sd,20); face(c,M_(M,0,-90),150,look,mouth='smile',size=.2,sd=20+sd)
def ask(c,t,k):
    """a police line-up"""
    u=t-sp(6); left=clock.dur-t; up=sm(left,0,.3); backdrop(c,'#D9C39A')
    for i in range(7): y=560+i*170; put(c,np.array([(-60,y),(1140,y),(1140,y+(9 if i%2 else 14)),(-60,y+(9 if i%2 else 14))],float),I,'#A88F62',.2,i,200); text(c,str(7-i),52,y-10,52,'#A88F62',k,i+2)
    ground(c,k,1660,[(0,'#6B5A7E',5),(140,'#574868',5)],50)
    for i,(w,X,Y,s,tw) in enumerate((('cucumber',215,1270,1.05,'food'),('avocado',545,1310,1.0,'investigate'),('corn',870,1290,1.0,'next'))):
        t0=at(tw)-.1; g=pop((t-t0)/.3)*up
        if t<t0: continue
        suspect(c,X,lerp(2500,Y,g),s,w,k,i*30,t,(.5*math.sin(u*3+i),-.1)); c.save(); c.translate(X,lerp(2500,Y,g)+130); c.rotate(-3+i*3+1.5*math.sin(t*5+i)); put(c,np.array([(-120,-84),(118,-88),(122,84),(-116,88)],float),I,'#FFF6E4',2,i+3,50); text(c,'?',0,60,170,['#D9483B','#3B7A3F','#3D6FB6'][i],k,i+2); c.restore()
SHOTS=[hook,flower,club,swell,dots,crowd,ask]
def SOUND():
    b=at('berry'); n=at('not'); on=at('one'); h=[(b-.05,'ding',.45),(n-.05,'stamp',1.),(at('ovary')-.1,'pop',.5),(on,'swish',.4),(on+.2,'pop',.4)]
    for w in ('bananas','tomatoes','grapes','pumpkins'): h+=[(at(w)-.1,'swish',.35),(at(w)+.18,'ding',.22)]
    h+=[(at('swollen')-.05,'squish',.8),(at('red')-.1,'squish',.4),(at('dots')-.1,'pop',.7),(at('inside')-.35,'paper',.6),(at('crowd')-.15,'pop',.6),(at('pretending')-.05,'paper',.9),(at('pretending')+.15,'thud',.5)]
    return h+[(at(w)-.1,'pop',.55) for w in ('food','investigate','next')]
