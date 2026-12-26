"""014: sunlight is older than writing."""
from ..kit import *
from ..props import *
EP={'voice': 'af_bella', 'speed': 1.1, 'mood': 'wonder', 'seed': 514}
SAY=[('The light on your face left the Sun 8 minutes ago. But its energy is older than writing.', 0.28), ('It starts in the core. Right away, it bumps into something, and bounces off in a random direction. Again. And again.', 0.28), ('Each step is less than a centimeter. And the way out is about 700,000 kilometers.', 0.28), ('Most estimates say that takes 10,000 to 170,000 years. Back then, nobody on Earth had written a single word.', 0.28), ('Then it finally gets out. And 8 minutes later, it lands on your nose.', 0.28), ('So be nice to it. It had a long trip.', 0.28), ('What are you curious about? Tell me in the comments.', 0.45)]
CAP="The light|*on your face|left the Sun|*8 minutes|*ago|But its energy|*is older|*than writing|It starts|*in the core|Right away|it bumps|*into something|and bounces off|*in a random|*direction|*Again|And|*again|Each step|is less than|*a centimeter|And the way out|is about|*700,000|*kilometers|Most estimates|say that takes|*10,000|to|*170,000|*years|Back then|nobody on Earth|*had written|*a single word|Then it finally|*gets out|And|*8 minutes later|it lands|*on your nose|So|*be nice to it|It had|*a long trip|What are you|*curious about?|Tell me|in the|*comments"
DARK={0,4,5}
WIPE={2:'#F2C66A',3:'#5A3A2E',4:'#8FCBE8',6:'#2B2350'}
from .e009 import mapp
from .e018 import suitcase
def photon(c,x,y,r,t,k,look=(0,0),mouth='smile',old=False,sd=0,shut=False,rot=0,case=False):
    """a speck of sunlight; when it is old it has the beard to show for it"""
    [put(c,stroke(np.array([(x+math.cos(a)*r*1.2,y+math.sin(a)*r*1.2),(x+math.cos(a)*r*1.5,y+math.sin(a)*r*1.5)]),max(4,r*.12)),I,'#FFE9A8',.5,sd+20+i,30) for i,a in enumerate(np.linspace(0,math.tau,9,endpoint=False)+t*.8)] if not old else None
    M=mat(x,y,1,rot); put(c,ell(0,0,r,r),M,'#FFD23F',1.8,sd,max(8,r*.17)); put(c,ell(-r*.1,-r*.12,r*.72,r*.72),M,'#FFE48A',.4,sd+1,max(8,r*.17))
    if old: put(c,spline(np.array([(-.86,.10),(-.70,.86),(-.30,1.45),(0,1.75),(.30,1.45),(.70,.86),(.86,.10),(.46,.34),(0,.28),(-.46,.34)])*r),M,'#FFFFFF',1.2,sd+3,max(9,r*.14)); [put(c,stroke(spline(np.array([(sg*.16,-.42),(sg*.36,-.54),(sg*.58,-.40)])*r,False),r*.12),M,'#FFFFFF',.6,sd+5+sg,20) for sg in (-1,1)]
    face(c,M,r*.95,look,shut,mouth,sd=sd+8)
    if case: suitcase(c,mat(x+r*1.25,y+r*.75,r/150,.08*math.sin(t*6)),sd+40)
def kid(c,x,y,s,t,k,look=(0,0),mouth='smile',shut=False,sd=0,glow=0.):
    M=mat(x,y,s); put(c,spline([(-230,520),(-200,280),(-90,190),(90,190),(200,280),(230,520)],n=8),M,'#D9483B',2,sd,40); put(c,ell(0,0,200,210),M,'#D79A72',2.2,sd+1,30); (put(c,spline([(-60,-196),(-150,-120),(-180,20),(-90,170),(20,60),(40,-120)]),M,'#F0C08E',.3,sd+2,30) if glow>.3 else None); put(c,spline([(-206,10),(-210,-130),(-100,-240),(60,-256),(190,-170),(214,10),(150,-90),(40,-130),(-110,-110)]),M,'#5E3A2A',1.6,sd+3,26); [put(c,ell(sg*204,20,34,46),M,'#D79A72',1.2,sd+4+sg,12) for sg in (-1,1)]; face(c,M,260,look,shut,mouth,sd=sd+8,size=.13); put(c,ell(0,28,24,28),M,'#C98A62',.6,sd+16,10)
