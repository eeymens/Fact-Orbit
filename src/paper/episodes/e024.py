"""024: Earth is closest to the Sun in early January."""
from ..kit import *
from ..props import *
from . import e016
EP={'voice':'af_bella','speed':1.12,'mood':'tense','seed':305}
SAY=[("In the north, early January is freezing.",.15),("It's also when Earth is closest to the Sun.",.3),
("Our orbit isn't a perfect circle.",.1),("In January, we're about 147 million kilometers away. In July, it's 152.",.3),
("So why the coat? Distance doesn't make the seasons. Tilt does.",.25),("Earth leans 23.5 degrees. In January, the north leans away.",.2),
("So sunlight comes in low, and spreads out thin.",.3),("In Australia, it's the opposite. Closest to the Sun, and it's beach season.",.35),
("What should I explain next? Ask me in the comments.",.45)]
CAP="In the north|early January|*is freezing|It's also when|Earth is|*closest|*to the Sun|Our orbit|isn't a|*perfect circle|In January|we're about|*147 million|kilometers away|In July|it's|*152=152 million|So why|*the coat?|Distance|doesn't make|the seasons|*Tilt does|Earth leans|*23.5 degrees|In January|the north|*leans away|So sunlight|*comes in low|and spreads|*out thin|In Australia|it's|*the opposite|Closest|to the Sun|and it's|*beach season|*What|should I|explain|*next?|Ask me|in the|*comments"
DARK={7}
WIPE={1:'#2B3560',4:'#3D6FB6',6:'#5B5085',7:'#F2C46A',8:'#2B3560'}
def snowman(c,x,y,s,t,k,shiver=1.):
    j=np.random.default_rng(k); dx=shiver*(6 if k%2 else -6)*s; M=mat(x+dx,y,s,.01*(k%2)); M2=mat(x-dx*.4,y,s)
    for q,sd in (((0,-120,190,160),1),((0,-350,140,128),2)): put(c,ell(*q),M2,'#F7F5EE',2.,sd,40)
    for sg in (-1,1): put(c,stroke(spline([(sg*110,-370),(sg*200,-430),(sg*265,-400 if sg>0 else -500)],False),13),M,'#6B4530',1.,sd+sg,26); put(c,stroke(np.array([(sg*205,-428),(sg*250,-470)],float),9),M,'#6B4530',.8,sd+3,20)
    put(c,ell(0,-545,112,104),M,'#FBF9F3',2.,4,30); 
    for i in range(3): put(c,ell(0,-400+i*62,14,14),M,'#2A1C18',.4,i,8)
    for sg in (-1,1): eye(c,M,sg*40,-566,20,(.2,.2),False,30+sg)
    put(c,np.array([(0,-545),(92,-520),(2,-516)],float),M,'#E8703A',1.,5,30)
    q=np.array([(-46+i*15.4,-484+(7 if (i+k)%2 else -7)) for i in range(7)],float); put(c,stroke(q,8),M,'#2A1C18',.3,6,12)
    put(c,stroke(spline([(-108,-468),(0,-440),(108,-468)],False),44),M,'#D1495B',1.2,7,26); put(c,np.array([(60,-452),(104,-464),(128,-330),(84,-322)],float),M,'#B8392F',1.2,8,26)
    put(c,spline([(-100,-610),(-84,-690),(0,-720),(84,-690),(100,-610)]),M,'#2E7D7A',1.3,9,26); put(c,stroke(np.array([(-112,-612),(112,-612)],float),38),M,'#F3E2C6',.9,10,30); put(c,ell(0,-728,30,30),M,'#F3E2C6',1.,11,10)
