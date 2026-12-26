"""002: lightning has no temperature; the air it runs through does."""
from ..kit import *
from ..props import *
EP={'voice': 'af_heart', 'speed': 1.1, 'mood': 'tense', 'seed': 402}
SAY=[("Lightning isn't hot.", 0.35), ("It has no temperature at all. It's just charge on the move.", 0.25), ('But air fights to keep it out. So the air heats up.', 0.2), ('To almost 28,000 degrees Celsius. Five times hotter than the surface of the Sun.', 0.3), ("That air bursts outward, then snaps back. And that's thunder.", 0.35), ('Count from flash to boom. Every three seconds is about one kilometer.', 0.25), ('And if you can hear it, get indoors.', 0.35), ('What should I explain next? Tell me in the comments.', 0.45)]
CAP="Lightning|*isn't hot|It has|*no temperature|at all|It's just|*charge|on the move|But air|*fights|to keep it out|So the air|*heats up|To almost|*28,000 degrees|Celsius|*Five times|hotter than|the surface of|*the Sun|That air|*bursts outward|then|*snaps back|And that's|-thunder|Count from|*flash|to|*boom|Every|*three seconds|is about|*one kilometer|And if you|can hear it|*get indoors|What should I|*explain next?|Tell me|in the|*comments"
DARK=set()
WIPE={1:'#3B4C8C',2:'#5A3F8E',3:'#2B2350',5:'#33407A',7:'#4A3B80'}
BOLT=np.array([(30,-420),(170,-420),(60,-130),(190,-130),(-90,420),(0,30),(-140,30)],float)
def bolt(c,x,y,s,k,look=(0,0),shut=False,mouth='smile',rot=0,sd=0,fc=True,col='#FFD23F'):
    """lightning: one zigzag of yellow card on a paler one"""
    j=np.random.default_rng(k*3+sd); M=mat(x+j.normal(0,1.2),y+j.normal(0,1.2),s,rot+j.normal(0,.006)); put(c,(BOLT-[10,0])*[1.16,1.07],M,'#FFF3C0',1.6,sd+1,60); put(c,BOLT,M,col,1.3,sd+2,60)
    if fc: A=skia.Matrix(); A.preConcat(M); A.preTranslate(20,-46); face(c,A,150,look,shut,mouth,sd=sd+30)
def storm(c,t,k,flash=0.,hills=True):
    backdrop(c,'#2F3A72' if flash<.5 else '#8FA2E0'); put(c,ell(560,1150,620,560),I,'#3C4988' if flash<.5 else '#B9C6F2',1.2,3,80)
    r=np.random.default_rng(4)
    for i in range(26): x,y=r.uniform(-40,1100),r.uniform(0,1500); y=(y+t*1500)%1500+620; put(c,np.array([(x,y),(x+7,y),(x-9,y+58),(x-15,y+58)],float),I,'#7F94D6',.4,i,40)
    for i,(x,y,w,col) in enumerate(((240,640,760,'#59629A'),(860,610,800,'#4B5388'),(520,560,900,'#6C76B0'))): cloud(c,x+12*math.sin(t*1.3+i),y,w,i+5,col)
    if hills: ground(c,k,1560,[(0,'#26305C',8),(150,'#1D254A',7)],14)
def charge(c,x,y,r,sd):
    put(c,ell(x,y,r,r),I,'#FFD23F',1.1,sd,max(7,r*.4)); put(c,np.array([(x-r*.5,y-r*.14),(x+r*.5,y-r*.14),(x+r*.5,y+r*.14),(x-r*.5,y+r*.14)]),I,'#6B2417',.2,sd+1,30)
