"""025: why a snowflake has six sides."""
from ..kit import *
from ..props import *
EP={'voice':'am_fenrir','speed':1.10,'mood':'wonder','seed':318}
SAY=[("Count the arms of a snowflake. You'll always get six.",.25),("That's not decoration. That's how water freezes.",.2),
("Its molecules lock into rings with six sides.",.15),("The crystal keeps copying that shape, until you can see it.",.3),
("Then it falls. Every change in temperature and moisture changes how it grows.",.2),("But all six arms ride through the same air, so they match.",.3),
("And no two flakes take the same trip down. So you'll never find a perfect twin.",.35),("Which winter question should I answer next? Ask me in the comments.",.45)]
CAP="Count|the arms of|*a snowflake|You'll always|*get six|That's not|*decoration|That's how|*water freezes|Its molecules|*lock into rings|with|*six sides|The crystal|keeps copying|*that shape|until you|*can see it|Then|*it falls|Every change|in temperature|and moisture|changes how|*it grows|But all|*six arms|ride through|*the same air|so|*they match|And no|two flakes|take the|*same trip down|So you'll|never find|*a perfect twin|*Which|*winter question|should I|answer|*next?|Ask me|in the|*comments"
DARK=set()
WIPE={1:'#7FB4D9',2:'#234A78',4:'#5A79A4',6:'#2B3560',7:'#3D6FB6'}
def big(c,x,y,r,rot,grow,sd,k,col='#FFFFFF',style=0,lift=1.8,tone='#CFE3F2',arms=6,only=None):
    """a stellar crystal in layers. grow 0..1; style picks the branches"""
    rs=np.random.default_rng(style*17+3); nb=3+style%3; pos=np.sort(rs.uniform(.28,.90,nb)); ln=rs.uniform(.34,.62,nb)*(1.15-pos); tip=style%3; core=.16+.10*rs.uniform()
    M=mat(x,y,1,rot); g=clamp(grow)
    for i in range(arms):
        if only is not None and i not in only: continue
        a=i*math.pi/3; A=skia.Matrix(); A.preConcat(M); A.preRotate(math.degrees(a)); L=r*lerp(core,1,g); w=r*.074
        for s_ in (1,-1):
            for p_,l_ in zip(pos,ln):
                gg=clamp((g-p_*.8)/.2)
                if p_*r<L and gg>0: n=np.array([(p_*r,0),(p_*r+l_*r*gg*.5,s_*l_*r*gg*.87)]); put(c,stroke(n,[w*1.25,w*.55]),A,col,lift*.6,sd+i,max(9,r*.09))
        put(c,np.array([(0,-w*.7),(L*.94,-w*.55),(L,0),(L*.94,w*.55),(0,w*.7)]),A,col,lift*.8,sd+i+9,max(10,r*.12))
        if tip and g>.9: q=r*.085*pop((g-.9)/.1); put(c,(star(L,0,q,3,.6) if tip==1 else np.array([(L-q,0),(L,-q*.8),(L+q*1.3,0),(L,q*.8)])),A,col,lift*.6,sd+20,max(8,r*.07))
        if r>200: put(c,np.array([(r*.1,-w*.16),(L*.86,-w*.10),(L*.86,w*.10),(r*.1,w*.16)]),A,tone,.2,sd+30,40)
    h=lambda q: np.array([(math.cos(i*math.pi/3)*q,math.sin(i*math.pi/3)*q) for i in range(6)])
    put(c,h(r*core*1.15),M,col,lift,sd+40,30)
    if r>120: put(c,h(r*core*.80),M,tone,.4,sd+41,26); put(c,h(r*core*.42),M,col,.4,sd+42,20)
def night(c,k,t,a='#2B4C7E',b='#335A92',sd=3): backdrop(c,a); put(c,ell(540,1120,640,640),I,b,1.1,sd,80); put(c,ell(540,1120,430,430),I,'#3D68A5' if b=='#335A92' else b,1.1,sd+1,70)
def count(c,t,k):
    g6=at('get'); u=t; night(c,k,t); snow(c,t,5,22,110,(6,14)); cam(c,lerp(1.0,1.08,sm(t,0,sp(1))),540,1080); rot=-math.pi/2+.10*math.sin(t*.7); big(c,540,1200,390,rot,1,10,k,style=4)
    t0,t1=at('arms')-.1,g6+.1
    for i in range(6):
        s=t0+(t1-t0)*i/6
        if t>s: g=pop((t-s)/.2); a=rot+i*math.pi/3; X,Y=540+math.cos(a)*462,1200+math.sin(a)*462; put(c,ell(X,Y,62*g,62*g),I,'#D9483B',1.5,i+3,16); text(c,str(i+1),X,Y+30*g,86*g+1,'#FFF6E4',k,i+2)
