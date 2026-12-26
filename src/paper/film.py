"""python -m src.paper.film 016 voice | still 1.2 3.4 | film   (work goes to work/paper/016/)

An episode module has EP (voice, speed, mood, seed), SAY [(sentence, pause)], CAP (what is
on screen, the spoken words split by |; * big, - said but not shown), SHOTS, DARK (shots on
light paper, so dark letters), WIPE {shot: page colour} and SOUND(). Optional: OVER(c,t,k) draws
above the letters, VOICE(v,rate) changes the narration.
"""
import importlib, json, subprocess, sys
from multiprocessing import Pool
from .kit import *
from .. import config
FPS=12
def load(n):
    ep=importlib.import_module(f'src.paper.episodes.e{n}'); d=config.ROOT/'work'/'paper'/n; d.mkdir(parents=True,exist_ok=True)
    f=d/'time.json'; T=json.loads(f.read_text()) if f.exists() else None
    if T is None or T['say']!=[list(s) for s in ep.SAY] or T['ep']!=ep.EP:
        import soundfile as sf
        from .. import tts
        v,s,w=tts.narrate({'voice':ep.EP['voice'],'speed':ep.EP['speed'],'scenes':[{'say':a,'hold':b} for a,b in ep.SAY]}); sf.write(d/'voice.wav',v,24000)
        T={'say':[list(s) for s in ep.SAY],'ep':ep.EP,'dur':len(v)/24000,'spans':[[float(x) for x in q] for q in s],'words':[{'word':x['word'],'start':float(x['start']),'end':float(x['end'])} for x in w]}; f.write_text(json.dumps(T))
    clock.dur=T['dur']; clock.sp=[a for a,_ in T['spans']]+[T['dur']]; clock.words=T['words']; return ep,d
def groups(ep):
    """what is on screen: [text, from, to, big]"""
    out=[]; i=0; n=sum(len(g.split('=')[0].split()) for g in ep.CAP.split('|')); assert n==len(clock.words),(n,len(clock.words),[w['word'] for w in clock.words])
    for g in ep.CAP.split('|'):
        said,_,shown=g.partition('='); big=g[0]=='*'; out.append([None if g[0]=='-' else (shown or said).lstrip('*').strip(),clock.words[i]['start']-.03,0,big]); i+=len(said.split())
    for a,b in zip(out,out[1:]+[[0,clock.dur-.4,0,0]]): a[2]=b[1]
    for a in out: s=[x for x in clock.sp if a[1]+.06<x<a[2]]; a[2]=min(a[2],s[0]) if s else a[2]     # never carried over a cut
    out[0][1]=0; return out
_f={}
def font(size): return _f.setdefault(size,skia.Font(skia.Typeface.MakeFromFile(F+'LilitaOne-Regular.ttf'),size))
def caption(c,txt,big,u,k,dark,y=420):
    size=186 if big else 128; txt=txt.upper(); lines=[txt]; wide=lambda l,s=None: font(s or size).measureText(l)+4*len(l)
    if wide(txt)>930:
        w=txt.split(' ')
        if len(w)>1 and big: j=min(range(1,len(w)),key=lambda j:max(wide(' '.join(w[:j])),wide(' '.join(w[j:])))); lines=[' '.join(w[:j]),' '.join(w[j:])]
        size=min(size,size*930/max(map(wide,lines)))
    y0=y if len(lines)==1 else y-70; c.save(); c.translate(540,y0); c.scale(u,u); c.translate(-540,-y0)
    cols=(['#5E1F16','#1C5F68'] if big else ['#5E1F16']) if dark else ['#FFF6E4','#FFD23F'] if big else ['#FFF6E4']
    for n,l in enumerate(lines): letters(c,l,540,y0+n*size*.98,size,cols,len(txt)+n+3,k)
    c.restore()
def page(c,v,col,seed):
    """a torn sheet pulled across, right to left; v from -1 to 1"""
    x0=-1300*v; e=torn(np.linspace(-80,H+80,12)[:,None]*[1,0],seed,9); L=np.stack([x0-90+e[:,1]*1.3,e[:,0]],1); Q=np.stack([x0+W+90+np.roll(e[:,1],40)*1.3,e[:,0]],1)
    piece(c,path(np.vstack([L-[12,0],(Q+[12,0])[::-1]])),'#F4E9D6',2.5,edge=False); piece(c,path(np.vstack([L,Q[::-1]])),col,.2,edge=False)
