"""015: Voyager 1, one light-day away."""
from ..kit import *
from ..props import *
EP={'voice': 'af_heart', 'speed': 1.1, 'mood': 'wonder', 'seed': 515}
SAY=[('Text this spacecraft today, and the answer comes back in two days.', 0.28), ("It's Voyager 1. It left Earth in 1977, and it never stopped.", 0.28), ("It's flying away at about 61,000 kilometers an hour.", 0.28), ('Its signal travels at the speed of light. Nothing is faster. And it still needs 24 hours to get here.', 0.28), ("In November 2026, it passed one full light-day from Earth. That's about 26 billion kilometers.", 0.28), ('So say hi on Monday. It says hi back on Wednesday.', 0.28), ('What would you ask it? Tell me in the comments.', 0.45)]
CAP="Text|*this spacecraft|today|and the answer|comes back|*in two days|It's|*Voyager 1|It left Earth|*in 1977|and it|*never stopped|It's flying away|at about|*61,000 kilometers|an hour|Its signal|travels at|*the speed of light|Nothing|*is faster|And it still|needs|*24 hours|to get here|In November|*2026=2026|it passed|one full|*light-day|from Earth|That's about|*26 billion|kilometers|So say hi|*on Monday|It says|hi back|*on Wednesday|What would|*you ask it?|Tell me|in the|*comments"
DARK={5}
WIPE={1:'#2B2350',2:'#3F2A6B',3:'#1F2A55',5:'#F2C66A',6:'#2B2350'}
from .e001 import night
def probe(c,x,y,s,k,rot=0,look=(0,0),shut=False,mouth='smile',sd=0,t=0):
    """Voyager: a big white dish with everything else hanging off it"""
    j=np.random.default_rng(k*3+sd); M=mat(x+j.normal(0,.7),y+j.normal(0,.7),s,rot)
    put(c,stroke(np.array([(60,60),(430,210)],float),15),M,'#C9BFA9',1,1+sd,40); [put(c,np.array([(300+i*44,150+i*17),(334+i*44,163+i*17),(320+i*44,204+i*17),(286+i*44,190+i*17)],float),M,'#3B4754',1,2+i+sd,30) for i in range(3)]
    put(c,stroke(np.array([(-60,60),(-460,260)],float),11),M,'#C9BFA9',1,6+sd,40); put(c,ell(-470,266,26,26),M,'#E9C46A',1,7+sd,9)
    for a in ((-120,-330),(130,-330)): put(c,stroke(np.array([(0,60),a],float),7),M,'#C9BFA9',.7,8+sd,40)
    put(c,np.array([(-120,40),(-70,0),(70,0),(120,40),(120,150),(70,190),(-70,190),(-120,150)],float),M,'#8C8375',1.8,9+sd,40); put(c,ell(0,112,44,44),M,'#E9C46A',.7,10+sd,11); put(c,ell(0,112,16,16),M,'#C9962F',.3,11+sd,7)
    put(c,ell(0,-90,232,150),M,'#D8D0BA',2,12+sd,28); put(c,ell(0,-100,204,126),M,'#F7F1E3',.5,13+sd,28); F=skia.Matrix(); F.preConcat(M); F.preTranslate(0,-104); face(c,F,190,look,shut,mouth,sd=20+sd,size=.13); return M
