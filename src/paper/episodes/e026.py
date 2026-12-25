"""026: the wood frog freezes solid and hops away in spring."""
from ..kit import *
from ..props import *
from .e003 import heartq,heart,thump,drop
EP={'voice':'af_heart','speed':1.10,'mood':'playful','seed':331}
SAY=[("This frog freezes solid every winter. In spring, it hops away.",.3),("It's the wood frog. In Alaska, it can stay frozen for up to eight months.",.2),
("No heartbeat. No breathing.",.35),("Ice inside a cell would wreck it. So the liver floods the body with sugar.",.2),
("That holds the water in the cells, and the ice stays outside.",.3),("In spring, it thaws from the inside out. First the heart. Then the brain. Then the legs.",.3),
("And its first stop, after eight months on ice? A pond, to find a date.",.35),("Which animal superpower is next? Tell me in the comments.",.45)]
CAP="This frog|*freezes solid|every winter|In spring|it|*hops away|It's the|*wood frog|In Alaska|it can stay|frozen for|up to|*eight months|*No heartbeat|*No breathing|Ice inside|a cell|would|*wreck it|So the liver|floods the body|*with sugar|That holds|the water|*in the cells|and the ice|*stays outside|In spring|it thaws from|*the inside out|First|*the heart|Then|*the brain|Then|*the legs|And its|*first stop|after eight months|on ice?|A pond|to find|*a date|Which animal|*superpower|is next?|Tell me|in the|*comments"
DARK={6}
WIPE={1:'#4C6A94',3:'#B34A6B',5:'#2B4C7E',6:'#2E7D5B',7:'#6E4A8C'}
G1,G2,G3='#A8703C','#8A5628','#E8CFA0'
BODY=[(0,-250),(90,-235),(165,-150),(225,-20),(250,120),(190,215),(80,245),(-80,245),(-190,215),(-250,120),(-225,-20),(-165,-150),(-90,-235)]
def limb(c,M,q,w,col,sd): put(c,stroke(spline(q,False,8),w),M,col,1.4,sd,24)
def foot(c,M,x,y,rot,s,col,sd): put(c,xf(np.array([(-18,-14),(20,-20),(92,-62),(100,-50),(52,-10),(122,-6),(122,8),(52,14),(96,52),(86,64),(18,22),(-18,14)],float)*s,1,rot=rot,to=(x,y)),M,col,1.3,sd,16)
def frog(c,x,y,s,k,ice=0.,look=(0,0),shut=False,mouth='smile',jump=0.,rot=0,sd=0,sq=0,open_=None,pal=None,legs=1.):
    """from the front, sitting; `ice` 0..1 turns it blue, `jump` stretches the legs, `open_` draws on the belly"""
    mix=lambda a,b: '#%02x%02x%02x'%tuple(int(lerp(int(a[i:i+2],16),int(b[i:i+2],16),round(ice*4)/4)) for i in (1,3,5)); g1,g2,g3=[mix(a,b) for a,b in zip(pal or (G1,G2,G3),('#8FC3E0','#6FA6CC','#DCEFF7'))]
    j=np.random.default_rng(k*3+sd); a=(1-ice)*.8; M=mat(x+j.normal(0,a),y+j.normal(0,a),s,rot,0,0,1+.10*sq,1-.12*sq); J=jump
    for sg in (-1,1):                             # back legs, then the arms
        limb(c,M,[(sg*150,140),(sg*lerp(330,250,J),lerp(60,300,J)),(sg*lerp(300,170,J),lerp(210,430,J)),(sg*lerp(230,260,J),lerp(255,600,J))],np.linspace(120,54,25),g2,3+sg+sd); foot(c,M,sg*lerp(250,270,J),lerp(262,620,J),0 if sg>0 else math.pi,1.15,g2,6+sg+sd)
    put(c,spline(BODY),M,g1,2,1+sd,30); put(c,spline([(0,-40),(120,0),(160,120),(110,215),(0,236),(-110,215),(-160,120),(-120,0)]),M,g3,.6,2+sd,28)
    if open_: open_(c,M)
    for sg in (-1,1): limb(c,M,[(sg*150,70),(sg*lerp(190,230,J),lerp(150,-60,J)),(sg*lerp(120,300,J),lerp(238,-190,J))],np.linspace(74,44,17),g1,9+sg+sd); foot(c,M,sg*lerp(116,310,J),lerp(250,-205,J),lerp(.3,-.9,J) if sg>0 else math.pi-lerp(.3,-.9,J),.72,g1,12+sg+sd)
    put(c,spline([(0,-300),(150,-290),(262,-215),(268,-130),(180,-62),(0,-40),(-180,-62),(-268,-130),(-262,-215),(-150,-290)]),M,g1,1.6,15+sd,28); put(c,spline([(0,-108),(170,-122),(238,-140),(176,-70),(0,-48),(-176,-70),(-238,-140),(-170,-122)]),M,g3,.4,16+sd,26)
    for sg in (-1,1): put(c,spline([(sg*96,-205),(sg*250,-215),(sg*300,-150),(sg*236,-120),(sg*150,-140)]),M,mix('#4A2E1B','#3E6F98'),.5,17+sg+sd,22); put(c,ell(sg*138,-276,86,82),M,g1,1.2,20+sg+sd,18); eye(c,M,sg*138,-282,60,look,shut,24+sg*3+sd,white=mix('#F8EEDC','#EAF6FB'))
    r=np.random.default_rng(3)
    for i in range(7): put(c,ell(r.uniform(-150,150),r.uniform(-250,-190) if i<4 else r.uniform(-150,-60)*0-215,r.uniform(8,16),r.uniform(7,13)),M,g2,.2,30+i,8)
    m={'smile':[(-120,-128),(0,-84),(120,-128)],'flat':[(-100,-112),(0,-108),(100,-112)],'o':None}[mouth]
    if m: put(c,stroke(spline(m,False),10),M,mix('#4A2E1B','#3E6F98'),.2,40+sd,20)
    else: put(c,ell(0,-104,30,26),M,'#4A2E1B',.3,41+sd,10)
    if ice>.6:
        for i,(a_,b_,w,h) in enumerate(((-210,-215,24,86),(-60,-48,20,70),(80,-46,24,100),(200,-120,18,64),(-150,220,20,70),(130,225,22,84))): put(c,np.array([(a_-w,b_),(a_+w,b_-4),(a_+2,b_+h)],float),M,'#DDF1FA',.9,50+i+sd,40)
        for i in range(5): put(c,star(r.uniform(-200,200),r.uniform(-240,200),r.uniform(12,22),4,.25),M,'#FFFFFF',.3,60+i,8)
    return M
