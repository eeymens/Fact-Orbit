"""004: a blue sunset, on Mars."""
from ..kit import *
from ..props import *
EP={'voice': 'af_bella', 'speed': 1.08, 'mood': 'wonder', 'seed': 404}
SAY=[("Something is wrong with this sunset. It's blue.", 0.3), ("No, nothing's broken. You're on Mars.", 0.3), ('A rover called Curiosity took photos of one in April 2015.', 0.25), ('The air there is full of very fine dust. Blue light slips through, and stays close to the Sun.', 0.2), ('The other colors scatter wide, so the rest of the sky glows yellow and orange.', 0.3), ("On Earth, you chase the red sunset. On Mars, you'd chase the blue one.", 0.35), ('Which planet should we visit next? Tell me in the comments.', 0.45)]
CAP="Something|*is wrong|with this|*sunset|It's|*blue|*No,=No|nothing's broken|You're on|*Mars|A rover called|*Curiosity|took photos|of one|in|*April 2015|The air there|is full of|very fine|*dust|*Blue light|slips through|and stays close|*to the Sun|The other colors|*scatter wide|so the rest|of the sky|glows|*yellow and orange|On Earth|you chase|*the red sunset|On Mars|you'd chase|*the blue one|Which|*planet|should we|visit next?|Tell me|in the|*comments"
DARK={0,2}
WIPE={1:'#8A4B2E',2:'#C98A4A',3:'#6B4A3A',5:'#2B3560',6:'#2B2350'}
def glow(c,x,y,r,t,k,g=1.,cols=('#C7B79A','#A9C0C4','#7FB2DA','#BFE3F6'),fc=None,shut=False):
    """the Sun in a halo of torn blue sheets"""
    for i,(m,col) in enumerate(zip((4.6,3.5,2.5,1.65),cols)): put(c,polar(x,y,lambda a:r*(1+(m-1)*g)*(1+.03*math.sin(a*7+i*2+t*.6)),46)[:-1],I,col,.7,i+3,40)
    put(c,ell(x,y,r,r),I,'#FFFFFF',1.2,9,r*.3); (face(c,mat(x,y,1),r,fc,shut,'smile') if fc is not None else None)
def dune(c,k,y=1400):
    q=np.array([(-200,y-20),(60,y-90),(190,y-190),(330,y-150),(470,y-60),(700,y-40),(840,y-130),(960,y-230),(1090,y-170),(1300,y-60),(1300,y+400),(-200,y+400)],float); put(c,q,I,'#8A4B2E',1.4,3,46)
    ground(c,k,y,[(0,'#7A3B26',8),(170,'#5E2C20',7)],18); r=np.random.default_rng(3)
    for i in range(11): x,yy,s=r.uniform(20,1060),r.uniform(y+90,y+430),r.uniform(16,46); put(c,ell(x,yy,s,s*.6),I,['#96512F','#4A2219'][i%2],1.1,i,14)
def redsky(c): backdrop(c,'#D9A766'); put(c,ell(540,900,900,620),I,'#CFAF80',1.,5,90)
def hook(c,t,k):
    b=at('blue')-.06; u=t; cam(c,1.0+.05*sm(t,0,sp(1)),540,1050); redsky(c); w=at('wrong'); g=.55+.45*pop((t-b)/.3) if t>b else .55; tw=.0
    cl=('#C7B79A','#A9C0C4','#7FB2DA','#BFE3F6') if t>b else ('#CDB893','#B9BFB0','#93B6CC','#BFE3F6')
    glow(c,560,lerp(1130,1215,sm(t,0,sp(1))),96,t,k,g,cl,(0,.5 if t<b else -.2),1.3<t<1.4); dune(c,k)
