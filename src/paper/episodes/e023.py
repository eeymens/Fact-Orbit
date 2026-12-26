"""023: honey, the food that does not go bad."""
from ..kit import *
from ..props import *
EP={'voice': 'af_heart', 'speed': 1.1, 'mood': 'curious', 'seed': 423}
SAY=[("Archaeologists dug this food up after thousands of years. It was still good.", 0.3), ("It's honey. And germs hate it.", 0.25), ("First, there's almost no water in it. Whatever lands in there dries out.", 0.2), ("Second, it's acidic. Most germs can't take that.", 0.2), ('Third, a secret weapon. Bees add an enzyme that makes hydrogen peroxide.', 0.2), ('People even used honey on wounds.', 0.3), ("There's just one rule. Keep the lid on. If water gets in, it can spoil.", 0.35), ('Which food should I open next? Tell me in the comments.', 0.45)]
CAP="Archaeologists|dug|*this food|up after|*thousands of years|It was|*still good|It's|*honey|And germs|*hate it|First|there's almost|*no water|in it|Whatever|lands in there|*dries out|Second|it's|*acidic|Most germs|*can't take that|Third|a secret|*weapon|Bees add|*an enzyme|that makes|*hydrogen peroxide|People even|used honey|*on wounds|There's just|*one rule|*Keep the lid on|If water|gets in|it can|*spoil|Which|*food|should I|open next?|Tell me|in the|*comments"
DARK={0,1}
WIPE={1:'#F2C66A',2:'#B5651F',3:'#6B3F7E',4:'#3F8FA6',5:'#C4654A',6:'#2E5E5A',7:'#5B5085'}
H1,H2,H3='#E08E1B','#F2A93A','#F9CE6B'
def germ(c,x,y,r,k,sd,col='#7DB05A',look=(0,0),mouth='smile',shut=False,dry=0.,rot=0):
    """a germ: a lump with stubby arms; `dry` wrinkles it"""
    j=np.random.default_rng(k*5+sd); M=mat(x+j.normal(0,.9),y+j.normal(0,.9),1,rot+j.normal(0,.01)); q=r*(1-.35*dry); d='#%02x%02x%02x'%tuple(int(int(col[i:i+2],16)*.78) for i in (1,3,5)); cl=col if dry<.5 else '#A89A72'
    for i in range(9): a=math.tau*i/9+.2; put(c,stroke(np.array([(math.cos(a)*q*.8,math.sin(a)*q*.8),(math.cos(a)*q*1.34,math.sin(a)*q*1.34)]),r*.17),M,d if dry<.5 else '#8C7F5C',.7,sd+i,r*.3); put(c,ell(math.cos(a)*q*1.36,math.sin(a)*q*1.36,r*.12,r*.12),M,d if dry<.5 else '#8C7F5C',.7,sd+i+9,7)
    put(c,polar(0,0,lambda b:q*(1+(.05+.12*dry)*math.sin(b*(5+6*dry)+sd)),34)[:-1],M,cl,1.5,sd+20,max(8,r*.2)); face(c,M,q,look,shut,mouth,sd=sd+30)
def drip(x,y,r): return xf(spline([(0,-1.5),(.42,-.72),(.86,.05),(.72,.72),(0,1.),(-.72,.72),(-.86,.05),(-.42,-.72)],n=6)*r,1,to=(x,y))
def honeyface(c,x,y,r,k,look=(0,0),shut=False,mouth='smile'): face(c,mat(x,y,1),r,look,shut,mouth,sd=90)
def jar(c,x,y,s,k,lid=0.,look=(0,0),shut=False,mouth='smile',lidrot=0.,label=True,level=1.,sd=0,wob=0.):
    """a honey jar standing on y; `lid` is how far the lid is lifted"""
    j=np.random.default_rng(k+sd); M=mat(x+j.normal(0,.5),y,s,wob); put(c,spline([(-250,0),(-286,-60),(-290,-440),(-230,-540),(-200,-590),(200,-590),(230,-540),(290,-440),(286,-60),(250,0)],n=6),M,'#CFE6EA',2.2,1+sd,46)
    top=lerp(-120,-520,level); put(c,spline([(-236,-18),(-262,-70),(-264,top+60),(-210,top),(0,top-14),(210,top),(264,top+60),(262,-70),(236,-18)],n=6),M,H1,.7,2+sd,44); put(c,spline([(-226,-60),(-236,top+90),(-190,top+30),(-150,top+60),(-170,-70)],n=6),M,H2,.4,3+sd,34)
    for i,(a,b,q) in enumerate(((160,-120,18),(196,-250,12),(120,-420,15),(-40,-90,12))): put(c,ell(a,b,q,q),M,H3,.3,4+i+sd,8)
    if label is True: face(c,_at(M,0,-270),200,look,shut,mouth,sd=80+sd)
    L=mat(0,0,1,lidrot,0,-590); L.postConcat(M); L2=skia.Matrix(); L2.setTranslate(0,-lid*s); L.postConcat(L2)
    put(c,np.array([(-226,-690),(226,-694),(238,-586),(-236,-582)],float),L,'#D9483B',2,10+sd,50); [put(c,stroke(np.array([(-190+i*48,-680),(-192+i*49,-592)],float),7),L,'#A8322B',.2,11+i+sd,24) for i in range(9)]; return M