def bubble(c,x,y,w,h,col,sd,g=1.,side=-1): M=mat(x,y,g); put(c,np.array([(side*w*.7,h*.7),(side*w*1.06,h*1.5),(side*w*.3,h*.9)],float),M,col,1.2,sd,30); put(c,spline([(-w,-h*.6),(-w*.8,-h),(w*.8,-h),(w,-h*.6),(w,h*.6),(w*.8,h),(-w*.8,h),(-w,h*.6)],n=5),M,col,1.6,sd+1,30); return M
def phone(c,t,k):
    s=.35; b=at('today'); d=at('answer')-.1; z=at('two')-.1; backdrop(c,'#2E7D7A'); put(c,ell(540,1150,640,640),I,'#3A918D',1.1,3,80); M=mat(540,1230,1,-.04+.01*math.sin(t*3)); R=lambda w,h,r: spline([(-w,-h+r),(-w+r*.3,-h+r*.3),(-w+r,-h),(w-r,-h),(w-r*.3,-h+r*.3),(w,-h+r),(w,h-r),(w-r*.3,h-r*.3),(w-r,h),(-w+r,h),(-w+r*.3,h-r*.3),(-w,h-r)],n=4)
    put(c,R(330,600,70),M,'#1D1A20',3,4,60); put(c,R(296,556,50),M,'#F3EBDA',.6,5,60); put(c,np.array([(-296,-500),(296,-506),(296,-400),(-296,-396)],float),M,'#3E4C8C',.6,6,70); c.save(); c.concat(M); text(c,'VOYAGER 1',0,-420,72,'#FFF6E4',k,3)
    g=pop((t-s)/.25) if t>s else 0
    if g>.05: bubble(c,110,-230,140,84,'#7FC4E8',10,g,1); text(c,'HI!',110,-196,100*g,'#1C3E66',k,4)
    if t>b and t<z:
        for i in range(3): q=.5+.5*math.sin(t*9-i*1.1); put(c,ell(-190+i*62,20,22+7*q,22+7*q),I,'#B9AE98',.8,20+i,8)
    if t>z: g=pop((t-z)/.25); bubble(c,-90,40,170,96,'#FFD23F',14,g,-1); text(c,'2 DAYS',-90,72,88*g+.1,'#6B2417',k,5)
    c.restore()
    put(c,spline([(300,1920),(330,1560),(420,1480),(500,1540),(560,1760),(560,1960)])+[-560,60],I,'#D79A72',1.8,30,30); [put(c,ell(880-0*i,1180+i*120,60,40,.2),I,'#D79A72',1.4,31+i,14) for i in range(4)]
def leave(c,t,k):
    y=at('1977')-.15; n=at('never')-.1; night(c,k,14); u=t-sp(1); lf=at('left')-.2; g=sm(t,sp(1)-.2,sp(1)+.5)
    if t<lf: probe(c,540,1200,1.0,k,.05*math.sin(t*2),(.2,-.2),1.0<u<1.1,'grin')
    else:
        e=sm(t,lf,lf+.4); globe(c,220,lerp(2300,1790,e),430,t*6,.3,25,k,step=42); q=sm(t,lf+.1,n+1.4); x,yy=lerp(330,800,q),lerp(1400,820,q); [put(c,ell(lerp(330,x,i/12),lerp(1400,yy,i/12)+10,8,8),I,'#F3E2C6',.5,i,6) for i in range(12)]; probe(c,x,yy,lerp(.7,.46,q),k,.25,(.6,-.4),False,'smile')
        if t>y: g=pop((t-y)/.25); M=mat(700,1480,g,.05); put(c,np.array([(-200,-110),(196,-116),(204,106),(-196,112)],float),M,'#FFF6E4',2,30,60); put(c,np.array([(-200,-110),(196,-116),(198,-66),(-199,-62)],float),M,'#D9483B',.5,31,60); c.save(); c.concat(M); text(c,'1977',0,70,130,'#3A2A3A',k,5); c.restore()
def fast(c,t,k):
    u=t-sp(2); m=at('61,000')-.1; backdrop(c,'#2B2350'); r=np.random.default_rng(6)
    for i in range(34): y=r.uniform(560,1880); L=r.uniform(70,260); x=(r.uniform(0,1500)-u*r.uniform(1500,2400))%1500-250; put(c,stroke(np.array([(x,y),(x+L,y)],float),r.uniform(6,12)),I,['#F3E2C6','#7F78B8'][i%2],.5,i,50)
    probe(c,540+14*math.sin(t*5),1130+16*math.sin(t*3),1.0,k,.10+.03*math.sin(t*4),(.7,0),False,'grin'); v=int(61000*sm(t,m,m+.8)); 
    if t>m: g=pop((t-m)/.3); M=mat(540,1660,g,-.02); put(c,np.array([(-370,-96),(366,-102),(376,92),(-364,98)],float),M,'#FFD23F',2,30,70); c.save(); c.concat(M); text(c,f'{v:,} KM/H',0,38,104,'#6B2417',k,7); c.restore()