def tablet(c,x,y,s,k,full,sd=0,rot=0): 
    M=mat(x,y,s,rot); put(c,spline([(-150,-190),(140,-196),(160,0),(146,190),(-150,196),(-166,0)],n=6),M,'#C98A5A',2.2,sd,40); r=np.random.default_rng(4)
    if full>0: [put(c,np.array([(X:=-110+j*46,Y:=-140+i*58),(X+26,Y+4),(X+8,Y+34)],float),M,'#7A4A2E',.1,sd+1+i*6+j,20) for i in range(6) for j in range(6) if (i*6+j)/36<full and r.uniform()<.86]
def hook(c,t,k):
    e=at('energy')-.35; w=at('older')-.2; z=at('8')-.15; backdrop(c,'#BFE3EE')
    if t<e:
        put(c,ell(540,1100,640,600),I,'#D3EDF4',1.1,3,80); sun(c,880,720,140,t,k,(-.6,.5),rays=16); kid(c,440,1370,1.1,t,k,(.5,-.4),'grin',.9<t<1.0,20,1); g=sm(t,.0,.5); a,b=np.array([800,810.]),np.array([500,1300.]); 
        for i in range(3): d=np.array([i*34-34,i*20-20.]); put(c,stroke(np.array([a+d,a+d+(b-a)*max(.03,g)*.86]),20),I,'#FFE48A',.6,60+i,60)
        photon(c,*(a+(b-a)*(.86*g)),52,t,k,(-.3,.4),'grin',False,80)
        if t>z: tag(c,'8 MIN',t,z,e,820,1130,(740,930),'#FFD23F','#6B2417',k,4,110)
    else: put(c,ell(540,1180,640,640),I,'#D3EDF4',1.1,3,80); ground(c,k,1700,[(0,'#C99A5B',7)],9); photon(c,350,1280,190,t,k,(.5,0),'smile',t>w,80); g=pop((t-w-.15)/.25) if t>w+.15 else 0; (tablet(c,790,1400,1.0*g,k,1,120,.06) if g>.05 else None)
CH=[np.array(p,float) for p in ((540,1180),(640,1080),(600,1270),(450,1230),(490,1040),(690,980),(720,1170),(610,1370),(420,1400),(330,1220),(390,1010),(560,900),(760,1000),(830,1230))]
def core(c,t,k):
    b=at('bumps')-.1; ts=[b]+[at('bounces')+i*.55 for i in range(3)]+[at('Again')-.05+i*.17 for i in range(10)]; backdrop(c,'#7A2F1C'); [put(c,ell(540,1190,R,R*.98),I,col,1.4,10+i,60) for i,(R,col) in enumerate(((640,'#C2452B'),(520,'#D9602E'),(390,'#EE8A3A'),(240,'#FFB84A')))]; r=np.random.default_rng(5)
    for i,p in enumerate(CH[1:]): q=p+(p-CH[i])/np.linalg.norm(p-CH[i])*62; put(c,ell(*(q+5*np.array([math.sin(t*6+i),math.cos(t*5+i)])),30,30),I,'#8E3F22',1,40+i,10)
    n=sum(t>=x for x in ts); P=CH[:min(len(CH),n+1)]; seg=min(n,len(CH)-1)
    if n==0: pos=CH[0]+0.
    else: f=clamp((t-ts[n-1])/.16) if n<=len(CH)-1 else 1; pos=CH[seg-1]+(CH[seg]-CH[seg-1])*f
    trail=np.vstack([CH[:seg],[pos]]) if n else np.array([pos,pos+1]); (put(c,stroke(np.array(trail),14),I,'#FFF1C9',.6,60,60) if n else None)
    if n==0: photon(c,*pos,lerp(1,86,pop(clamp((t-sp(1))/.3))),t,k,(.4,-.4),'smile',False,80)
    else: photon(c,*pos,64,t,k,(0,0),'o' if (t-ts[n-1])<.3 else 'smile',False,80)
