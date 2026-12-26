"""022: Pando, a forest that is one tree."""
from ..kit import *
from ..props import *
EP={'voice': 'af_bella', 'speed': 1.08, 'mood': 'wonder', 'seed': 422}
SAY=[('There is only one tree in this forest.', 0.4), ('Every trunk you see grows from the same roots. All 47,000 of them.', 0.3), ("It's called Pando, it lives in Utah, and every trunk is a clone.", 0.25), ("Put it on a scale, and it's about 6 million kilograms.", 0.3), ('In Latin, its name means I spread. And it did, across 60 soccer fields.', 0.3), ("But there's a problem. Deer keep eating the baby trunks.", 0.25), ('So people built fences, to protect one tree.', 0.4), ('Which giant should we meet next? Tell me in the comments.', 0.45)]
CAP="There is only|*one tree|in this forest|Every trunk|you see|grows from|*the same roots|All|*47,000|of them|It's called|*Pando|it lives in|*Utah|and every trunk|*is a clone|Put it|on a scale|and it's about|*6 million|*kilograms|In Latin|its name means|*I spread|And it did|across|*60 soccer fields|But there's|*a problem|Deer keep eating|*the baby trunks|So people|*built fences|to protect|*one tree|Which|*giant|should we|meet next?|Tell me|in the|*comments"
DARK={0,1,2,5,6}
WIPE={1:'#5B3A2A',2:'#E9B654',3:'#4B6EA8',4:'#3E7A4A',5:'#A9D3DF',7:'#5B5085'}
G=['#F2B632','#F7CB52','#E39A28','#FBE08A']
def trunk(c,x,y0,y1,w,sd,fc=None,k=0,M=I,shut=False,mouth='smile'):
    """an aspen: pale bark with dark eyes in it"""
    q=np.array([(x-w,y0),(x-w*.72,y1),(x+w*.72,y1),(x+w,y0)],float); put(c,q,M,'#F1ECDC',1.5,sd,70); put(c,np.array([(x+w*.36,y0),(x+w*.26,y1),(x+w*.70,y1),(x+w*.96,y0)],float),M,'#D8D0BA',.3,sd+1,70); r=np.random.default_rng(sd)
    n=int(abs(y0-y1)/95)
    for i in range(n): yy=lerp(y0,y1,(i+.5)/n)+r.uniform(-24,24); s=r.choice([-1,1]); ww=w*r.uniform(.5,1.); put(c,np.array([(x-s*w*.82,yy-7),(x-s*(w*.82-ww),yy-3),(x-s*w*.82,yy+9)],float),M,'#3A322E',.2,sd+i+3,18)
    if fc is not None: A=skia.Matrix(); A.preConcat(M); A.preTranslate(x,fc); face(c,A,w*2.1,(0,0),shut,mouth,sd=sd+30)
def crown(c,x,y,r,sd,t=0,M=I,cols=G):
    q=np.random.default_rng(sd)
    for i in range(7): a=q.uniform(0,math.tau); d=r*(.55 if i else 0); put(c,polar(x+math.cos(a)*d+4*math.sin(t*2+i+sd),y+math.sin(a)*d*.8,lambda b:r*.62*(1+.10*math.sin(b*7+i)),20)[:-1],M,cols[(i+sd)%len(cols)],1.2,sd+i,max(10,r*.16))
def leaf(c,x,y,s,rot,col,sd): put(c,xf(spline([(0,-1),(.8,-.3),(.7,.4),(0,1),(-.7,.4),(-.8,-.3)],n=5)*s,1,rot=rot,to=(x,y)),I,col,1.,sd,max(6,s*.4))
def fall(c,t,seed,n,y1=1900):
    r=np.random.default_rng(seed)
    for i in range(n): x,y,s=r.uniform(0,1080),r.uniform(0,y1),r.uniform(12,24); leaf(c,x+50*math.sin(t*1.6+i),(y+t*170*r.uniform(.7,1.2))%y1,s,t*2+i,G[i%4],i)
