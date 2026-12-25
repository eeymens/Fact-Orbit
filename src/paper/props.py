"""Things more than one episode needs: the Earth, the Sun, the Moon, weather, a torch."""
from .kit import *
LAND={
'nam':[(-168,66),(-156,71),(-128,70),(-110,68),(-95,69),(-82,68),(-94,59),(-82,53),(-79,52),(-78,60),(-66,59),(-56,52),(-66,48),(-60,46),(-70,43),(-74,40),(-76,35),(-81,31),(-80,25),(-82,29),(-90,30),(-97,27),(-97,21),(-94,18),(-88,21),(-88,16),(-83,14),(-83,10),(-78,8),(-82,8),(-92,14),(-105,20),(-112,28),(-117,33),(-124,41),(-124,48),(-135,57),(-150,60),(-160,56),(-166,61)],
'sam':[(-78,8),(-72,12),(-62,10),(-51,4),(-44,-2),(-35,-7),(-39,-15),(-41,-22),(-48,-27),(-54,-34),(-58,-38),(-65,-43),(-69,-52),(-74,-52),(-73,-40),(-71,-30),(-71,-18),(-77,-12),(-81,-5),(-80,1)],
'afr':[(-17,15),(-16,22),(-9,31),(-6,36),(10,37),(11,33),(20,31),(32,31),(37,22),(43,12),(51,12),(46,3),(40,-4),(40,-15),(35,-20),(33,-27),(27,-34),(18,-34),(14,-23),(12,-16),(13,-6),(9,0),(9,4),(-4,5),(-12,8)],
'eur':[(-9,37),(-9,43),(-2,44),(-4,48),(4,52),(9,54),(9,57),(13,55),(20,55),(23,59),(30,60),(22,61),(22,65),(18,61),(16,57),(11,59),(5,60),(12,66),(20,70),(30,70),(42,67),(60,69),(73,72),(100,77),(113,74),(140,72),(170,70),(180,68),(178,63),(163,60),(156,52),(155,59),(142,59),(135,54),(140,48),(130,42),(129,36),(126,38),(121,39),(119,35),(122,30),(116,23),(108,21),(109,12),(104,9),(100,14),(103,2),(98,8),(97,17),(90,22),(85,19),(80,13),(77,8),(73,19),(67,25),(57,26),(50,30),(56,24),(59,22),(52,16),(43,13),(39,21),(35,28),(36,36),(27,37),(26,40),(23,37),(19,41),(13,46),(18,40),(16,38),(12,42),(8,44),(3,42),(0,39),(-5,36)],
'aus':[(114,-22),(116,-32),(118,-35),(129,-32),(135,-35),(140,-38),(147,-39),(150,-37),(153,-30),(150,-23),(145,-15),(142,-11),(140,-17),(136,-15),(132,-11),(127,-14),(122,-18)],
'gre':[(-45,60),(-52,65),(-55,70),(-68,76),(-60,82),(-30,83),(-20,77),(-24,70),(-38,65)],
'uk':[(-5,50),(1,51),(0,53),(-2,56),(-4,58),(-6,56),(-4,54)],'jap':[(131,31),(136,34),(141,37),(142,43),(145,44),(140,42),(139,37),(133,35)],'mad':[(44,-25),(47,-25),(50,-15),(46,-16)],
'nz':[(167,-46),(174,-41),(178,-38),(173,-35),(174,-39),(170,-43)],'bor':[(109,1),(113,-3),(118,-1),(118,6),(113,3)],'sum':[(95,5),(104,-2),(106,-6),(102,-4)],'ng':[(131,-1),(141,-3),(150,-10),(143,-8),(138,-8)]}
def _dense(q,m=2.5):
    q=np.array(q+[q[0]],float); out=[]
    for a,b in zip(q,q[1:]): n=max(1,int(np.hypot(*(b-a))/m)); out+=[a+(b-a)*i/n for i in range(n)]
    return np.array(out)
_L={k:_dense(v) for k,v in LAND.items()}
def ortho(ll,lon,lat=0):
    """longitude/latitude to a unit disc seen from (lon, lat); also how near each point is"""
    l,f=np.radians(ll[:,0]-lon),np.radians(ll[:,1]); p=math.radians(lat); x=np.cos(f)*np.sin(l); y=np.cos(p)*np.sin(f)-math.sin(p)*np.cos(f)*np.cos(l); z=math.sin(p)*np.sin(f)+math.cos(p)*np.cos(f)*np.cos(l); return x,-y,z
