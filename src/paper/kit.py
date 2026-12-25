"""Cut paper, moved by hand under a lamp: 12 drawings a second.

Everything on screen is a sheet of coloured paper: textured, cut with scissors or torn,
lying a little above the sheet under it. An episode draws its shots with these tools and
`film.py` adds the letters, the page turns and the lamp.
"""
import math
from pathlib import Path

import numpy as np
import skia

W, H = 1080, 1920
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def lerp(a,b,t): return a+(b-a)*t
def ramp(t,a,b): return clamp((t-a)/(b-a))
def sm(t,a,b):
    x=ramp(t,a,b); return x*x*(3-2*x)
def spline(p, closed=True, n=14):
    p=np.asarray(p,float); m=len(p); out=[]
    rng = range(m) if closed else range(m-1)
    for i in rng:
        g=lambda j: p[j%m] if closed else p[min(max(j,0),m-1)]
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for k in range(n):
            t=k/n
            out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    if not closed: out.append(p[-1])
    return np.array(out)
def path(q, closed=True):
    P=skia.Path(); P.moveTo(*map(float,q[0]))
    for x in q[1:]: P.lineTo(float(x[0]),float(x[1]))
    if closed: P.close()
    return P
def ell(cx,cy,rx,ry,rot=0,n=40):
    a=np.linspace(0,math.tau,n,endpoint=False); c,s=math.cos(rot),math.sin(rot)
    x,y=rx*np.cos(a),ry*np.sin(a)
    return np.stack([cx+x*c-y*s, cy+x*s+y*c],1)
def xf(q,sx=1,sy=None,rot=0,at=(0,0),to=(0,0)):
    """scale and turn about `at`, then put `at` on `to`"""
    sy=sx if sy is None else sy; q=(np.asarray(q,float)-at)*[sx,sy]; c,s=math.cos(rot),math.sin(rot)
    return np.stack([q[:,0]*c-q[:,1]*s, q[:,0]*s+q[:,1]*c],1)+to