def wood(c,t,k,base=1500,rows=3,faces=False):
    for z in range(rows):
        r=np.random.default_rng(z+3); n=(9,7,5)[z]; w=(15,24,38)[z]; y0=base-(rows-1-z)*46
        for i in range(n): x=(i+.5)*1080/n+r.uniform(-24,24); trunk(c,x,y0+40,300,w,z*40+i*3+1,(1010+r.uniform(-60,60)) if faces and z==2 else None,k)
        for i in range(n+1): crown(c,i*1080/n+r.uniform(-20,20),640-z*40+r.uniform(-60,40),(100,130,160)[z],z*30+i,t)
        if z<rows-1: ground(c,k,y0,[(0,['#C9A24A','#B98B36'][z],6)],20+z)
def hook(c,t,k):
    o=at('one')-.05; backdrop(c,'#BFE0E6'); cam(c,1.0+.07*sm(t,0,2.4),540,1000); wood(c,t,k); ground(c,k,1520,[(0,'#8E6B2E',8),(190,'#6E4F26',7)],12); fall(c,t,5,12)
    put(c,np.array([(-60,-300),(1140,-300),(1140,520),(900,560),(620,500),(300,560),(-60,510)],float),I,'#BFE0E6',1.4,3,90)
    if t>o: g=pop((t-o)/.25); M=mat(540,1130,g,-.06+.02*math.sin(t*5)); put(c,ell(0,0,190,190),M,'#D9483B',2.6,4,28); put(c,ell(0,0,156,156),M,'#FFF6E4',.6,5,26); c.save(); c.concat(M); text(c,'1',0,92,260,'#D9483B',k,3); c.restore()
TR=[(110,30,3),(290,42,9),(500,36,14),(700,46,20),(910,34,27)]
def rootnet():
    r=np.random.default_rng(7); out=[]
    for x,w,_ in TR:
        for s in (-1,1,0): out.append([(x,1010),(x+s*60+r.uniform(-20,20),1130),(x+s*130+r.uniform(-30,30),1290),(x+s*210+r.uniform(-40,40),1480+r.uniform(-40,60)),(x+s*300,1700+r.uniform(-60,60))])
    for y in (1230,1420,1620): out.append([(-60,y),(200,y+50),(430,y-30),(660,y+44),(880,y-24),(1140,y+30)])
    return out
NET=rootnet()
def roots(c,t,k):
    s=at('same')-.1; f=at('47,000')-.05; u=t-sp(1); g=sm(u,.5,1.9); cam(c,1.0,540,lerp(700,800,g)); backdrop(c,'#BFE0E6',700)
    for x,w,sd in TR: trunk(c,x,1040,470,w,sd,820,k,shut=(int(t*3)+sd)%17==0); 
    for i in range(7): crown(c,i*180,460+30*math.sin(i*2),150,i+60,t)
    x_=np.linspace(-240,1320,42); q=torn(np.stack([x_,1010+14*np.sin(x_/150)],1),5,8); piece(c,path(np.vstack([q-[0,10],[(1320,2600),(-240,2600)]])),'#F4E9D6',1.4,edge=False); piece(c,path(np.vstack([q,[(1320,2600),(-240,2600)]])),'#5B3A2A',.2,edge=False); q2=q+[0,46]; piece(c,path(np.vstack([q2,[(1320,2600),(-240,2600)]])),'#4A2E22',.7,edge=False)
    for i,p in enumerate(NET):
        L=spline(p,False,8); lit=sm(t,s+i*.03,s+i*.03+.3); put(c,stroke(L,[44,30,20,12] if i<15 else 30),I,'#E8D9B4' if lit>.5 else '#A58A63',1.3,i+3,30)
        if lit>.5: a=((t-s)*.9+i*.17)%1; P=L[int(a*(len(L)-1))]; put(c,ell(P[0],P[1],17,17),I,'#FFD23F',1.,i+40,8)
    if t>f:
        q=pop((t-f)/.25)*sm(sp(2)-t,.05,.2)
        for i in range(12): a=.0
