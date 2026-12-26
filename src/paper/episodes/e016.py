"""016: the only animal that poops cubes."""
from ..kit import *
FUR=['#7A5138','#8A5E41','#6B4530','#94694A','#7F5539']
# ---- wombat from the side, facing right, in a 1000 x 560 box
def flip(p): return [(1000-x,y) for x,y in p]
SIDE = {k:flip(v) for k,v in {
 'body':[(250,190),(330,140),(450,100),(590,82),(730,95),(850,145),(925,225),(950,320),(930,410),(870,470),(760,492),(620,498),(470,495),(350,470),(270,420),(235,330)],
 'head':[(48,292),(60,262),(98,238),(140,196),(196,160),(262,146),(330,168),(372,230),(376,320),(340,395),(270,425),(190,418),(120,400),(72,374),(50,338)],
 'ear':[(236,172),(222,120),(236,84),(262,70),(290,92),(304,140),(296,182),(264,196)],
 'earin':[(248,162),(242,122),(256,98),(274,110),(284,144),(278,172)],
 'fearr':[(196,166),(178,124),(188,92),(210,84),(232,108),(240,152)],
 'nose':[(44,290),(56,258),(88,250),(104,270),(98,304),(72,322),(50,314)],
 'fl':[(300,400),(400,410),(410,480),(396,540),(384,566),(290,566),(276,548),(296,520),(298,460)],
 'ffl':[(410,410),(480,410),(486,480),(470,535),(462,556),(388,556),(380,540),(398,515)],
 'hl':[(730,330),(850,330),(912,400),(906,470),(880,520),(872,566),(748,566),(736,546),(764,516),(740,460),(700,400)],
 'fhl':[(640,410),(720,410),(730,490),(716,540),(708,556),(628,556),(622,540),(640,510)],
}.items()}
EYE=(1000-168,250); MOUTH=flip([(66,348),(100,362),(140,362),(172,350)])
# ---- the face, about (0,0), 1000 wide
def mir(p): return p+[(-x,y) for x,y in reversed(p) if x!=0]
FACE={
 'head':mir([(0,-330),(130,-322),(262,-272),(352,-170),(398,-30),(400,120),(340,250),(220,330),(90,356),(0,360)]),
 'ear':[(210,-270),(226,-372),(276,-440),(336,-446),(378,-392),(376,-300),(330,-214),(270,-220)],
 'earin':[(258,-280),(268,-358),(306,-398),(340,-372),(342,-304),(310,-252)],
 'nose':mir([(0,20),(70,14),(128,40),(142,92),(104,146),(44,166),(0,168)]),
 'muzzle':mir([(0,-30),(110,-24),(190,40),(214,140),(180,240),(90,300),(0,306)]),
}
AUS=np.array([(114,-22),(113.6,-26),(115.7,-31.8),(115,-34.2),(118,-35),(121.5,-33.8),(124,-33),(129,-31.6),(131.2,-31.5),(134,-32.8),(135.6,-34.9),(137.8,-32.6),(138,-35.6),(139.8,-37),(141,-38.3),(143.6,-38.8),(146.3,-39),(149.9,-37.4),(150.8,-34.3),(152.8,-31.5),(153.5,-28.2),(153,-25.3),(150.8,-23.3),(148.7,-20.3),(146.2,-18.8),(145.4,-15),(143.5,-14.2),(142.5,-10.8),(141.7,-13),(140.9,-17.3),(139.2,-17.4),(135.6,-15),(136.8,-12.2),(132.6,-11.4),(130.8,-12.6),(129.6,-14.9),(126.9,-13.9),(124.2,-16.3),(122.2,-18.1),(119,-20),(116.8,-20.7)])
TAS=np.array([(144.7,-40.8),(148.2,-40.9),(148.3,-42.2),(147.2,-43.5),(146,-43.4),(145.2,-42.2)])
def aus(cx,cy,w):
    f=lambda a: np.stack([cx+(a[:,0]-133.6)*w/40, cy-(a[:,1]+25)*w/40*1.12],1)
    return f(AUS),f(TAS)
# ---- cubes: when each lands, where, and its size
CUBES=[(9,252,0),(9,84,0),(9,160,1)]
def aim():
    """the first cube lands on the word it belongs to"""
    CUBES[:]=[(at('cubes')+.12,252,0),(at('word')+.02,84,0),(at('poops',1)+.10,160,1)]
def cube_at(t,i,ground,size,x0,y0):
    """None before it leaves; else centre x, bottom y, turn, squash"""
    land,x,row=CUBES[i]; go=land-.34
    if t<go: return None
    yb=ground-row*size*.96
    if t<land:
        u=(t-go)/.34; return lerp(x0,x,u), lerp(y0,yb,u*u), (1-u)*(-1.1 if i%2 else .9), 1.
    k=t-land; hop=abs(math.sin(k*13))*math.exp(-k*9)*46
    return x, yb-hop, [.05,-.07,.09][i]+.1*math.exp(-k*8)*math.sin(k*25), 1-.16*math.exp(-k*16)*math.cos(k*30)
def strain(t):
    """how hard the wombat is pushing, 0..1"""
    return max(math.exp(-((t-(l-.42))/.12)**2) for l,_,_ in CUBES)
def cube(c,x,yb,a,sq,s,seed,k):
    j=np.random.default_rng(seed*7+k); d=s*.30; M=skia.Matrix(); M.preTranslate(x+j.normal(0,.8),yb); M.preRotate(math.degrees(a)+j.normal(0,.5)); M.preScale(1+(1-sq)*.6,sq)
    fr=[(-s/2,-s),(s/2,-s),(s/2,0),(-s/2,0)]; top=[(-s/2,-s),(-s/2+d,-s-d*.8),(s/2+d,-s-d*.8),(s/2,-s)]; side=[(s/2,-s),(s/2+d,-s-d*.8),(s/2+d,-d*.8),(s/2,0)]
    allp=path(np.array([(-s/2,0),(-s/2,-s),(-s/2+d,-s-d*.8),(s/2+d,-s-d*.8),(s/2+d,-d*.8),(s/2,0)])); allp.transform(M); piece(c,allp,'#5B3A22',1.7)
    for q,col in ((side,'#4A2E1B'),(top,'#8A623C'),(fr,'#6E4A2C')):
        P=path(np.array(q,float)+np.random.default_rng(seed+len(col)).normal(0,1.6,(4,2))); P.transform(M); piece(c,P,col,.25,uv=(seed*70,seed*40))
    r=np.random.default_rng(seed)       # bits of grass stuck in it, as in the real thing
    for _ in range(9):
        px,py,an=r.uniform(-s*.4,s*.4),r.uniform(-s*.9,-s*.1),r.uniform(0,3); q=np.array([(0,0),(16,2),(17,6),(1,5)])*r.uniform(.7,1.3)
        P=path(xf(q,1,rot=an,to=(px,py))); P.transform(M); piece(c,P,'#A9824F',.18,edge=False)
