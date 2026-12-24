import cairocffi as C, numpy as np, cv2, math, io, random
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
F=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'ruqaa.ttf')
class Font:
    def __init__(s,p):
        f=TTFont(p); f.flavor=None; b=io.BytesIO(); f.save(b); s.b=b.getvalue(); s.f=hb.Font(hb.Face(s.b)); s.gs=f.getGlyphSet(); s.o=f.getGlyphOrder(); s.u=f['head'].unitsPerEm
AR=Font(F)
def hexc(h,a=1): return (int(h[1:3],16)/255,int(h[3:5],16)/255,int(h[5:7],16)/255,a)
class S:
    def __init__(s,w,h):
        s.w,s.h=w,h; s.s=C.ImageSurface(C.FORMAT_ARGB32,w,h); s.c=C.Context(s.s); s.c.set_line_cap(C.LINE_CAP_ROUND); s.c.set_line_join(C.LINE_JOIN_ROUND)
    def arr(s): s.s.flush(); return np.frombuffer(s.s.get_data(),np.uint8).reshape(s.h,s.w,4)
    def put(s,a): s.c.save(); s.c.identity_matrix(); im=C.ImageSurface.create_for_data(bytearray(np.ascontiguousarray(a).tobytes()),C.FORMAT_ARGB32,s.w,s.h); s.c.set_source_surface(im); s.c.paint(); s.c.restore()
    def blurlayer(s,fn,r):   # draw on a clear layer, blur at quarter size, lay over
        t=S(s.w,s.h); fn(t); a=cv2.resize(t.arr(),(s.w//4,s.h//4),interpolation=cv2.INTER_AREA); a=cv2.GaussianBlur(a,(0,0),max(.6,r/4)); s.put(cv2.resize(a,(s.w,s.h),interpolation=cv2.INTER_CUBIC))
    def grad(s,stops,x0=0,y0=0,x1=0,y1=None):
        g=C.LinearGradient(x0,y0,x1,s.h if y1 is None else y1)
        for t,h,*a in stops: g.add_color_stop_rgba(t,*hexc(h,a[0] if a else 1))
        return g
    def bg(s,stops): s.c.set_source(s.grad(stops)); s.c.paint()
    def fill(s,src):
        s.c.set_source_rgba(*hexc(*src)) if isinstance(src,tuple) else s.c.set_source_rgba(*hexc(src)) if isinstance(src,str) else s.c.set_source(src); s.c.fill()
    def stroke(s,src,w): s.c.set_source_rgba(*hexc(*src)) if isinstance(src,tuple) else s.c.set_source_rgba(*hexc(src)); s.c.set_line_width(w); s.c.stroke()
    def poly(s,p,src):
        s.c.move_to(*p[0]); [s.c.line_to(*q) for q in p[1:]]; s.c.close_path(); s.fill(src)
    def rect(s,x,y,w,h,src): s.c.rectangle(x,y,w,h); s.fill(src)
    def rr(s,x,y,w,h,r):
        c=s.c; c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
    def disc(s,x,y,r,src): s.c.new_sub_path(); s.c.arc(x,y,r,0,7); s.fill(src)
    def ring(s,x,y,r,src,w): s.c.new_sub_path(); s.c.arc(x,y,r,0,2*math.pi); s.stroke(src,w)
    def line(s,x0,y0,x1,y1,src,w): s.c.move_to(x0,y0); s.c.line_to(x1,y1); s.stroke(src,w)
    def glow(s,x,y,r,h,a=1,add=True):
        g=C.RadialGradient(x,y,0,x,y,r)
        for t,k in((0,1),(.15,.72),(.35,.36),(.6,.12),(1,0)): g.add_color_stop_rgba(t,*hexc(h,a*k))
        s.c.save()
        if add: s.c.set_operator(C.OPERATOR_ADD)
        s.c.set_source(g); s.c.arc(x,y,r,0,7); s.c.fill(); s.c.restore()
    def text(s,t,cx,y,size,src,align=.5,font=AR):
        b=hb.Buffer(); b.add_str(t); b.guess_segment_properties(); hb.shape(font.f,b); k=size/font.u; x=0; w=sum(p.x_advance for p in b.glyph_positions)*k; ox=cx-w*align; c=s.c
        for i,p in zip(b.glyph_infos,b.glyph_positions):
            pen=DecomposingRecordingPen(font.gs); font.gs[font.o[i.codepoint]].draw(pen); X=lambda q:(ox+(x+p.x_offset+q[0])*k,y-(p.y_offset+q[1])*k); cur=None
            for op,a in pen.value:
                if op=='moveTo': c.move_to(*X(a[0])); cur=a[0]
                elif op=='lineTo': c.line_to(*X(a[0])); cur=a[0]
                elif op=='curveTo': c.curve_to(*X(a[0]),*X(a[1]),*X(a[2])); cur=a[2]
                elif op=='qCurveTo':
                    pts=list(a)
                    for j in range(len(pts)-1):
                        q=pts[j]; e=pts[j+1] if j==len(pts)-2 else ((q[0]+pts[j+1][0])/2,(q[1]+pts[j+1][1])/2)
                        c.curve_to(*X((cur[0]+2/3*(q[0]-cur[0]),cur[1]+2/3*(q[1]-cur[1]))),*X((e[0]+2/3*(q[0]-e[0]),e[1]+2/3*(q[1]-e[1]))),*X(e)); cur=e
                elif op=='closePath': c.close_path()
            x+=p.x_advance
        s.fill(src); return w
def noise(w,h,seed,cells=(4,8,16,32),stretch=2.2):
    r=np.random.default_rng(seed); o=np.zeros((h,w),np.float32); a=1;tot=0
    for c in cells:
        o+=a*cv2.resize(r.random((c+1,int(c*w/h/stretch)+2),dtype=np.float32),(w,h),interpolation=cv2.INTER_CUBIC); tot+=a; a*=.55
    return np.clip(o/tot,0,1)
def fog(s,seed,h,amt,top,bot,peak=None):   # a band of drifting fog
    n=noise(s.w,s.h,seed); y=np.linspace(0,1,s.h,dtype=np.float32)[:,None]; peak=peak or (top+bot)/2; m=np.interp(y,[top,peak,bot],[0,1,0]).astype(np.float32); al=np.clip((n-.32)*2.1,0,1)*m*amt; c=hexc(h); im=np.stack([al*c[2],al*c[1],al*c[0],al],2); s.put((im*255).astype(np.uint8))
def finish(s,path,vig=.55,grain=7,seed=1,q=88,tint=None):
    a=s.arr()[:,:,:3].copy(); y,x=np.mgrid[-1:1:s.h*1j,-1:1:s.w*1j]; d=(x**2+y**2).astype(np.float32); v=np.clip(1-vig*np.clip(d-.45,0,2)*.62,0,1)
    g=np.random.default_rng(seed).normal(0,grain,(s.h,s.w)).astype(np.float32); lut=v[:,:,None]; b=cv2.multiply(a.astype(np.float32),cv2.merge([v,v,v]))+g[:,:,None]; cv2.imwrite(path,np.clip(b,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,q])
def lancet(s,x,y,w,h,src):   # pointed window, x centre, y foot
    c=s.c; c.move_to(x-w/2,y); c.line_to(x-w/2,y-h*.6); c.curve_to(x-w/2,y-h*.8,x-w*.15,y-h*.93,x,y-h); c.curve_to(x+w*.15,y-h*.93,x+w/2,y-h*.8,x+w/2,y-h*.6); c.line_to(x+w/2,y); c.close_path(); s.fill(src)
def spire(s,x,base,w,h,col,edge,rng,lit='#FFB24A',plit=.5,scale=1):
    """a gothic tower: shaft, belfry, pinnacles, steep roof with crockets and a finial"""
    c=s.c; roof=h*rng.uniform(.38,.5); sh=h-roof; top=base-sh
    s.rect(x-w/2,top,w,sh+2,col); s.rect(x-w/2,top,w*.13,sh,edge)
    for k in(.0,.42): s.rect(x-w*.56,top+sh*k,w*1.12,max(2,w*.05),edge); 
    for sx in(-1,1):   # buttress and pinnacle
        px=x+sx*w*.5; pw=w*.17; s.poly([(px-pw/2,base),(px-pw/2,top-roof*.08),(px,top-roof*.36),(px+pw/2,top-roof*.08),(px+pw/2,base)],col)
    s.poly([(x-w*.46,top+1),(x-w*.1,top-roof*.62),(x,top-roof),(x+w*.1,top-roof*.62),(x+w*.46,top+1)],col); s.poly([(x-w*.46,top+1),(x-w*.1,top-roof*.62),(x,top-roof),(x-w*.12,top)],edge)
    for i in range(1,7):
        t=i/7; yy=top-roof*t; xx=w*.46*(1-t)*(1 if t<.5 else .72)+w*.02; 
        for sx in(-1,1): s.disc(x+sx*xx,yy,max(1.2,w*.026),col)
    s.line(x,top-roof,x,top-roof-w*.26,col,max(1.4,w*.03)); s.disc(x,top-roof-w*.26,max(1.5,w*.045),col)
    n=max(1,int(sh/(w*.95)))
    for r in range(n):
        yy=top+w*.72+r*w*.95
        if yy>base-4: break
        for dx in((-.2,.2) if w>34 else (0,)):
            on=rng.random()<plit; ww=w*.17
            if on: s.glow(x+dx*w,yy-w*.2,w*.42,lit,.38)
            lancet(s,x+dx*w,yy,ww,w*.46,lit if on else edge)
def city(s,base,seed,n,hr,wr,col,edge,lit='#FFB24A',plit=.45,x0=0,x1=None):
    rng=random.Random(seed); x1=x1 or s.w
    for i in range(n*2):   # low gabled roofs between
        x=x0+(x1-x0)*rng.random(); w=rng.uniform(*wr)*1.7; h=rng.uniform(*hr)*.42; s.poly([(x-w/2,base+4),(x-w/2,base-h*.6),(x,base-h),(x+w/2,base-h*.6),(x+w/2,base+4)],col); s.rect(x+w*.22,base-h*1.02,w*.09,h*.4,col)
        if rng.random()<plit: s.glow(x,base-h*.36,w*.3,lit,.3); lancet(s,x,base-h*.26,w*.12,h*.3,lit)
    for i in range(n): spire(s,x0+(x1-x0)*(i+.5+rng.uniform(-.35,.35))/n,base,rng.uniform(*wr),rng.uniform(*hr),col,edge,rng,lit,plit)
def moon(s,x,y,r,a='#FFE9C8',b='#D9A066',glowc='#F0A060',g=.6,seed=3):
    s.glow(x,y,r*2.7,glowc,g*.55); s.glow(x,y,r*1.6,glowc,g)
    gr=C.RadialGradient(x-r*.3,y-r*.3,r*.1,x,y,r); gr.add_color_stop_rgba(0,*hexc(a)); gr.add_color_stop_rgba(1,*hexc(b)); s.disc(x,y,r,gr)
    rng=random.Random(seed); s.c.save(); s.c.arc(x,y,r,0,7); s.c.clip()
    def seas(t):
        for i in range(16): q=rng.random()*6.28; d=r*rng.random()**.6*.9; t.disc(x+math.cos(q)*d,y+math.sin(q)*d,r*rng.uniform(.06,.27),('#5A2418',.16))
    s.blurlayer(seas,r*.035); s.c.restore()
def raven(s,x,y,k,wing,col='#0B0809'):
    c=s.c; c.save(); c.translate(x,y); c.scale(k,k); c.move_to(-3,1); u=-9*wing; c.curve_to(-9,u*.4,-14,u,-24,u*.9+2); c.curve_to(-17,u*.55+3,-11,u*.2+5,-5,5); c.line_to(-9,9); c.line_to(0,6); c.curve_to(4,6,8,5,14,2); c.line_to(9,0); c.curve_to(7,-2,4,-2,2,0); c.curve_to(8,u*.5,14,u*1.05,25,u*1.1); c.curve_to(15,u*.35,8,u*.05,-3,1); c.close_path(); c.restore(); s.fill(col)
def lamp(s,x,base,h,col='#0D0B0C',edge='#2B2421',on=1.,g='#FFB653'):
    w=h*.05; hy=base-h
    s.glow(x,hy+h*.09,h*.75,g,.5*on); s.glow(x,hy+h*.09,h*.25,'#FFE0A0',.85*on)
    s.poly([(x-w*1.8,base),(x-w*.9,base-h*.1),(x-w*.45,base-h*.14),(x-w*.35,hy+h*.2),(x+w*.35,hy+h*.2),(x+w*.45,base-h*.14),(x+w*.9,base-h*.1),(x+w*1.8,base)],col); s.rect(x-w*.3,hy+h*.2,w*.16,h*.62,edge)
    for t in(.3,.62): s.rect(x-w*.75,hy+h*t,w*1.5,w*.4,col)
    s.line(x-w*2.4,hy+h*.27,x+w*2.4,hy+h*.27,col,w*.38); [s.disc(x+q*w*2.4,hy+h*.27,w*.4,col) for q in(-1,1)]
    s.poly([(x-w*.9,hy+h*.18),(x-w*1.75,hy+h*.03),(x+w*1.75,hy+h*.03),(x+w*.9,hy+h*.18)],('#FFD98A',.35+.6*on)); s.disc(x,hy+h*.11,w*.75,('#FFF6D8',on))
    for q in(-1,-.33,.33,1): s.line(x+q*w*.9,hy+h*.18,x+q*w*1.75,hy+h*.03,col,w*.22)
    s.poly([(x-w*2,hy+h*.035),(x-w*.8,hy-h*.03),(x,hy-h*.075),(x+w*.8,hy-h*.03),(x+w*2,hy+h*.035)],col); s.line(x,hy-h*.07,x,hy-h*.12,col,w*.3); s.disc(x,hy-h*.12,w*.28,col); s.rect(x-w*1.1,hy+h*.175,w*2.2,w*.5,col)