def tree(c,x,y,s,snowy,sd):
    M=mat(x,y,s); put(c,np.array([(-26,0),(26,0),(22,-150),(-22,-150)],float),M,'#5E4030',1.2,sd,50)
    for i in range(3): w=190-i*48; h=-110-i*130; put(c,np.array([(-w,h),(0,h-220),(w,h)],float),M,'#2E6B4F' if not snowy else '#3E6A72',1.4,sd+i+1,46); (put(c,np.array([(-w*.62,h-85),(0,h-226),(w*.62,h-85),(w*.3,h-66),(0,h-96),(-w*.3,h-62)],float),M,'#F1F5F6',.8,sd+i+5,26) if snowy else None)
def winter(c,t,k,off=0):
    backdrop(c,'#6E93B8'); put(c,ell(540,1300,640,640),I,'#7D9FC1',1.2,3,80)
    for x,s,i in ((120,.95,1),(330,.7,2),(780,.75,3),(990,1.05,4)): tree(c,x,1290,s,True,i*9)
    ground(c,k,1270,[(0,'#B9CCDE',8),(230,'#E4ECF0',7)],12)
def spring(c,t,k):
    backdrop(c,'#8ECbd0'.replace('b','B')); sun(c,820,760,130,t,k,rays=14)
    for x,s,i in ((120,.95,1),(330,.7,2),(990,1.05,4)): tree(c,x,1290,s,False,i*9)
    ground(c,k,1270,[(0,'#7DB05A',8),(230,'#5F9A48',7)],12); r=np.random.default_rng(5)
    for i in range(12): x,y=r.uniform(20,1060),r.uniform(1560,1840); [put(c,ell(x+math.cos(a)*17,y+math.sin(a)*17,13,13),I,['#F7D3DC','#FFF6E4','#F4CB3D'][i%3],.6,i,7) for a in np.linspace(0,math.tau,5,endpoint=False)]; put(c,ell(x,y,9,9),I,'#E9A93A',.5,i,6)