def shotA(c,t,k):
    aim(); j=np.random.default_rng(900+k); ph=t*.9
    z=1.0+.05*sm(t,0,sp(2)); c.save(); c.translate(W/2,1000); c.scale(z,z); c.translate(-W/2,-1000)
    c.drawImage(tex('#F0B45C'),0,0); c.drawImageRect(tex('#F0B45C'),skia.Rect.MakeXYWH(-60,-60,W+120,H+120),skia.SamplingOptions())
    put(c,ell(770,560,330,330),skia.Matrix(),'#E8703A',1.6,4,60)
    for i,(x,y,w) in enumerate(((150,300,300),(820,200,240))):
        q=spline([(-.5,0),(-.4,-.16),(-.18,-.2),(0,-.3),(.22,-.2),(.4,-.14),(.5,0),(.2,.05),(-.2,.05)])*w*1.5+[x+t*7,y]; put(c,q,skia.Matrix(),'#FBEBD0',1.3,i+40,30)
    ground(c,k,1040,[(0,'#C9562E',7),(150,'#D98A3C',6)],20)
    e=strain(t); G=1330; s=.93; ox,oy=128+e*5,G-566*s
    hop=j.normal(0,.7,2); sq=1-.035*e
    M=mat(ox+hop[0],oy+hop[1],s,0,500,566,1+.02*e,sq)
    for n in ('fhl','ffl'): put(c,spline(SIDE[n]),M,'#543524',1.0,11 if n=='fhl' else 12)
    # shadow on the ground
    furry(c,spline(SIDE['body']),M,3,8,92,FUR)
    for n,sd in (('hl',21),('fl',22)): furry(c,spline(SIDE[n]),M,sd,4,74,FUR)
    for n in ('hl','fl'):
        q=SIDE[n]; x0=min(p[0] for p in q[4:7]); x1=max(p[0] for p in q[4:7]); 
        for i in range(3): put(c,ell(x1-14-i*30,556,13,17),M,'#2C1E18',.4,60+i,12)
    nod=.03*math.sin(t*5)-.10*e+j.normal(0,.004); px,py=(650,330); Mh=mat(ox+hop[0]+e*4,oy+hop[1]+e*10,s,nod,px,py)
    ear=.10*math.sin(t*9)*(1 if .9<t<1.4 else .2)
    put(c,xf(spline(SIDE['fearr']),1,rot=ear,at=(800,160),to=(800,160)),Mh,'#543524',.8,31)
    furry(c,spline(SIDE['head']),Mh,5,6,66,['#8A5E41','#9A6D4C','#7D5439','#A47653','#8F6344'],.45)
    put(c,xf(spline(SIDE['ear']),1,rot=-ear,at=(735,190),to=(735,190)),Mh,'#7A5138',1.,33); put(c,xf(spline(SIDE['earin']),1,rot=-ear,at=(735,190),to=(735,190)),Mh,'#D99A7C',.4,34)
    put(c,ell(905,330,78,66),Mh,'#B98D66',.6,35); put(c,spline(SIDE['nose']),Mh,'#2A1C18',.9,36); put(c,ell(935,276,9,6),Mh,'#6A4C42',.2,38,8)
    shut=e>.55 or 2.75<t<2.9
    if shut: put(c,spline([(EYE[0]-26,EYE[1]-3),(EYE[0],EYE[1]+8),(EYE[0]+26,EYE[1]-6),(EYE[0]+24,EYE[1]+2),(EYE[0],EYE[1]+17),(EYE[0]-26,EYE[1]+5)]),Mh,'#22140F',.3,37,9)
    else:
        look=-6 if t>2.3 or .45<t<1.0 else 5
        put(c,ell(*EYE,27,25),Mh,'#F8EEDC',.5,37,12); put(c,ell(EYE[0]+look,EYE[1]+2,17,18),Mh,'#1B110E',.3,39,9); put(c,ell(EYE[0]+look+5,EYE[1]-6,5,5),Mh,'#FFFFFF',.1,41,5)
    for l in ([(66,348),(100,364),(140,364),(172,350)],): 
        q=spline(flip(l),False); P=path(np.vstack([q-[0,3],(q+[0,4])[::-1]])); P.transform(Mh); piece(c,P,'#3A241B',.2)
    size=158
    for i in (0,1,2):
        p=cube_at(t,i,G+44,size,190,G-190)
        if p: cube(c,*p,size,i+3,k)
        l=CUBES[i][0]
        if 0<=t-l<.3:
            u=(t-l)/.3; r=np.random.default_rng(i)
            for q in range(7):
                a=r.uniform(math.pi,math.tau); d=70+150*u; X,Y=CUBES[i][1]+math.cos(a)*d*1.2,G+30-CUBES[i][2]*size+math.sin(a)*d*.55
                put(c,ell(X,Y,13*(1-u)+3,11*(1-u)+3),skia.Matrix(),'#F1C184',.5,q+70,9)
    ground(c,k,G+118,[(0,'#A63F23',7),(170,'#7E2E1C',6)],30)
    for i,(x,s2) in enumerate(((70,150),(955,190),(610,120))): grass(c,x,G+165+i*14,s2,i+50,k,['#E6B04A','#C98A2E','#F0C76A'])
    c.restore()
