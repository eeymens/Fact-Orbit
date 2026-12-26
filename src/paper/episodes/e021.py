"""021: the kilogram that lost weight."""
from ..kit import *
from ..props import *
EP={'voice': 'af_bella', 'speed': 1.08, 'mood': 'curious', 'seed': 521}
SAY=[('The kilogram lost weight. Seriously.', 0.28), ('For over a century, one lump of metal near Paris decided what a kilogram is.', 0.28), ('Only three people had keys to its vault.', 0.28), ('Then scientists weighed it against its copies. It was about 50 micrograms lighter.', 0.28), ("Here's the problem. By definition, it could never be wrong. So on paper, everything else in the universe got heavier.", 0.28), ('In 2019, it retired. Now a constant of nature does the job. And nobody can drop that.', 0.28), ('What should we weigh next? Tell me in the comments.', 0.45)]
CAP="The kilogram|*lost weight|Seriously|For over|*a century|one lump of|*metal|near Paris|decided|*what a kilogram is|Only|*three people|had keys|*to its vault|Then scientists|weighed it|against|*its copies|It was about|*50 micrograms|*lighter|Here's|*the problem|By definition|it could|*never be wrong|So on paper|*everything else|*in the universe|*got heavier|In 2019|it|*retired|Now|*a constant|*of nature|does the job|And nobody|*can drop that|What should|*we weigh next?|Tell me|in the|*comments"
DARK={0,3,5}
WIPE={1:'#3F2A6B',2:'#3A3444',3:'#BFE3EE',4:'#20264A',5:'#8FCBE8',6:'#2E6F6A'}
from .e020 import person
from .e005 import fluff
GR='#B9C0C8'
def kilo(c,x,y,s,k,look=(0,0),shut=False,mouth='smile',sd=0,band=False,rot=0,squash=1.):
    """the metal kilogram: a plain shiny cylinder with a face"""
    j=np.random.default_rng(k+sd); M=mat(x+j.normal(0,.6),y+j.normal(0,.6),s,rot); w=120*squash
    put(c,np.vstack([np.stack([np.linspace(-w,w,14),130+26*np.sin(np.linspace(0,math.pi,14))],1),np.stack([np.linspace(w,-w,14),-130+26*np.sin(np.linspace(0,math.pi,14))*0],1)]),M,GR,2.4,sd,40); put(c,np.array([(-w+16,-110),(-w+52,-108),(-w+50,138),(-w+16,132)],float),M,'#E3E7EB',.3,sd+1,50); put(c,np.array([(w-36,-108),(w-2,-110),(w-2,130),(w-34,140)],float),M,'#8F98A3',.3,sd+2,50); put(c,ell(0,-130,w,28),M,'#DCE1E6',.8,sd+3,18); face(c,M,190*squash,look,shut,mouth,sd=sd+20)
    if band: put(c,np.array([(-w-4,-98),(w+4,-98),(w+4,-62),(-w-4,-62)],float),M,'#D9483B',1,sd+9,40)
def jar(c,x,y,s,sd=0): M=mat(x,y,s); put(c,stroke(spline([(-190,200),(-190,-60),(-120,-220),(0,-262),(120,-220),(190,-60),(190,200)],False),15),M,'#D7ECF2',1,sd,30); put(c,ell(0,-292,28,28),M,'#D7ECF2',1,sd+1,9); put(c,stroke(np.array([(-130,-60),(-126,90)],float),14),M,'#FFFFFF',.3,sd+2,30); put(c,np.array([(-240,196),(240,192),(250,240),(-250,244)],float),M,'#8E5B34',2,sd+3,50)
def hook(c,t,k):
    l=at('lost')-.1; s=at('Seriously')-.1; backdrop(c,'#BFE3EE'); put(c,ell(540,1180,640,640),I,'#D3EDF4',1.1,3,80); ground(c,k,1700,[(0,'#D9A05B',7)],9); y=1500; put(c,np.array([(210,y),(870,y-6),(920,1720),(160,1724)],float),I,'#2E9C8F',2.4,4,90); put(c,np.array([(170,y-40),(910,y-46),(916,y+20),(166,y+24)],float),I,'#3B4754',2,5,90); put(c,ell(540,1612,150,84),I,'#FFF6E4',1,6,22); a=-.0-.9*sm(t,l,l+.5)+.03*math.sin(t*9); [put(c,stroke(np.array([(540+math.sin(q)*118,1660-math.cos(q)*118),(540+math.sin(q)*98,1660-math.cos(q)*98)]),7),I,'#3A2A3A',.1,10+i,30) for i,q in enumerate(np.linspace(-1.1,1.1,9))]; put(c,stroke(np.array([(540,1660),(540+math.sin(a)*106,1660-math.cos(a)*106)]),11),I,'#D9483B',.8,20,30)
    b=abs(math.sin(t*5))*(26 if t<s else 0); kilo(c,540,1310-b,1.12,k,(0,-.2) if t<l else (0,.8),False,'smile' if t<l else 'o' if t<s else 'flat',60,True,.03*math.sin(t*5),lerp(1,.93,sm(t,l,l+.4)))