def hook(c,t,k):
    f=at('freezes')-.05; sg=at('spring')-.05; h=at('hops')-.05
    if t<sg:
        cam(c,1.0+.06*sm(t,0,sg),540,1300); winter(c,t,k); ic=sm(t,f,f+.35); frog(c,540,1430,1.1,k if ic<1 else 5,ic,look=(0,-.6) if ic<.5 else (.2,.1),mouth='o' if ic<1 and t>f-.2 else 'flat' if ic>0 else 'smile'); snow(c,t,5,34,170,(6,15))
    else:
        v=sm(t,sg,sg+.18); spring(c,t,k); u=max(0,t-h); q=clamp(u/.62); x=540+760*max(0,u-.0)*1.0; y=1430-520*math.sin(math.pi*min(1,q)) ; J=math.sin(math.pi*clamp(q*1.1)) if u>0 else 0
        frog(c,min(x,1600),y,1.1,k,max(0,1-(t-sg)/.45),look=(.6,-.2),mouth='smile',jump=J,sq=1.1*sm(t,h-.22,h-.03)*(u<=0),rot=.12*J)
        if t<sg+.2: page(c,(t-sg)/.2*1.0,'#E4ECF0')
def page(c,v,col):
    x0=-1300*v; e=torn(np.linspace(-80,H+80,12)[:,None]*[1,0],7,9); L=np.stack([x0-90+e[:,1]*1.3,e[:,0]],1); piece(c,path(np.vstack([L,[(x0+W+200,2000),(x0+W+200,-80)]])),col,2.5,edge=False)
MON=['OCT','NOV','DEC','JAN','FEB','MAR','APR','MAY']
def months(c,t,k):
    """a tear-off calendar runs through the winter"""
    u=t-sp(1); cam(c,1.04,540,1200); e=at('eight')-.75; winter(c,t,k); frog(c,335,1500,.88,3,1.,look=(.6,-.2),mouth='flat'); 
    for i in range(6): put(c,ell(335+(i-2.5)*90,1735+8*math.sin(i*2),84,34),I,'#F1F5F6',1.2,i+3,26)
    g=pop((t-at('Alaska')+.1)/.25)
    if t>at('Alaska')-.1:
        M=mat(815,960,g*.95,.03); put(c,np.array([(-170,-180),(168,-186),(174,190),(-166,186)],float),M,'#FFF6E4',2,3,60); put(c,np.array([(-170,-180),(168,-186),(170,-110),(-170,-104)],float),M,'#D9483B',.5,4,60); n=int(clamp((t-e)/1.15)*7.99) if t>e else 0
        c.save(); c.concat(M); text(c,MON[n],0,96,150,'#3A2A3A',k,n+2); c.restore()
        for i in range(1,n+1):
            s=e+i*1.15/8; f=t-s
            if 0<=f<.6: A=mat(815-560*f*(1 if i%2 else .6),960+900*f*f-160*f,1,-2.4*f); put(c,np.array([(-168,-100),(168,-104),(174,186),(-166,182)],float),A,'#FFF6E4',1.6,i,60); c.save(); c.concat(A); text(c,MON[i-1],0,96,150,'#3A2A3A',k,i+1); c.restore()
    snow(c,t,9,34,170,(6,15))