def shotB(c,t,k):
    u=t-sp(2); j=np.random.default_rng(300+k); z=1.10-.07*sm(u,0,.5)+.02*u
    c.save(); c.translate(W/2,960); c.scale(z,z); c.translate(-W/2,-960)
    c.drawImageRect(tex('#2F7F86'),skia.Rect.MakeXYWH(-90,-90,W+180,H+180),skia.SamplingOptions())
    grow=1.; A,B=aus(540,900,1180); 
    for q,sd in ((A,1),(B,2)):
        q2=np.vstack([spline(q,n=5)]); P=path(torn(np.vstack([q2,q2[:1]]),sd,3)); P2=path(torn(np.vstack([q2,q2[:1]])*1.0,sd,3)); 
        piece(c,P,'#F2A94B',2.0)
    chew=math.sin(u*15)*(1 if u<9 else 0); s=.98; ox,oy=540+j.normal(0,.7),1190+j.normal(0,.7)+3*math.sin(u*3)
    M=mat(ox,oy,s,.012*math.sin(u*4)+j.normal(0,.002)); mm=lambda q:np.stack([-q[:,0],q[:,1]],1)
    tw=.16*max(0,math.sin(u*11))*(1 if .9<u<1.5 else 0)
    # shoulders
    furry(c,spline([(-520,900),(-480,420),(-330,180),(0,110),(330,180),(480,420),(520,900)]),M,8,8,120,FUR,.6)
    for sgn,sd in ((1,51),(-1,52)):
        for nm,col,l in (('ear','#7A5138',1.4),('earin','#D99A7C',.6)):
            q=xf(spline(FACE[nm]),1,rot=tw if sgn>0 else 0,at=(300,-240),to=(300,-240)); put(c,q if sgn>0 else mm(q),M,col,l,sd)
    furry(c,spline(FACE['head']),M,7,9,100,['#8A5E41','#9A6D4C','#7D5439','#A47653','#8F6344'],.6)
    jaw=mat(ox,oy+9*chew,s)
    put(c,spline(FACE['muzzle'])+[0,16+7*chew],M,'#A97C57',.9,54); put(c,spline(FACE['muzzle'])*[1,.86],M,'#BE9269',.9,53)
    put(c,spline(FACE['nose']),M,'#2A1C18',1.1,55); 
    for sg in (1,-1): put(c,ell(sg*46,112,20,13,sg*.5),M,'#5A3D34',.2,56,9)
    blink=1.55<u<1.68
    for sg in (1,-1):
        x=sg*212
        if blink: put(c,spline([(x-36,-92),(x,-80),(x+36,-92),(x+34,-82),(x,-66),(x-34,-82)]),M,'#22140F',.3,57,9)
        else: put(c,ell(x,-90,46,44),M,'#F8EEDC',.7,57,14); put(c,ell(x-4,-86,31,32),M,'#1B110E',.4,58,12); put(c,ell(x+7,-99,9,9),M,'#FFFFFF',.1,59,7)
    for i in range(7):       # grass sticking out of its mouth
        r=np.random.default_rng(i+5); a=-.5+i*.17+.10*chew*(1 if i%2 else -1); L=r.uniform(170,260); q=np.array([(0,-9),(L*.6,-7),(L,0),(L*.6,8),(0,9)])
        q=xf(q,1,rot=a*.8+.25,to=(20+i*16,236+i*3+5*chew)); put(c,q,M,['#8FA24A','#B6B65A','#6F8A3C'][i%3],.6,80+i,40)
    for sg in (1,-1):
        for i in range(3):
            q=np.array([(0,-2),(230,-1),(230,1),(0,2)],float); q=xf(q,1,rot=-.16+i*.17,to=(120,170+i*22)); q=q if sg>0 else mm(q); put(c,q,M,'#F3E2C6',.4,90+i,200)
    c.restore()
SHADE=['#8A5E41','#9A6D4C','#7D5439','#A47653','#8F6344']; NIGHT=['#5E4552','#6C4F5A','#523C49','#775762','#634955']
def wombat(c,ox,oy,s,k,sd=0,e=0,nod=0,look=5,shut=False,walk=None,ear=0,fur=FUR,hfur=SHADE,front=None,look_y=2):
    """side view, facing right; feet at oy. `walk` is a phase, `front` draws what sits on the coat"""
    j=np.random.default_rng(900+k*7+sd); ox-=500*s; oy-=566*s; hop=j.normal(0,.7,2)*s; b=0
    if walk is not None: b=-abs(math.sin(walk))*9*s
    def leg(ph,px,py):
        if walk is None: return mat(ox+hop[0],oy+hop[1],s,0,500,566,1+.02*e,1-.035*e)
        a=.30*math.sin(walk+ph); lift=max(0,math.cos(walk+ph))*20*s; return mat(ox,oy-lift,s,a,px,py)
    M=mat(ox+hop[0],oy+hop[1]+b,s,0,500,566,1+.02*e,1-.035*e)
    ph={'fhl':math.pi,'ffl':0,'hl':0,'fl':math.pi}; pv={'fhl':(325,430),'ffl':(560,430),'hl':(190,360),'fl':(650,420)}
    for n in ('fhl','ffl'): put(c,spline(SIDE[n]),leg(ph[n],*pv[n]),'#543524' if fur is FUR else '#3C2B38',1.0,11 if n=='fhl' else 12)
    furry(c,spline(SIDE['body']),M,3,8,92,fur)
    if front: front(c,M)
    for n,q in (('hl',21),('fl',22)):
        L=leg(ph[n],*pv[n]); furry(c,spline(SIDE[n]),L,q,4,74,fur); x1=max(p[0] for p in SIDE[n][4:7])
        for i in range(3): put(c,ell(x1-14-i*30,556,13,17),L,'#2C1E18',.4,60+i,12)
    head(c,mat(ox+hop[0]+e*4*s,oy+hop[1]+b+e*10*s,s,nod+j.normal(0,.004),650,330),ear,look,shut,fur,hfur,look_y)
def head(c,Mh,ear=0,look=5,shut=False,fur=FUR,hfur=SHADE,look_y=2):
    nt=fur is not FUR
    put(c,xf(spline(SIDE['fearr']),1,rot=ear,at=(800,160),to=(800,160)),Mh,'#3C2B38' if nt else '#543524',.8,31)
    furry(c,spline(SIDE['head']),Mh,5,6,66,hfur,.45)
    put(c,xf(spline(SIDE['ear']),1,rot=-ear,at=(735,190),to=(735,190)),Mh,fur[0],1.,33); put(c,xf(spline(SIDE['earin']),1,rot=-ear,at=(735,190),to=(735,190)),Mh,'#A8737A' if nt else '#D99A7C',.4,34)
    put(c,ell(905,330,78,66),Mh,'#8E6B70' if nt else '#B98D66',.6,35); put(c,spline(SIDE['nose']),Mh,'#2A1C18',.9,36); put(c,ell(935,276,9,6),Mh,'#6A4C42',.2,38,8)
    if shut: put(c,spline([(EYE[0]-26,EYE[1]-3),(EYE[0],EYE[1]+8),(EYE[0]+26,EYE[1]-6),(EYE[0]+24,EYE[1]+2),(EYE[0],EYE[1]+17),(EYE[0]-26,EYE[1]+5)]),Mh,'#22140F',.3,37,9)
    else: put(c,ell(*EYE,27,25),Mh,'#F8EEDC',.5,37,12); put(c,ell(EYE[0]+look,EYE[1]+look_y,17,18),Mh,'#1B110E',.3,39,9); put(c,ell(EYE[0]+look+5,EYE[1]+look_y-8,5,5),Mh,'#FFFFFF',.1,41,5)
    q=spline(flip([(66,348),(100,364),(140,364),(172,350)]),False); Q=path(np.vstack([q-[0,3],(q+[0,4])[::-1]])); Q.transform(Mh); piece(c,Q,'#3A241B',.2)