def _at(M,x,y): A=skia.Matrix(); A.preConcat(M); A.preTranslate(x,y); return A
def dig(c,t,k):
    up_=at('up')-.35; g=sm(t,up_,up_+.55); y=at('good')-.12; op=pop((t-y)/.3) if t>y else 0; backdrop(c,'#F0D59A'); sun(c,860,720,96,t,k,rays=14)
    for i,(x,w,h) in enumerate(((190,330,300),(470,230,200))): put(c,np.array([(x-w,1240),(x,1240-h),(x+w,1240)],float),I,['#D9A95A','#E3BA72'][i],1.4,i+3,60); put(c,np.array([(x,1240-h),(x+w,1240),(x+w*.25,1240)],float),I,['#C2914A','#CFA25C'][i],.4,i+6,60)
    ground(c,k,1230,[(0,'#D9A95A',7)],9); by=lerp(1740,1560,g); M=mat(520,by,1.0,-.10*(1-g)+.02*math.sin(t*20)*(up_<t<up_+.5))
    if op>0:
        for i in range(12): a=-math.pi*(i+.5)/12; put(c,np.array([(520+math.cos(a-.05)*150,1130+math.sin(a-.05)*150),(520+math.cos(a)*(330+20*math.sin(t*6+i))*op,1130+math.sin(a)*(330+20*math.sin(t*6+i))*op),(520+math.cos(a+.05)*150,1130+math.sin(a+.05)*150)]),I,'#FFE08A',.8,i,50)
    put(c,spline([(-90,-430),(-120,-370),(-220,-250),(-230,-110),(-150,0),(0,30),(150,0),(230,-110),(220,-250),(120,-370),(90,-430)],n=8),M,'#B5653A',2.2,12,36)
    for q,col in (((-228,-170),'#E9C99A'),((-222,-120),'#5E2F1E')): put(c,stroke(spline([(q[0],q[1]),(0,q[1]+34),(-q[0],q[1])],False),24),M,col,.4,int(-q[1]),30)
    for i in range(7): x=-168+i*56; put(c,np.array([(x-20,-222+abs(i-3)*-6),(x,-262-abs(i-3)*2),(x+20,-222-abs(i-3)*6)],float),M,'#5E2F1E',.3,30+i,24)
    if op>0: put(c,spline([(-84,-420),(-70,-470),(0,-486),(70,-470),(84,-420),(60,-330),(40,-400),(0,-360),(-40,-410),(-66,-350)]),M,H1,.8,40,18); honeyface(c,520,by-452,66,k,(0,-.2),mouth='grin')
    L=mat(0,0,1,.9*op,0,0); L.postConcat(M); L.postTranslate(190*op,-150*op); put(c,np.array([(-120,-452),(120,-456),(110,-410),(-110,-406)],float),L,'#8E4A2A',1.6,45,30); put(c,ell(0,-474,34,28),L,'#8E4A2A',1.2,46,12)
    fr=lerp(1300,1500,g); ground(c,k,int(fr),[(0,'#C99548',9),(170,'#B5813A',7)],22)
    a=-.5+.35*math.sin(t*9)*(t<up_+.4); X=lerp(840,1300,sm(t,up_+.5,up_+1.0)); T=mat(X,1430,1.05,a); put(c,np.array([(-34,-330),(34,-330),(30,-110),(-30,-110)],float),T,'#7A3B30',1.6,50,40); put(c,np.array([(-14,-120),(14,-120),(14,-40),(-14,-40)],float),T,'#8C8375',1,51,30); put(c,np.array([(-84,-50),(84,-50),(70,110),(0,210),(-70,110)],float),T,'#B9C2CA',1.8,52,36)