def nothing(c,t,k):
    u=t-sp(2); b=at('breathing')-.15; cam(c,1.36+.05*u,540,1255); winter(c,3,k); frog(c,540,1430,1.1,4,1.,look=(.1,.1),mouth='flat'); 
    g=pop((t-sp(2))/.25); heart(c,540,1500,82*g+.1,0,3,col='#7FA3BF',dead=1.,sd=80) if t<99 else None
    if t>b:                                           # a mirror held to the nose stays clear
        g=pop((t-b)/.25); M=mat(720,1250,g*.9,.3); put(c,stroke(np.array([(0,120),(60,330)],float),40),M,'#8E5A3A',1.8,3,30); put(c,ell(0,0,140,140),M,'#E9C46A',1.8,4,24); put(c,ell(0,0,114,114),M,'#CFE8F4',.4,5,22); put(c,stroke(np.array([(-60,10),(10,-62)],float),18),M,'#FFFFFF',.2,6,20); put(c,stroke(np.array([(-36,46),(46,-38)],float),10),M,'#FFFFFF',.2,7,20)
    snow(c,t,9,16,110,(5,11))
HEX=[(0,0)]+[(math.cos(i*math.pi/3+.5)*1.,math.sin(i*math.pi/3+.5)*1.) for i in range(6)]
def cell(c,x,y,r,k,sd,full=1.,look=(0,0),sugar=0.,shut=False,mouth='smile',cr=0.,col='#F2A6B4'):
    j=np.random.default_rng(k*3+sd); M=mat(x+j.normal(0,.7),y,1); q=spline([(math.cos(a)*r*(1+.05*math.sin(a*3+sd)),math.sin(a)*r*(1+.05*math.cos(a*2+sd))) for a in np.linspace(0,math.tau,10,endpoint=False)]); put(c,q,M,'#D9738A',1.6,sd,24); put(c,q*.86,M,col,.4,sd+1,24); put(c,q*.70*[1,1],M,'#9FD0EA',.3,sd+2,24)
    rs=np.random.default_rng(sd+5)
    if sugar>0:
        for i in range(9): a,d=rs.uniform(0,6.28),rs.uniform(.38,.66)*r; s=r*.10*pop(sugar*2-i*.1); put(c,xf(np.array([(-1,-1),(1,-1),(1,1),(-1,1)],float)*max(s,.1),1,rot=rs.uniform(0,1.5),to=(math.cos(a)*d,math.sin(a)*d)),M,'#FFFFFF',.8,sd+i+9,10)
    face(c,M,r*.72,look,shut,mouth,sd=sd+20,size=.19)