# ---- a cube, photographed once and laid down many times
_s={}
def sprite(v,size=92):
    if v not in _s: s=skia.Surface(240,240); cube(s.getCanvas(),105,180,[.05,-.06,.02,-.02][v],1,size,v+3,0); _s[v]=s.makeImageSnapshot()
    return _s[v]
# ---- shot 1 is paper.shotA (the sample), shot 2 is paper.shotB
def outback(c,t,k,sun=(770,560),front=True):
    c.drawImageRect(tex('#F0B45C'),skia.Rect.MakeXYWH(-160,-160,W+320,H+320),skia.SamplingOptions()); put(c,ell(*sun,330,330),I,'#E8703A',1.6,4,60)
    for i,(x,y,w) in enumerate(((150,300,300),(820,200,240))):
        q=spline([(-.5,0),(-.4,-.16),(-.18,-.2),(0,-.3),(.22,-.2),(.4,-.14),(.5,0),(.2,.05),(-.2,.05)])*w*1.5+[x+t*7,y]; put(c,q,I,'#FBEBD0',1.3,i+40,30)
    ground(c,k,1040,[(0,'#C9562E',7),(150,'#D98A3C',6)],20)
def outfront(c,k):
    ground(c,k,1330+118,[(0,'#A63F23',7),(170,'#7E2E1C',6)],30)
    for i,(x,s2) in enumerate(((70,150),(955,190),(610,120))): grass(c,x,1495+i*14,s2,i+50,k,['#E6B04A','#C98A2E','#F0C76A'])
def count(c,t,k):
    """a hundred of them, and somebody behind the wall"""
    u=t-sp(3); full=at('day',0)-sp(3); cam(c,1.0+.05*sm(u,0,2.5),540,980)
    sky(c,'#2F7F86'); put(c,ell(540,1000,560,560),I,'#3E979A',1.2,9,70)
    rise=pop((u-1.45)/.35)*450 if u>1.45 else 0
    if rise>0:                                          # the wombat looks over the top
        M=mat(540,1030+330-rise,.62); mm=lambda q:np.stack([-q[:,0],q[:,1]],1)
        for sg,sd in ((1,51),(-1,52)):
            for nm,col,l in (('ear','#7A5138',1.4),('earin','#D99A7C',.6)): q=spline(FACE[nm]); put(c,q if sg>0 else mm(q),M,col,l,sd)
        furry(c,spline(FACE['head']),M,7,9,100,SHADE,.6)
        bl=2.2<u<2.32
        for sg in (1,-1):
            x=sg*212
            if bl: put(c,spline([(x-36,-92),(x,-80),(x+36,-92),(x+34,-82),(x,-66),(x-34,-82)]),M,'#22140F',.3,57,9)
            else: put(c,ell(x,-90,46,44),M,'#F8EEDC',.7,57,14); put(c,ell(x,-76,31,32),M,'#1B110E',.4,58,12); put(c,ell(x+9,-88,9,9),M,'#FFFFFF',.1,59,7)
        put(c,spline(FACE['muzzle']),M,'#BE9269',.9,53); put(c,spline(FACE['nose']),M,'#2A1C18',1.1,55)
    ground(c,k,1730,[(0,'#C9562E',7),(110,'#A63F23',6)],33)
    r=np.random.default_rng(8); order=[(i,j) for i in range(10) for j in range(10)]; jit=np.random.default_rng(k+5)
    for n,(row,col) in enumerate(order):
        land=.12+1.35*(n/100)**.8+r.uniform(-.03,.03); X=112+col*95+r.normal(0,2.5); Y=1790-row*80+r.normal(0,2); rr=r.normal(0,2.4); v=int(r.integers(4))
        if u<land-.25: continue
        q=clamp((u-land+.25)/.25); y=lerp(Y-1200-r.uniform(0,200),Y,q*q); a=rr+(1-q)*60*(1 if n%2 else -1); kk=u-land
        if kk>0: y-=abs(math.sin(kk*14))*math.exp(-kk*12)*20
        c.save(); c.translate(X+jit.normal(0,.35),y); c.rotate(a); c.drawImage(sprite(v),-105,-180); c.restore()
def inside(c,t,k):
    """a flap in the coat opens on a coil of gut"""
    u=t-sp(4); o=sm(u,.35,.85); z=1.10+.24*sm(u,.1,1.5); cam(c,z,540+35*sm(u,0,1),1050)
    c.drawImageRect(tex('#3D3557'),skia.Rect.MakeXYWH(-160,-160,W+320,H+320),skia.SamplingOptions()); put(c,ell(520,1040,600,600),I,'#4B4270',1.2,9,70); put(c,ell(500,1050,430,430),I,'#5B5085',1.2,10,60)
    ground(c,k,1360,[(0,'#2C2743',7),(190,'#231E37',6)],35)
    cx,cy,rx,ry=430,300,190,150
    def door(c,M):
        hole=ell(cx,cy,rx,ry); 
        if o>0:
            H_=path(snip(hole,3,24)); H_.transform(M); piece(c,H_,'#3A1420',.1)
            c.save(); c.clipPath(H_,True)
            q=spline([(cx+(rx-30)*math.cos(a)*(1-a/19)*1.0,cy+(ry-24)*math.sin(a)*(1-a/19)) for a in np.linspace(0,16.5,46)],False,5)
            pp=skia.Path(path(q,False)); pp.transform(M)
            for w,dx,dy,col,al in ((60,7,11,'#1A0810',.55),(56,0,0,'#C9606B',1),(46,-1,-2,'#E58A8C',1)):
                Q=skia.Path(pp); Q.offset(dx,dy); p=skia.Paint(Style=skia.Paint.kStroke_Style,StrokeWidth=w*.93,AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap)
                if al<1: p.setColor(skia.Color4f(.08,.02,.04,al)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,7))
                else: p.setShader(tex(col).makeShader(skia.TileMode.kMirror,skia.TileMode.kMirror))
                c.drawPath(Q,p)
            d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; L=d[-1]
            for i,s0 in enumerate(np.arange(0,L,27)):                      # rings of the gut
                x,y=np.interp(s0,d,q[:,0]),np.interp(s0,d,q[:,1]); x2,y2=np.interp(s0+4,d,q[:,0]),np.interp(s0+4,d,q[:,1]); a=math.atan2(y2-y,x2-x)+math.pi/2
                put(c,xf(np.array([(-26,-2.5),(26,-2.5),(26,2.5),(-26,2.5)]),1,rot=a,to=(x,y)),M,'#C9606B',.12,i,30)
            for i in range(5):
                s0=(i*L/5+u*110)%L; put(c,xf(np.array([(-15,-15),(15,-15),(15,15),(-15,15)]),1,rot=s0*.01,to=(np.interp(s0,d,q[:,0]),np.interp(s0,d,q[:,1]))),M,'#6E4A2C',.5,i,20)
            c.restore()
        if o<1 or True:                                                         # the flap, hinged on its left edge
            f=math.cos(o*math.pi*.80); q=hole.copy(); q[:,0]=(cx-rx)+(q[:,0]-(cx-rx))*f; Q=path(snip(q,3,24)); Q.transform(M)
            if u>.3: piece(c,Q,'#8A5E41' if f>0 else '#E9D3AE',1+2.2*math.sin(o*math.pi*.8))
            if u<=.36 and u>.0:
                n=int(clamp(u/.3)*26)
                for i in range(n): p=hole[(20+int(i*40/26))%40]; put(c,ell(p[0],p[1],6,6),M,'#FFF6E4',.3,i,6)
    look=-9 if u>.4 else 5
    wombat(c,540,1390,1.02,k,nod=-.06*sm(u,.4,.7),look=look,shut=.95<u<1.05,front=door,ear=.1*math.sin(u*9)*(u<.6),look_y=8 if u>.4 else 2)