def lat_ring(a,lon,lat=0,n=80): return _limb(np.stack([np.linspace(-180,180,n,endpoint=False),np.full(n,float(a))],1),lon,lat)
def _limb(ll,lon,lat):
    x,y,z=ortho(ll,lon,lat)
    if (z>0).sum()<3: return None
    r=np.maximum(np.hypot(x,y),1e-6); b=z<0; x=np.where(b,x/r,x); y=np.where(b,y/r,y); return np.stack([x,y],1)
def globe(c,x,y,r,lon=0,tilt=0,lat=0,k=0,sd=0,land='#6FA04A',sea='#3E8FC4',ice=True,lift=2.2,shade=None,clouds=False,step=None):
    """the Earth, `tilt` in radians clockwise; returns its matrix (unit = radius r)"""
    j=np.random.default_rng(k*5+sd); M=mat(x+j.normal(0,.6),y+j.normal(0,.6),1,tilt); step=step or max(10,r*.09)
    put(c,ell(0,0,r,r,n=60),M,sea,lift,sd+1,step*1.3); B=path(ell(0,0,r*.992,r*.992,n=70)); B.transform(M); c.save(); c.clipPath(B,True)
    for i,(n,ll) in enumerate(_L.items()):
        q=_limb(ll,lon,lat)
        if q is None: continue
        q=q*r; P_=path(snip(q,sd+i+3,max(6,step*.5),max(.5,r*.004))); P_.transform(M); piece(c,P_,'#F4F6F2' if n=='gre' else land,.7,uv=(i*90,i*50))
    if ice:
        for a,f in ((76,1),(-70,-1)):
            q=lat_ring(a,lon,lat)
            if q is not None:
                X,Y,Z=ortho(np.array([[0,90*f]],float),lon,lat); q=q*(1+.05*np.sin(np.arange(len(q))*1.7)[:,None]*0); P_=path(snip(q*r,sd+40+f,max(6,step*.6),r*.008)); P_.transform(M); piece(c,P_,'#F4F6F2',.7)
    if clouds:
        for i,(cl,cf,w) in enumerate(((20,30,40),(120,-20,46),(-100,10,44),(-40,-38,40),(70,52,34))):
            u=np.linspace(0,math.tau,18,endpoint=False); q=_limb(np.stack([cl+k*.25+np.cos(u)*w*.6,cf+np.sin(u)*6+3*np.sin(u*3)],1),lon,lat)
            if q is not None: P_=path(spline(q*r*1.0,n=3)); P_.transform(M); piece(c,P_,'#FFFFFF',1.0,edge=False)
    if shade is not None:                                          # night: a sheet of dark tissue, `shade` = where the light is
        a=np.linspace(math.pi/2,3*math.pi/2,30); q=np.vstack([np.stack([np.cos(a),np.sin(a)],1)*1.05,np.stack([-.10*np.cos(a),-np.sin(a)],1)*1.05])*[-r,r]; P_=path(xf(q,1,rot=shade-tilt)); P_.transform(M); c.drawPath(P_,skia.Paint(Color=skia.Color4f(.05,.06,.20,.52),AntiAlias=True))
    c.restore(); return M
def face(c,M,r,look=(0,0),shut=False,mouth='smile',sd=70,gap=.30,y=-.05,size=.15,ink='#2A1C18'):
    for sg in (-1,1): eye(c,M,sg*r*gap,r*y,r*size,look,shut,sd+sg*3)
    m={'smile':[(-.16,.20),(0,.30),(.16,.20)],'flat':[(-.13,.25),(0,.245),(.13,.25)],'sad':[(-.15,.31),(0,.21),(.15,.31)],'o':None,'grin':[(-.24,.17),(0,.36),(.24,.17)]}[mouth]
    if m is None: put(c,ell(0,r*.27,r*.07,r*.09),M,ink,.3,sd+9,8)
    else: put(c,stroke(spline(np.array(m)*r+[0,(y+.05)*r],False),r*.055),M,ink,.2,sd+9,14)
def sun(c,x,y,r,t,k,look=None,rays=16,shut=False,mouth='smile',sd=5,spin=.25,cols=('#F2A33A','#FFC94A','#FFDB75')):
    j=np.random.default_rng(k+sd)
    for ring,(col,L,o) in enumerate(((cols[0],1.52,0),(cols[1],1.36,.5))):
        for i in range(rays): a=math.tau*(i+o)/rays+t*spin*(1 if ring else -.6); L2=L+.05*math.sin(t*6+i*2.1); w=.17; put(c,np.array([(x+math.cos(a-w)*r*.95,y+math.sin(a-w)*r*.95),(x+math.cos(a)*r*L2,y+math.sin(a)*r*L2),(x+math.cos(a+w)*r*.95,y+math.sin(a+w)*r*.95)]),I,col,1.,i+ring*30,60)
    put(c,ell(x,y,r,r),I,cols[1],1.8,sd,r*.2); put(c,ell(x-r*.05,y-r*.05,r*.80,r*.80),I,cols[2],.5,sd+1,r*.2)
    if look is not None: face(c,mat(x+j.normal(0,.6),y,1),r,look,shut,mouth)