def house(c,x,y,s,col,roof,sd):
    M=mat(x,y,s); put(c,np.array([(-120,0),(-120,-190),(120,-190),(120,0)],float),M,col,1.6,sd,60); put(c,np.array([(-150,-180),(0,-310),(150,-180)],float),M,roof,1.6,sd+1,60); put(c,np.array([(-156,-184),(0,-322),(156,-184),(128,-196),(0,-300),(-126,-196)],float),M,'#F7F5EE',1.2,sd+2,40)
    for i in (-1,1): put(c,np.array([(i*56-28,-140),(i*56+28,-140),(i*56+28,-76),(i*56-28,-76)],float),M,'#FFD66B',.4,sd+4+i,30); put(c,np.array([(i*56-3,-140),(i*56+3,-140),(i*56+3,-76),(i*56-3,-76)],float),M,col,.2,sd+4,40)
def cold(c,t,k):
    f=at('freezing'); cam(c,1.0+.05*sm(t,0,2.8),540,1150); backdrop(c,'#4C6A94'); put(c,ell(260,700,330,330),I,'#5A79A4',1.,3,70)
    ground(c,k,1130,[(0,'#7F9BC0',8)],10); house(c,170,1240,.9,'#9C5A4A','#5E3A3A',3); house(c,420,1200,.66,'#C08A4E','#5E3A3A',7); house(c,980,1230,1.0,'#5F7F6B','#3E4A5A',5)
    ground(c,k,1230,[(0,'#C9D8E8',8),(230,'#EAF0F2',7)],12); snowman(c,610,1640,1.05,t,k,sm(t,f-.3,f))
    # thermometer
    M=mat(200,1560,1.,-.05); put(c,spline([(-52,-440),(0,-480),(52,-440),(52,-20),(84,50),(0,130),(-84,50),(-52,-20)],n=8),M,'#FFF6E4',2,5,30); put(c,ell(0,50,52,52),M,'#D9483B',.4,6,16); h=lerp(330,60,sm(t,.3,f+.1)); put(c,np.array([(-16,40),(-16,-h),(16,-h),(16,40)],float),M,'#D9483B',.3,7,40)
    for i in range(7): put(c,np.array([(26,-60-i*52),(48,-60-i*52),(48,-54-i*52),(26,-54-i*52)],float),M,'#5E1F16',.1,i,20)
    snow(c,t,5,46,190,(6,17))
def space(c,k,sd=4,av=None,n=26): backdrop(c,'#232B52'); put(c,spline([(-100,300),(400,120),(900,420),(1200,900),(800,1300),(200,1000)]),I,'#2A3463',1.,sd,90); put(c,spline([(300,1200),(900,1000),(1250,1500),(900,2050),(200,1900)]),I,'#2F3A6E',1.,sd+1,90); stars(c,k,sd,n,1900,av)
def scarfed(c,x,y,r,t,k,lon,tilt=0,look=(0,0),mouth='smile',shut=False,hat=True,shiver=0):
    x+=shiver*(4 if k%2 else -4); M=globe(c,x,y,r,lon,tilt,12,k,step=r*.11); face(c,M,r,look,shut,mouth,y=-.02)
    if hat: put(c,spline(np.array([(-.86,-.52),(-.72,-1.02),(0,-1.34),(.72,-1.02),(.86,-.52),(0,-.66)])*r),M,'#D1495B',1.4,9,r*.12); put(c,stroke(spline(np.array([(-.90,-.50),(0,-.68),(.90,-.50)])*r,False),r*.24),M,'#F3E2C6',1.,10,r*.12); put(c,ell(0,-1.36*r,.17*r,.17*r),M,'#F3E2C6',1.2,11,r*.06)
    put(c,stroke(spline(np.array([(-.84,.52),(0,.84),(.84,.52)])*r,False),r*.24),M,'#2E9C8F',1.3,12,r*.12); put(c,np.array([(.38,.72),(.62,.64),(.80,1.24),(.52,1.30)])*r,M,'#23796F',1.3,13,r*.12); return M