def ring(t):
    """shape of what is in the pipe: 0 round, 1 square; and how hard each wall presses"""
    a,b=sp(5),sp(7); sq=at('squeeze'); co=at('corners',1)
    beats=[a+.5,a+1.15,a+1.9,a+2.6,sq,sq+.5,sq+1.0,sq+1.5,co]
    fast=sum(math.exp(-((t-x-.05)/.07)**2)+.55*math.exp(-max(0,t-x-.05)*7)*(t>x+.05) for x in beats); slow=sum(math.exp(-((t-x-.24)/.15)**2) for x in beats)
    return sm(t,sq,sq+1.2)*.26+.74*pop((t-co)/.25)*(t>co),min(1,fast),min(1,slow)
def gut(c,t,k):
    """looking down the pipe"""
    u=t-sp(5); m,fa,sl=ring(t); j=np.random.default_rng(k); co=at('corners',1); z=.98+.05*sm(u,0,2.8)-.04*sm(t,sp(6)-.05,sp(6)+.35)+.17*sm(t,co-.05,co+.2)
    c.translate(0,60); cam(c,z,540,960,rot=-1.5+1.2*math.sin(u*.6)); sky(c,'#7A2436')
    for i,(r,col) in enumerate(((820,'#8E2F42'),(690,'#A33C4C'))): put(c,polar(540,1090,lambda a:r+26*math.sin(a*9+i+t*1.2)),I,col,1.3,i,50)
    p=2+m*7
    def R(a,base):                                    # superellipse, pressed by stiff walls (left, right) and soft ones (top, bottom)
        C,S=abs(math.cos(a)),abs(math.sin(a)); r=base/((C**p+S**p)**(1/p)); return r*(1-.13*fa*C*C-.13*sl*S*S)
    wall=lambda b,w,a0,a1,n=26: np.vstack([polar(540,1090,lambda a:R(a,b+w),n,a0,a1),polar(540,1090,lambda a:R(a,b),n,a0,a1)[::-1]])
    q_=math.pi/4
    put(c,polar(540,1090,lambda a:R(a,300)),I,'#3A1420',.4,5,40)
    for s0 in (1,3):                                   # stretchy: thin, folded like a fan
        a0,a1=s0*q_-.0,(s0+2)*q_ if s0==1 else (s0+2)*q_
        pass
    for mid in (math.pi/2,-math.pi/2):
        put(c,wall(262,92,mid-q_-.03,mid+q_+.03),I,'#F0A6A0',1.8,int(mid>0)+60,40); n=13
        for i in range(n):
            a=mid-q_+(i+.5)*2*q_/n; w=.030+.012*sl; f0=polar(540,1090,lambda x:R(x,350),2,a-w,a+w); f1=polar(540,1090,lambda x:R(x,266),2,a-w,a+w); put(c,np.vstack([f0,f1[::-1]]),I,['#E58A8C','#F7C0B4'][i%2],.7,i,60,uv=(i*40,0))
    for mid in (0,math.pi):                            # stiff: thick card in two layers
        put(c,wall(258,128,mid-q_+.01,mid+q_-.01),I,'#8C3B2E',2.2,70+int(mid>0),46); put(c,wall(272,98,mid-q_+.06,mid+q_-.06),I,'#B5523C',.8,72+int(mid>0),46)
        for i in range(9):
            a=mid-q_+.11+i*(2*q_-.22)/8; f0=polar(540,1090,lambda x:R(x,362),2,a-.013,a+.013); f1=polar(540,1090,lambda x:R(x,280),2,a-.013,a+.013); put(c,np.vstack([f0,f1[::-1]]),I,'#8C3B2E',.15,i,60)
    b=polar(540,1090,lambda a:R(a,236)*(1+.02*math.sin(a*7+1)*(1-m)),80); hot=t>co
    put(c,b,I,'#4A2E1B',2.0,8,34); put(c,(b-[540,1090])*.95+[536,1085],I,'#6E4A2C',.5,8,34)
    r=np.random.default_rng(4)
    for i in range(26):
        a,d=r.uniform(0,math.tau),r.uniform(.1,.85); X=540+math.cos(a)*d*R(a,225); Y=1090+math.sin(a)*d*R(a,225); put(c,xf(np.array([(0,0),(26,3),(27,9),(1,8)]),r.uniform(.7,1.4),rot=r.uniform(0,3),to=(X,Y)),I,['#A9824F','#8A623C'][i%2],.25,i,30)
    # what presses: arrows cut from cream paper
    ar=np.array([(-60,-22),(4,-22),(4,-52),(66,0),(4,52),(4,22),(-60,22)],float)
    if sp(6)-.1<t<co+.06:
        g=pop((t-sp(6)+.1)/.25)*sm(co+.1-t,0,.2)
        for a in (0,math.pi): put(c,xf(ar,g*1.05,rot=a+math.pi,to=(540+math.cos(a)*(455-70*fa),1090)),I,'#FFD23F',1.6,int(a)+3,30)
        for a in (math.pi/2,-math.pi/2): put(c,xf(ar,g*1.05,rot=a+math.pi,to=(540,1090+math.sin(a)*(455-70*sl))),I,'#FFF6E4',1.6,int(a)+6,30)
    if hot:
        g=pop((t-co)/.2); 
        for i in range(4):
            a=math.pi/4+i*math.pi/2; rr=R(a,392)+14
            for d in (-.16,0,.16): put(c,xf(np.array([(0,-7),(96*g+1,-3),(96*g+1,3),(0,7)]),1,rot=a+d*1.6,to=(540+math.cos(a+d*.55)*rr,1090+math.sin(a+d*.55)*rr)),I,'#FFD23F',1.,i+9,40)
    # tags on strings
    def tag(txt,w0,x,y,col,ink,pt,rot):
        g=pop((t-w0+.05)/.22)
        if t<w0-.05 or t>sp(6)-.1: return
        s=np.array([(x,y),pt],float); d=s[1]-s[0]; n=np.array([-d[1],d[0]])/np.hypot(*d)*2.5; put(c,np.vstack([s+n,(s-n)[::-1]]),I,'#FFF6E4',.6,3,60)
        c.save(); c.translate(x,y); c.rotate(rot+math.sin(t*5)*1.2); c.scale(g,g); f=skia.Font(skia.Typeface.MakeFromFile(F+'LilitaOne-Regular.ttf'),84); wd=f.measureText(txt)/2+46
        put(c,np.array([(-wd,-62),(wd-26,-66),(wd,-34),(wd-2,60),(-wd+4,64)],float),I,col,1.8,len(txt),60); letters(c,txt,-6,30,84,[ink],len(txt),k); c.restore()
    tag('STIFF',at('stiff'),250,700,'#FFD23F','#6B2417',(262,950),-5); tag('STRETCHY',at('stretchy'),715,1500,'#FFF6E4','#B3404D',(600,1385),3)