def water(c,x,y,s,rot,k,sd,sp_=True):
    M=mat(x,y,s,rot)
    for sg in (-1,1): put(c,ell(sg*62,-44,38,38),M,'#F7F5EE',1.2,sd+sg+2,13)
    put(c,ell(0,0,70,70),M,'#D9483B',1.6,sd,16); put(c,ell(-22,-22,16,13),M,'#F0907C',.2,sd+1,8)
    if sp_: face(c,M,66,(0,.2),mouth='smile',size=.2,gap=.34,y=.05,sd=sd+30)
def deco(c,t,k):
    """a paper decoration on a string is snipped down; then a tray of water turns to ice"""
    u=t-sp(1); d=at('decoration')+.45; backdrop(c,'#7FB4D9'); put(c,ell(540,1100,600,600),I,'#92C1E1',1.1,3,80); f=max(0,t-d); y=1010+2200*f*f; sw=.16*math.sin(u*4)
    if y<2500: put(c,stroke(np.array([(540,-40),(540+math.sin(sw)*300,y-300 if f==0 else y-300)]) if f==0 else np.array([(540,-40),(540+26*math.sin(u*9),520)]),6),I,'#D9483B',.8,3,60); big(c,540+math.sin(sw)*300,y,290,-math.pi/2+sw+f*2,1,30,k,col='#FFF6E4',style=1,tone='#D9483B')
    if t>d-.12 and t<d+.5:                                     # scissors
        o=.5*(1-clamp((t-d+.12)/.12)); q=lerp(0,1,sm(t,d+.15,d+.45))
        for sg in (-1,1): M=mat(620+500*q,560,1.2,math.pi+sg*o*.7); put(c,np.array([(-10,-12),(190,-3),(190,3),(-10,12)],float),M,'#A9B2BC',1.4,3,40); put(c,ell(-86,sg*-34,56,38),M,'#D9483B',1.4,5,14); put(c,ell(-86,sg*-34,30,18),M,'#92C1E1',.1,6,10)
    tw=at('water')-.15
    if t>tw:
        n=pop((t-tw)/.3); fr=sm(t,at('freezes'),at('freezes')+.5); 
        for i in range(9): r=np.random.default_rng(i); a=i*2.4; d2=lerp(420,250,fr)*math.sqrt((i+.6)/9); X,Y=540+math.cos(a)*d2+(1-fr)*22*math.sin(t*6+i*2),1120+math.sin(a)*d2+(1-fr)*22*math.cos(t*5+i); water(c,X,lerp(2100,Y,n),.92,r.uniform(-.6,.6)+(1-fr)*.5*math.sin(t*4+i),k,i*5+3)
def lattice(n):
    out=[]; 
    for q in range(-n,n+1):
        for r in range(-n,n+1):
            if abs(q+r)<=n: out.append((max(abs(q),abs(r),abs(q+r)),q,r))
    return sorted(out)
LAT=lattice(9)
def ringat(cx,cy,R): return np.array([(cx+math.cos(math.pi/6+i*math.pi/3)*R,cy+math.sin(math.pi/6+i*math.pi/3)*R) for i in range(6)])
def rings(c,t,k):
    u=t-sp(2); lk=at('lock')-.1; six=at('six',1)-.1; cam(c,1.0+.05*u/2.4,540,1120); backdrop(c,'#1D3E68'); put(c,ell(540,1120,620,620),I,'#234A78',1.1,3,80); g=sm(t,lk,lk+.45); h=ringat(540,1120,300)
    if g>.7:
        b=pop((g-.7)/.3)
        for i in range(6): p,q=h[i],h[(i+1)%6]; put(c,stroke(np.array([p,p+(q-p)*b]),34),I,'#7FC4E8',1.,i,30)
    for i in range(6):
        a=i*math.pi/3+math.pi/6; s=np.array([540+math.cos(a*1.0+u*1.4)*430+30*math.sin(t*5+i),1120+math.sin(a+u*1.4)*520]); X,Y=s+(h[i]-s)*g; water(c,X,Y,1.12,(a+math.pi/2)*g+(1-g)*math.sin(t*3+i),k,i*5+3)
    if t>six:
        for i in range(6):
            s=six+i*.07
            if t>s: v=pop((t-s)/.18); m=(h[i]+h[(i+1)%6])/2; m=m+(m-[540,1120])*.34; text(c,str(i+1),m[0],m[1]+34*v,100*v+1,'#FFD23F',k,i+2)