_y,_x=np.mgrid[0:H,0:W]; LAMP=(1.06-.34*(((_x-330)/1500)**2+((_y-620)/1900)**2)).astype(np.float32)[...,None]
def frame(ep,gr,t,k):
    s=skia.Surface(W,H); c=s.getCanvas(); i=max(i for i in range(len(ep.SHOTS)) if t>=sp(i)-1e-6); c.save(); ep.SHOTS[i](c,t,k); c.restore()
    for j,col in ep.WIPE.items():
        if abs(t-sp(j))<.19: page(c,(t-sp(j))/.19,col,j*10+int(sp(j)))
    for txt,a,b,big in gr:
        if a<=t<b and txt:
            m=txt.split(' ')[0].replace(',','')
            if big and m.isdigit() and int(m)>=1000 and ',' in txt: txt=txt.replace(txt.split(' ')[0],f"{int(int(m)*sm(t,a,a+.42)):,}")
            caption(c,txt,big,pop((t-a+.05)/.14),k,i in ep.DARK)
    if hasattr(ep,'OVER'): c.save(); ep.OVER(c,t,k); c.restore()
    a=s.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3].astype(np.float32); f=1+np.random.default_rng(k).normal(0,.006); g=np.random.default_rng(k+7).normal(0,3.2,(H//2,W//2)).repeat(2,0).repeat(2,1).astype(np.float32)
    return np.clip(a*LAMP*f*np.array([1.02,1.,.95],np.float32)+g[...,None],0,255).astype(np.uint8)
def sound(ep,d):
    import soundfile as sf
    from .. import audio
    from ..studio import foley
    v,_=sf.read(d/'voice.wav',dtype='float32'); v=ep.VOICE(v,_) if hasattr(ep,'VOICE') else v; h=ep.SOUND()+[(sp(j)-.2,'paper',1.) for j in ep.WIPE]
    sf.write(d/'mix0.wav',foley.lay(audio.mix(v,clock.dur,ep.EP['mood'],ep.EP['seed'],[]),h,7),audio.SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i',d/'mix0.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.79:level=false','-ar','48000',d/'mix.wav'],check=True)
def _one(k): ep,gr=_g; return frame(ep,gr,min((k+.5)/FPS,clock.dur-.01),k).tobytes()
def main(n,what,*a):
    global _g
    ep,d=load(n); _g=(ep,groups(ep))
    if what=='voice': print(round(clock.dur,2),[round(x,2) for x in clock.sp]); print(' '.join(f"{w['word']}@{w['start']:.2f}" for w in clock.words))
    if what=='still':
        ks=[int(float(t)*FPS) for t in a]; w=330
        with Pool(4) as p: ims=p.map(_one,ks)
        s=skia.Surface(w*len(ks),int(w*16/9)); c=s.getCanvas()
        for i,b in enumerate(ims): im=skia.Image.fromarray(np.dstack([np.frombuffer(b,np.uint8).reshape(H,W,3),np.full((H,W),255,np.uint8)]).copy(order='C'),colorType=skia.kRGBA_8888_ColorType); c.drawImageRect(im.withDefaultMipmaps(),skia.Rect.MakeXYWH(i*w,0,w,w*16/9),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
        s.makeImageSnapshot().save(str(d/'still.jpg'),skia.kJPEG)
    if what=='film':
        sound(ep,d); N=int(np.ceil(clock.dur*FPS)); ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-i',d/'mix.wav','-r','24','-c:v','libx264','-preset','slow','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',d/'film.mp4'],stdin=subprocess.PIPE)
        with Pool(4) as p:
            for b in p.imap(_one,range(N)): ff.stdin.write(b)
        ff.stdin.close(); assert ff.wait()==0
        subprocess.run(['ffmpeg','-v','error','-y','-i',d/'film.mp4','-vf','fps=2,scale=180:-1,tile=11x6','-frames:v','1',d/'sheet.jpg'],check=True)
if __name__=='__main__': main(*sys.argv[1:])