def meet(c,t,k):
    u=t-sp(1); h=at('hate')-.1; backdrop(c,'#F2C66A'); put(c,ell(540,1150,620,620),I,'#F6D587',1.1,3,80); ground(c,k,1660,[(0,'#C9833A',7)],9); f=sm(t,h,h+.5); 
    for i,(x,y,r,col) in enumerate(((120,1560,74,'#7DB05A'),(960,1580,82,'#8A6BB5'),(980,1200,60,'#4FA3A0'),(110,1160,58,'#D9737A'))): sg=1 if x>540 else -1; germ(c,x+sg*f*500,y-20*abs(math.sin(t*8+i)),r,k,i*7+3,col,(-sg*.8 if f<.1 else sg*.8,0),'smile' if t<h else 'o')
    jar(c,540,1700,1.12,k,0,(.6*math.sin(u*3),0),1.4<u<1.5,'grin' if t>h else 'smile')
def under(c,t,k,col=H1): 
    backdrop(c,'#8FD0D9'); x=np.linspace(-240,1320,50); q=np.stack([x,860+16*np.sin(x/90+t*1.5)],1); piece(c,path(np.vstack([q-[0,14],[(1320,2300),(-240,2300)]])),H3,1.6,edge=False); piece(c,path(np.vstack([q,[(1320,2300),(-240,2300)]])),col,.3,edge=False); put(c,ell(300,1500,420,360),I,H2,.4,5,60); r=np.random.default_rng(6)
    for i in range(12): a,b,s=r.uniform(40,1040),r.uniform(960,1860),r.uniform(9,24); put(c,ell(a,b-(t*20)%60,s,s),I,H3,.4,i,8)
def dry(c,t,k):
    l=at('lands')-.15; d=at('dries')-.35; w=at('no')-.1; under(c,t,k); g=clamp((t-l)/.3); dr=sm(t,d,d+.6); 
    if t<l:                                            # a water drop shown, and crossed out
        if t>w-.25: q=pop((t-w+.25)/.25)*sm(l+.02-t,0,.15); (put(c,drip(540,1330,190*q),I,'#3E8FC4',2.2,3,24),face(c,mat(540,1370,1),190*q,(0,0),False,'sad')) if q>.05 else None; (put(c,stroke(np.array([(360,1540),(lerp(360,730,clamp((t-w)/.12)),lerp(1540,1110,clamp((t-w)/.12)))]),44),I,'#D9483B',2.,5,50) if t>w and q>.5 else None)
    else:
        y=lerp(600,1300,g*g) if g<1 else 1300+min(80,(t-l-.3)*60); germ(c,540,y,150,k,7,look=(0,.3) if dr<.5 else (0,0),mouth='o' if t<d else 'sad',shut=dr>.8,dry=dr)
        r=np.random.default_rng(3)
        for i in range(16):                            # its water walks out into the honey
            q=(t-d-.05*i)/.8
            if 0<q<1.: a=math.tau*i/16; put(c,drip(540+math.cos(a)*(150+330*q),y+math.sin(a)*(150+330*q),34*(1-q)+6),I,'#5FB3E0',1.,i,9)
        if t<l+.35 and g>=1 or .7<g<1: [put(c,ell(540+(i-3)*90*(1+3*(t-l)),830-abs(3-i)*-26-120*math.sin(min(3.1,(t-l)*7)),22,26),I,H2,1.2,i,9) for i in range(7)]