def puff(c,x,y,r,k,sd,heat=0.,look=(0,0),mouth='flat',shut=False,fc=True):
    """a bit of air"""
    j=np.random.default_rng(k*5+sd); a=heat*3; cols=['#A9CDEB','#F3B25E','#EE7B3A','#D9483B']; col=cols[int(round(clamp(heat)*3))]; M=mat(x+j.normal(0,.7+a),y+j.normal(0,.7+a),1)
    put(c,polar(0,0,lambda q:r*(1+.07*math.sin(q*5+sd)),26)[:-1],M,col,1.5,sd,max(9,r*.3)); 
    if fc: face(c,M,r,look,shut,mouth,sd=sd+50)
def hook(c,t,k):
    s=.14; h=at("isn't")-.04; fl=1. if s<t<s+.12 or s+.2<t<s+.27 else 0.; storm(c,t,k,fl)
    if t>s: g=pop((t-s)/.16); bolt(c,500,1090,1.28*lerp(1.25,1,g),k,(.2,0),False,'smile' if t<h else 'grin',sd=2)
    if t>s+.05:                                        # the label it never deserved
        q=t-h-.12; M=mat(790,1360+ (900*max(0,q-.25)**2*3),1,.10+.05*math.sin(t*9)+max(0,q-.25)*1.2)
        if q<.25: put(c,stroke(np.array([(620,1120),(760,1290)],float),6),I,'#FFF6E4',.6,3,60)
        c.save(); c.concat(M); put(c,np.array([(-170,-84),(150,-90),(182,-40),(178,82),(-166,86)],float),I,'#D9483B',1.8,8,60); text(c,'HOT',0,42,118,'#FFF6E4',k)
        if t>h: g=clamp((t-h)/.1); put(c,stroke(np.array([(-196,96),(lerp(-196,196,g),lerp(96,-96,g))],float),34),I,'#1D1A20',1.4,5,60)
        c.restore()
def none(c,t,k):
    b=at("It's")-.12
    if t<b:
        u=t-sp(1); storm(c,t,k); bolt(c,770,1130,1.1,k,(-.9,.1),1.5<u<1.6,'smile',sd=2)
        M=mat(330,1420,1.35,-.04); put(c,spline([(-52,-440),(0,-480),(52,-440),(52,-20),(84,50),(0,130),(-84,50),(-52,-20)],n=8),M,'#FFF6E4',2,5,30); put(c,ell(0,50,52,52),M,'#C9C2B4',.4,6,16); put(c,np.array([(-14,-400),(14,-400),(14,20),(-14,20)],float),M,'#E3DBCB',.3,7,60)
        for i in range(9): put(c,np.array([(24,-40-i*42),(46,-40-i*42),(46,-34-i*42),(24,-34-i*42)],float),M,'#5E1F16',.1,i,20)
        n=at('no')-.05
        if t>n: g=pop((t-n)/.25); text(c,'?',330,1320,300*g+1,'#D9483B',k,4)
    else:
        u=t-b; backdrop(c,'#3B4C8C'); cam(c,1.0+.03*u,540,980); path_=np.array([(520,640),(790,860),(400,1010),(800,1240),(330,1430),(640,1720),(560,2050)],float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(path_,axis=0).T))]
        put(c,stroke(path_,190),I,'#2B3870',1.6,3,60); put(c,stroke(path_,120),I,'#5468B4',.6,4,60)
        for i in range(22): s=(i*d[-1]/22+u*620)%d[-1]; x,y=np.interp(s,d,path_[:,0]),np.interp(s,d,path_[:,1]); charge(c,x+14*math.sin(i*2.3),y+10*math.cos(i*3.1),40,i)
