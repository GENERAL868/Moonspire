from lib import *
import re, lib
K=2   # every design is painted at twice its units
class S(lib.S):
    def __init__(s,w,h):
        s.w,s.h=w,h; s.s=C.ImageSurface(C.FORMAT_ARGB32,w*K,h*K); s.c=C.Context(s.s); s.c.scale(K,K); s.c.set_line_cap(C.LINE_CAP_ROUND); s.c.set_line_join(C.LINE_JOIN_ROUND)
    def arr(s): s.s.flush(); return np.frombuffer(s.s.get_data(),np.uint8).reshape(s.h*K,s.w*K,4)
    def put(s,a):
        if a.shape[1]!=s.w*K: a=cv2.resize(np.ascontiguousarray(a),(s.w*K,s.h*K),interpolation=cv2.INTER_LINEAR)
        s.c.save(); s.c.identity_matrix(); im=C.ImageSurface.create_for_data(bytearray(np.ascontiguousarray(a).tobytes()),C.FORMAT_ARGB32,s.w*K,s.h*K); s.c.set_source_surface(im); s.c.paint(); s.c.restore()
    def blurlayer(s,fn,r):
        t=S(s.w,s.h); fn(t); q=2 if r<8 else 4; a=cv2.resize(t.arr(),(s.w*K//q,s.h*K//q),interpolation=cv2.INTER_AREA); a=cv2.GaussianBlur(a,(0,0),max(.6,r*K/q)); s.put(cv2.resize(a,(s.w*K,s.h*K),interpolation=cv2.INTER_LINEAR))
N='node_modules/@fontsource/%s/files/%s-%s-%s-normal.woff2'
def fo(n,sub,w): return Font(N%(n,n,sub,w))
A_={}
L_={}
INK='#0F151E';FOG='#8C99A5';IV='#F1E7D2';AM='#F2B65C';WINE='#7A1722';BR='#B98F4E';VE='#4E8276'
isar=lambda t:bool(re.search('[\u0600-\u06ff]',t))
def _run(s,t,f,size,x,y,go):
    b=hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(f.f,b); k=size/f.u; w=sum(p.x_advance for p in b.glyph_positions)*k
    if go: s.text(t,x,y,size,go,0,f)
    return w
def T(s,t,x,y,size,col,ar='ru',la='bo',al=.5,sh=0,fit=0,shc=('#000000',.55),lk=.92):
    """mixed Arabic and figures, right to left; al 0 = left edge, 1 = right edge"""
    parts=[]
    for w in t.split(' '):
        a=isar(w)
        if parts and parts[-1][0]==a: parts[-1][1]+=' '+w
        else: parts.append([a,w])
    def lay(sz):
        o=[]
        for a,w in parts:
            f=A_[ar] if a else L_[la]; z=sz if a or len(parts)==1 else sz*lk; o.append((w,f,z,_run(s,w,f,z,0,0,None)))
        return o
    r=lay(size); gap=size*.26; W=sum(i[3] for i in r)+gap*(len(r)-1)
    if fit and W>fit: size*=fit/W; r=lay(size); gap=size*.26; W=sum(i[3] for i in r)+gap*(len(r)-1)
    if isar(t): r=r[::-1]
    x0=x-W*al
    def put(c,dx=0,dy=0,q=None):
        X=x0
        for w,f,z,wd in r: _run(q or s,w,f,z,X+dx,y+dy,c); X+=wd+gap
    if sh: s.blurlayer(lambda q:put(shc,0,sh*.5,q),sh); 
    put(col); return W
def wide(): return S(1200,600)
def sq(): return S(600,600)
def strip(): return S(1200,290)
def big(): return S(1200,1200)
def lancetP(s,x,y,w,h):
    c=s.c; sp=y-h+w*.95; c.move_to(x-w/2,y); c.line_to(x-w/2,sp); c.curve_to(x-w/2,sp-w*.45,x-w*.2,sp-w*.78,x,y-h); c.curve_to(x+w*.2,sp-w*.78,x+w/2,sp-w*.45,x+w/2,sp); c.line_to(x+w/2,y); c.close_path()
def grain(s,seed,amt=70,cells=(5,18,60),st=1.4,dark=True):
    n=noise(s.w,s.h,seed,cells,st); a=np.clip(np.abs(n-.5)*amt*4*(1 if True else 0),0,150).astype(np.uint8); z=np.zeros_like(a) if dark else a; s.put(np.stack([z,z,z,a],2))
def brass(s,x0,y0,x1,y1,a='#F0D49A',b='#B0834A',c='#5E3F1F'): return s.grad([(0,a),(.45,b),(1,c)],x0,y0,x1,y1)
def shadow(s,fn,r=16,a=.6): s.blurlayer(lambda t:(fn(t),t.fill(('#000000',a))),r)
def icons(s,k,x,y,q,c):
    P=s.poly
    if k=='play': P([(x-q*.55,y-q),(x+q*.95,y),(x-q*.55,y+q)],c)
    if k=='pause': s.rect(x-q*.75,y-q,q*.5,q*2,c); s.rect(x+q*.25,y-q,q*.5,q*2,c)
    if k=='next': P([(x-q,y-q*.8),(x+q*.4,y),(x-q,y+q*.8)],c); s.rect(x+q*.5,y-q*.8,q*.28,q*1.6,c)
    if k=='prev': P([(x+q,y-q*.8),(x-q*.4,y),(x+q,y+q*.8)],c); s.rect(x-q*.78,y-q*.8,q*.28,q*1.6,c)
def cloudi(s,x,y,k,c):
    for a,b,r in((-22,4,17),(0,-9,23),(24,3,18)): s.disc(x+a*k,y+b*k,r*k,c)
    s.rr(x-39*k,y+2*k,81*k,19*k,9.5*k); s.fill(c)
def wx(s,kind,x,y,k,c,c2=AM):
    if kind=='moon':
        t=s.c; t.new_sub_path(); t.arc(x,y,24*k,-.5*math.pi-.35,.5*math.pi+.75); t.arc_negative(x-10*k,y-3*k,21*k,.5*math.pi+.25,-.5*math.pi+.35); t.close_path(); s.fill(c2)
    if kind=='sun':
        s.disc(x,y,15*k,c2); [s.line(x+22*k*math.cos(a),y+22*k*math.sin(a),x+31*k*math.cos(a),y+31*k*math.sin(a),c2,4*k) for a in [i*math.pi/4 for i in range(8)]]
    if kind in('part',): s.disc(x+16*k,y-14*k,16*k,c2); cloudi(s,x-3*k,y+4*k,.86*k,c)
    if kind in('cloud','rain','fog'): cloudi(s,x,y-(8*k if kind!='cloud' else 0),k*.9,c)
    if kind=='rain': [s.line(x+d*k,y+18*k,x+(d-5)*k,y+32*k,c2 if c2!=AM else c,4*k) for d in(-18,2,22)]
def moonphase(s,x,y,r,lit,wax,a='#F2E8D0',b='#B9A988',dark='#1C232D'):
    s.disc(x,y,r,dark); c=s.c; k=1-2*lit; c.save(); c.translate(x,y); c.scale(1 if wax else -1,1); c.new_sub_path(); c.arc(0,0,r,-math.pi/2,math.pi/2); c.save(); c.scale(abs(k) if abs(k)>.01 else .01,1)
    (c.arc_negative if k>0 else c.arc)(0,0,r,math.pi/2,-math.pi/2); c.restore(); c.close_path(); c.restore()
    g=C.RadialGradient(x+r*.3,y-r*.3,r*.1,x,y,r*1.1); g.add_color_stop_rgba(0,*hexc(a)); g.add_color_stop_rgba(1,*hexc(b)); c.set_source(g); c.fill_preserve(); c.save(); c.clip(); rng=random.Random(5)
    def seas(t):
        for i in range(18): q=rng.random()*6.28; d=r*rng.random()**.6*.9; t.disc(x+math.cos(q)*d,y+math.sin(q)*d,r*rng.uniform(.05,.24),('#4A3A28',.2))
    s.blurlayer(seas,max(2,r*.03)); c.restore()
def lantern(s,x,y,k,on=1.,chain=True):
    """an iron lantern, x centre, y its ring; about 330k high"""
    I='#12100F';E='#4A4038'; c=s.c
    if chain:
        yy=y-8*k; i=0
        while yy>-20: c.save(); c.translate(x,yy-13*k); c.scale(.55 if i%2 else .95,1); c.new_sub_path(); c.arc(0,0,12*k,0,7); c.restore(); s.stroke('#2A2622',4*k); yy-=19*k; i+=1
    s.glow(x,y+175*k,430*k,'#F09A3C',.42*on); s.glow(x,y+175*k,190*k,'#FFC870',.75*on)
    s.ring(x,y+6*k,14*k,I,6*k); s.poly([(x-12*k,y+20*k),(x+12*k,y+20*k),(x+26*k,y+46*k),(x-26*k,y+46*k)],I)
    c.move_to(x-84*k,y+92*k); c.curve_to(x-70*k,y+58*k,x-34*k,y+48*k,x,y+42*k); c.curve_to(x+34*k,y+48*k,x+70*k,y+58*k,x+84*k,y+92*k); c.close_path(); s.fill(I); s.line(x-60*k,y+72*k,x-16*k,y+52*k,E,3*k)
    s.rect(x-92*k,y+90*k,184*k,13*k,I); s.rect(x-92*k,y+90*k,184*k,3*k,E)
    s.poly([(x-76*k,y+103*k),(x+76*k,y+103*k),(x+60*k,y+262*k),(x-60*k,y+262*k)],s.grad([(0,'#7A3D12'),(.5,'#F0A040'),(1,'#B8641E')],0,y+103*k,0,y+262*k))
    s.glow(x,y+190*k,92*k,'#FFE9B0',.95*on)
    for q,col in((1,'#FF9A2E'),(.68,'#FFD679'),(.36,'#FFFDF0')):
        b=y+232*k; H=78*k*q; c.move_to(x,b); c.curve_to(x-25*k*q,b-4*k,x-20*k*q,b-H*.55,x+3*k,b-H); c.curve_to(x+18*k*q,b-H*.55,x+25*k*q,b-4*k,x,b); c.close_path(); s.fill((col,.96))
    s.rect(x-16*k,y+232*k,32*k,30*k,'#4A2A14')
    for a,b in((-76,-60),(76,60)): s.line(x+a*k,y+103*k,x+b*k,y+262*k,I,9*k)
    for t in(-.33,.33): s.line(x+76*2*t*.5*k*1.0*1.5*.67,y+103*k,x+60*2*t*.5*k*1.5*.67,y+262*k,('#12100F',.75),3.4*k)
    for t in(.5,): s.line(x-68*k,y+183*k,x+68*k,y+183*k,('#12100F',.6),3*k)
    for d in(-50,0,50): 
        lancetP(s,x+d*k*.98,y+140*k,48*k,36*k); s.stroke(I,5*k)
    s.rect(x-74*k,y+260*k,148*k,15*k,I); s.poly([(x-56*k,y+275*k),(x+56*k,y+275*k),(x+22*k,y+306*k),(x-22*k,y+306*k)],I); s.disc(x,y+314*k,9*k,I); s.rect(x-74*k,y+260*k,148*k,3*k,E)
def out(s,name,vig=.35,gr=3.2,seed=1,rad=74):
    a=s.arr()[:,:,:3].astype(np.float32); y,x=np.mgrid[-1:1:s.h*K*1j,-1:1:s.w*K*1j]; d=(x**2+y**2).astype(np.float32); v=np.clip(1-vig*np.clip(d-.5,0,2)*.6,0,1); g=np.random.default_rng(seed).normal(0,gr,(s.h*K,s.w*K)).astype(np.float32)
    b=np.clip(a*v[:,:,None]+g[:,:,None],0,255).astype(np.uint8); m=S(s.w,s.h); m.rr(0,0,s.w,s.h,rad); m.fill('#FFFFFF'); al=m.arr()[:,:,3]; cv2.imwrite('o/%s.png'%name,np.dstack([b,al]))