def long(c,t,k):
    """all of it, unrolled"""
    u=t-sp(7); z=1.9-.92*sm(u,.0,1.0)-.02*u; cam(c,z,lerp(300,540,sm(u,0,1.)),lerp(760,960,sm(u,0,1.)))
    c.drawImageRect(tex('#F3C9A5'),skia.Rect.MakeXYWH(-200,-200,W+400,H+400),skia.SamplingOptions())
    ys=[610,820,1030,1240,1450]; pts=[]
    for i,y in enumerate(ys):
        xs=np.linspace(190,890,9); xs=xs if i%2==0 else xs[::-1]; pts+=[(x,y+8*math.sin(x/90+i)) for x in xs]
        if i<4: sx=1 if i%2==0 else -1; e=890 if sx>0 else 190; pts+=[(e+sx*88,y+46),(e+sx*106,y+105),(e+sx*88,y+164)]
    pts=[(-160,570),(20,600)]+pts+[(1050,1460),(1220,1490)]; q=spline(pts,False,8); d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; L=d[-1]; pt=lambda s:(np.interp(s,d,q[:,0]),np.interp(s,d,q[:,1])); stp=30; n=int(L/stp)
    wv=lambda s: math.sin(s/62-t*9)
    # tape along the first row
    for i in range(n):
        s=i*stp; x,y=pt(s); x2,y2=pt(s+6); a=math.atan2(y2-y,x2-x); w=62+15*wv(s); 
        if not -150<y<2100: continue
        put(c,xf(spline([(-22,-w*.86),(0,-w),(24,-w*.86),(24,w*.86),(0,w),(-22,w*.86)],n=4),1,rot=a,to=(x,y)),I,['#E58A8C','#D9737A','#EFA09B'][i%3],.62,i,40,uv=(i*37%400,i*53%600))
    num=at('40,000')
    m10=at('10')
    if t>m10-.1:                                        # the measuring tape
        g=sm(t,m10-.1,m10+.55); x1=lerp(60,1020,g); put(c,np.array([(60,1668),(x1,1660),(x1,1752),(60,1760)],float),I,'#FFD23F',1.7,4,90)
        for i in range(0,41):
            X=78+i*23.2
            if X<x1-8: put(c,np.array([(X-2.5,1664),(X+2.5,1664),(X+2.5,1664+(44 if i%4==0 else 24)),(X-2.5,1664+(44 if i%4==0 else 24))],float),I,'#6B2417',.1,i,30)
        put(c,np.array([(x1-6,1640),(x1+46,1644),(x1+50,1776),(x1-4,1780)],float),I,'#B5523C',2,6,60)
        if x1>200: wombat(c,x1-125,1664,.27,k,sd=9,walk=t*17 if g<1 else None,look=5)
def dusk(c,k,t,mx=860,my=900,mr=165):
    c.drawImageRect(tex('#2B3560'),skia.Rect.MakeXYWH(-200,-200,W+400,H+400),skia.SamplingOptions()); put(c,ell(mx,my,mr*1.55,mr*1.55),I,'#38447A',1.,9,60); put(c,ell(mx,my,mr,mr),I,'#F6E3B0',1.6,10,46); put(c,ell(mx-mr*.3,my-mr*.35,mr*.17,mr*.14),I,'#E6CD92',.3,11,20); put(c,ell(mx+mr*.3,my-mr*.1,mr*.24,mr*.2),I,'#E6CD92',.3,12,20)
    r=np.random.default_rng(12)
    for i in range(22):
        x,y=r.uniform(20,1060),r.uniform(150,1060); s=r.uniform(9,20)*(1+.25*math.sin(k*1.1+i))
        if math.hypot(x-mx,y-my)<mr*1.7: continue
        put(c,polar(x,y,lambda a:s*(1 if int(round(a/(math.pi/4)))%2==0 else .38),9,0,math.tau)[:8],I,'#FFF1C9',.7,i,8)
    ground(c,k,1110,[(0,'#4A3B6B',8),(130,'#3C2F5A',7)],44)
ROCK=np.array([(-120,2400),(-60,1560),(60,1420),(230,1372),(560,1385),(760,1420),(905,1500),(985,1640),(1060,2400)],float)
def rock(c):
    put(c,ROCK,I,'#6D5F86',2.4,3,70)
    for q,col,sd in (([(60,1424),(230,1376),(556,1390),(600,1500),(330,1560),(110,1530)],'#8A7BA3',4),([(556,1390),(758,1424),(900,1506),(780,1600),(600,1500)],'#7A6C94',5),([(110,1530),(330,1560),(300,2400),(-100,2400),(-50,1570)],'#5E5178',6),([(330,1560),(600,1500),(780,1600),(720,2400),(300,2400)],'#6A5C84',7)): put(c,np.array(q,float),I,col,.5,sd,80)