def fight(c,t,k):
    u=t-sp(2); f=at('fights'); h=at('heats'); backdrop(c,'#5A3F8E'); put(c,ell(540,1300,680,620),I,'#6A4DA0',1.1,3,80); cam(c,1.0+.05*sm(u,0,3),540,1040); heat=sm(t,h-.55,h+.15); push=sm(t,f-.15,f+.2); ram=30*math.sin(t*22)*push*(1-heat)
    r=np.random.default_rng(6); P=[(130+j*165+(80 if i%2 else 0),1270+i*165) for i in range(5) for j in range(7)]
    bolt(c,540,lerp(700,960,sm(u,0,.45))+ram+70*heat,.84,k,(0,.8),False,'flat' if heat<.5 else 'o',sd=2)
    for i,(x,y) in enumerate(P):
        d=math.hypot(x-540,(y-1270)*.7); near=math.exp(-(d/260)**2); hh=clamp(heat*1.5-(1-near)*.75); dx=(x-540)/max(d,40)*near*70*(push*.6+heat*.5)
        puff(c,x+dx,y+near*(ram*.8+40*heat),86,k,i+3,hh,((540-x)/500,-.8),'flat' if hh<.4 else 'o',(i*7+int(t*4))%23==0)
def scale(c,t,k):
    u=t-sp(3); f=at('Five')-.1; backdrop(c,'#2B2350'); stars(c,k,8,26,1300); G=1760; g=sm(t,at('28,000')-.1,at('28,000')+.75); cam(c,1.0,540,960); unit=186
    ground(c,k,G,[(0,'#4A3B80',7)],9)
    def col(x,h,w,cl,sd): put(c,np.array([(x-w,G+20),(x-w+5,G-h),(x+w-4,G-h-6),(x+w,G+20)],float),I,cl,2,sd,70)
    s=pop((t-f+.35)/.3)
    H=5.1*unit*g
    if H>8: col(720,H,120,'#EE7B3A',3); put(c,np.array([(612,G+16),(612,G-H*.62),(700,G-H*.7),(700,G+16)],float),I,'#F3B25E',.4,4,70)
    puff(c,720,G-H-96,112,k,9,1.,(-.6,.5 if t>f else 0),'grin' if t>f else 'o')
    if s>0: col(300,unit*s,112,'#FFC94A',5); sun(c,300,G-unit*s-118,104,t,k,(.7,-.8),rays=12,shut=2.9<u<3.0,mouth='o' if t>f else 'smile')
    if t>f:
        for i in range(5):
            tt=f+i*.16
            if t>tt: q=pop((t-tt)/.2); y=G-(i+.5)*unit*1.02; put(c,stroke(np.array([(878,y-unit*.42*q),(878,y+unit*.42*q)]),26),I,'#FFD23F',.9,i,22); text(c,str(i+1),950,y+34,104*q+1,'#FFF6E4',k,i+3)
    tag(c,'AIR',t,at('28,000')+.5,sp(4),720,G-120,(720,G-200),'#FFF6E4','#6B2417',k,-3,74); tag(c,"SUN'S SURFACE",t,f+.1,sp(4),300,G+72,(300,G-30),'#FFF6E4','#6B2417',k,2,50)
def thunder(c,t,k):
    b=at('bursts')-.02; s=at('snaps')-.02; T=at('thunder')-.06; backdrop(c,'#2B2350'); e=sm(t,b,b+.22)*(1-sm(t,s,s+.22)); sh=9*math.exp(-max(0,t-T)*4)*(t>T); cam(c,1.0+.12*(t>T)*math.exp(-max(0,t-T)*5),540,1030,dx=sh*(1 if k%2 else -1))
    for i in range(5,0,-1): R=(170+i*150)*(1+.16*e*(1 if i%2 else .6)); put(c,polar(540,1240,lambda a:R*(1+.03*math.sin(a*9+i)),50),I,['#3A2F6A','#473A80'][i%2],1.2,i,50)
    if t>T:
        for i in range(4):
            R=(t-T-i*.13)*1500
            if 0<R<1500: q=polar(540,1240,lambda a:R*(1+.02*math.sin(a*14)),70); c.drawPath(path(q),skia.Paint(Color=skia.Color4f(1,.84,.35,max(0,.9-R/1500)),Style=skia.Paint.kStroke_Style,StrokeWidth=30,AntiAlias=True))
    if t<T: bolt(c,540,1240,.9+.05*e,k,(0,0),False,'o' if e>.3 else 'smile',sd=2,col='#FFD23F')
    for i in range(14):
        a=math.tau*i/14+.2; R=290+ (200*e if t<T else 190*sm(t,T,T+.2)); puff(c,540+math.cos(a)*R,1240+math.sin(a)*R,76,k,i+3,1 if t<s else lerp(1,.35,sm(t,s,s+.5)),(math.cos(a)*(1 if e>.4 else -1),math.sin(a)*(1 if e>.4 else -1)),'o')
    if t>T: g=pop((t-T)/.2); text(c,'BOOM',540,1345,300*g+1,['#FFD23F','#FFF6E4'],k,6); 