def lump(c,t,k):
    d=at('decided')-.1; g=pop(clamp((t-sp(1))/.35)); backdrop(c,'#3F2A6B'); put(c,ell(540,1180,640,640),I,'#4F3A7B',1.1,3,80); [put(c,stroke(np.array([(540+math.cos(a)*520,1180+math.sin(a)*520),(540+math.cos(a)*640,1180+math.sin(a)*640)]),20),I,'#FFD23F',.7,30+i,40) for i,a in enumerate(np.linspace(0,math.tau,14,endpoint=False)+t*.1)] if t>d else None
    kilo(c,540,1340,1.05*g+.01,k,(.4*math.sin(t*2),-.1),1.2<t-sp(1)<1.3,'grin' if t>d else 'smile',60); jar(c,540,1310,1.25*g+.01,90)
    if t>d: q=pop((t-d)/.25); M=mat(540,1158,q,.03*math.sin(t*4)); put(c,np.array([(-84,30),(-100,-60),(-46,-14),(0,-86),(46,-14),(100,-60),(84,30)],float),M,'#FFD23F',1.8,120,30); M=mat(540,1720,q); put(c,np.array([(-250,-66),(246,-70),(252,64),(-248,68)],float),M,'#FFD23F',1.8,130,60); c.save(); c.concat(M); text(c,'= 1 KG',0,38,112,'#6B2417',k,5); c.restore()