A_,B_=np.array([260,1590.]),np.array([800,850.])
def clockface(c,x,y,r,h,k,g=1.): M=mat(x,y,g); put(c,ell(0,0,r,r),M,'#D9483B',2,30,20); put(c,ell(0,0,r*.84,r*.84),M,'#FFF6E4',.5,31,20); [put(c,stroke(np.array([(math.sin(i*math.pi/6)*r*.66,-math.cos(i*math.pi/6)*r*.66),(math.sin(i*math.pi/6)*r*.78,-math.cos(i*math.pi/6)*r*.78)]),r*.05),M,'#3A2A3A',.1,i+32,14) for i in range(12)]; [put(c,stroke(np.array([(0,0),(math.sin(a)*L*r,-math.cos(a)*L*r)]),w*r),M,'#3A2A3A',.6,46+i,20) for i,(a,L,w) in enumerate(((h*math.tau/12,.44,.09),(h*math.tau,.64,.06)))]; put(c,ell(0,0,r*.08,r*.08),M,'#D9483B',.5,49,6)
def signal(c,t,k):
    u=t-sp(3); f=at('faster')-.1; h=at('needs')-.1; en=sp(4)-.25; night(c,k,18,24); globe(c,A_[0]-60,A_[1]+60,210,t*10,.3,20,k,step=24); probe(c,B_[0]+20,B_[1]-10,.46,k,.0,(-.7,.6),1.2<u<1.3)
    for i in range(24): p=A_+(B_-A_)*(.20+.62*i/24); put(c,ell(*p,7,7),I,'#6F69A8',.4,i,6)
    q=clamp((t-sp(3)-.3)/(en-sp(3)-.3)); q=q if t<h else q; p=B_+(A_-B_)*lerp(.18,.80,q); an=math.atan2(*(A_-B_)[::-1]); 
    for i in range(3): R=60+i*42; a=np.linspace(an-.55,an+.55,10); o=p-np.array([math.cos(an),math.sin(an)])*(110+0*i); put(c,stroke(np.stack([o[0]+np.cos(a)*R,o[1]+np.sin(a)*R],1),18),I,['#FFD23F','#F2A93A','#EE7B3A'][i],1.2,i+40,22)
    if t>h: g=pop((t-h)/.3); clockface(c,790,1480,170,(t-h)*4.,k,g); tag(c,'24 HOURS',t,h+.35,sp(4),790,1760,(790,1640),'#FFF6E4','#6B2417',k,-2,84)
def lightday(c,t,k):
    u=t-sp(4); l=at('light-day')-.1; b=at('26')-.1; night(c,k,26,24); g=sm(t,sp(4)+.2,l+.1); x0,x1=150,lerp(170,900,g); globe(c,110,1330,120,t*10,.3,20,k,step=16)
    put(c,np.array([(x0+60,1300),(x1,1294),(x1,1366),(x0+60,1370)],float),I,'#FFD23F',1.6,4,90); [put(c,stroke(np.array([(X,1298),(X,1298+(44 if i%6==0 else 24))],float),7),I,'#6B2417',.1,i,20) for i,X in enumerate(np.linspace(230,880,25)) if X<x1-8]
    probe(c,min(960,x1+20),1080,.5,k,.05,(-.4,.3),False,'grin' if t>l else 'smile')
    if t>l: g=pop((t-l)/.3); put(c,stroke(np.array([(900,1380),(900,1620)],float),16),I,'#C99A5B',1.2,30,50); M=mat(760,1560,g); put(c,np.array([(-250,-84),(140,-90),(140,76),(-250,82),(-210,0)],float),M,'#D9483B',2,31,60); c.save(); c.concat(M); text(c,'1 LIGHT-DAY',-36,20,56,'#FFF6E4',k,5); c.restore()
    if t>b: g=pop((t-b)/.3); text(c,'26,000,000,000 KM',540,1790,92*g+.1,'#FFD23F',k,8)