def house(c,x,y,s,sd,lit=True):
    M=mat(x,y,s); put(c,np.array([(-190,0),(-184,-250),(184,-256),(190,0)],float),M,'#B5523C',2,sd,70); put(c,np.array([(-240,-236),(0,-430),(240,-240)],float),M,'#4A2E4A',1.8,sd+1,60); put(c,np.array([(90,-340),(136,-306),(136,-420),(90,-420)],float),M,'#7A3B30',1,sd+2,40); put(c,np.array([(-140,-190),(-30,-194),(-28,-84),(-138,-82)],float),M,'#FFD66B' if lit else '#3C4A80',.6,sd+3,50); put(c,stroke(np.array([(-84,-194),(-84,-82)],float),9),M,'#7A3B30',.3,sd+4,30); put(c,stroke(np.array([(-140,-138),(-28,-138)],float),9),M,'#7A3B30',.3,sd+5,30); return M
def count(c,t,k):
    fl=at('flash')-.05; bo=at('boom')-.05; e=at('Every'); on=1. if fl<t<fl+.13 or fl+.2<t<fl+.27 else 0.; storm(c,t,k,on,False); ground(c,k,1500,[(0,'#3A4A8C',8)],14); ground(c,k,1590,[(0,'#26305C',8),(180,'#1D254A',7)],24)
    if t>fl: bolt(c,190,1240,.62,k,(1,.2),False,'smile',sd=2)
    M=house(c,860,1650,.92,7); A=skia.Matrix(); A.preConcat(M)
    if t>fl:
        for i in range(3):
            X=270+(t-fl)*lerp(620,620,0)-i*90; X=min(X,690) if t<bo+9 else X
            q=sm(t,fl+.02+i*.05,fl+.25); a=np.linspace(-.7,.7,12); xx=lerp(260,650-i*92,sm(t,fl+.05,bo)); 
            if xx>280: put(c,stroke(np.stack([xx-80+np.cos(a)*120,1300+np.sin(a)*150],1),20),I,'#FFF6E4',.9,i+3,30)
    if t>bo: g=pop((t-bo)/.2)*sm(e+.1-t,0,.15); (text(c,'BOOM',640,1010,150*g,'#FFD23F',k,5) if g>.02 else None)
    n3=at('three')-.1
    for i in range(3):
        tt=n3+i*.3
        if t>tt: g=pop((t-tt)/.2); x=440+i*200; put(c,ell(x,930,86*g,86*g),I,'#FFF6E4',1.8,i+4,20); put(c,ell(x,930,70*g,70*g),I,['#EE7B3A','#D9483B','#C23A6B'][i],.5,i+8,20); text(c,str(i+1),x,972,120*g+1,'#FFF6E4',k,i+3)
    o=at('one')-.05
    if t>o:
        g=sm(t,o,o+.4); put(c,stroke(np.array([(190,1580),(lerp(190,680,g),1580)],float),18),I,'#FFD23F',1.4,3,60); [put(c,stroke(np.array([(x,1545),(x,1615)],float),16),I,'#FFD23F',1.2,int(x),40) for x in (190,lerp(190,680,g))]
        text(c,'1 KM',lerp(300,435,g),1710,100,'#FFD23F',k,4)