def cells(c,t,k):
    u=t-sp(3); w=at('wreck')-.05; lv=at('liver')-.15; su=at('sugar')-.1; backdrop(c,'#8E2F5B')
    if t<lv:                                          # ice grows spikes inside one cell and it bursts
        cam(c,1.0+.05*u,540,1130); put(c,ell(540,1130,620,620),I,'#A63E68',1.2,3,80); g=sm(t,sp(3)+.2,w)
        if t<w: cell(c,540,1130,360*(1+.05*g),k,3,look=(0,.2),mouth='flat' if g<.4 else 'o')
        else:
            f=t-w
            for i in range(8): a=i*math.pi/4+.2; d=60+900*min(f,.35)+120*f; put(c,xf(np.array([(-120,-70),(40,-130),(140,20),(10,120),(-110,60)],float),1,rot=a*2+f*2,to=(540+math.cos(a)*d*.7,1130+math.sin(a)*d*.7)),I,['#D9738A','#F2A6B4','#9FD0EA'][i%3],1.6,i,30)
        gg=.95*g+.25*pop((t-w)/.15)*(t>w); q=star(540,1130,330*gg+1,9,.45); put(c,q,I,'#DDF1FA',1.6,7,40); put(c,star(540,1130,220*gg+1,9,.45),I,'#FFFFFF',.5,8,40)
    else:
        v=t-lv; cam(c,1.0,540,960); put(c,ell(540,1130,620,620),I,'#A63E68',1.2,3,80); g=pop(v/.3); M=mat(400,1040,1.25*g,-.08+.03*math.sin(t*8)); L=spline([(-250,-60),(-150,-150),(40,-160),(230,-100),(280,-20),(190,60),(40,70),(-60,150),(-190,130),(-260,40)]); 
        if t>su-.6:                                   # the flood of sugar
            r=np.random.default_rng(6); n=int(clamp((t-su+.6)/.9)*75)
            for i in range(n): s0=su-.6+i*.012; f=t-s0; x0=520+f*r.uniform(-120,560); y0=1130+r.uniform(-60,60)-r.uniform(100,420)*f+900*f*f; X,Y=x0,min(y0,1850-r.uniform(0,1)*420*clamp((t-su+.3)/.9)); q=r.uniform(24,44); put(c,xf(np.array([(-1,-1),(1,-1),(1,1),(-1,1)],float)*q,1,rot=r.uniform(0,3)+min(f,.6)*4,to=(X%1120-20,Y)),I,['#FFFFFF','#FFF6E4','#F4E6EC'][i%3],1.1,i,22)
        put(c,L,M,'#8A3A2C',2,1,34); put(c,L*.84+[-6,-6],M,'#A54B39',.4,2,34); face(c,M_(M,-20,-30),190,(.7,.6),mouth='grin',size=.18); tag(c,'LIVER',t,lv+.15,sp(4),760,790,(560,960),'#FFD23F','#6B2417',k,4,84)
def M_(M,x,y): A=skia.Matrix(); A.preConcat(M); A.preTranslate(x,y); return A
def safe(c,t,k):
    """sweet cells sit warm, the ice stays between them"""
    u=t-sp(4); ic=at('ice',1)-.1; cam(c,1.0+.04*u/3,540,900); backdrop(c,'#8E2F5B'); put(c,ell(540,1130,640,640),I,'#A63E68',1.2,3,80); g=sm(t,ic,ic+.6); P=[(540,1130)]+[(540+math.cos(i*math.pi/3+.5)*350,1130+math.sin(i*math.pi/3+.5)*350) for i in range(6)]
    if g>0:
        for i in range(6):
            a=i*math.pi/3+.5+math.pi/6
            for d,s in ((215,96),(470,170)): X,Y=540+math.cos(a)*d,1130+math.sin(a)*d; q=star(X,Y,s*pop((t-ic-i*.05)/.3)+1,6,.42); put(c,q,I,'#BFE3F4',1.2,i+int(d),30); put(c,(q-[X,Y])*.6+[X,Y],I,'#FFFFFF',.4,i,24)
    for i,(x,y) in enumerate(P): cell(c,x,y,165,k,i*9+3,sugar=1.,look=(.5*math.sin(t*2+i),.1 if t<ic else -.1),shut=(k+i*7)%41<2,mouth='smile' if t<ic+.3 else 'grin')