def way(c,t,k):
    w=at('way')-.15; km=at('700,000')-.15; ce=at('centimeter')-.15; 
    if t<w:
        backdrop(c,'#F2C66A'); put(c,ell(540,1180,640,640),I,'#F6D587',1.1,3,80); put(c,np.array([(140,1370),(940,1362),(940,1560),(140,1566)],float),I,'#FFF6E4',2.4,4,90); [put(c,stroke(np.array([(200+i*68,1372),(200+i*68,1372+(100 if i%10==0 else 72 if i%5==0 else 46))],float),8),I,'#3A2A3A',.1,5+i,30) for i in range(11)]; text(c,'0',200,1540,76,'#3A2A3A',k,3); text(c,'1 CM',850,1540,76,'#3A2A3A',k,4); g=sm(t,sp(2)+.3,ce); x=200+400*g; put(c,np.array([(200,1310),(x+4,1306),(x+4,1352),(200,1354)],float),I,'#D9483B',1.4,30,60); photon(c,x,1200-abs(math.sin(g*math.pi))*120,88,t,k,(.5,.3),'smile',False,80)
    else:
        backdrop(c,'#7A2F1C'); put(c,ell(540,2000,1080,1080),I,'#C2452B',1.6,10,80); put(c,ell(540,2000,880,880),I,'#D9602E',1.2,11,80); put(c,ell(540,2000,640,640),I,'#EE8A3A',1.2,12,80); put(c,ell(540,2000,380,380),I,'#FFB84A',1.2,13,60); g=sm(t,w+.1,km+.5); put(c,stroke(np.array([(540,1790),(540,1790-840*g)]),16),I,'#FFF6E4',.8,20,60); [put(c,np.array([(540-46,1790-840*g+50),(540,1790-840*g-20),(540+46,1790-840*g+50)],float),I,'#FFF6E4',1,21,30)]; r=np.random.default_rng(3); q=[np.array([540,1790.])]; [q.append(np.clip(q[-1]+r.uniform(-60,60,2),[330,1600],[760,1850])) for _ in range(26)]; put(c,stroke(np.array(q[:max(2,int(26*clamp((t-w)/3)))]),7),I,'#FFF1C9',.4,30,40); photon(c,*q[min(25,int(26*clamp((t-w)/3)))],46,t,k,(0,-.7),'flat',False,80); (tag(c,'700,000 KM',t,km,sp(3),540,1330,(540,1200),'#FFD23F','#6B2417',k,-3,110) if t>km else None)
def ages(c,t,k):
    a=at('10,000')-.15; b=at('170,000')-.15; bt=at('Back')-.1; w=at('written')-.15; backdrop(c,'#5A3A2E'); put(c,ell(540,1180,640,640),I,'#6B4838',1.1,3,80)
    if t<bt:
        photon(c,540,1130,190,t,k,(.3*math.sin(t*2),0),'flat' if t<b else 'o',t>a,80); g=pop((t-a)/.25) if t>a else 0
        if g>.05: v=10000 if t<b else int(lerp(10000,170000,sm(t,b,b+.8))); M=mat(540,1700,g,-.02); put(c,np.array([(-390,-92),(386,-96),(392,88),(-388,92)],float),M,'#FFD23F',2,130,60); c.save(); c.concat(M); text(c,f'{v:,} YEARS',0,38,94,'#6B2417',k,5); c.restore()
    else:                                                     # a cave wall with hands and animals, and a clay tablet with nothing on it
        put(c,spline([(-100,600),(300,560),(800,590),(1200,560),(1200,1700),(700,1660),(300,1690),(-100,1650)]),I,'#8E6B52',1.6,10,60); 
        for i,(x,y,ro) in enumerate(((190,820,-.2),(880,900,.25),(250,1130,.1))): M=mat(x,y,.62,ro); put(c,ell(0,30,60,64),M,'#C2452B',.2,20+i*8,16); [put(c,stroke(np.array([(fx,0),(fx*1.5,-L)],float),26),M,'#C2452B',.2,21+i*8+j,20) for j,(fx,L) in enumerate(((-42,96),(-14,124),(16,122),(44,92)))]; put(c,stroke(np.array([(50,40),(104,0)],float),26),M,'#C2452B',.2,26+i*8,20)
        M=mat(580,900,.9); put(c,spline([(-150,-20),(-60,-70),(70,-60),(130,-90),(180,-60),(160,-10),(110,20),(-120,30)]),M,'#3A2A3A',.2,60,24); [put(c,stroke(np.array([(x,10),(x+dx,110)],float),18),M,'#3A2A3A',.2,61+i,30) for i,(x,dx) in enumerate(((-110,-24),(-80,16),(80,-10),(104,24)))]; put(c,stroke(spline([(150,-86),(170,-150),(140,-180)],False),10),M,'#3A2A3A',.2,66,20)
        ground(c,k,1680,[(0,'#4A2E22',7)],9); tablet(c,540,1430,1.05,k,0,100,-.03); (face(c,mat(540,1430,1),190,(0,0),False,'flat',sd=120) if t<w else text(c,'EMPTY',540,1460,96*pop((t-w)/.25)+.1,'#7A4A2E',k,5))