def telly(c,t,k):
    y=at("You're")-.12
    if t<y:                                           # somebody thumps the set
        u=t-sp(1); n=at("nothing's"); hit=[n-.02,n+.33]; e=sum(math.exp(-((t-h)/.05)**2)+.5*math.exp(-max(0,t-h)*9)*(t>h) for h in hit); backdrop(c,'#8A4B2E'); put(c,ell(520,1200,620,620),I,'#9A5A38',1.1,4,80); ground(c,k,1640,[(0,'#5E2C20',7)],8)
        M=mat(480+e*26*(1 if k%2 else -1),1240,1.,.035*e*(1 if k%2 else -1)); 
        for sg in (-1,1): put(c,stroke(np.array([(0,-330),(sg*190,-560)],float),14),M,'#3B2A22',1.2,sg+3,40); put(c,ell(sg*190,-566,20,20),M,'#D9483B',1,sg+5,9); put(c,np.array([(sg*230,330),(sg*280,330),(sg*330,440),(sg*280,440)],float),M,'#3B2A22',1.2,sg+8,40)
        put(c,np.array([(-420,-330),(410,-340),(424,330),(-410,340)],float),M,'#2E7D7A',2.2,3,90); scr=spline([(-350,-262),(-20,-280),(210,-262),(226,0),(208,258),(-20,276),(-346,258),(-362,0)],n=8); put(c,scr,M,'#F3E2C6',.8,4,40)
        S=path(scr*.94+[-4,0]); S.transform(M); c.save(); c.clipPath(S,True); c.concat(M); c.translate(-70,-10); c.scale(.62,.62); c.translate(-560,-1130); redsky(c); glow(c,560,1130,96,t,k,1.); dune(c,k,1330); c.restore()
        for i in range(2): put(c,ell(322,-170+i*150,52,52),M,'#F3E2C6',1.2,20+i,16); put(c,stroke(np.array([(322,-170+i*150),(322+34*math.cos(i*2+1),-170+i*150-34)],float),13),M,'#3B2A22',.5,22+i,20)
        for i in range(4): put(c,stroke(np.array([(280,140+i*34),(368,140+i*34)],float),12),M,'#23605D',.3,25+i,30)
        a=-.75+.75*max(math.exp(-((t-h+.02)/.09)**2) for h in hit); H=mat(1010,1240,1.05,a,0,0)         # the hand
        put(c,np.array([(30,120),(150,120),(190,900),(10,900)],float),H,'#D9483B',1.8,31,70); put(c,spline([(-90,110),(-120,10),(-110,-70),(-40,-110),(60,-100),(130,-40),(160,60),(140,150),(20,170)]),H,'#E9B98C',1.8,30,22)
        for i in range(4): put(c,ell(-104+i*4,-62+i*46,40,25,.1),H,'#F0C79F',.6,32+i,12)
        if e>.5: [put(c,stroke(np.array([(870+math.cos(b)*60,1040+math.sin(b)*60),(870+math.cos(b)*130,1040+math.sin(b)*130)]),16),I,'#FFD23F',1.,i,20) for i,b in enumerate((-2.4,-1.9,-1.4,-.9))]
    else: marsball(c,t,k,t-y)
def mars(c,x,y,r,t,k,look=(0,0),shut=False,mouth='smile',sd=3):
    j=np.random.default_rng(k+sd); M=mat(x+j.normal(0,.6),y+j.normal(0,.6),1,-.3); put(c,ell(0,0,r,r),M,'#C8613A',2.2,sd,r*.16); P_=path(ell(0,0,r*.99,r*.99)); P_.transform(M); c.save(); c.clipPath(P_,True)
    for i,(a,b,w,h) in enumerate(((-.5,-.3,.7,.13),(.5,.05,.8,.16),(-.2,.42,.9,.14),(.3,-.62,.5,.1))): put(c,spline([(a-w*.6,b),(a-w*.2,b-h),(a+w*.3,b-h*.6),(a+w*.6,b+h*.2),(a+w*.1,b+h),(a-w*.4,b+h*.8)])*r,M,'#A84A2C',.5,sd+i+1,r*.12)
    put(c,spline([(-.5,-1.1),(-.36,-.86),(0,-.80),(.36,-.86),(.5,-1.1)])*r,M,'#F4F0E6',.7,sd+9,r*.1); c.restore(); face(c,mat(x,y,1),r,look,shut,mouth)
def marsball(c,t,k,u):
    backdrop(c,'#2B2350'); stars(c,k,8,34,1800); m=at('Mars'); g=pop((u+.1)/.35); mars(c,540,1170,360*g*(1+.05*(t>m)*math.exp(-max(0,t-m)*6)),t,k,(.3*math.sin(u*4),-.1),.9<u<1.0,'grin' if t>m else 'smile')