def indoors(c,t,k):
    from . import e016
    u=t-sp(6); g=at('get')-.35; ins=sm(t,g,g+.55); fl=1. if 0<=u<.1 or .2<u<.27 or 1.5<u<1.58 else 0.; storm(c,t,k,fl,False); ground(c,k,1600,[(0,'#26305C',8),(190,'#1D254A',7)],24)
    if fl or u<.45: bolt(c,190,1100,.8,k,(.6,.5),fc=False,sd=2)
    M=mat(700,1690,1.9); put(c,np.array([(-190,0),(-184,-330),(184,-336),(190,0)],float),M,'#B5523C',2,7,70); put(c,np.array([(-240,-316),(0,-500),(240,-320)],float),M,'#4A2E4A',1.8,8,60)
    door=np.array([(-140,0),(-140,-232),(50,-234),(50,0)],float); put(c,door,M,'#FFD66B',.4,9,60)
    x=lerp(60,640,ins); P=path(np.vstack([[(-900,-900),(M.mapXY(50,0).x(),-900),(M.mapXY(50,0).x(),3000),(-900,3000)]])); c.save(); c.clipPath(P,True); e016.wombat(c,x-60 if ins<1 else 640,1690,.50,k,sd=3,walk=t*22 if 0<ins<1 else None,look=6 if ins<1 else -7,ear=.12*math.sin(t*9),shut=False) if True else None; c.restore()
    put(c,np.array([(56,-240),(186,-240),(190,0),(56,0)],float),M,'#B5523C',.5,11,60); put(c,np.array([(84,-206),(160,-206),(160,-120),(84,-120)],float),M,'#FFD66B',.5,12,50); put(c,stroke(np.array([(122,-206),(122,-120)],float),7),M,'#7A3B30',.3,13,30)
def ask(c,t,k):
    u=t-sp(7); up=sm(clock.dur-t,0,.3); storm(c,t,k); cam(c,1.0,540,1000)
    bolt(c,540,1230,1.2,k,(.5*math.sin(u*3),-.6),1.6<u<1.7,'smile',.05*math.sin(t*3),sd=2)
    for i,(w,col,x,y,h) in enumerate((('what','#D9483B',200,1130,0.),('explain','#2E9C8F',890,1040,.6),('next','#EE7B3A',870,1500,1.))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; puff(c,x,y+14*math.sin(t*3+i*2),112*g+1,k,i+9,h,(.8 if x<540 else -.8,0),'smile'); text(c,'?',x,y-130*g,190*g+1,'#FFD23F',k,i+3)
SHOTS=[hook,none,fight,scale,thunder,count,indoors,ask]
def SOUND():
    f=at('Five')-.1; b=at('bursts'); T=at('thunder')-.06; fl=at('flash')-.05
    h=[(.12,'zap',.8),(.2,'crash',.35),(at("isn't")-.04,'stamp',.8),(0,'rain',.35),(at('no')-.05,'pop',.5),(at("It's")-.1,'zap',.35),(at('move'),'zap',.25)]
    h+=[(at('fights')+a,'thud',.45) for a in (0,.28,.56)]+[(at('heats')-.35,'flame',.5),(at('28,000')-.1,'ratchet',.4)]+[(f+i*.16,'tick',.6) for i in range(5)]
    h+=[(b,'boom',.45),(at('snaps'),'swish',.6),(T,'boom',1.),(T+.05,'crash',.4),(fl,'zap',.7),(at('boom')-.05,'boom',.6)]+[(at('three')-.1+i*.3,'tick',.8) for i in range(3)]+[(at('one')-.05,'ratchet',.3),(sp(6),'zap',.5),(sp(6),'rain',.4),(at('get')+.2,'thud',.7)]
    return h+[(at(w)-.05,'pop',.55) for w in ('what','explain','next')]