def grow(c,t,k):
    """the same ring again and again, pulling back until it is a snowflake"""
    u=t-sp(3); D=sp(4)-sp(3)-.35; z=u/D; s=lerp(1,.075,sm(z,0,.92)**.62); backdrop(c,'#1D3E68'); put(c,ell(540,1120,620,620),I,'#234A78',1.1,3,80); c.clipPath(path(snip(ell(540,1190,640,600),5,40)),True); R=300*s; n=int(lerp(0,9.9,clamp(z*1.25))); fl=sm(z,.62,.86)
    if fl<1:
        for d,q,r in LAT:
            if d<=n:
                X,Y=540+R*math.sqrt(3)*(q+r/2),1120+R*1.5*r
                if -300<X<1400 and 400<Y<2000:
                    if s>.30: 
                        for i in range(3): h=ringat(X,Y,R); put(c,stroke(h[[i,i+1]],34*s+2),I,'#7FC4E8',.8*s+.3,i,40); put(c,stroke(h[[i+3,(i+4)%6]],34*s+2),I,'#7FC4E8',.8*s+.3,i,40)
                        for i in range(6): h=ringat(X,Y,R); put(c,ell(h[i][0],h[i][1],74*s+2,74*s+2),I,'#D9483B',.9*s+.3,i,max(8,18*s))
                    else: h=ringat(X,Y,R*.94); put(c,h,I,['#7FC4E8','#A9D8EE','#CFE8F4'][(q-r)%3],.5,d,30)
    if fl>0: big(c,540,1120,lerp(300,430,fl),-math.pi/2,fl,10,k,style=4)
def fall(c,t,k):
    u=t-sp(4); ch=at('changes')-.0; gr=at('grows')-.3; backdrop(c,'#4C6A94')
    for y,i in sorted(((i*420-u*430)%2520-420,i) for i in range(6)):          # bands of air going by
        x=np.linspace(-240,1320,42); q=torn(np.stack([x,y+22*np.sin(x/170+i)],1),i,7); col=['#4C6A94','#5F7FAE','#6E93B8','#5A79A4','#7B86B4','#5480A0'][i]; piece(c,path(np.vstack([q-[0,9],[(1320,y+430),(-240,y+430)]])),'#DCE6EE',1.2,edge=False); piece(c,path(np.vstack([q,[(1320,y+430),(-240,y+430)]])),col,.2,edge=False)
    snow(c,-t,8,26,520,(5,13)); g=sm(t,sp(4)+.3,sp(5)-.2); x=560+150*math.sin(u*1.7); big(c,x,1080+30*math.sin(u*2.6),lerp(190,360,g),-math.pi/2+u*.35,lerp(.15,1,g),10,k,style=4)
    tt=at('temperature')-.1; tm=at('moisture')-.1
    if t>tt: 
        g=pop((t-tt)/.25); M=mat(150,1660,g*.92,-.06); put(c,spline([(-52,-440),(0,-480),(52,-440),(52,-20),(84,50),(0,130),(-84,50),(-52,-20)],n=8),M,'#FFF6E4',2,5,30); put(c,ell(0,50,52,52),M,'#D9483B',.4,6,16); h=200+130*math.sin(t*3.2); put(c,np.array([(-16,40),(-16,-h),(16,-h),(16,40)],float),M,'#D9483B',.3,7,40)
        for i in range(7): put(c,np.array([(26,-60-i*52),(48,-60-i*52),(48,-54-i*52),(26,-54-i*52)],float),M,'#5E1F16',.1,i,20)
    if t>tm:
        g=pop((t-tm)/.25); M=mat(925,1560,g); put(c,spline([(0,-150),(84,-20),(72,72),(0,100),(-72,72),(-84,-20)],n=8),M,'#7FC4E8',1.8,8,24); face(c,M,90,(-.6,-.6),size=.2,y=.05)