def thaw(c,t,k):
    """a flap over the chest; what wakes up lights up"""
    u=t-sp(5); h,b,l=at('heart')-.1,at('brain')-.1,at('legs')-.1; cam(c,1.0+.05*u/5,540,1180); backdrop(c,'#3E6FA0'); put(c,ell(540,1160,620,620),I,'#4C7FB2',1.2,3,80); w=sm(t,sp(5)+.8,l+.5)
    for i in range(16): a=i*math.pi/8+t*.12; q=.5+.5*math.sin(t*5+i); put(c,np.array([(540+math.cos(a-.05)*470,1160+math.sin(a-.05)*470),(540+math.cos(a)*(540+30*q),1160+math.sin(a)*(540+30*q)),(540+math.cos(a+.05)*470,1160+math.sin(a+.05)*470)]),I,'#FFD23F',.8,i,40) if w>i/16 else None
    lv=[t>h,t>b,t>l]; ice=1-.35*sm(t,h,h+.3)-.3*sm(t,b,b+.3)-.35*sm(t,l,l+.3)
    def opened(c,M): put(c,ell(0,95,132,122),M,'#3A1420',.2,70,20); c.save(); P_=path(ell(0,95,132,122)); P_.transform(M); c.clipPath(P_,True); c.concat(M); heart(c,0,105,78*(1.12 if t>h else 1),t if t>h else 0,k,col='#D9483B' if t>h else '#7FA3BF',dead=0. if t>h else 1.,sd=90); c.restore()
    st=math.sin((t-l)*16) if t>l else 0; M=frog(c,540+0*st,1230-26*abs(st),1.25,k if t>h else 5,ice,look=(.6*math.sin(t*5),-.2) if t>b else (.1,.1),shut=not t>b,mouth='smile' if t>b else 'flat',open_=opened,sq=.6*st,jump=.14*(st>0)*abs(st))
    if t>b-.0: g=pop((t-b)/.25); A=M_(M,0,-330); A.preScale(g,g); [put(c,ell(sg*46,q,52,40),A,['#F2A6B4','#E58A9C'][(i+(sg>0))%2],1.1,75+i,14) for i,q in enumerate((0,-44)) for sg in (-1,1)]; put(c,stroke(np.array([(0,-84),(0,34)],float),9),A,'#C9657A',.3,79,20)
    for i,(tt,n) in enumerate(((h,'1'),(b,'2'),(l,'3'))):
        if t>tt: g=pop((t-tt)/.22); X,Y=((250,1300),(790,830),(860,1560))[i]; put(c,ell(X,Y,64*g,64*g),I,'#D9483B',1.6,i+3,16); text(c,n,X,Y+31*g,90*g+1,'#FFF6E4',k,i+2)
def pond(c,t,k):
    u=t-sp(6); d=at('date')-.1; pp=at('pond')-.1; backdrop(c,'#F0B45C' if t>pp-9 else '#8ECBD0'); sun(c,540,860,190,t,k,rays=18,cols=('#E8703A','#F2A33A','#FFC94A')); ground(c,k,1090,[(0,'#4E8A5A',8)],15); x=np.linspace(-240,1320,50)
    for i,(y,col) in enumerate(((1190,'#3B8E9E'),(1330,'#3286A0'),(1500,'#2B7894'))): q=np.stack([x,y+9*np.sin(x/60+t*2+i)],1); piece(c,path(np.vstack([q-[0,7],[(1320,2300),(-240,2300)]])),'#E9F2EE',1.,edge=False); piece(c,path(np.vstack([q,[(1320,2300),(-240,2300)]])),col,.2,edge=False)
    def pad(x,y,r,sd): put(c,np.array([(x,y)]+[(x+math.cos(a)*r,y+math.sin(a)*r*.36) for a in np.linspace(.35,6.0,24)]),I,'#5FAE55',1.6,sd,30); put(c,np.array([(x,y)]+[(x+math.cos(a)*r*.8,y+math.sin(a)*r*.28) for a in np.linspace(.45,5.9,20)]),I,'#74C168',.3,sd+1,30)
    pad(270,1620,250,3); pad(815,1610,250,5); pad(540,1800,130,7)
    for q in (60,1010): [put(c,stroke(spline([(q+i*26,1330),(q+i*30-10,1100),(q+i*34+12*math.sin(t*2+i),900-i*40)],False),9),I,'#4E7A3A',.8,i,40) or put(c,ell(q+i*34+12*math.sin(t*2+i),880-i*40,16,58),I,'#7A4A2A',1.,i+4,14) for i in range(3)]
    land=sm(t,sp(6)+.15,sp(6)+.75); X=lerp(-260,270,land); Y=1490-420*math.sin(math.pi*land); J=math.sin(math.pi*land); frog(c,X,Y,.74,k,0,look=(.8,0),jump=J,rot=.25*J*(1-land),sq=.8*math.exp(-max(0,t-sp(6)-.75)*8)*(land>=1),mouth='smile')
    if land>=1 and t>sp(6)+1.0: g=pop((t-sp(6)-1.)/.25); q=np.array([(-46,-28),(0,0),(-46,28)],float); [put(c,q*[sg*g,g]+[270,1470],I,'#D9483B',1.1,i,20) for i,sg in enumerate((1,-1))]; put(c,ell(270,1470,15*g,15*g),I,'#8E1F2A',.8,5,8)
    if t>pp:
        g=pop((t-pp)/.35); frog(c,815,1480+(1-g)*420,.74,k,0,look=(-.8,0),shut=t>d+.2 and int((t-d)*3)%3==0,sd=100,pal=('#C98A4E','#A86C34','#F3DDB4')); put(c,xf(np.array([(-30,-18),(0,0),(-30,18),(30,18),(0,0),(30,-18)],float)*1.5,1,to=(815,1268+(1-g)*420)),I,'#E58AA8',1.2,9,20)
        if t>d:
            for i in range(5): f=(t-d)*.8-i*.16; (heart(c,540+60*math.sin(f*6+i*2),1330-420*f,(26+34*min(f*2,1)),t,k,face=False,sd=60+i*7) if f>0 else None)