def rover(c,x,y,s,k,look=(0,0),drive=0.,sd=0,shut=False,bob=0.):
    """the rover: six wheels, a flat back and a camera on a mast"""
    M=mat(x,y+bob,s); W_=mat(x,y,s)
    for i,(X,Y) in enumerate(((-210,-40),(0,-40),(210,-40))):
        put(c,ell(X+16,Y-6,60,60),W_,'#3B3230',1.,40+i,14); put(c,ell(X,Y,62,62),W_,'#5B504A',1.6,43+i,14); put(c,ell(X,Y,30,30),W_,'#CFC6B4',.4,46+i,10)
        for a in range(4): put(c,stroke(np.array([(X+math.cos(a*1.57+drive)*18,Y+math.sin(a*1.57+drive)*18),(X+math.cos(a*1.57+drive)*52,Y+math.sin(a*1.57+drive)*52)]),9),W_,'#CFC6B4',.2,50+a,16)
    put(c,stroke(np.array([(-210,-44),(-90,-130),(60,-130),(210,-44)],float),18),M,'#8C8375',1.,60,40); put(c,np.array([(-240,-250),(200,-256),(230,-140),(-250,-136)],float),M,'#EFE7D6',2,61,60); put(c,np.array([(-240,-250),(200,-256),(206,-222),(-242,-218)],float),M,'#C9BFA9',.4,62,60)
    put(c,np.array([(-330,-330),(-216,-300),(-232,-180),(-346,-214)],float),M,'#6B625A',1.4,63,40); put(c,np.array([(-20,-216),(60,-218),(60,-160),(-20,-158)],float),M,'#D9483B',.6,64,30)
    put(c,stroke(np.array([(130,-250),(136,-470)],float),30),M,'#C9BFA9',1.2,65,40); put(c,np.array([(20,-600),(240,-606),(246,-456),(26,-452)],float),M,'#EFE7D6',1.8,66,50)
    for i,X in enumerate((82,186)): eye(c,M,X,-530,46,look,shut,70+i*3)
    return M
def curiosity(c,t,k):
    u=t-sp(2); ph=at('photos')-.02; o=at('one')-.06; a=at('April')-.06; redsky(c); glow(c,870,1100,70,t,k,.9); dune(c,k); dr=sm(u,-.15,1.0); x=lerp(-420,330,dr); sn=.0
    ground(c,k,1610,[(0,'#4A2219',7)],28); rover(c,x,1650,1.0,k,(.8,-.3),x/62,shut=ph<t<ph+.08,bob=5*math.sin(t*16)*(dr<1))
    if ph<t<ph+.12 or ph+.3<t<ph+.38: put(c,star(x+140,1650-530,300,8,.3),I,'#FFFFFF',1.,4,60)
    if t>o:                                           # the picture slides out
        g=pop((t-o)/.35); M=mat(690,lerp(1300,1060,g),lerp(.2,1.,g),.08+.02*math.sin(t*3)); put(c,np.array([(-250,-270),(250,-276),(256,330),(-246,336)],float),M,'#FBF7EC',3.,5,120); S=path(np.array([(-212,-232),(212,-236),(214,190),(-210,192)],float)); S.transform(M); c.save(); c.clipPath(S,True); c.concat(M); c.translate(0,-10); c.scale(.42,.42); c.translate(-540,-1130); redsky(c); glow(c,540,1090,104,t,k,1.); dune(c,k,1330); c.restore()
        if t>a: q=pop((t-a)/.2); c.save(); c.concat(M); text(c,'APRIL 2015',0,290,78*q+1,'#5E2C20',k,5); c.restore()