def close(c,t,k):
    u=t-sp(1); cl=at('closest'); g=sm(t,cl-.15,cl+.3); space(c,k,4); cam(c,1.0+.05*g,540,1100)
    sun(c,150-20*g,1010,330,t,k,(1,.25),shut=cl+.7<t<cl+.8,mouth='grin' if t>cl else 'smile'); scarfed(c,lerp(960,800,g)+0*u,lerp(1430,1270,g),190,t,k,20+u*8,.41,look=(-.9,-.5),mouth='o' if cl-.1<t<cl+.6 else 'smile',shiver=1-g)
def orbit(c,t,k):
    u=t-sp(2); space(c,k,14); cam(c,1.02,540,960); cx,cy=560,1130; pc=at('perfect'); e=sm(t,pc-.2,pc+.2)
    A=lerp(370,410,e); B=lerp(370,345,e); f=lerp(0,-88,e); q=ell(cx,cy,A,B,n=64)
    if t<pc+.9:                                       # what a circle would be
        for i in range(0,48,2): a=math.tau*i/48; put(c,stroke(np.array([(cx+math.cos(a)*370,cy+math.sin(a)*370),(cx+math.cos(a+.07)*370,cy+math.sin(a+.07)*370)]),7),I,'#55619A',.3,i,20)
    for i in range(0,64): put(c,stroke(np.array([q[i],q[i]+(q[(i+1)%64]-q[i])*.55]),12),I,'#F3E2C6',.7,i,30)
    jan=[w['start'] for w in clock.words if w['word'].startswith('January') and w['start']>sp(3)][0]; jul=at('July'); 
    th=math.pi+ (sm(t,sp(2),jan-.05)-1)*math.tau*.8 if t<jul-.3 else math.pi+sm(t,jul-.3,jul+.35)*math.pi
    if t>jan+.3: g=sm(t,jan+.3,jan+.8); a=np.array([(cx+f,cy),(lerp(cx+f,cx-A,g),cy)],float); put(c,stroke(a,16),I,'#FFD23F',1.,4,50)
    if t>jul+.25: g=sm(t,jul+.25,jul+.7); a=np.array([(cx+f,cy),(lerp(cx+f,cx+A,g),cy)],float); put(c,stroke(a,16),I,'#7FC4E8',1.,5,50)
    sun(c,cx+f,cy,92,t,k,(math.cos(th),math.sin(th)),rays=12); globe(c,cx+math.cos(th)*A,cy+math.sin(th)*B,74,t*40,.41,10,k)
    n147=at('147')
    tag(c,'JANUARY',t,jan-.05,sp(4),215,1600,(cx-A,cy+70),'#FFD23F','#6B2417',k,-4,70); tag(c,'JULY',t,jul-.05,sp(4),850,1600,(cx+A,cy+70),'#7FC4E8','#1C3E66',k,4,70)
    if t>n147+.8: text(c,'not to scale',540,1790,44,'#A9B2D9',k)