def named(c,t,k):
    """hello, my name is; then the copies"""
    ut=at('Utah')-.1; cl=at('every',1)-.1; backdrop(c,'#E9B654'); put(c,ell(540,1150,640,640),I,'#F0C675',1.1,3,80); n=at('Pando')-.1; ground(c,k,1690,[(0,'#8E6B2E',8)],12)
    if t<cl:
        x=540 if t<ut else lerp(540,330,sm(t,ut,ut+.3)); fall(c,t,9,8); trunk(c,x,1740,640,105,3,940,k,shut=n+.7<t<n+.8); [crown(c,x-210+i*140,640+20*math.sin(i*3),170,i+8,t) for i in range(4)]
        if t>n: g=pop((t-n)/.25); M=mat(x,1330,g,-.05); put(c,np.array([(-230,-130),(226,-136),(232,130),(-226,136)],float),M,'#D9483B',2.2,5,60); put(c,np.array([(-206,-46),(204,-50),(208,108),(-204,112)],float),M,'#FFF6E4',.5,6,60); c.save(); c.concat(M); text(c,'HELLO, I AM',0,-66,54,'#FFF6E4',k,4); text(c,'PANDO',0,74,120,'#1C5F68',k,5); c.restore()
        if t>ut: g=pop((t-ut)/.3); M=mat(800,1180,g,.04); put(c,np.array([(-150,-200),(30,-200),(30,-110),(150,-110),(150,210),(-150,210)],float),M,'#C8613A',2.2,9,70); put(c,star(20,60,46,5,.42),M,'#FFD23F',1.2,10,14); c.save(); c.concat(M); text(c,'UTAH',0,-10,84,'#FFF6E4',k,4); c.restore()
    else:
        for i in range(5):
            t0=cl+i*.17
            if t<t0: continue
            g=pop((t-t0)/.25); x=110+i*215; M=mat(x,1720,g); trunk(c,0,0,-820,58,3,-560,k,M,shut=int(t*2.2)%5==0); [crown(c,-90+j*90,-820,110,j+8,0,M) for j in range(3)]
            for z in range(1): put(c,np.array([(-74,-250),(74,-254),(76,-150),(-72,-146)],float),M,'#FFF6E4',1.2,20,40); c.save(); c.concat(M); text(c,'SAME',0,-178,50,'#D9483B',k,5); c.restore()
def weigh(c,t,k):
    s=at('scale')-.25; m=at('6')-.6; backdrop(c,'#4B6EA8'); put(c,ell(540,1150,640,640),I,'#5A7DB8',1.1,3,80); ground(c,k,1720,[(0,'#34507F',7)],9); q=sm(t,m,m+.75); sq=14*math.exp(-max(0,t-s)*5)*math.cos((t-s)*24)*(t>s); y=1420+sq
    put(c,np.array([(130,y),(950,y-6),(1000,1740),(80,1744)],float),I,'#D9483B',2.4,4,90); put(c,np.array([(90,y-44),(990,y-50),(996,y+24),(86,y+28)],float),I,'#3B4754',2,5,90)
    put(c,np.array([(300,y+60),(780,y+56),(786,y+230),(296,y+234)],float),I,'#FFF6E4',.8,6,70)
    v=int(round(6000000*q)); text(c,f'{v:,}',540,y+162,96,'#1D1A20',k,8); text(c,'KG',540,y+218,50,'#D9483B',k,3)
    d=clamp((t-s+.35)/.35); yy=lerp(-900,0,d*d)
    for x,w,sd in ((210,26,3),(380,34,9),(540,40,14),(700,34,20),(870,26,27)): trunk(c,x,y-46+yy,820+yy,w,sd,1130+yy if sd in (9,14,20) else None,k,mouth='o' if t<m+.7 and t>s else 'smile')
    for i in range(6): crown(c,130+i*164,830+yy+24*math.sin(i*2),124,i+70,t)