def nose(c,t,k):
    o=at('out')-.2; m=at('minutes',1)-.3; l=at('lands')-.1; n=at('nose')-.1; backdrop(c,'#8FCBE8'); u=t-sp(4)
    if t<m:
        put(c,ell(540,2350,1100,1100),I,'#F2A33A',2,10,60); [put(c,np.array([(540+math.cos(a-.03)*1090,2350+math.sin(a-.03)*1090),(540+math.cos(a)*1230,2350+math.sin(a)*1230),(540+math.cos(a+.03)*1090,2350+math.sin(a+.03)*1090)]),I,'#FFC94A',1,20+i,40) for i,a in enumerate(np.linspace(-2.1,-1.04,12)+.02*math.sin(t*2))]; g=clamp((t-o)/.35); y=lerp(1400,960,1-(1-g)**2) if t>o else 1400+20*math.sin(t*20); photon(c,540,y,130,t,k,(0,-.5),'grin' if t>o else 'flat',True,80); ([put(c,star(540+math.cos(a)*(160+300*g),1260+math.sin(a)*(160+300*g)*.6,28,4,.4),I,'#FFF6E4',.8,60+i,20) for i,a in enumerate(np.linspace(math.pi,math.tau,8))] if t>o else None)
    else: put(c,ell(540,1180,640,640),I,'#A5D6EC',1.1,3,80); kid(c,540,1330,1.25,t,k,(0,-.3) if t<l else (0,.35),'smile' if t<n else 'grin',False,20,1); q=clamp((t-m)/(n-m)); photon(c,lerp(980,540,q),lerp(620,1318,q*q),lerp(90,56,q),t,k,(-.3,.4),'grin',q<1 and False or True,80)
def trip(c,t,k):
    h=at('long')-.2; u=t-sp(5); backdrop(c,'#8FCBE8'); put(c,ell(540,1180,640,640),I,'#A5D6EC',1.1,3,80); ground(c,k,1700,[(0,'#7DB35A',7)],9); kid(c,300,1380,.85,t,k,(.6,0),'grin',False,20,1); put(c,ell(780,1700,190,30),I,'#5E9A48',.2,70,20); photon(c,770,1370+8*math.sin(t*3),150,t,k,(-.5,0),'smile' if t<h else 'grin',True,80,.9<u<1.0,0,True); (put(c,xf(np.array([(-90,30),(0,-70),(90,30),(60,30),(0,-30),(-60,30)],float),1,to=(770,1170)),I,'#D9483B',1.6,140,30),) if t>at('nice')-.1 and False else None
    if t>at('nice')-.1: g=pop((t-at('nice')+.1)/.25); M=mat(520,1010+10*math.sin(t*4),g); a=np.linspace(0,math.tau,30,endpoint=False); put(c,np.stack([16*np.sin(a)**3,-(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a))],1)*6,M,'#F0A6B8',1.8,150,14)
def ask(c,t,k):
    u=t-sp(6); up=sm(clock.dur-t,0,.3); backdrop(c,'#2B2350'); put(c,ell(540,1180,620,620),I,'#3A3068',1.1,3,80); stars(c,k,9,16,1850); photon(c,540,1270,180,t,k,(.5*math.sin(u*3),-.4),'smile',True,80,1.2<u<1.3)
    for i,(w,x,y,col) in enumerate((('What',220,900,'#7FC4E8'),('you',860,900,'#F0A6B8'),('curious',860,1660,'#57B85A'))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; (put(c,ell(x,y+14*math.sin(t*2.4+i*2),104*g,104*g),I,col,1.8,150+i,18),text(c,'?',x,y+14*math.sin(t*2.4+i*2)+56*g,160*g,'#2B2350',k,3+i)) if g>.05 else None
SHOTS=[hook,core,way,ages,nose,trip,ask]
def SOUND():
    b=at('bumps')-.1; ts=[b]+[at('bounces')+i*.55 for i in range(3)]+[at('Again')-.05+i*.17 for i in range(10)]
    return [(.0,'swish',.5),(at('8')-.15,'ding',.4),(at('older')-.2,'pop',.6),(at('older')-.0,'stamp',.5),(sp(1),'pop',.5)]+[(x,'pop' if i%2 else 'tick',.5) for i,x in enumerate(ts)]+[(at('centimeter')-.3,'ding',.3),(at('way')-.15,'swish',.4),(at('700,000')-.15,'stamp',.6),(at('10,000')-.15,'stamp',.5),(at('170,000')-.15,'ratchet',.6),(at('written')-.15,'stamp',.5),(at('out')-.2,'rocket',.4),(at('lands')-.2,'swish',.5),(at('nose')-.1,'pop',.7),(at('nice')-.1,'heart',.6)]+[(at(q)-.05,'pop',.55) for q in ('What','you','curious')]
