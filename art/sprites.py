import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import inspect,k as KK
from m2 import *
from PIL import Image
OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),''); os.makedirs(OUT+'png',exist_ok=True)
def save(s,name,sc=1.,q=90,opaque=False):
    a=s.arr().astype(np.float32).copy(); al=a[:,:,3:]; rgb=np.where(al>0,a[:,:,:3]*255/np.maximum(al,1),0); im=np.dstack([np.clip(rgb,0,255)[:,:,::-1],al]).astype(np.uint8); i=Image.fromarray(im,'RGBA')
    if sc!=1: i=i.resize((round(i.width*sc),round(i.height*sc)),Image.LANCZOS)
    if opaque: i=i.convert('RGB')
    i.save(OUT+'png/%s.png'%name); i.save(OUT+'app/res/drawable-nodpi/%s.webp'%name,quality=q,method=6)
# skylines
for nm,sd,n,hr,wr,col,ed,pl in(('city_a',3,15,(100,235),(26,46),'#141B25','#212C39',.16),('city_b',41,17,(120,265),(30,52),'#161A26','#262B3A',.24)):
    s=S(1500,300); city(s,300,sd,n+4,hr,wr,col,ed,'#F2B65C',pl); save(s,nm,.8)
s=S(400,400); moon(s,200,200,196,g=0); save(s,'moon',.9)
def tex_(name,seed,cells,st,amt,w=700,h=700):
    n=noise(w,h,seed,cells,st); a=np.clip(np.abs(n-.5)*amt*4,0,150).astype(np.uint8); Image.fromarray(np.dstack([a*0]*3+[a]),'RGBA').save(OUT+'png/%s.png'%name); Image.fromarray(np.dstack([a*0]*3+[a]),'RGBA').save(OUT+'app/res/drawable-nodpi/%s.webp'%name,quality=70,method=6)
tex_('stone',14,(8,30,120),1,60); tex_('wood',21,(3,7,30),9,80)
s=S(600,300); fog(s,5,'#9FB2C8',.6,.05,1.2); save(s,'fog',.6,80)
# the lantern, without its light; its flame is a layer of its own
src=inspect.getsource(KK.lantern); i=src.index("    s.glow(x,y+190*k"); j=src.index("    s.rect(x-16*k,y+232*k"); base=src[:i]+src[j:]
ns=dict(vars(KK)); exec(base.replace('def lantern','def body'),ns); exec(base.replace('def lantern','def dead').replace("'#7A3D12'","'#1A2026'").replace("'#F0A040'","'#39454F'").replace("'#B8641E'","'#232B32'"),ns)
for nm,f in(('lantern',ns['body']),('lantern_off',ns['dead'])): s=S(200,340); f(s,100,10,1.,0.,False); save(s,nm,1.2)
def flame(s,x,b,h,lean,wd):
    c=s.c; s.glow(x,b-h*.52,h*.60,'#FFE2A0',.8)
    for q,col in((1,'#FF9A2E'),(.68,'#FFD679'),(.36,'#FFFDF0')):
        H=h*q; w=h*.33*wd*q; t=x+lean*q; c.move_to(x,b); c.curve_to(x-w,b-H*.05,x-w*.85,b-H*.55,t+h*.03,b-H); c.curve_to(x+w*.75,b-H*.55,x+w,b-H*.05,x,b); c.close_path(); s.fill((col,.97))
N=10
for f in range(N):
    p=f*2*pi/N; s=S(100,120); flame(s,50,104,80*(1+.09*sin(p*2+.6)+.05*sin(p*3)),7*sin(p)+3*sin(p*3+1),1+.08*cos(p*2)); save(s,'flame%d'%f,1.,86)
# bells
def bl(s,a,on):
    bell(s,110,14,1.,a,*(('#FFE7AE','#E0A94E','#8A5A20','#F4D58E') if on else ('#6A646C','#37333B','#1A181D','#4A4550')))