def tilt(c,t,k):
    td=at('tilt'); u=t-sp(4); lean=pop((t-td)/.3) if t>td else 0; fifth=t>=sp(5)-.0; m=sm(t,sp(5)-.05,sp(5)+.45); backdrop(c,'#3D6FB6'); put(c,ell(540,1150,620,620),I,'#4B7DC4',1.2,3,70)
    away=at('leans',1) if sum(w['word'].lower().startswith('leans') for w in clock.words)>1 else at('away')
    ta=.41*lean; cam(c,1.0,540,960); x,y=540+60*m,1160
    if m>0:
        for i in range(6): y0=800+i*150; L=lerp(-300,190-(abs(i-2.5)-2.5)*26+30*math.sin(t*4+i)-60,m); put(c,np.array([(-80,y0-13),(L,y0-13),(L,y0-34),(L+58,y0),(L,y0+34),(L,y0+13),(-80,y0+13)],float),I,'#FFD23F',1.4,i,50)
    M=mat(x,y,1,ta)
    if lean>0: g=lean; put(c,stroke(np.array([(0,-330-190*g),(0,330+170*g)]),22),M,'#F3E2C6',1.4,4,60)
    if t<sp(5): scarfed(c,x,y,300,t,k,20+u*7,ta,look=((-.6 if u<1.1 else .5)*math.sin(u*3),-.1),mouth='flat' if t<td else 'o',shut=1.6<u<1.7,shiver=1. if u<1.2 else 0)
    else: globe(c,x,y,300,20+u*7,ta,0,k,step=30,shade=0.)
    if t>sp(5)+.1:                                    # the upright line and the angle between
        for i in range(9): put(c,stroke(np.array([(x,y-330-i*24),(x,y-330-i*24-14)],float),9),I,'#FFFFFF',.5,i,20)
        a0=-math.pi/2; g=sm(t,at('23.5')-.1,at('23.5')+.3); a=np.linspace(a0,a0+.41*g+.001,14); put(c,stroke(np.stack([x+np.cos(a)*455,y+np.sin(a)*455],1),20),I,'#D9483B',1.,5,20)
        P_=M.mapXY(0,-420); X,Y=P_.x(),P_.y()
        if t>away-.05: g2=pop((t-away+.05)/.25); c.save(); c.translate(X+52,Y+70); c.rotate(-20+8*math.sin(t*6)); c.scale(g2,g2); put(c,np.array([(0,-26),(110,-26),(110,-56),(178,0),(110,56),(110,26),(0,26)],float),I,'#D9483B',1.5,6,40); c.restore()
def beam(c,t,k):
    lo=at('low')-.1; th=at('thin'); backdrop(c,'#3D3557'); cam(c,1.0+.03*(t-sp(6))/3,540,1100)
    g=sm(t,lo-.25,lo+.35); a=lerp(math.pi/2,.40,g); G=1500; ground(c,k,G,[(0,'#E7EDF0',5),(190,'#C5D3DE',6)],21)
    # one beam of fixed width: upright it makes a small bright spot, low a long pale one
    w=120; hx,hy=lerp(540,640,g),G+34; L=lerp(640,560,g); X,Y=hx-math.cos(a)*L,hy-math.sin(a)*L; n=np.array([-math.sin(a),math.cos(a)]); sp_=w/math.sin(a)
    q=np.array([(X,Y)+n*w*.75,(X,Y)-n*w*.75,(hx+sp_*1.05,hy),(hx-sp_*1.05,hy)]) if g>.02 else np.array([(X-w*.75,Y),(X+w*.75,Y),(hx+w*1.05,hy),(hx-w*1.05,hy)])
    if g>.02: q=np.array([(X,Y)-n*w*.75,(X,Y)+n*w*.75,(hx-sp_*1.05,hy),(hx+sp_*1.05,hy)])
    tissue(c,q,'#FFE08A',lerp(.75,.34,g)); put(c,ell(hx,hy,sp_*1.05,lerp(46,38,g)),I,['#FFD23F','#FFE9A8'][int(g>.6)],.5,4,26)
    torch(c,X-math.cos(a)*20,Y-math.sin(a)*20,1.15,a)
    M=mat(hx+sp_*.0,G+10,.42); 
    if g>.3: snowman(c,560,G+44,.42*pop((g-.3)/.5),t,k,1.)
    tag(c,'JANUARY LIGHT',t,lo+.1,sp(7),540,1735,(hx,hy+30),'#FFF6E4','#5B3F8A',k,-2,70); tag(c,'JULY LIGHT',t,sp(6)+.25,lo-.2,540,1735,(540,hy+30),'#FFD23F','#6B2417',k,2,70)