def key(c,x,y,s,rot,col,sd): M=mat(x,y,s,rot); put(c,stroke(np.array([(0,20),(0,230)],float),30),M,col,1.6,sd,40); [put(c,stroke(np.array([(0,yy),(62,yy)],float),28),M,col,.8,sd+1+i,30) for i,yy in enumerate((160,214))]; P=path(snip(ell(0,-30,74,74),sd+3,14)); P.addPath(path(snip(ell(0,-30,34,34),sd+4,10))); P.setFillType(skia.PathFillType.kEvenOdd); P.transform(M); piece(c,P,col,1.6)
def vault(c,t,k):
    a=at('three')-.1; backdrop(c,'#3A3444'); [put(c,np.array([(x,y),(x+300,y),(x+300,y+130),(x,y+130)],float),I,'#443D50',.6,int(x+y),70) for y in range(560,1900,150) for x in range(-160+(y//150%2)*150,1100,316)]; put(c,ell(540,1180,370,370),I,'#7D8791',2.6,4,40); put(c,ell(540,1180,310,310),I,'#9AA3AD',1.2,5,40); [put(c,ell(540+math.cos(i*math.tau/12)*340,1180+math.sin(i*math.tau/12)*340,18,18),I,'#5F6873',.6,20+i,8) for i in range(12)]; r=t*1.2*(t>at('vault')-.2); [put(c,stroke(np.array([(540,1180),(540+math.cos(r+i*math.tau/3)*190,1180+math.sin(r+i*math.tau/3)*190)]),30),I,'#5F6873',1.4,40+i,40) for i in range(3)]; put(c,ell(540,1180,70,70),I,'#C3CAD1',1.4,45,14)
    for i in range(3):
        t0=a+i*.16
        if t>t0: g=pop((t-t0)/.25); key(c,250+i*290,1600+12*math.sin(t*5+i),.95*g,.25*math.sin(t*4+i),('#FFD23F','#F2A93A','#E9C46A')[i],60+i*8)
def copies(c,t,k):
    b=at('against')-.1; f=at('50')-.15; l=at('lighter')-.1; backdrop(c,'#BFE3EE'); put(c,ell(540,1180,640,640),I,'#D3EDF4',1.1,3,80); ang=.0+.10*sm(t,l-.8,l+.1)+.012*math.sin(t*4); P=np.array([540,980]); put(c,np.array([(500,970),(580,970),(610,1700),(470,1700)],float),I,'#C9A24A',2,4,60); put(c,np.array([(330,1690),(750,1690),(790,1760),(290,1760)],float),I,'#A8843A',2,5,60); A=[P+np.array([sg*350*math.cos(ang),sg*350*math.sin(ang)]) for sg in (-1,1)]; put(c,stroke(np.array(A),34),I,'#E9C46A',2,6,60); put(c,ell(*P,44,44),I,'#D9483B',1.4,7,12)
    for i,a in enumerate(A):
        q=a+[0,430]; [put(c,stroke(np.array([a,q+[sg*150,0]]),8),I,'#8E6B3F',.6,10+i*2+sg,60) for sg in (-1,1)]; put(c,spline([(q[0]-175,q[1]-6),(q[0]+175,q[1]-6),(q[0]+110,q[1]+62),(q[0]-110,q[1]+62)],n=6),I,'#C9A24A',1.8,16+i,40)
        if i==0 or t>b: g=1 if i==0 else pop((t-b)/.25); kilo(c,q[0],q[1]-105,.72*g+.01,k,(.7,.2) if i==0 else (-.7,-.2),False,'o' if i==0 and t>l else 'smile',60+i*40)
    if t>b: q=A[1]+[0,430]; text(c,'COPY',q[0],q[1]-22,58,'#6B2417',k,4)
    if t>f: g=pop((t-f)/.25); M=mat(250,820,g,-.05); put(c,np.array([(-190,-70),(186,-74),(192,68),(-188,72)],float),M,'#D9483B',1.8,130,60); c.save(); c.concat(M); text(c,'-50 µg' if False else '50 µG',0,38,100,'#FFF6E4',k,5); c.restore()
def paperwork(c,t,k):
    w=at('wrong')-.25; e=at('everything')-.2; h=at('heavier')-.2; u=t-sp(4); backdrop(c,'#20264A'); put(c,spline([(-100,300),(400,120),(900,420),(1200,900),(800,1300),(200,1000)]),I,'#2A3160',1.,8,90); stars(c,k,12,28,1850)
    if t<e:
        kilo(c,540,1300,1.25,k,(0,-.3),1.3<u<1.4,'flat' if t<w else 'grin',60); M=mat(540,1660,1,-.02); put(c,np.array([(-330,-70),(326,-74),(332,68),(-328,72)],float),M,'#FFF6E4',1.8,120,60); c.save(); c.concat(M); text(c,'I = 1 KG',0,38,112,'#3A2A3A',k,5); c.restore()
        if t>w: g=pop((t-w)/.25); put(c,stroke(np.array([(330,1010),(420,1100),(620,860)],float),44),mat(540*(1-g)+220*g,0,1) if False else mat(330*(1-g)+40,-60+980*(1-g),g),'#57B85A',1.8,125,30)
    else:
        d=sm(t,h,h+.5); kilo(c,540,900-30*d,.62,k,(0,.6),False,'grin',60); it=[(210,1200,lambda x,y:globe(c,x,y,130,t*10,.3,20,k,step=16)),(540,1330,lambda x,y:(put(c,xf(ell(0,0,215,44),1,rot=-.2,to=(x,y)),I,'#D9B27A',1,70,20),put(c,ell(x,y,118,118),I,'#E3B778',1.8,71,18),face(c,mat(x,y,1),118,(0,-.5),False,'sad' if t>h else 'smile',sd=72))),(870,1200,lambda x,y:sun(c,x,y,120,t,k,(0,-.4),rays=12,mouth='sad' if t>h else 'smile')),(240,1540,lambda x,y:fluff(c,x,y,300,k,(0,-.5),False,'sad' if t>h else 'smile',sd=140)),(850,1560,lambda x,y:person(c,x,y-60,.42,k,(0,-.5),False,'o' if t>h else 'smile'))]
        for i,(x,y,f) in enumerate(it):
            t0=e+i*.12
            if t>t0:
                g=1; Y=y+(1-sm(t,t0,t0+.3))*900+110*d+8*math.sin(t*22+i)*d*(1-sm(t,h+.4,h+.8)); f(x,Y); (put(c,np.array([(-20,-50),(20,-50),(20,0),(46,0),(0,56),(-46,0),(-20,0)],float),mat(x+(130 if x<700 else -150),Y-70,1.),'#D9483B',1.2,150+i,30) if t>h else None)
def beach(c,t,k):
    y=at('2019')-.1; r=at('retired')-.2; n=at('constant')-.35; d=at('drop')-.15; u=t-sp(5)
    if t<at('Now')-.1:
        backdrop(c,'#8FCBE8'); sun(c,850,760,120,t,k,(-.3,.3),rays=14); put(c,np.array([(-200,1290),(1300,1280),(1300,1520),(-200,1520)],float),I,'#3E8FC4',1.2,4,80); ground(c,k,1480,[(0,'#F2D9A0',8),(180,'#E3C27F',7)],14); g=sm(t,r,r+.4); M=mat(430,1560,1,-.0); put(c,np.array([(-250,90),(250,20),(262,60),(-240,140)],float),M,'#D9483B',2,20,50); put(c,np.array([(-250,110),(-330,-170),(-290,-184),(-206,90)],float),M,'#D9483B',2,21,50); [put(c,stroke(np.array(q,float),18),M,'#8E5B34',1,22+i,30) for i,q in enumerate((((-180,120),(-210,230)),((180,60),(220,230))))]; kilo(c,lerp(-300,400,g),1500-abs(math.sin(g*9))*60,.95,k,(.3,-.3),t>r+.6 and False,'grin',60,False,-.22*g)
        if g>.9: M=mat(400,1470,.95,-.22); [put(c,ell(sg*56,-6,48,38),M,'#1D1A20',1,90+sg,12) for sg in (-1,1)]; put(c,stroke(np.array([(-14,-10),(14,-10)],float),12),M,'#1D1A20',.6,93,20)
        q=pop((t-y)/.25) if t>y else 0
        if q>.05: M=mat(790,1130,q*.9,.05); put(c,np.array([(-190,-130),(186,-136),(194,126),(-186,130)],float),M,'#FFF6E4',2.2,30,60); put(c,np.array([(-190,-130),(186,-136),(188,-76),(-188,-72)],float),M,'#D9483B',.5,31,60); c.save(); c.concat(M); text(c,'2019',0,80,130,'#3A2A3A',k,5); c.restore()
    else:
        backdrop(c,'#8FCBE8'); put(c,ell(540,1180,640,640),I,'#A5D6EC',1.1,3,80); g=pop((t-n)/.3) if t>n else .01; a=t*.8; [put(c,stroke(np.array([(540+math.cos(a+i*math.tau/12)*350,1210+math.sin(a+i*math.tau/12)*350),(540+math.cos(a+i*math.tau/12)*430,1210+math.sin(a+i*math.tau/12)*430)]),26),I,'#FFD23F',1,40+i,40) for i in range(12)]; M=mat(540,1210,g*1.); put(c,ell(0,0,310,310),M,'#2B3A67',2.4,60,40); put(c,ell(0,0,270,270),M,'#3E4C8C',.6,61,40); c.save(); c.concat(M); text(c,'h',-0,40,360,'#FFF6E4',k,5) ; c.restore(); face(c,mat(540,1350,g),200,(0,-.3),False,'grin',sd=70,ink='#FFF6E4'); 
        if t>d: q=sm(t,d,d+.35); hx=lerp(1300,860,q); put(c,spline([(hx+40,1520),(hx-60,1470),(hx-90,1500),(hx-10,1560),(hx-60,1600),(hx+20,1640),(hx+400,1700),(hx+400,1520)],n=6),I,'#D79A72',2,80,30); tag(c,'NOPE!',t,d+.4,sp(6),300,1700,(400,1520),'#D9483B','#FFF6E4',k,-5,110)
def ask(c,t,k):
    u=t-sp(6); up=sm(clock.dur-t,0,.3); backdrop(c,'#2E6F6A'); put(c,ell(540,1180,620,620),I,'#3A807A',1.1,3,80); kilo(c,540,1300,1.05,k,(.5*math.sin(u*3),-.4),1.2<u<1.3,'smile',60)
    def f1(c,x,y,g): fluff(c,x,y,300*g,k,(.3,.3),sd=140)
    def f2(c,x,y,g): moon(c,x,y,110*g,31); face(c,mat(x,y,1),110*g,(-.3,.3),False,'smile',sd=33)
    def f3(c,x,y,g): globe(c,x,y,130*g,t*10,.3,20,k,step=16)
    for i,(w,x,y,f) in enumerate((('should',220,890,f1),('weigh',860,890,f2),('next',850,1650,f3))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; (f(c,x,y+14*math.sin(t*2.4+i*2),g) if g>.05 else None)
SHOTS=[hook,lump,vault,copies,paperwork,beach,ask]
def SOUND():
    a=at('three')-.1; e=at('everything')-.2; h=at('heavier')-.2; n=at('constant')-.35
    return [(.1,'clunk',.6),(at('lost')-.1,'creak',.6),(sp(1)+.1,'glass',.5),(at('decided')-.1,'ding',.4)]+[(a+i*.16,'key',.6) for i in range(3)]+[(at('vault')-.2,'clunk',.7),(at('against')-.1,'clunk',.6),(at('50')-.15,'stamp',.6),(at('lighter')-.8,'creak',.5),(at('wrong')-.25,'ding',.4)]+[(e+i*.12,'pop',.4) for i in range(5)]+[(h,'thud',.8),(at('2019')-.1,'stamp',.5),(at('retired')-.2,'boom' if False else 'squish',.4),(sp(5)+.1,'sea',.4),(n,'pop',.6),(at('drop')-.15,'swish',.6),(at('drop')+.25,'stamp',.6)]+[(at(w)-.05,'pop',.55) for w in ('should','next')]