def acid(c,t,k):
    a=at('acidic')-.1; b=at("can't")-.1; backdrop(c,'#6B3F7E'); put(c,ell(540,1150,640,640),I,'#7C4F90',1.1,3,80); ground(c,k,1700,[(0,'#4C2A5C',7)],9); n=7; cols=['#D9342B','#EE7B3A','#F7C23C','#8FC77A','#4FA36B','#3F8FA6','#4B4F9A']; g=pop((t-sp(3))/.3)
    put(c,np.array([(90,790),(990,784),(996,1010),(84,1014)],float),I,'#FFF6E4',2,4,70)
    for i,col in enumerate(cols): x=118+i*122; put(c,np.array([(x,816),(x+112,814),(x+112,984),(x,986)],float),I,col,.6,i+5,50)
    text(c,'ACID',210,1080+0,70,'#FFF6E4',k,3)
    x=lerp(630,300,pop((t-a)/.4)) if t>a else 630+20*math.sin(t*6); M=mat(x,770,1.); put(c,np.array([(0,0),(-56,-100),(56,-100)],float),M,H1,1.8,20,24); put(c,ell(0,-128,74,66),M,H2,1.6,21,18)
    f=sm(t,b,b+.35); r=np.random.default_rng(4)
    for i in range(5): x=150+i*195; germ(c,x,lerp(1540,1640,f)+(0 if t>b else -16*abs(math.sin(t*7+i))),72,k,i*9+3,['#7DB05A','#D9737A','#4FA3A0','#E0A23C','#8FB5E0'][i],(0,-.6),'smile' if t<a else 'o' if t<b else 'sad',shut=t>b+.2,rot=f*(1.57 if i%2 else -1.57)*.92)
def bee(c,x,y,s,k,t,look=(.4,.2),rot=0,mouth='smile',shut=False):
    M=mat(x,y,s,rot); w=.55*math.sin(k*2.4)
    for sg in (0,1): L=mat(0,0,1,-.5-.3*sg+w*.5,-20,-70); L.postConcat(M); put(c,ell(-40,-160,56,110),L,'#DCEFF5',.9,3+sg,18)
    put(c,np.array([(-190,0),(-236,14),(-186,34)],float),M,'#2A1C18',.8,6,20); put(c,spline([(-190,10),(-130,-80),(0,-104),(130,-80),(176,0),(130,84),(0,104),(-130,84)]),M,'#F7C23C',1.8,7,22); P=path(spline([(-190,10),(-130,-80),(0,-104),(130,-80),(176,0),(130,84),(0,104),(-130,84)])); P.transform(M); c.save(); c.clipPath(P,True); [put(c,stroke(spline([(X,-120),(X-22,0),(X,120)],False),38),M,'#2A1C18',.4,8+i,24) for i,X in enumerate((-100,-20))]; c.restore()
    for sg in (-1,1): put(c,stroke(spline([(110+sg*24,-90),(130+sg*34,-150),(160+sg*34,-164)],False),9),M,'#2A1C18',.6,12+sg,14); put(c,ell(162+sg*34,-166,12,12),M,'#2A1C18',.5,15+sg,6)
    face(c,_at(M,100,0),120,look,shut,mouth,sd=20); return M
def enzyme(c,t,k):
    b=at('Bees')-.3; e=at('enzyme')-.1; h=at('hydrogen')-.25; backdrop(c,'#3F8FA6'); put(c,ell(540,1100,620,620),I,'#4E9DB4',1.1,3,80); x=np.linspace(-240,1320,50); q=np.stack([x,1440+14*np.sin(x/90+t*2)],1); piece(c,path(np.vstack([q-[0,14],[(1320,2300),(-240,2300)]])),H3,1.6,edge=False); piece(c,path(np.vstack([q,[(1320,2300),(-240,2300)]])),H1,.3,edge=False)
    if t<b:
        g=pop((t-at('secret')+.1)/.3) if t>at('secret')-.1 else 0; text(c,'?',540,1300,520*g+1,'#FFD23F',k,4) if g>.02 else None
    else:
        g=sm(t,b,b+.45); bee(c,lerp(-300,470,g),1010+18*math.sin(t*5),1.15,k,t,look=(.3,.7),mouth='grin' if t>e else 'smile',shut=e+.6<t<e+.7)
        if t>e:
            u=clamp((t-e)/.4); y=lerp(1140,1470,u*u); (put(c,star(560,y,44,6,.6),I,'#D9483B',1.4,5,12) if u<1 else None)
        if t>h-.1:
            r=np.random.default_rng(5)
            for i in range(18):
                q=((t-h)*.8+r.uniform(0,1))%1; X=180+r.uniform(0,760); s=r.uniform(20,46)*min(1,(t-h+.1)*3); put(c,ell(X+14*math.sin(t*4+i),1840-q*430,s,s),I,'#DDF3F7',1.,i,9); put(c,ell(X+14*math.sin(t*4+i)-s*.3,1840-q*430-s*.3,s*.24,s*.24),I,'#FFFFFF',.1,i+20,5)
        if t>h: g=pop((t-h)/.3); M=mat(810,1290,g,.06*math.sin(t*4)); put(c,np.array([(-190,-92),(180,-98),(192,88),(-184,94)],float),M,'#FFF6E4',2,30,60); c.save(); c.concat(M); text(c,'H',-112,42,124,'#1C5F68',k,3); text(c,'2',-44,66,70,'#1C5F68',k,4); text(c,'O',44,42,124,'#D9483B',k,5); text(c,'2',118,66,70,'#D9483B',k,6); c.restore()