def turf(c,t,k):
    """its rock, its cubes"""
    u=t-sp(8); cam(c,1.0+.06*u/2.2,540,1200); dusk(c,k,t); 
    w=sm(u,0,1.15); x=lerp(-420,450,w); put_c=at('territory')-.15
    ph=x/42. if w<1 else None; e=math.exp(-((t-put_c+.3)/.13)**2)
    rock(c)
    if t>put_c-.3:
        q=clamp((t-put_c+.3)/.3); kk=t-put_c; y=lerp(1200,1440,q*q)-(abs(math.sin(kk*13))*math.exp(-kk*9)*40 if kk>0 else 0); cube(c,lerp(175,142,q),y,-.06+(1-q)*.9,1-.14*math.exp(-kk*16)*math.cos(kk*30) if kk>0 else 1,112,5,k)
        if kk>.05:
            for i in range(3):                               # the smell of it
                qx=np.linspace(0,1,14); g=sm(kk,.05+i*.08,.5+i*.08); yy=1290-qx*170*g; xx=108+i*46+16*np.sin(qx*8+t*7+i); Q=np.vstack([np.stack([xx-7*(1-qx)-1,yy],1),np.stack([xx+7*(1-qx)+1,yy],1)[::-1]]); put(c,Q,I,'#B9D36B',.8,i,18)
    wombat(c,x+100,1404+10*w,.66,k,sd=3,e=e,walk=ph,nod=-.05-.1*e,look=6 if t<put_c else -8,shut=e>.6,ear=.12*math.sin(t*8)*(ph is None),fur=NIGHT,hfur=NIGHT)
def roll(c,t,k):
    u=t-sp(9); cam(c,1.42-.05*u/3,650,1300); dusk(c,k,t,990,1070,125); rock(c)
    tb=at('ball'); tr=at('rolls'); tc=at('cube',0)
    # the cube drops first and does nothing at all
    if t>tc-.3:
        q=clamp((t-tc+.3)/.3); kk=t-tc; y=lerp(700,1432,q*q)-(abs(math.sin(kk*13))*math.exp(-kk*9)*46 if kk>0 else 0); cube(c,520,y,.02+(1-q)*1.2,1-.16*math.exp(-kk*16)*math.cos(kk*30) if kk>0 else 1,128,4,k)
    if t>tb-.28:
        q=clamp((t-tb+.28)/.28); g=max(0,t-tr+.05); s=40*g+520*g*g; y0=1378
        X=705+s; prof=lambda X: float(np.interp(X,[560,760,905,985,1060],[1385,1420,1500,1640,1980])); Y=prof(X)-62 if X<985 else 1578+(X-985)*1.1; Y=lerp(700,Y,q*q); a=s/64
        put(c,ell(X,Y,66,66),I,'#4A2E1B',1.8,3,20); put(c,ell(X-3,Y-4,60,60),I,'#6E4A2C',.4,4,20)
        r=np.random.default_rng(3)
        for i in range(9): aa,dd=r.uniform(0,6.28)+a,r.uniform(12,48); put(c,xf(np.array([(0,0),(17,2),(18,7),(1,6)]),1,rot=a+i,to=(X+math.cos(aa)*dd,Y+math.sin(aa)*dd)),I,'#A9824F',.2,i,20)
    look=11 if t<tr else 14; turn=.02+(.10*sm(t,tr,tr+.6)); s=.60; j=np.random.default_rng(k)
    # it watches from the left, only the front half in the picture
    wombat(c,145,1418,.66,k,sd=4,nod=turn,look=look if t>tc-.2 else 4,look_y=7 if t>tr else 3,shut=(tc+.55<t<tc+.65) or (tr+.95<t<tr+1.05),ear=.14*math.sin(t*10)*(tr<t<tr+.5),fur=NIGHT,hfur=NIGHT)
# ---- puppets on sticks for the question
def narwhal(c,M):
    put(c,spline([(-190,10),(-120,-70),(20,-90),(130,-50),(165,10),(120,64),(0,84),(-120,56)]),M,'#7FA7B8',1.6,1,26); put(c,spline([(-60,60),(60,40),(150,24),(110,66),(0,84)]),M,'#DCE9E6',.4,2,20)
    put(c,np.array([(-180,8),(-262,-62),(-240,6),(-270,60)],float),M,'#5F8799',1.,3,30); put(c,np.array([(140,-34),(158,-12),(330,-128)],float),M,'#FFF1C9',1.,4,30)
    for i in range(4): put(c,np.array([(172+i*36,-44-i*24),(180+i*36,-50-i*24),(188+i*35,-30-i*23),(180+i*35,-25-i*23)],float),M,'#D8B26A',.1,i,20)
    put(c,ell(92,-14,12,13),M,'#1B110E',.3,5,8); put(c,ell(96,-18,4,4),M,'#FFFFFF',.1,6,4)
def flamingo(c,M):
    put(c,np.array([(8,40),(18,40),(26,250),(14,250)],float),M,'#D9737A',.6,1,60); put(c,spline([(-120,10),(-60,-60),(40,-62),(96,-10),(60,52),(-30,64)]),M,'#F08A8C',1.6,2,26); put(c,spline([(-150,-6),(-50,-34),(40,-10),(-20,34)]),M,'#E2686F',.8,3,26)
    q=spline([(70,-10),(118,-70),(96,-140),(62,-190),(84,-240),(128,-244)],False); n=np.gradient(q,axis=0); n=np.stack([-n[:,1],n[:,0]],1)/np.hypot(*n.T)[:,None]*17; put(c,np.vstack([q+n,(q-n)[::-1]]),M,'#F08A8C',1.,4,26); put(c,ell(128,-238,36,30),M,'#F08A8C',.8,5,16); put(c,np.array([(154,-252),(204,-226),(196,-186),(172,-206),(150,-222)],float),M,'#2A1C18',.7,6,20); put(c,ell(134,-246,8,8),M,'#1B110E',.2,7,6)