def ask(c,t,k):
    u=t-sp(7); left=clock.dur-t; up=sm(left,0,.3); backdrop(c,'#6E4A8C'); put(c,ell(540,1130,620,620),I,'#7D589C',1.2,3,80); put(c,ell(540,1130,430,430),I,'#8E69AC',1.1,4,70); fl=.5+.5*math.sin(t*9); y=1240+26*math.sin(u*3)
    put(c,spline([(-150,-160),(150,-160),(330+20*fl,240),(200,330-20*fl),(60,300+24*fl),(-60,330-18*fl),(-210,300+20*fl),(-330-18*fl,240)])+[540,y],I,'#D9483B',2,5,40); frog(c,540,y,1.05,k,0,look=(.5*math.sin(u*3),-.4),shut=1.5<u<1.6,mouth='smile',open_=lambda c,M:(put(c,ell(0,90,92,84),M,'#FFD23F',.8,71,18),put(c,flake_star(0,90,60),M,'#6E4A8C',.5,72,14)))
    for i,(w,x,y2,col) in enumerate((('animal',150,850,'#FFD23F'),('superpower',930,850,'#7FC4E8'),('next',540,700,'#FFF6E4'))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; text(c,'?',x,y2+70*g+12*math.sin(t*4+i),230*g+1,col,k,i+3)
def flake_star(x,y,r): return star(x,y,r,5,.45)
SHOTS=[hook,months,nothing,cells,safe,thaw,pond,ask]
def SOUND():
    f=at('freezes'); h_=at('hops'); e=at('eight')-.75; b=1/1.7
    h=[(0,'wind',.45),(f-.05,'ice',.8),(at('spring')-.2,'paper',.8),(h_-.05,'swish',.6),(h_+.5,'thud',.5),(sp(1),'wind',.4)]+[(e+i*1.15/8,'paper',.45) for i in range(1,8)]
    h+=[(sp(2),'thud',.5),(at('breathing')-.15,'pop',.4),(sp(3)+.3,'ice',.6),(at('wreck')-.05,'crash',.55),(at('liver')-.15,'pop',.6),(at('sugar')-.6,'sugar',.8),(at('ice',1)-.05,'ice',.45)]
    h+=[(at('heart')-.1+i*b,'heart',.9) for i in range(5)]+[(at('brain')-.1,'ding',.35),(at('legs')-.1,'squish',.5),(sp(6)+.75,'thud',.5),(sp(6)+.2,'frogs',.4),(at('pond')-.1,'pop',.5),(at('date'),'frogs',.4)]
    return h+[(at(w)-.05,'pop',.55) for w in ('animal','superpower','next')]