def wound(c,t,k):
    w=at('wounds')-.15; h=at('honey',1)-.1; u=t-sp(5); backdrop(c,'#C4654A'); put(c,ell(540,1150,620,620),I,'#D07A5E',1.1,3,80)
    M=mat(560,1330,1.15,-.12); put(c,spline([(-700,-120),(-300,-110),(0,-96),(180,-130),(330,-120),(400,-60),(380,20),(330,96),(180,110),(0,110),(-300,130),(-700,150)],n=8),M,'#C98A62',2.2,4,40)
    for i in range(4): put(c,ell(392-i*6,-84+i*52,74,28,.05),M,'#D79A72',1.,5+i,16)
    put(c,ell(236,-128,70,34,-.5),M,'#D79A72',1.,10,16)
    put(c,spline([(-150,-20),(-90,-46),(-20,-30),(40,-44),(70,-6),(20,26),(-60,20),(-130,24)]),M,'#B5483B',.3,11,18) if t<w+.05 else None
    if h<t<w+.1: q=clamp((t-h)/.35); put(c,drip(540-30,lerp(760,1290,q*q),70),I,H2,1.8,12,14)
    if t>h+.3: g=pop((t-h-.3)/.3); put(c,spline([(-170,-14),(-100,-66),(-10,-50),(60,-62),(96,-4),(30,46),(-60,38),(-150,40)])*g+[-20*(1-g),0],M,H1,1.2,13,18); put(c,ell(-60,-22,60*g,14*g),M,H3,.3,14,12)
    if t>w:
        g=pop((t-w)/.3); B=mat(0,0,g,.1,-30,0); B.postConcat(M); put(c,spline([(-270,-70),(-230,-90),(190,-94),(226,-70),(230,70),(190,92),(-230,90),(-268,70)],n=4),B,'#F3E2C6',2,15,30); put(c,np.array([(-110,-70),(80,-74),(84,68),(-108,72)],float),B,'#FFFBF0',.6,16,40); [put(c,ell(X,Y,7,7),B,'#D8C39C',.2,17+i,5) for i,(X,Y) in enumerate(((-220,-40),(-180,0),(-220,40),(180,-40),(140,0),(180,40)))]; face(c,_at(B,-14,-4),100,(0,-.2),False,'grin',sd=60)
def lid(c,t,k):
    r1=at('Keep')-.1; l=at('lid')-.05; w=at('If')-.1; s=at('spoil')-.15; u=t-sp(6); backdrop(c,'#2E5E5A'); put(c,ell(540,1150,640,640),I,'#386F6A',1.1,3,80); ground(c,k,1660,[(0,'#1F4542',7)],9)
    if t<w:
        d=clamp((t-l+.3)/.3); jar(c,540,1700,1.05,k,lerp(330,0,d*d)+(10*math.sin(t*6) if t<l-.3 else 0),(0,-.6) if t<l else (0,0),shut=l+.6<t<l+.7,mouth='smile' if t<l else 'grin',lidrot=.10*(1-d),wob=.02*math.exp(-max(0,t-l)*6)*math.sin((t-l)*30)*(t>l))
        if t>l+.2: r=np.random.default_rng(2); [put(c,drip(r.uniform(60,1020),(r.uniform(0,900)+(t*900))%950+560 if not 260<r.uniform(60,1020)<820 else (r.uniform(0,300)+(t*900))%330+600,20),I,'#7FC4E8',.8,i,8) for i in range(12)]
    else:
        f=sm(t,s,s+.4); q=clamp((t-at('water',1)+.1)/.45); jar(c,540,1700,1.05,k,0,(0,-.8),mouth='o' if f<.5 else 'sad',lidrot=.0,level=1.) if False else None
        M=jar(c,540,1700,1.05,k,1600,(0,-.8),mouth='o' if f<.5 else 'sad',level=.92)
        if 0<q<1: put(c,drip(540,lerp(640,1190,q*q),74),I,'#3E8FC4',2,40,16)
        if f>0:
            for i,(x,y,r_,col) in enumerate(((330,1530,56,'#7DB05A'),(540,1610,62,'#8A6BB5'),(740,1540,58,'#4FA3A0'),(430,1090,48,'#D9737A'),(660,1080,50,'#7DB05A'))): g=pop((t-s-i*.07)/.25) if t>s+i*.07 else 0; germ(c,x,y-14*abs(math.sin(t*9+i)),r_*g,k,i*9+5,col,(0,0),'grin') if g>.1 else None