def snail(c,M):
    put(c,spline([(-170,70),(-60,44),(80,40),(120,-30),(150,-54),(182,-30),(176,40),(140,84),(-100,90)]),M,'#C9B45A',1.4,1,26)
    for x in (146,176): put(c,np.array([(x-4,-44),(x+4,-44),(x+16,-104),(x+8,-106)],float),M,'#C9B45A',.6,2,40); put(c,ell(x+12,-108,11,11),M,'#1B110E',.4,3,7)
    for r_,col in ((112,'#B5523C'),(84,'#E79B63'),(56,'#B5523C'),(28,'#E79B63')): put(c,ell(-30+(112-r_)*.12,-20+(112-r_)*.2,r_,r_*.95),M,col,1.,int(r_),24)
def ask(c,t,k):
    u=t-sp(10); left=clock.dur-t; cam(c,1.0+.0*u,540,960); outback(c,t-sp(10),k); 
    b=[1.0,1.12,1.0]; ups=[(at('strange')-.05,165,1200,flamingo,-4),(at('animal',1)-.05,500,810,narwhal,3),(at('next')-.05,690,1320,snail,5)]
    G=1330
    wombat(c,128*1+500*.93,G,.93,k,nod=.03*math.sin(t*5)-.10*sm(u,.3,.7)*(left>.35),look=9 if u>.4 and left>.35 else 5,look_y=-7 if u>.4 and left>.35 else 2,shut=1.9<u<2.0,ear=.10*math.sin(t*9))
    for i,(t0,x,y,f,ro) in enumerate(ups):
        h=pop((t-t0)/.3)*sm(left,.05,.38)
        if t<t0 or h<=0: continue
        yy=lerp(2250,y,h); a=ro+3.5*math.sin(t*6+i*2); M=skia.Matrix(); M.preTranslate(x,2000); M.preRotate(a*.5); M.preTranslate(0,yy-2000)
        put(c,np.array([(-9,40),(9,40),(11,1100),(-11,1100)],float),M,'#C99A5B',1.2,i,200); M.preScale(1.12,1.12); f(c,M)
    outfront(c,k)
SHOTS=[shotA,shotA,shotB,count,inside,gut,gut,long,turf,roll,ask]
EP={'voice':'af_bella','speed':1.08,'mood':'playful','seed':201}
SAY=[("This animal poops cubes.",.22),("Relax. The word is poops.",.3),("It's the wombat, from Australia.",.2),("It can drop up to 100 cubes a day.",.25),("So where do the corners come from?",.25),("Some parts of its gut are stiff. Others are stretchy.",.1),("They squeeze at different speeds, and that makes the corners.",.35),("It takes about 40,000 squeezes, along 10 meters of gut.",.3),("Why bother? Maybe to mark its territory.",.2),("On a rock, a cube stays put. A ball rolls away.",.45),("Which strange animal is next? Tell me in the comments.",.45)]
CAP="This animal|-poops|*cubes|Relax.=Relax|-The word is|*poops|It's the|*wombat|from|*Australia|It can drop|up to|*100 cubes|a day|So where do|*the corners|come from?|Some parts|of its gut|-are stiff|Others are|-stretchy|They squeeze|*at different speeds|and that|makes the|*corners|It takes about|*40,000|*squeezes|along|*10 meters|of gut|*Why bother?|Maybe to|mark its|*territory|On a rock|a cube|*stays put|A ball|*rolls away|Which|*strange animal|is next?|Tell me|in the|*comments"
def word(n):
    w=[w for w in clock.words if w['word'].lower().strip('.')=='poops'][n]; return w['start'],w['end']
def bar(c,t,t0,k,seed):
    """a strip of black paper slapped over a word nobody may read"""
    g=pop((t-t0)/.12); j=np.random.default_rng(seed*50+k); q=np.array([(-390,-98),(384,-106),(396,92),(-380,104)],float); M=mat(540+j.normal(0,.8),372,1.25-.25*g,math.radians(-2.5)); put(c,q,M,'#1D1A20',3.2,seed,120)
    for x in (-352,352): put(c,np.array([(x-58,-30),(x+52,-34),(x+58,26),(x-50,32)],float),M,'#EFE0B8',.4,seed+int(x>0)+1,40)          # tape
def OVER(c,t,k):
    """drawn on top of the letters"""
    a,b=word(0); r,_=word(1)
    if a-.04<=t<at('cubes')-.03: bar(c,t,a-.04,k,3)
    t0=at('the')-.05
    if t0<=t<r+.5:
        u=sm(t,r-.02,r+.34); c.save(); c.translate(1250*u,-120*math.sin(u*3.1)+260*u); c.rotate(-24*u,540,372); bar(c,t,t0,k,4); c.restore()
def VOICE(v,sr):
    """the beep: a soft 1 kHz tone in place of the word"""
    a,b=word(0); i,j=int((a-.02)*sr),int((b+.01)*sr); n=j-i; e=np.minimum(1,np.minimum(np.arange(n),np.arange(n)[::-1])/(sr*.008)); lv=float(np.sqrt(np.mean(v[np.abs(v)>.02]**2)))
    v=v.copy(); v[i:j]=(np.sin(2*np.pi*1000*np.arange(n)/sr)*e*lv*.85).astype(v.dtype); return v
DARK={0,1,7,10}
WIPE={4:'#5B5085',7:'#E79B63',8:'#38447A',10:'#C9562E'}
def SOUND():
    aim()
    co=at('corners',1); sq=at('squeeze'); m10=at('10'); tc=at('cube',0); tr=at('rolls'); tb=at('ball')
    h=[(l-.01,'thud',.9) for l,_,_ in CUBES]+[(at('the')-.05,'paper',.6),(word(1)[0]-.02,'swish',.8)]+[(sp(2)-.03,'paper',.8),(sp(3)-.03,'swish',.5)]
    h+=[(sp(3)+.12+1.35*(n/100)**.8,'thud',.16) for n in range(0,100,5)]+[(sp(3)+1.5,'pop',.5),(sp(4)+.42,'paper',.9),(sp(4)+.7,'squish',.5)]
    h+=[(sp(5)+a,'squish',.35) for a in (.5,1.15,1.9)]+[(at('stiff')-.05,'pop',.6),(at('stretchy')-.05,'pop',.6)]+[(sq+a,'squish',.5) for a in (0,.5,1.)]+[(co,'stamp',.8),(co+.03,'ding',.25)]
    h+=[(at('40,000'),'ratchet',.35),(m10-.1,'ratchet',.4),(m10+.55,'tick',.6),(at('territory')-.14,'thud',.9),(tc,'thud',1.),(tb,'thud',.6),(tr,'roll',.55)]
    return h+[(at(w,n)-.05,'pop',.55) for w,n in (('strange',0),('animal',1),('next',0))]+[(clock.dur-.4,'swish',.4)]