def spread(c,t,k):
    f=at('across')-.05; n=at('60')-.05; w=at('means')-.1; backdrop(c,'#3E7A4A' if t<f else '#2E6B3E'); u=t-sp(4)
    if t<f:
        put(c,ell(540,1200,640,640),I,'#4B8A57',1.1,3,80); sp_=at('spread')-.05; g=sm(t,sp_,sp_+.5)
        for i in range(18): a=math.tau*i/18; R=lerp(120,470,g)*(1+.1*math.sin(i*5)); x,y=540+math.cos(a)*R,1200+math.sin(a)*R; put(c,stroke(np.array([(540,1200),(x,y)]),[22,9]),I,'#E8D9B4',.8,i,40); 
        for i in range(18): a=math.tau*i/18; R=lerp(120,470,g)*(1+.1*math.sin(i*5)); crown(c,540+math.cos(a)*R,1200+math.sin(a)*R,52+30*g,i+5,t)
        crown(c,540,1200,150,4,t); face(c,mat(540,1200,1),150,(0,-.3),False,'grin' if g>.3 else 'smile')
    else:
        c.translate(0,20); r=np.random.default_rng(3); tot=60
        for i in range(tot):
            X,Y=108+(i%6)*173,690+(i//6)*112; t0=f+.05+i*.013; g=pop((t-t0)/.2)
            if t<t0: continue
            M=mat(X,Y,max(.01,g)); put(c,np.array([(-80,-50),(80,-51),(81,50),(-79,51)],float),M,'#6FB04F',1.,i,60); [put(c,np.array([(q,-48),(q+32,-48),(q+32,48),(q,48)],float),M,'#83C361',.1,i+q,60) for q in (-78,-14,46)]; put(c,stroke(np.array([(0,-48),(0,48)],float),5),M,'#FFFFFF',.1,i+1,40); put(c,stroke(np.vstack([ell(0,0,19,19),ell(0,0,19,19)[:2]]),5),M,'#FFFFFF',.1,i+2,9)
            for sg in (-1,1): put(c,stroke(np.array([(sg*56,-26),(sg*56,26)],float),5),M,'#FFFFFF',.1,i+3+sg,20)
        for i in range(26):
            t0=n+.1+i*.03
            if t>t0: x,y=r.uniform(40,1040),r.uniform(660,1760); leaf(c,x,y,34*pop((t-t0)/.2)+.1,i*1.3,G[i%4],i)
def deer(c,x,y,s,k,t=0,chew=False,look=(0,0),shut=False,head=0.,flip=1,mouth='smile'):
    j=np.random.default_rng(k); M=mat(x+j.normal(0,.6),y,s,0,0,0,flip); a,b,h='#B5784A','#935C36','#E4C39C'
    for i,X in enumerate((-190,-120,90,160)): put(c,np.array([(X-22,-60),(X+22,-60),(X+13,250),(X-13,250)],float),M,b if i%2 else a,1.,i+3,50); put(c,np.array([(X-15,226),(X+15,226),(X+17,258),(X-17,258)],float),M,'#3A2A22',.3,i+8,20)
    put(c,spline([(-250,-60),(-200,-150),(0,-160),(180,-150),(220,-40),(150,40),(-60,60),(-210,40)]),M,a,1.8,12,26); put(c,spline([(-150,20),(0,40),(140,20),(60,56),(-60,58)]),M,h,.4,13,22); put(c,ell(-262,-86,34,24,.6),M,h,.9,14,10)
    for i in range(7): put(c,ell(-150+i*46,-110+26*(i%2),12,10),M,h,.2,15+i,7)
    H_=mat(0,0,1,head+(.04*math.sin(t*16) if chew else 0),170,-110); H_.postConcat(M); put(c,np.array([(120,-80),(210,-120),(290,-330),(210,-360)],float),H_,a,1.,30,34)
    for sg,col in ((-1,b),(1,a)): put(c,spline([(212+sg*8,-388),(150+sg*16,-450),(176+sg*16,-396),(226,-352)]),H_,col,.8,31+sg,16)
    for q in ([(240,-400),(226,-500),(180,-560)],[(228,-490),(280,-560)],[(268,-396),(290,-490),(350,-540)],[(288,-480),(268,-556)]): put(c,stroke(spline(q,False) if len(q)>2 else np.array(q,float),15),H_,'#E4C39C',.8,34+int(q[0][0])%7,20)
    put(c,spline([(190,-380),(270,-410),(340,-370),(420,-310),(430,-270),(380,-250),(280,-270),(200,-310)]),H_,a,1.5,40,22); put(c,ell(420,-292,26,22),H_,'#2A1C18',.6,41,9); put(c,spline([(300,-280),(400,-268),(380,-250),(290,-266)]),H_,h,.3,42,12); eye(c,H_,300,-346,28,look,shut,43); return H_
def sapling(c,x,y,s,sd,eaten=0.,t=0,sad=False,k=0):
    M=mat(x,y,s,.03*math.sin(t*4+sd)); h=-230*(1-.62*eaten); put(c,np.array([(-13,0),(13,0),(9,h),(-9,h)],float),M,'#F1ECDC',1.1,sd,40); [put(c,stroke(np.array([(-10,h*(.3+i*.3)),(2,h*(.3+i*.3))]),7),M,'#3A322E',.1,sd+i,20) for i in range(2)]
    if eaten<.5: [put(c,xf(spline([(0,-1),(.8,-.3),(.7,.4),(0,1),(-.7,.4),(-.8,-.3)],n=5)*32,1,rot=a,to=(math.cos(a-1.57)*44,h+math.sin(a-1.57)*44)),M,G[(i+sd)%4],1.,sd+i+4,11) for i,a in enumerate((-1.3,-.6,0,.6,1.3))]
def eat(c,t,k):
    d=at('Deer')-.5; b=at('eating')-.1; fence=t>=sp(6)-.0; backdrop(c,'#A9D3DF'); 
    for i,(x,w) in enumerate(((90,30),(330,22),(620,26),(960,34))): trunk(c,x,1500,300,w,i*7+3,None,k)
    for i in range(7): crown(c,i*180,690+30*math.sin(i*2),130,i+40,t)
    put(c,np.array([(-60,-300),(1140,-300),(1140,560),(800,600),(400,560),(-60,590)],float),I,'#A9D3DF',.2,3,90)
    ground(c,k,1480,[(0,'#A9853A',8),(210,'#8E6B2E',7)],12); xs=[(640,1690,1.0),(790,1650,.9),(930,1710,1.05)]; g=sm(t,d,d+.6)
    if not fence:
        n=(t-b)/.6; [sapling(c,x,y,s,i*9+3,1. if i==0 and n>.8 else 0.,t) for i,(x,y,s) in enumerate(xs)]; deer(c,lerp(-500,235,g),1450,1.0,k,t,chew=t>b,head=lerp(.1,1.02,sm(t,b-.35,b)),look=(.6,.3),shut=False)
        if t>b+.3: [leaf(c,590+i*30+20*math.sin(t*5+i),1510+((t-b)*260+i*50)%210,20,t*3+i,G[i%4],i) for i in range(4)]
    else:
        fe=at('built')-.1; g2=pop((t-fe)/.35) if t>fe else 0; o=at('one',1)-.05
        [sapling(c,x,y,s,i*9+3,1. if i==0 and t<fe+.9 else 0.,t) for i,(x,y,s) in enumerate(xs)]; deer(c,235-55*sm(t,fe,fe+.3),1450,1.0,k,t,head=lerp(1.02,.05,sm(t,fe-.1,fe+.2)),look=(.7,.4),shut=fe+1.2<t<fe+1.3)
        if g2>0:
            for i in range(6): X=560+i*98; put(c,np.array([(X-17,1840),(X-17,1840-450*g2),(X,1840-490*g2),(X+17,1840-450*g2),(X+17,1840)],float),I,'#C99A5B',1.8,i+3,60)
            for y in (1480,1690): (put(c,np.array([(520,y),(1120,y-8),(1120,y+30),(520,y+36)],float),I,'#A97C43',1.4,int(y),70) if t>fe+.15 else None)
        if t>o: q=pop((t-o)/.25); M=mat(820,1290,q,.05); put(c,np.array([(-200,-70),(200,-76),(206,66),(-196,72)],float),M,'#FFF6E4',2,30,60); c.save(); c.concat(M); text(c,'ONE TREE',0,28,80,'#D9483B',k,5); c.restore()
def whale(c,M,t):
    put(c,spline([(-230,10),(-330,-90),(-300,-10),(-340,70),(-240,50)],n=6),M,'#4A6E9A',1,3,20); put(c,spline([(-250,20),(-130,-90),(60,-120),(210,-70),(240,20),(160,100),(-40,112),(-180,70)]),M,'#5F86B5',1.8,4,24); put(c,spline([(-60,60),(120,40),(236,24),(160,96),(-30,108)]),M,'#DCE9F0',.5,5,18); eye(c,M,140,-20,20,(.3,-.3),False,6)
    for a in (-.5,0,.5): put(c,stroke(spline([(40,-124),(40+a*60,-190),(40+a*150,-200+abs(a)*50)],False),12),M,'#A9D3EF',.8,int(a*4)+12,14)
def giraffe(c,M,t):
    for X in (-70,60): put(c,np.array([(X-14,90),(X+14,90),(X+10,260),(X-10,260)],float),M,'#D9A23F',1,int(X)%7+3,30)
    put(c,spline([(-120,40),(-60,-30),(60,-30),(110,40),(60,110),(-70,110)]),M,'#EDBE55',1.6,4,20); put(c,np.array([(40,10),(100,30),(150,-240),(108,-250)],float),M,'#EDBE55',1.2,5,40); put(c,spline([(96,-300),(160,-310),(230,-260),(220,-226),(150,-226),(100,-246)]),M,'#EDBE55',1.4,6,16)
    for a,b in ((-60,20),(0,60),(40,0),(80,-60),(110,-140),(122,-200),(-20,-6)): put(c,ell(a,b,17,14),M,'#B5703F',.3,abs(a)+7,7)
    eye(c,M,160,-274,17,(.3,-.2),False,8); [put(c,stroke(np.array([(X,-300),(X-4,-344)],float),9),M,'#B5703F',.7,X%7+9,14) for X in (118,142)]
def shroom(c,M,t):
    put(c,spline([(-50,20),(-60,170),(0,190),(60,170),(50,20)]),M,'#FFF6E4',1.4,3,20); put(c,spline([(-180,40),(-150,-80),(0,-150),(150,-80),(180,40),(60,56),(-60,56)]),M,'#D9483B',1.8,4,24); [put(c,ell(a,b,r,r*.9),M,'#FFF6E4',.5,5+a%7,9) for a,b,r in ((-90,-20,28),(0,-90,32),(84,-30,26),(20,10,20))]; eye(c,M,-20,90,15,(0,-.2),False,10); eye(c,M,20,90,15,(0,-.2),False,13)
def ask(c,t,k):
    u=t-sp(7); up=sm(clock.dur-t,0,.3); backdrop(c,'#5B5085'); put(c,ell(540,1250,640,640),I,'#675C94',1.1,3,80); ground(c,k,1700,[(0,'#3F3663',7)],9); trunk(c,540,1740,900,80,3,1250,k,shut=1.5<u<1.6); [crown(c,540-180+i*120,900+20*math.sin(i*3),140,i+8,t) for i in range(4)]
    for i,(w,x,y,f,z) in enumerate((('giant',215,1010,whale,.62),('meet',890,1080,giraffe,.8),('next',880,1590,shroom,.8))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; f(c,mat(x,y+14*math.sin(t*2.4+i*2),max(.01,g*z),.05*math.sin(t*2+i)),t)
SHOTS=[hook,roots,named,weigh,spread,eat,eat,ask]
def SOUND():
    s=at('same')-.1; n=at('Pando')-.1; cl=at('every',1)-.1; sc=at('scale')-.25; f=at('across'); b=at('eating')-.1; fe=at('built')-.1
    h=[(0,'wind',.45),(at('one')-.05,'stamp',.8),(sp(1)+.5,'swish',.5),(s,'zap',.3),(s+.05,'ding',.3),(at('47,000')-.05,'ratchet',.4),(n,'stamp',.7),(at('Utah')-.1,'pop',.6)]+[(cl+i*.17,'stamp',.45) for i in range(5)]
    h+=[(sc,'thud',1.),(sc+.05,'creak',.5),(at('6')-.6,'ratchet',.45),(at('spread')-.05,'swish',.6)]+[(f+i*.08,'tick',.35) for i in range(10)]+[(b+i*.3,'paper',.4) for i in range(4)]+[(fe+i*.09,'thud',.6) for i in range(4)]+[(at('one',1)-.05,'pop',.6)]
    return h+[(at(w)-.05,'pop',.55) for w in ('giant','meet','next')]