def cheese(c,M,t):
    put(c,np.array([(-170,70),(150,-90),(180,70)],float),M,'#F7C23C',1.8,3,40); put(c,np.array([(-170,70),(180,70),(176,160),(-168,156)],float),M,'#E9A93A',1.4,4,40); [put(c,ell(a,b,q,q*.8),M,'#C9862A',.2,5+i,9) for i,(a,b,q) in enumerate(((90,10,22),(-70,120,18),(120,118,24)))]; eye(c,M,-4,104,20,(0,-.2),False,10); eye(c,M,50,104,20,(0,-.2),False,13)
def egg(c,M,t):
    put(c,spline([(0,-170),(90,-60),(116,50),(60,140),(-60,140),(-116,50),(-90,-60)]),M,'#F6E7D2',1.8,3,24); face(c,_at(M,0,30),110,(0,-.2),False,'smile',sd=20)
def milk(c,M,t):
    put(c,np.array([(-100,-90),(100,-94),(104,170),(-102,172)],float),M,'#F7F5EE',1.8,3,50); put(c,np.array([(-100,-90),(-40,-180),(44,-182),(100,-94)],float),M,'#3F8FC9',1.4,4,40); put(c,np.array([(-44,-180),(46,-184),(46,-220),(-44,-216)],float),M,'#2F6FA6',1,5,30); put(c,np.array([(-101,90),(102,86),(104,170),(-102,172)],float),M,'#3F8FC9',.4,6,50); face(c,_at(M,0,0),110,(0,-.2),False,'smile',sd=20)
def ask(c,t,k):
    u=t-sp(7); up=sm(clock.dur-t,0,.3); backdrop(c,'#5B5085'); put(c,ell(540,1250,640,640),I,'#675C94',1.1,3,80); ground(c,k,1700,[(0,'#3F3663',7)],9); jar(c,440,1750,.80,k,0,(.5*math.sin(u*3),-.6),1.6<u<1.7)
    for i,(w,x,y,f,z) in enumerate((('food',230,960,cheese,.85),('open',830,960,egg,.85),('next',880,1500,milk,.85))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; f(c,mat(x,y+14*math.sin(t*2.4+i*2),max(.01,g*z),.06*math.sin(t*2+i)),t)
SHOTS=[dig,meet,dry,acid,enzyme,wound,lid,ask]
def SOUND():
    up_=at('up')-.35; y=at('good')-.12; l=at('lands')-.15; d=at('dries')-.35; a=at('acidic')-.1; b=at("can't")-.1; e=at('enzyme')-.1; h=at('hydrogen')-.25
    s=[(.2+i*.32,'paper',.45) for i in range(5)]+[(up_,'creak',.4),(up_+.5,'thud',.7),(y,'clunk',.6),(y+.1,'ding',.35),(at('hate')-.1,'swish',.6),(at('no')-.1,'stamp',.6),(l+.25,'squish',.7),(d,'bubbles',.5),(a,'swish',.5),(a+.3,'ding',.25),(b,'pop',.5),(b+.3,'thud',.6)]
    s+=[(at('Bees')-.3,'buzz',.4),(e,'pop',.5),(e+.4,'squish',.5),(h,'bubbles',.7),(at('honey',1)+.2,'squish',.6),(at('wounds')-.15,'pop',.6),(at('lid')-.05,'clunk',.9),(at('lid')+.2,'rain',.4),(at('water',1)+.35,'squish',.6)]+[(at('spoil')-.15+i*.08,'pop',.4) for i in range(5)]
    return s+[(at(w)-.05,'pop',.55) for w in ('food','open','next')]
