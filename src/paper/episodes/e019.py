"""019: the metals inside fireworks."""
from ..kit import *
from ..props import *
EP={'voice': 'af_heart', 'speed': 1.1, 'mood': 'playful', 'seed': 519}
SAY=[('Every color in a firework comes from a metal.', 0.28), ('Strontium makes red. Calcium makes orange. Sodium makes yellow. Barium makes green.', 0.28), ("Heat gives the metal's electrons extra energy. When they drop back down, they let it go as light.", 0.28), ('But one color is a nightmare. Blue.', 0.28), ('It comes from copper, and only at just the right temperature. Miss it, and the blue fades.', 0.28), ('So if you ever see a deep blue one, clap. Somebody nailed it.', 0.28), ('Which color is your favorite? Tell me in the comments.', 0.45)]
CAP="Every color|in a firework|comes from|*a metal|Strontium makes|*red|Calcium makes|*orange|Sodium makes|*yellow|Barium makes|*green|Heat gives|the metal's|*electrons|extra|*energy|When they|*drop back down|they let it go|*as light|But one color|*is a nightmare|*Blue|It comes from|*copper|and only at|just|*the right|*temperature|Miss it|and the blue|*fades|So if you|ever see|*a deep blue one|*clap|Somebody|*nailed it|Which color is|*your favorite?|Tell me|in the|*comments"
DARK=set()
WIPE={2:'#5A2E6B',4:'#7A3B2A',5:'#141A3E'}
COL={'Sr':'#E8402F','Ca':'#F28A2E','Na':'#FFD23F','Ba':'#57B85A','Cu':'#3F7FE8'}
def night(c,k,col='#141A3E',in_='#1E2650',sd=8,n=26): backdrop(c,col); put(c,spline([(-100,300),(400,120),(900,420),(1200,900),(800,1300),(200,1000)]),I,in_,1.,sd,90); stars(c,k,sd,n,1850)
def burst(c,x,y,R,u,col,sd,n=16,fade=0.,w=1.):
    """a firework: strips of paper flying out from (x, y), u seconds after the bang"""
    if u<=0 or fade>=1: return
    g=1-math.exp(-u*5); r=np.random.default_rng(sd); d=40*min(u,1.1)**2
    for ring,(m,q) in enumerate(((n,1.),(n*2//3,.6))):
        for i in range(m): a=math.tau*(i+.5*ring)/m+r.uniform(-.05,.05); R1=R*q*g*(1+.03*math.sin(u*6+i)); R0=R1*lerp(.25,.72,clamp(u*1.6)); s=(1-fade); p=np.array([(x+math.cos(a)*R0,y+math.sin(a)*R0+d),(x+math.cos(a)*R1,y+math.sin(a)*R1+d)]); put(c,stroke(p,(17-4*ring)*w*s+1),I,col,.8,sd+i+ring*40,40); put(c,ell(p[1][0],p[1][1],(17-3*ring)*w*s+1,(17-3*ring)*w*s+1),I,'#FFF6E4' if ring else col,.8,sd+i+90+ring*40,8)
def shell(c,x,y0,y1,u,L,col,sd):
    """the rocket on its way up"""
    q=clamp(u/L)
    if 0<=q<1: Y=lerp(y0,y1,1-(1-q)**2); put(c,stroke(np.array([(x,Y+160*(1-q)+20),(x,Y)]),12),I,'#FFD98A',.7,sd,30); put(c,ell(x,Y,17,17),I,col,1,sd+1,8)
def metal(c,x,y,s,k,sym,col,look=(0,0),shut=False,mouth='smile',sd=0,rot=0):
    M=mat(x,y,s,rot); put(c,np.array([(-150,-70),(-90,-140),(60,-150),(150,-60),(140,80),(50,140),(-90,136),(-156,50)],float),M,'#9AA3AD',2.2,sd,50); put(c,np.array([(-90,-140),(60,-150),(20,-80),(-110,-60)],float),M,'#C3CAD1',.5,sd+1,50); put(c,np.array([(150,-60),(140,80),(80,40),(70,-70)],float),M,'#7D8791',.5,sd+2,50); face(c,M,170,look,shut,mouth,sd=sd+20)
    if sym: put(c,ell(110,110,66,66),M,col,1.4,sd+9,14); c.save(); c.concat(M); text(c,sym,110,136,74,'#FFFFFF' if sym!='Na' else '#6B2417',k,sd+3); c.restore()
def hook(c,t,k):
    m=at('metal')-.15; night(c,k); cs=list(COL.values())
    for i,(x,y,t0,R) in enumerate(((540,980,.12,330),(250,820,.65,230),(840,860,1.0,250),(300,1300,1.35,230),(800,1330,1.6,240))): shell(c,x,1900,y,t-t0+.12 if i==0 else t-t0+.45,.45 if i else .12,cs[i],i*7+200); burst(c,x,y,R,t-t0,cs[i],i*200+10,14 if i else 18)
    if t>m: metal(c,540,1520,1.25*pop((t-m)/.25),k,'','#fff',(0,-.7),False,'grin',300)
def four(c,t,k):
    night(c,k,sd=14); u=t-sp(1)
    for i,(w,s,e) in enumerate((('Strontium','Sr','red'),('Calcium','Ca','orange'),('Sodium','Na','yellow'),('Barium','Ba','green'))):
        t0=at(w)-.12; b=at(e)-.1; x=(300,780)[i%2]; y=(900,1440)[i//2]
        if t>t0:
            burst(c,x,y,250,t-b,COL[s],i*200+30,14); g=pop((t-t0)/.25); metal(c,x,y+60,.62*g,k,s,COL[s],(0,-.3),False,'grin' if t>b else 'smile',i*30+300)
def atom(c,t,k):
    e=at('energy')-.35; d=at('drop')-.1; l=at('light')-.35; backdrop(c,'#5A2E6B'); X,Y=540,1170; put(c,ell(X,Y,600,600),I,'#6A3E7B',1.1,3,80); hot=clamp((t-sp(2)-.2)/1.2)*(1-sm(t,d,d+.4))
    for i in range(7): x=250+i*97; h=(130+60*math.sin(t*9+i*2))*hot; (put(c,spline([(x-44,1880),(x-38,1880-h*.8),(x,1880-h*2.),(x+38,1880-h*.8),(x+44,1880)]),I,['#EE7B3A','#FFB03A'][i%2],1.2,i+10,30) if h>8 else None)
    for r,cc in ((230,'#C9A6D6'),(420,'#8F6FA6')): q=ell(X,Y,r,r,n=72); [put(c,stroke(np.array([q[i],q[i]+(q[(i+1)%72]-q[i])*.6]),9),I,cc,.5,i,40) for i in range(0,72,2 if r<300 else 1)]
    put(c,ell(X,Y,118,118),I,'#D9483B',2,30,18); face(c,mat(X,Y,1),118,(.3,-.2),False,'smile',sd=31); a=-1.2+t*1.5; J=sm(t,e,e+.3)-sm(t,d,d+.25); R=lerp(230,420,J); P=np.array([X+math.cos(a)*R,Y+math.sin(a)*R]); (put(c,star(*P,100,10,.7),I,'#FFB03A',1,50,20) if J>.5 else None); put(c,ell(*P,58,58),I,'#7FC4E8',1.6,51,12); face(c,mat(*P,1),58,(0,0),False,'grin' if J>.5 else 'smile',sd=52,size=.2)
    if t>l:
        g=t-l
        for w in range(2):
            s=np.linspace(0,1,40); L=min(1,g*1.8-w*.35)
            if L>.05: a0=-.75+w*.0; D=np.array([math.cos(-.55 if w==0 else -2.6),math.sin(-.55 if w==0 else -2.6)]); N=np.array([-D[1],D[0]]); q=np.array([X,Y])+D*(260+s[:,None]*L*420)+N*(np.sin(s*L*26)[:,None]*34); put(c,stroke(q,24),I,'#FFD23F',1.2,60+w,40)
def nightmare(c,t,k):
    b=at('Blue')-.12; night(c,k,'#0F1230','#171B42',18,20)
    if t<b: metal(c,540,1300,1.5,k,'?','#6C4FA0',(.0,-.4),False,'flat',300,.04*math.sin(t*20)*(t>at('nightmare')-.1))
    else: burst(c,540,1130,520,t-b,COL['Cu'],40,20,0,1.6); 
def copper(c,t,k):
    q=at('right')-.2; m=at('Miss')-.1; f=at('fades')-.15; backdrop(c,'#7A3B2A'); put(c,ell(540,1180,640,640),I,'#8E4A36',1.1,3,80); lv=.18+.44*sm(t,sp(4)+.4,q)+(.30*sm(t,m,m+.5)); 
    X=850; put(c,spline([(X-62,760),(X,690),(X+62,760),(X+62,1500),(X-62,1500)],n=5),I,'#FFF6E4',2,4,50); put(c,ell(X,1590,118,118),I,'#FFF6E4',2,5,20); put(c,ell(X,1590,92,92),I,'#D9483B',.6,6,16); y=lerp(1520,740,lv); put(c,np.array([(X-30,y),(X+30,y),(X+30,1560),(X-30,1560)],float),I,'#D9483B',.5,7,50); z=lerp(1520,740,.62); put(c,np.array([(X-110,z-34),(X-66,z-34),(X-66,z+34),(X-110,z+34)],float),I,'#3F7FE8',1.2,8,30); [put(c,stroke(np.array([(X+34,1460-i*70),(X+62,1460-i*70)],float),8),I,'#3A2A3A',.2,20+i,30) for i in range(10)]
    ok=q+.2<t<m+.15; fd=sm(t,m+.2,f+.5); (burst(c,400,1000,300,t-q-.15,COL['Cu'] if t<m+.2 else '#8FA0C8',40,16,fd*.95,1.3) if t>q else None)
    M=mat(400,1440,1.15); put(c,np.array([(-150,-70),(-90,-140),(60,-150),(150,-60),(140,80),(50,140),(-90,136),(-156,50)],float),M,'#C9713A',2.2,30,50); put(c,np.array([(-90,-140),(60,-150),(20,-80),(-110,-60)],float),M,'#E89A62',.5,31,50); face(c,M,170,(.6,-.2),False,'grin' if ok else 'sad' if t>m+.2 else 'smile',sd=33); put(c,ell(110,110,66,66),M,COL['Cu'],1.4,40,14); c.save(); c.concat(M); text(c,'Cu',110,136,74,'#FFFFFF',k,5); c.restore()
def hands(c,x,y,s,q,k):
    for sg in (-1,1):
        M=mat(x+sg*lerp(170,44,q)*s,y,s,sg*lerp(.30,.04,q)); N=skia.Matrix.Scale(sg,1); N.postConcat(M); col='#D79A72' if sg<0 else '#C98A62'
        for i,(fx,L) in enumerate(((-52,150),(-18,185),(18,180),(52,140))): put(c,stroke(np.array([(fx,-20),(fx*1.15,-20-L)],float),40),N,col,1.2,5+i+sg*9,24); put(c,ell(fx*1.15,-20-L,20,20),N,col,.4,45+i+sg*9,8)
        put(c,stroke(np.array([(60,80),(120,-20)],float),42),N,col,1.2,60+sg,24); put(c,ell(120,-20,21,21),N,col,.4,62+sg,8); put(c,spline([(-78,-30),(76,-30),(84,80),(50,180),(-50,180),(-84,80)],n=6),N,col,1.6,64+sg,30); put(c,np.array([(-62,150),(66,150),(90,520),(-80,520)],float),N,'#D9483B',1.8,20+sg,50)
def clap(c,t,k):
    b=at('deep')-.15; cl=at('clap')-.1; night(c,k,sd=22); shell(c,540,1900,960,t-b+.6,.6,COL['Cu'],60); burst(c,540,960,440,t-b,COL['Cu'],40,20,0,1.5); (burst(c,540,960,260,t-b-.15,'#7FB0FF',400,12) if t>b+.15 else None)
    if t>cl-.3: g=sm(t,cl-.3,cl); q=abs(math.cos((t-cl)*math.pi*2.6)) if t>cl else 0; hands(c,540,lerp(2300,1580,g),1.05,q**2,k); (put(c,star(540,1330,90,8,.45),I,'#FFD23F',1,80,20) if q>.93 and t>cl else None)
def ask(c,t,k):
    u=t-sp(6); up=sm(clock.dur-t,0,.3); night(c,k,sd=30)
    for i,(w,x,y,s) in enumerate((('Which',300,960,'Sr'),('color',780,960,'Na'),('your',300,1480,'Ba'),('favorite',780,1480,'Cu'))):
        t0=at(w,1 if w=='color' and False else 0)-.05 if w!='color' else at('is',1)-.35 if False else sp(6)+.3
        if t>t0: g=pop((t-t0)/.25)*up; (burst(c,x,y+10*math.sin(t*2+i),230*g,.8,COL[s],i*200+30,12),put(c,ell(x,y+42+10*math.sin(t*2+i),92*g,92*g),I,COL[s],1.8,i+500,16),face(c,mat(x,y+42+10*math.sin(t*2+i),1),92*g,(.4*math.sin(u*3+i),-.2),1.3<u<1.4,'grin' if i==3 else 'smile',sd=510+i*8)) if g>.05 else None
SHOTS=[hook,four,atom,nightmare,copper,clap,ask]
def SOUND():
    h=[(.12,'firework',.6),(.65,'firework',.4),(1.0,'firework',.4),(1.35,'firework',.35),(at('metal')-.15,'clunk',.6)]
    for w,e in (('Strontium','red'),('Calcium','orange'),('Sodium','yellow'),('Barium','green')): h+=[(at(w)-.12,'clunk',.45),(at(e)-.1,'firework',.5)]
    cl=at('clap')-.1
    return h+[(sp(2)+.3,'flame',.5),(at('energy')-.35,'zap',.4),(at('drop')-.1,'swish',.4),(at('light')-.35,'ding',.4),(at('Blue')-.12,'firework',.7),(at('right')-.05,'firework',.45),(at('Miss')-.1,'creak',.5),(at('fades')-.15,'wind',.4),(at('deep')-.15,'firework',.7)]+[(cl+i/2.6,'heart' if False else 'pop',.6) for i in range(5)]+[(sp(6)+.05+i*.2,'pop',.5) for i in range(4)]