def beach(c,t,k):
    u=t-sp(7); cl=at('closest',1); z=1.0+.06*u/4.5; cam(c,z,540,1200); backdrop(c,'#8ED1D6'); sun(c,810,860,185+24*sm(t,cl-.1,cl+.3),t,k,(-.6,.6),mouth='grin',shut=cl+.8<t<cl+.9)
    for i,(y,col) in enumerate(((1090,'#2F8F9F'),(1150,'#3BA3AE'),(1215,'#57B8BC'))):
        x=np.linspace(-240,1320,60); q=np.stack([x,y+16*np.sin(x/52+t*(2.2+i*.5)+i)],1); piece(c,path(np.vstack([q-[0,8],[(1320,2300),(-240,2300)]])),'#F7F5EE',1.4,edge=False); piece(c,path(np.vstack([q,[(1320,2300),(-240,2300)]])),col,.2,edge=False)
    ground(c,k,1330,[(0,'#F0CF8E',7),(280,'#E0B66C',7)],31)
    M=mat(230,1590,1,-.12); put(c,np.array([(-9,0),(9,0),(9,-800),(-9,-800)],float),M,'#F3E2C6',1.2,3,80)
    for i in range(6): a0,a1=math.pi+i*math.pi/6,math.pi+(i+1)*math.pi/6; put(c,np.array([(0,-800)]+[(math.cos(a)*330*(1+.0*i),-590+math.sin(a)*70) for a in np.linspace(a0,a1,5)],float),M,['#D1495B','#FFF6E4'][i%2],1.3,i,40)
    def shades(c,M): pass
    e016.wombat(c,560,1650,.80,k,sd=2,nod=-.05+.05*math.sin(t*6),ear=.1*math.sin(t*7)); j=np.random.default_rng(907+k*7+0)
    Mh=mat(560-500*.8,1650-566*.8,.8,-.05+.05*math.sin(t*6),650,330)
    put(c,spline([(778,206),(862,208),(872,250),(842,290),(796,286),(776,246)]),Mh,'#1B1B26',1.2,6,18); put(c,stroke(np.array([(786,232),(690,214)],float),13),Mh,'#1B1B26',.8,7,30); put(c,np.array([(792,222),(816,222),(800,262),(790,250)],float),Mh,'#6F87B8',.1,8,16)
    put(c,ell(930,1690,58,58),I,'#FFF6E4',1.6,9,18); 
    for i in range(3): a=i*2.1+t*0; put(c,np.array([(930,1690)]+[(930+math.cos(b)*56,1690+math.sin(b)*56) for b in np.linspace(a,a+1.05,5)],float),I,['#D1495B','#2E9C8F','#FFD23F'][i],.2,i,20)
def ask(c,t,k):
    u=t-sp(8); left=clock.dur-t; space(c,k,24); up=sm(left,0,.3); sun(c,1010,560,150,t,k)
    M=globe(c,540,1200,340,-30+u*26,.41,10,k,step=30,clouds=True); face(c,M,340,(.4*math.sin(u*3),-.5),1.5<u<1.6,'smile',y=.0)
    for i,(w,col) in enumerate((('what','#D9483B'),('explain','#FFD23F'),('next','#2E9C8F'))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; a=-2.5+i*.95+.05*math.sin(t*3+i); X,Y=540+math.cos(a)*470,1200+math.sin(a)*470; text(c,'?',X,Y+70*g,230*g+1,col,k,i+3)
SHOTS=[cold,close,orbit,orbit,tilt,tilt,beam,beach,ask]
def SOUND():
    cl=at('closest'); td=at('tilt'); lo=at('low')
    h=[(0,'wind',.55),(at('freezing')-.1,'ice',.5),(cl-.15,'swish',.7),(cl+.1,'ding',.3),(at('perfect')-.1,'creak',.3),(at('147')-.3,'ratchet',.35),(at('july')-.2,'swish',.4),(at('152')-.2,'ratchet',.35)]
    h+=[(td,'creak',.6),(td+.1,'thud',.6),(at('23.5')-.05,'tick',.6),(lo-.3,'swish',.6),(lo+.1,'pop',.5),(sp(6)+.25,'pop',.5),(sp(7),'sea',.55),(at('closest',1)-.05,'ding',.25)]
    return h+[(at(w)-.05,'pop',.55) for w in ('what','explain','next')]