def dusty(c,t,k):
    """light from the left through a sky full of dust"""
    s4=t>=sp(4)-.0; u=t-sp(3); d=at('dust')-.55; bl=at('blue',1)-.08; sc=at('scatter')-.12; y1=at('yellow')-.1; backdrop(c,'#6B4A3A'); warm=sm(t,y1,y1+.5)
    put(c,ell(180,1180,980,900),I,'#A8743F' if warm>.5 else '#7C5642',1.,5,90)
    if warm>0: put(c,polar(180,1180,lambda a:lerp(600,760,warm)*(1+.03*math.sin(a*8)),50),I,'#D9923F',1.,6,60); put(c,polar(180,1180,lambda a:lerp(400,560,warm)*(1+.03*math.sin(a*7+1)),50),I,'#E9B654',1.,7,60)
    r=np.random.default_rng(11); G=[]
    for i in range(46): G.append((r.uniform(330,1070),r.uniform(640,1760),r.uniform(12,28)))
    gx=sm(t,bl,bl+.7)
    for i in range(3 if t>bl else 0):                  # blue goes straight on
        y=1100+i*80; L=lerp(230,1180,gx); put(c,np.array([(200,y-15),(L,y-15),(L,y-40),(L+70,y),(L,y+40),(L,y+15),(200,y+15)],float),I,['#7FB2DA','#4F93CF','#7FB2DA'][i],1.3,i+3,60)
    if t>sp(4)-.05:
        cols=['#D9483B','#F0C24A','#EE7B3A']; hits=[(430,860,-1.15),(560,760,-.75),(700,900,-1.9),(470,1480,1.2),(620,1590,.7),(760,1450,2.0),(820,1040-140,-.5),(850,1420,.55),(390,1330,1.9)]
        for i,(hx,hy,a) in enumerate(hits):
            st=sp(4)+.05+i*.10; g=clamp((t-st)/.35); g2=sm(t,max(st+.3,sc+i*.05),max(st+.3,sc+i*.05)+.4)
            if g>0: p0=np.array([210,1180+(hy-1180)*.25]); p1=np.array([hx,hy]); put(c,stroke(np.array([p0,p0+(p1-p0)*g]),20),I,cols[i%3],.9,i+20,50)
            if g2>0:
                for da in (-.45,.35): e=np.array([math.cos(a+da),math.sin(a+da)])*330*g2; put(c,stroke(np.array([p1,p1+e]),17),I,cols[i%3],.8,i+30,40)
            G.append((hx,hy,34))
    for i,(x,y,s) in enumerate(G):
        q=pop((t-d+r.uniform(0,.5)-.0)/.3) if t<d+.9 else 1.; big=s>=34
        if q>0 and (not big or t>sp(4)): put(c,ell(x+7*math.sin(t*1.4+i),y+6*math.cos(t*1.1+i*2),s*q,s*.8*q),I,['#E0B07A','#C98A5A','#EBC79A'][i%3],1.1,i,9)
    glow(c,150,1180,120,t,k,.55 if t<bl else .85,fc=(.9,0),shut=2.1<u<2.2)
def chase(c,t,k):
    """two evenings, one above the other"""
    m=at('Mars',1)-.45; red=at('red')-.1; g=sm(t,m,m+.35); from_=1920
    c.save(); backdrop(c,'#E8743B'); 
    for i,(R,col) in enumerate(((720,'#EE8A3F'),(540,'#F3A24A'),(360,'#F7BE62'))): put(c,ell(540,lerp(1180,900,g),R,R),I,col,1.,i+3,70)
    sy=lerp(1180,900,g); put(c,ell(540,sy,130*(1+.10*(t>red)*math.exp(-max(0,t-red)*5)),130),I,'#D9342B',1.6,7,26); face(c,mat(540,sy,1),130,(0,.4),False,'smile')
    x=np.linspace(-240,1320,60)
    for i,(dy,col) in enumerate(((60,'#8A2F4A'),(130,'#74264A'),(210,'#5E1F46'))): yy=sy+dy; q=np.stack([x,yy+10*np.sin(x/60+t*(2+i*.4)+i)],1); piece(c,path(np.vstack([q,[(1320,2300),(-240,2300)]])),col,1.2,edge=False)
    for i in range(4): put(c,stroke(np.array([(470-i*20+8*math.sin(t*4+i),sy+95+i*42),(610+i*20+8*math.sin(t*4+i),sy+95+i*42)],float),13),I,'#F7BE62',.4,i,40)
    c.restore()
    if g>0:
        off=lerp(1000,0,g); top=np.stack([np.linspace(-80,1160,14),np.full(14,1210+off)],1); e=torn(top,5,9); P=path(np.vstack([e,[(1200,2100),(-120,2100)]])); piece(c,path(np.vstack([e-[0,12],[(1200,2100),(-120,2100)]])),'#F4E9D6',2.4,edge=False); c.save(); c.clipPath(P,True); c.translate(0,off+430); redsky(c); put(c,ell(540,1100,900,420),I,'#CFAF80',1.,5,90); bl=at('blue',2)-.1; glow(c,300,1090,86,t,k,.75+.2*sm(t,bl,bl+.3),fc=(.7,.2)); dune(c,k,1270); rover(c,780,1420,.52,k,(-.9,-.3),t*0); c.restore()