def match(c,t,k):
    u=t-sp(5); s=at('six',2)-.1; m=at('match')-.05; night(c,k,t); rot=-math.pi/2; big(c,540,1150,420,rot,1,10,k,style=4); snow(c,t,5,16,420,(6,14)); a0=at('same')-.1
    if s<t<m+.3:                                      # a paper lens steps from arm to arm
        q=(t-s)/max(.01,m-s)*6; i=min(5,int(q)); f=sm(q-i,0,.5); a=rot+(i-1+f)*math.pi/3; X,Y=540+math.cos(a)*300,1150+math.sin(a)*300; put(c,stroke(np.array([(X+110,Y+110),(X+250,Y+260)]),46),I,'#8E5A3A',1.8,3,40)
        P_=skia.Path(); P_.addPath(path(snip(ell(X,Y,172,172),3,30))); P_.addPath(path(snip(ell(X,Y,138,138),4,26))); P_.setFillType(skia.PathFillType.kEvenOdd); piece(c,P_,'#FFD23F',2.2); tissue(c,ell(X,Y,138,138),'#BFE6F5',.25)
    if t>m:
        for i in range(6):
            g=pop((t-m-i*.03)/.2)
            if g>0: a=rot+i*math.pi/3; X,Y=540+math.cos(a)*500*.98,1150+math.sin(a)*500; M=mat(X,Y,g*.62); put(c,stroke(np.array([(-52,2),(-14,42),(60,-50)],float),30),M,'#8FD07A',1.4,i,30)
def twins(c,t,k):
    u=t-sp(6); tr=at('trip')-.1; tw=at('perfect')-.1; backdrop(c,'#2B3560'); put(c,ell(300,900,420,420),I,'#323F70',1.1,3,80); ground(c,k,1640,[(0,'#C9D8E8',7),(150,'#EAF0F2',6)],12); snow(c,t,12,18,170,(5,12)); D=sp(7)-sp(6)
    m=sm(t,tw-.35,tw)
    def way(i,v): return (540+(-1 if i==0 else 1)*(250+90*math.sin(v*(7 if i==0 else 11)+i)),640+v*760)
    vv=sm(u,.2,max(.5,tw-sp(6)-.3))
    for i,(st,col) in enumerate(((4,'#7FC4E8'),(6,'#F2A6B4'))):
        n=int(vv*26)
        for j in range(n): X,Y=way(i,j/26); put(c,ell(X,Y,8,8),I,col,.4,j,7)
        X,Y=way(i,vv); X2,Y2=(285,1180) if i==0 else (795,1180); X,Y=lerp(X,X2,m),lerp(Y,Y2,m); big(c,X,Y,lerp(150,235,m),-math.pi/2+(1-m)*math.sin(u*2+i)*.5,1,i*50+10,k,style=st)
    if t>tw: g=pop((t-tw)/.22); M=mat(540,1180,g*1.1); [put(c,stroke(np.array([(-70,y),(70,y)],float),26),M,'#FFD23F',1.6,j+3,40) for j,y in enumerate((-30,30))]; put(c,stroke(np.array([(-46,86),(46,-86)],float),24),M,'#D9483B',1.8,6,40)
def ask(c,t,k):
    u=t-sp(7); left=clock.dur-t; up=sm(left,0,.3); night(c,k,t,'#3D6FB6','#4B7DC4'); snow(c,t,5,30,140,(6,14)); rot=-math.pi/2+.10*math.sin(t*.7); big(c,540,1160,lerp(380,400,up),rot,1,10,k,style=4)
    M=mat(540,1160,1); put(c,ell(0,0,118,118),M,'#FFFFFF',1.4,3,24); face(c,M,120,(.7*math.sin(u*2.6),-.5),1.4<u<1.5,size=.2)
    for i,(w,col) in enumerate((('winter','#D9483B'),('question','#FFD23F'),('answer','#8E2F5B'),('next','#D9483B'))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; a=rot+math.pi/6+(i-2)*math.pi/3+(math.pi/3 if i>1 else 0)*0; X,Y=540+math.cos(a)*440,1160+math.sin(a)*440; text(c,'?',X,Y+66*g,210*g+1,col,k,i+3)
SHOTS=[count,deco,rings,grow,fall,match,twins,ask]
def SOUND():
    a,b=at('arms')-.1,at('get')+.1; d=at('decoration')+.45; m=at('match')-.05; s=at('six',2)-.1; lk=at('lock')
    h=[(a+(b-a)*i/6,'pop',.55) for i in range(6)]+[(d-.05,'clink',.5),(d+.1,'swish',.5),(at('water')-.15,'pop',.5),(at('freezes'),'ice',.6),(lk+.2,'clunk',.5)]+[(at('six',1)-.1+i*.07,'tick',.6) for i in range(6)]
    h+=[(sp(3)+i*.28,'ice',.22) for i in range(8)]+[(sp(4)-2.9+2.4,'ding',.3),(sp(4)+.1,'wind',.55),(at('temperature')-.1,'pop',.5),(at('moisture')-.1,'pop',.5)]
    h+=[(s+(m-s)*i/6,'tick',.5) for i in range(6)]+[(m,'ding',.35),(at('perfect')-.1,'stamp',.7)]
    return h+[(at(w)-.05,'pop',.55) for w in ('winter','question','answer','next')]