def moon(c,x,y,r,sd=9,col='#EADFC3',dark='#CFC2A2',rot=0,lift=2.):
    M=mat(x,y,1,rot); put(c,ell(0,0,r,r),M,col,lift,sd,r*.2)
    for i,(a,b,q) in enumerate(((-.34,-.38,.20),(.30,-.12,.26),(-.42,.24,.15),(.10,.46,.19),(.46,-.52,.10),(-.05,-.02,.09),(.62,.28,.10))): put(c,ell(a*r,b*r,q*r,q*r*.88),M,dark,.3,sd+i+1,max(7,q*r*.5)); put(c,ell(a*r+q*r*.12,b*r+q*r*.14,q*r*.74,q*r*.62),M,'#DDD0B0',.1,sd+i+20,max(7,q*r*.5))
    return M
def flake(c,x,y,r,rot,sd,col='#FFFFFF',lift=1.,w=.12):
    """a six-armed snowflake, folded and cut"""
    M=mat(x,y,1,rot); q=[]
    P_=skia.Path()
    for i in range(6):
        a=i*math.pi/3; A=lambda u,v: (math.cos(a)*u-math.sin(a)*v,math.sin(a)*u+math.cos(a)*v)
        for s in ([(0,-w),(1,-w*.7),(1.06,0),(1,w*.7),(0,w)],[(.48,0),(.74,.34),(.84,.29),(.66,-.02)],[(.48,0),(.74,-.34),(.84,-.29),(.66,.02)],[(.24,0),(.40,.22),(.49,.17),(.40,0)],[(.24,0),(.40,-.22),(.49,-.17),(.40,0)]):
            S=path(np.array([A(u*r,v*r) for u,v in s])); P_=skia.Op(P_,S,skia.PathOp.kUnion_PathOp) or P_
    P_=skia.Path(P_); P_.transform(M); piece(c,P_,col,lift,uv=(sd*40,sd*70))
def snow(c,t,seed,n,v=160,r0=(5,15),y1=2000,col='#FFFFFF',drift=0):
    r=np.random.default_rng(seed)
    for i in range(n): x,y,q=r.uniform(0,1080),r.uniform(0,y1),r.uniform(*r0); put(c,ell((x+18*math.sin(t*1.7+i)+drift*t)%1120-20,(y+t*v*r.uniform(.6,1.4))%y1-40,q,q),I,col,.8,i,max(6,q*.7))
def torch(c,x,y,s,rot):
    """a hand lamp whose light leaves toward +x"""
    M=mat(x,y,s,rot); put(c,np.array([(-250,-44),(-40,-44),(-40,44),(-250,44)],float),M,'#D1495B',1.8,1,50); put(c,np.array([(-44,-46),(24,-84),(24,84),(-44,46)],float),M,'#3B4754',1.6,2,40); put(c,np.array([(22,-88),(48,-88),(48,88),(22,88)],float),M,'#E9C46A',1.,3,40)
    for i in range(3): put(c,np.array([(-220+i*30,-46),(-208+i*30,-46),(-208+i*30,46),(-220+i*30,46)],float),M,'#8E2F3D',.2,i,60)
    put(c,np.array([(-120,-20),(-76,-20),(-76,2),(-120,2)],float),M,'#FFF6E4',.5,5,20)
def tissue(c,q,col,a=.35):
    """see-through paper: a beam of light, a shadow"""
    r,g,b=[int(col[i:i+2],16)/255 for i in (1,3,5)]; P_=path(snip(q,3,60)); c.drawPath(P_,skia.Paint(Color=skia.Color4f(r,g,b,a),AntiAlias=True)); c.drawPath(P_,skia.Paint(Color=skia.Color4f(1,1,1,a*.5),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=2.5))
def text(c,s,x,y,size,col,k,sd=3): letters(c,s,x,y,size,[col] if isinstance(col,str) else col,sd,k)
def cloud(c,x,y,w,sd,col='#FBEBD0'): put(c,spline([(-.5,0),(-.42,-.16),(-.2,-.2),(-.02,-.34),(.22,-.24),(.4,-.14),(.5,0),(.2,.05),(-.2,.05)])*w+[x,y],I,col,1.3,sd,30)