def ask(c,t,k):
    u=t-sp(6); up=sm(clock.dur-t,0,.3); backdrop(c,'#2B2350'); stars(c,k,12,34,1850); mars(c,540,1210,215,t,k,(.5*math.sin(u*3),-.4),1.5<u<1.6)
    def ringed(x,y,r): 
        q=ell(x,y,r*1.9,r*.5,-.25); put(c,q,I,'#E9C99A',1.2,41,24); put(c,ell(x,y,r,r),I,'#D9A766',1.6,42,20); c.save(); P=path(np.array([(x-r*3,y+r*.02+r*.75),(x+r*3,y-r*.75),(x+r*3,y+r*3),(x-r*3,y+r*3)])); c.clipPath(P,True); put(c,np.vstack([ell(x,y,r*1.9,r*.5,-.25),]),I,'#E9C99A',.8,41,24); put(c,ell(x,y-r*.10,r*1.2,r*.24,-.25),I,'#D9A766',.3,43,24); c.restore(); face(c,mat(x,y-r*.2,1),r,(.6,.4))
    for i,(w,x,y) in enumerate((('planet',250,850),('visit',860,900),('next',800,1610))):
        t0=at(w)-.05
        if t<=t0: continue
        g=pop((t-t0)/.25)*up; yy=y+12*math.sin(t*2.5+i*2)
        if g<.05: continue
        if i==0: ringed(x,yy,118*g)
        if i==1: put(c,ell(x,yy,122*g,122*g),I,'#3F7FC9',1.6,51,20); put(c,ell(x-20*g,yy-52*g,70*g,14*g,.1),I,'#7FB2E4',.4,52,14); put(c,ell(x+30*g,yy+66*g,54*g,11*g,.1),I,'#7FB2E4',.4,53,14); face(c,mat(x,yy,1),122*g,(-.6,.4))
        if i==2: put(c,ell(x,yy,138*g,138*g),I,'#E3B778',1.6,54,20); [put(c,stroke(spline([(x-118*g+abs(b)*30*g,yy+b*62*g),(x,yy+b*62*g+10*g),(x+118*g-abs(b)*30*g,yy+b*62*g)],False),24*g+1),I,'#B5703F',.3,55+b,20) for b in (-1,1)]; put(c,ell(x+58*g,yy+70*g,26*g,17*g),I,'#C23A2B',.4,58,8); face(c,mat(x,yy-4*g,1),138*g,(-.6,-.5))
SHOTS=[hook,telly,curiosity,dusty,dusty,chase,ask]
def SOUND():
    n=at("nothing's"); bl=at('blue',1)-.08; sc=at('scatter')-.1; ph=at('photos'); m=at('Mars',1)-.45
    h=[(0,'wind',.5),(at('blue')-.06,'ding',.35),(n-.02,'thud',.9),(n+.33,'thud',.9),(at("You're")-.15,'swish',.7),(sp(2),'hum',.35),(ph-.02,'clink',.8),(ph+.3,'clink',.5),(at('one')-.06,'swish',.6),(at('April')-.05,'stamp',.6)]
    h+=[(at('dust')-.5,'wind',.6),(bl,'laser',.3),(bl+.05,'swish',.6)]+[(sc+i*.12,'pop',.4) for i in range(5)]+[(at('yellow')-.1,'paper',.5),(at('red')-.1,'ding',.25),(m,'paper',.9),(at('blue',2)-.1,'ding',.35),(sp(5),'sea',.4)]
    return h+[(at(w)-.05,'pop',.55) for w in ('planet','visit','next')]