def week(c,t,k):
    m=at('Monday')-.1; b=at('It',4)-.1 if False else at('says')-.15; w=at('Wednesday')-.15; backdrop(c,'#F2C66A'); put(c,ell(540,1180,640,640),I,'#F6D587',1.1,3,80)
    for i,d in enumerate(('MON','TUE','WED')):
        on=(i==0 and t>m) or (i==2 and t>w) or (i==1 and t>b); y=lerp(1330,1290,1. if on else 0); M=mat(200+i*340,y,1,(-.05,.02,.05)[i]); put(c,np.array([(-150,-200),(146,-206),(154,200),(-146,206)],float),M,'#FFFBF0',2.2,i*4+5,60); put(c,np.array([(-150,-200),(146,-206),(148,-100),(-149,-96)],float),M,['#D9483B','#8C8375','#2E9C8F'][i],.6,i*4+6,60); c.save(); c.concat(M); text(c,d,0,-118,88,'#FFF6E4',k,i+3); c.restore()
        if i==1 and on: clockface(c,200+i*340,y+60,88,(t-b)*3,k,pop((t-b)/.25))
    if t>m: g=pop((t-m)/.25); bubble(c,200,1390,112,72,'#7FC4E8',40,g,-1); text(c,'HI!',200,1420,90*g+.1,'#1C3E66',k,4); globe(c,200,1640,110,t*10,.3,20,k,step=15)
    if t>w: g=pop((t-w)/.25); bubble(c,880,1390,112,72,'#FFD23F',44,g,1); text(c,'HI!',880,1420,90*g+.1,'#6B2417',k,5); probe(c,860,1650,.36*g+.01,k,0,(-.3,-.3),False,'grin')
def ask(c,t,k):
    u=t-sp(6); up=sm(clock.dur-t,0,.3); night(c,k,30); probe(c,540,1330,.92,k,.05*math.sin(t*2),(.5*math.sin(u*3),-.4),1.3<u<1.4)
    for i,(w,x,y,s,col) in enumerate((('would',230,900,'?','#7FC4E8'),('you',540,800,'!','#FFD23F'),('ask',850,900,'?','#F0A6B8'))):
        t0=at(w)-.05
        if t>t0: g=pop((t-t0)/.25)*up; yy=y+14*math.sin(t*2.4+i*2); (bubble(c,x,yy,118,92,col,50+i*3,g,1 if x<540 else -1),text(c,s,x,yy+50,150*g+.1,'#3A2A3A',k,i+3)) if g>.05 else None
SHOTS=[phone,leave,fast,signal,lightday,week,ask]
def SOUND():
    h=[(.35,'pop',.7),(at('two')-.1,'ding',.45),(at('today'),'type',.3),(at('left')-.2,'rocket',.4),(at('1977')-.15,'stamp',.6),(sp(2),'wind',.6),(at('61,000')-.1,'ratchet',.4),(sp(3)+.3,'beep',.4),(sp(3)+1.6,'beep',.3),(sp(3)+3.,'beep',.3),(at('needs')-.1,'pop',.5)]+[(at('needs')+i*.35,'tick',.4) for i in range(5)]
    h+=[(sp(4)+.2,'ratchet',.4),(at('light-day')-.1,'stamp',.7),(at('26')-.1,'ding',.3),(at('Monday')-.1,'pop',.7),(at('says')-.1,'tick',.5),(at('Wednesday')-.15,'ding',.45)]
    return h+[(at(w)-.05,'pop',.55) for w in ('would','you','ask')]