s=S(220,220); bl(s,0,False); save(s,'bell_off',1.); s=S(220,220); bl(s,0,True); save(s,'bell_on',1.)
for f in range(12): s=S(220,220); bl(s,.24*cos(f*2*pi/12),True); save(s,'bell%d'%f,.8,86)
# a raven in flight
for f in range(8): s=S(180,180); swift(s,90,95,1.25,-.18,sin(f*2*pi/8)*1.15 if abs(sin(f*2*pi/8))>.15 else .15,'#0B0D14'); save(s,'raven%d'%f,1.)
# the paper city on the stage
s=S(1000,520); s.bg([(0,'#1B1730'),(.55,'#6A2E3E'),(1,'#D07A48')]); moon(s,540,220,92)
for b,sd,hr,wr,col,ed in((420,4,(150,270),(26,44),'#7A3E4C','#8A4C58'),(476,9,(130,250),(34,54),'#4C2438','#5C3044'),(530,21,(90,190),(44,70),'#241226','#34203A')):
    s.blurlayer(lambda q:city(q,b+6,sd,18,hr,wr,'#0A0410','#0A0410','#0A0410',0.),9); city(s,b,sd,18,hr,wr,col,ed,'#FFC060',.18 if b>500 else 0.)
save(s,'stage',.8,88,True)
# windows on the weather
def win(kind):
    s=S(170,250); x,y,w,h=85,248,166,244; lancetP(s,x,y,w,h); s.fill('#A79C82'); lancetP(s,x,y-7,w-18,h-20); s.c.save(); s.c.clip()
    a,b={'sun':('#2F6FA8','#F0C070'),'part':('#3A5F8A','#C8B08A'),'cloud':('#46525E','#93989A'),'rain':('#1E2A3A','#4E6478'),'storm':('#15182A','#4A4668'),'snow':('#4A6078','#C8D4DC'),'fog':('#6A7880','#B8C0C0'),'moon':('#0E1630','#3A4C74')}[kind]; s.rect(0,0,170,250,s.grad([(0,a),(1,b)],0,0,0,250)); cy=112
    if kind in('sun','part'): X=x+(0 if kind=='sun' else 22); s.glow(X,cy-6,120,'#FFE0A0',.8); s.disc(X,cy-6,29,'#FFF0C8')
    if kind=='moon': s.glow(x,cy,90,'#B8C8F0',.5); wx(s,'moon',x+4,cy,1.3,'#F1E7D2','#F1E7D2'); [s.disc(u,v,2.4,'#F1E7D2') for u,v in((50,90),(118,66),(126,140),(44,150),(84,52))]
    if kind in('part','cloud','rain','storm','snow'): cloudi(s,x-(10 if kind=='part' else 0),cy+(18 if kind=='part' else 0),1.35,'#E6E4DC' if kind in('part','cloud') else '#A9B4BE')
    if kind=='rain': [s.line(x-50+i*17,cy+44+(i%3)*10,x-58+i*17,cy+74+(i%3)*10,'#CFE0EA',4.5) for i in range(7)]
    if kind=='snow': [s.disc(x-48+i*16,cy+48+(i%3)*18,5,'#FFFFFF') for i in range(7)]
    if kind=='storm': s.poly([(x+4,cy+30),(x-20,cy+72),(x-2,cy+72),(x-12,cy+106),(x+24,cy+58),(x+5,cy+58),(x+18,cy+30)],'#FFD27A')
    if kind=='fog': [s.rr(20+(i%2)*14,cy-30+i*26,116,11,5.5) or s.fill(('#F1F1EA',.85)) for i in range(4)]
    r=random.Random(3); [s.poly([(q*40-20,250),(q*40-20,214),(q*40,214-r.uniform(14,40)),(q*40+20,214),(q*40+20,250)],'#121316') for q in range(5)]; s.c.restore(); save(s,'win_'+kind,.9)
[win(z) for z in 'sun part cloud rain storm snow fog moon'.split()]
# icon: the lantern under a pointed arch
s=S(432,432); s.bg([(0,'#101826'),(1,'#33404F')]); save(s,'ic_bg',.5,90,True)
s=S(432,432); lancetP(s,216,330,196,236); s.fill(('#F2B65C',.16)); lancetP(s,216,330,196,236); s.stroke('#D9A860',9); s.glow(216,226,120,'#F09A3C',.7); ns['body'](s,216,132,.56,0.,False); flame(s,216,132+130,44,2,1); save(s,'ic_fg',.5)
s=S(96,96); lancetP(s,48,88,56,80); s.stroke('#FFFFFF',8); c=s.c; c.move_to(48,76); c.curve_to(30,72,34,54,49,36); c.curve_to(62,54,66,72,48,76); s.fill('#FFFFFF'); save(s,'note',.5)
for nm in('play','pause','next','prev'): s=S(96,96); icons(s,nm,48,48,26,'#FFFFFF'); save(s,'i_'+nm,.5)