def noise(h,w,oct,seed,p=.5):
    r=np.random.default_rng(seed); out=np.zeros((h,w),np.float32); amp=1; tot=0
    for s in oct:
        a=r.standard_normal((max(2,h//s+2),max(2,w//s+2))).astype(np.float32)
        im=skia.Image.fromarray(np.repeat((np.clip(a*40+128,0,255)).astype(np.uint8)[...,None],4,2).copy(order='C'))
        sf=skia.Surface(w,h); sf.getCanvas().drawImageRect(im,skia.Rect.MakeXYWH(0,0,a.shape[1]*s,a.shape[0]*s),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        b=(sf.toarray()[...,0].astype(np.float32)-128)/40
        out+=b*amp; tot+=amp; amp*=p
    return out/tot
F=str(Path(__file__).resolve().parents[2]/'assets'/'fonts')+'/'
grain=noise(H,W,[2,4,9],1,.7); mottle=noise(H,W,[60,170,420],2,.8)
rng0=np.random.default_rng(5)
def fibres(n,seed):
    s=skia.Surface(W,H); c=s.getCanvas(); c.clear(0xFF808080); r=np.random.default_rng(abs(int(seed)))
    for _ in range(n):
        x,y,a,l=r.uniform(0,W),r.uniform(0,H),r.uniform(0,math.pi),r.uniform(12,46); b=r.uniform(-.5,.5)
        P=skia.Path(); P.moveTo(x,y); P.quadTo(x+math.cos(a+b)*l/2,y+math.sin(a+b)*l/2,x+math.cos(a)*l,y+math.sin(a)*l)
        v=int(r.choice([70,190])); c.drawPath(P,skia.Paint(Color=skia.Color(v,v,v,110),Style=skia.Paint.kStroke_Style,StrokeWidth=r.uniform(.8,1.8),AntiAlias=True))
    return (s.toarray()[...,0].astype(np.float32)-128)/128
fib=fibres(2600,3)
relief=np.roll(grain,(1,1),(0,1))-grain
def paper(hexc,rough=1.):
    c=np.array([int(hexc[i:i+2],16) for i in (1,3,5)],np.float32)
    k=1+.055*rough*relief*2.2+.05*mottle+.06*fib*rough
    a=np.clip(c*k[...,None]+6*grain[...,None],0,255).astype(np.uint8)
    return skia.Image.fromarray(np.dstack([a,np.full((H,W),255,np.uint8)]).copy(order='C'),colorType=skia.kRGBA_8888_ColorType)
_p={}
def tex(c):
    if c not in _p: _p[c]=paper(c)
    return _p[c]
def snip(q,seed,step=26,j=1.6):
    """scissors: short straight cuts, never quite on the line"""
    q=np.asarray(q); d=np.r_[0,np.cumsum(np.hypot(*np.diff(np.vstack([q,q[:1]]),axis=0).T))]; r=np.random.default_rng(abs(int(seed)))
    n=max(5,int(d[-1]/step)); u=np.sort((np.arange(n)+r.uniform(-.3,.3,n))/n*d[-1])%d[-1]; Q=np.vstack([q,q[:1]])
    return np.stack([np.interp(u,d,Q[:,0]),np.interp(u,d,Q[:,1])],1)+r.normal(0,j,(n,2))
def torn(q,seed,amp=5):
    q=np.asarray(q); d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; n=int(d[-1]/7); u=np.linspace(0,d[-1],n); r=np.random.default_rng(abs(int(seed)))
    w=np.convolve(r.normal(0,1,n+8),np.ones(5)/5,'same')[4:-4]*amp*1.8+r.normal(0,amp*.35,n)
    return np.stack([np.interp(u,d,q[:,0]),np.interp(u,d,q[:,1])+w],1)
def piece(c,P,col,lift=1.,uv=(0,0),edge=True,ea=.5):
    """a sheet of paper lying `lift` above what is under it, lamp at the upper left"""
    for dx,dy,s,a in ((3*lift,5*lift,2.2*lift,.34),(11*lift,17*lift,11*lift,.30)):
        Q=skia.Path(P); Q.offset(dx,dy)
        c.drawPath(Q,skia.Paint(Color=skia.Color4f(.10,.05,.03,a),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,s)))
    m=skia.Matrix.Translate(*map(float,uv)); sh=tex(col).makeShader(skia.TileMode.kMirror,skia.TileMode.kMirror,skia.SamplingOptions(),m)
    c.drawPath(P,skia.Paint(Shader=sh,AntiAlias=True))
    if edge:
        c.save(); c.clipPath(P,True)
        c.drawPath(P,skia.Paint(Color=skia.Color4f(1,.98,.93,ea),Style=skia.Paint.kStroke_Style,StrokeWidth=3.2,AntiAlias=True))
        Q=skia.Path(P); Q.offset(-2.5,-3.5)
        c.drawPath(Q,skia.Paint(Color=skia.Color4f(0,0,0,.16),Style=skia.Paint.kStroke_Style,StrokeWidth=4,AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,1.5)))
        c.restore()
def letters(c,txt,cx,cy,size,cols,seed,k,font='LilitaOne-Regular.ttf'):
    f=skia.Font(skia.Typeface.MakeFromFile(F+font),size); r=np.random.default_rng(seed); j=np.random.default_rng(seed*91+k); q=clamp(size/128,.25,1.)
    adv=[f.measureText(ch)*1.0+(4 if ch!=' ' else 0) for ch in txt]; x=cx-sum(adv)/2; n=0
    for ch,a in zip(txt,adv):
        if ch!=' ':
            g=f.textToGlyphs(ch)[0]; P=f.getPath(g); b=P.getBounds()
            # scissor-cut: sample outline into facets
            Q=skia.Path(); ms=skia.PathMeasure(P,False,1)
            while True:
                L=ms.getLength(); m=max(4,int(L/(11*q)))
                for i in range(m if L>0 else 0):
                    p=ms.getPosition(L*i/m) if hasattr(ms,'getPosition') else ms.getPosTan(L*i/m)[0]; px,py=p.x()+r.normal(0,.8*q),p.y()+r.normal(0,.8*q)
                    Q.moveTo(px,py) if i==0 else Q.lineTo(px,py)
                if L>0: Q.close()
                if not ms.nextContour(): break
            Q.setFillType(P.getFillType())
            M=skia.Matrix(); M.preTranslate(x+a/2,cy+(r.uniform(-7,7)+j.normal(0,.7))*q); M.preRotate(r.uniform(-5,5)+j.normal(0,.4)); M.preTranslate(-b.centerX(),-0.0)
            Q.transform(M); piece(c,Q,cols[n%len(cols)],.75*q,uv=(seed*37%500,n*90)); n+=1
        x+=a
def tuft(x0,x1,ytop,depth,seed,dx):
    """one strip of fringed paper: straight on top, snipped into points below"""
    r=np.random.default_rng(seed); x=x0; pts=[(x0,ytop(x0)-46),(x1,ytop(x1)-46)]; low=[]
    while x<x1:
        w=r.uniform(15,30); d=depth*r.uniform(.7,1.15); y=ytop(x+w/2)
        low+= [(x,y),(x+w*.5+dx*d*.35,y+d)]; x+=w
    return np.array(pts+[(x1,ytop(x1))]+low[::-1]+[(x0,ytop(x0))])
def furry(c,out,M,seed,rows,depth,cols,lift=.5):
    """shingles of fringe from the belly up, kept to a slightly bigger outline"""
    b=out.min(0),out.max(0); base=path(snip(out,seed,30,2)); base.transform(M); piece(c,base,cols[2],1.5)
    grow=out.mean(0)+(out-out.mean(0))*1.0
    c.save(); c.clipPath(base,True)
    for i in range(rows,0,-1):
        u=i/rows; y=lerp(b[0][1]-10,b[1][1]+10,u-.5/rows)
        cy=lambda x,y=y: y-26*math.sin(math.pi*clamp((x-b[0][0])/(b[1][0]-b[0][0])))*(1-u*.5)
        P=path(tuft(b[0][0]-30,b[1][0]+30,cy,depth,seed*10+i,-.9)); P.transform(M); piece(c,P,cols[(i*2+seed)%len(cols)],lift,uv=(i*83,i*57),ea=.26)
    c.restore()
def mat(ox,oy,s,rot=0,px=0,py=0,sx=1,sy=1):
    M=skia.Matrix(); M.preTranslate(ox+px*s,oy+py*s); M.preRotate(math.degrees(rot)); M.preScale(s*sx,s*sy); M.preTranslate(-px,-py); return M
def put(c,q,M,col,lift,seed,step=24,uv=(0,0)):
    P=path(snip(q,seed,step)); P.transform(M); piece(c,P,col,lift,uv)
def ground(c,k,y,cols,seed):
    x=np.linspace(-240,W+240,42)
    for i,(dy,col,am) in enumerate(cols):
        q=np.stack([x,y+dy+18*np.sin(x/ (150+40*i)+i*2)],1); q=torn(q,seed+i,am)
        full=lambda e: path(np.vstack([q+[0,e],[(W+260,H+500),(-260,H+500)]]))
        piece(c,full(-9),'#F4E9D6',1.4,edge=False); c.drawPath(full(0),skia.Paint(Shader=tex(col).makeShader(skia.TileMode.kMirror,skia.TileMode.kMirror,skia.SamplingOptions(),skia.Matrix.Translate(i*130,i*90)),AntiAlias=True))
def grass(c,x,y,s,seed,k,col):
    r=np.random.default_rng(seed); j=np.random.default_rng(seed*3+k)
    for i in range(6):
        a=r.uniform(-.55,.55)+j.normal(0,.015); h=s*r.uniform(.6,1.1); w=s*.11
        q=np.array([(-w,0),(math.sin(a)*h*.5-w*.5,-h*.55),(math.sin(a)*h,-h),(math.sin(a)*h*.5+w*.6,-h*.5),(w,0)])+[x+r.uniform(-s*.3,s*.3),y]
        piece(c,path(q),col[i%len(col)],.6,uv=(i*50,seed*9))
I=skia.Matrix()
def pop(x):
    """0 to 1 with one small overshoot"""
    x=clamp(x); return 1+2.2*(x-1)**3+1.2*(x-1)**2 if x<1 else 1.
def cam(c,z,cx=540,cy=960,dx=0,dy=0,rot=0): c.translate(540+dx,960+dy); c.rotate(rot); c.scale(z,z); c.translate(-cx,-cy)
def sky(c,col,m=500): c.drawPaint(skia.Paint(Shader=tex(col).makeShader(skia.TileMode.kMirror,skia.TileMode.kMirror)))
def polar(cx,cy,f,n=60,a0=0,a1=math.tau): a=np.linspace(a0,a1,n); r=np.array([f(q) for q in a]); return np.stack([cx+np.cos(a)*r,cy+np.sin(a)*r],1)
class clock:
    """when things are said; film.py fills it in"""
    sp=[]; dur=0.; words=[]
def at(word,n=0):
    """when the n-th `word` starts"""
    return [w['start'] for w in clock.words if w['word'].strip('.,?!;:').lower()==word.lower()][n]
def sp(i): return clock.sp[i]
def stroke(q,w):
    """a strip of paper of width w (a number, or one for every point) along the line q"""
    q=np.asarray(q,float); n=np.gradient(q,axis=0); n=np.stack([-n[:,1],n[:,0]],1)/np.maximum(np.hypot(*n.T),1e-6)[:,None]; w=np.atleast_1d(np.asarray(w,float)); w=np.interp(np.linspace(0,1,len(q)),np.linspace(0,1,len(w)),w)[:,None]/2
    return np.vstack([q+n*w,(q-n*w)[::-1]])
def eye(c,M,x,y,r,look=(0,0),shut=False,seed=37,white='#F8EEDC'):
    if shut: put(c,stroke(spline([(x-r,y-r*.1),(x,y+r*.3),(x+r,y-r*.1)],False),r*.36),M,'#22140F',.3,seed,9); return
    put(c,ell(x,y,r,r*.95),M,white,.6,seed,max(8,r*.4)); X,Y=x+look[0]*r*.28,y+look[1]*r*.28; put(c,ell(X,Y,r*.66,r*.68),M,'#1B110E',.35,seed+1,max(7,r*.35)); put(c,ell(X+r*.2,Y-r*.26,r*.19,r*.19),M,'#FFFFFF',.1,seed+2,5)
def star(x,y,s,points=4,inner=.38): return np.array([(x+math.cos(a)*r,y+math.sin(a)*r) for i in range(points*2) for a,r in ((math.pi*i/points-math.pi/2,s if i%2==0 else s*inner),)])
def backdrop(c,col,m=200): c.drawImageRect(tex(col),skia.Rect.MakeXYWH(-m,-m,W+2*m,H+2*m),skia.SamplingOptions())
def stars(c,k,seed,n,y1=1100,avoid=None,col='#FFF1C9'):
    r=np.random.default_rng(abs(int(seed)))
    for i in range(n):
        x,y,s=r.uniform(20,1060),r.uniform(40,y1),r.uniform(8,20)
        if avoid is None or math.hypot(x-avoid[0],y-avoid[1])>avoid[2]: put(c,star(x,y,s*(1+.25*math.sin(k*1.1+i))),I,col,.7,i,8)
def tag(c,txt,t,t0,t1,x,y,pt,col,ink,k,rot=0,size=84):
    """a paper label on a string, up between t0 and t1"""
    if not t0<=t<t1: return
    g=pop((t-t0)/.22)*sm(t1-t,0,.12); s=np.array([(x,y),pt],float); put(c,stroke(s,5),I,'#FFF6E4',.6,3,60)
    c.save(); c.translate(x,y); c.rotate(rot+math.sin(t*5)*1.2); c.scale(max(g,.01),max(g,.01)); f=skia.Font(skia.Typeface.MakeFromFile(F+'LilitaOne-Regular.ttf'),size); wd=f.measureText(txt)/2+size*.55; h=size*.75
    put(c,np.array([(-wd,-h),(wd-26,-h-4),(wd,-h*.55),(wd-2,h*.95),(-wd+4,h)],float),I,col,1.8,len(txt),60); letters(c,txt,-6,size*.36,size,[ink],len(txt),k); c.restore()
