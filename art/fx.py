from lib import *
from scenes import CAND
import subprocess,glob,os
os.makedirs('fr',exist_ok=True)
SZ=dict(clock=(1200,600),street=(1200,600),bottles=(1200,600),card1=(1200,700),card2=(1200,700),card3=(1200,700),rose=(1000,1000),gate=(1000,1000),gazette=(1000,1000),bridge=(1000,1000),carriage=(1200,340),candles=(1200,340))
def save(s,n):
    a=cv2.resize(s.arr(),(s.w//2,s.h//2),interpolation=cv2.INTER_AREA).astype(np.float32); al=a[:,:,3:]; rgb=np.where(al>0,a[:,:,:3]*255/np.maximum(al,1),0); o=np.dstack([np.clip(rgb,0,255),al]).astype(np.uint8); o[al[:,:,0]<3]=0
    from PIL import Image; Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGRA2RGBA)).quantize(96,method=2).save('fr/%s.png'%n)
def gl(s,*a): s.glow(*a,add=False)
def flock(s,birds,i,n,col='#0B0809'):
    for j,(x0,y0,x1,y1,k) in enumerate(birds):
        t=((i/n)+j*.37)%1; x=x0+(x1-x0)*t; y=y0+(y1-y0)*t+12*math.sin(t*9+j); raven(s,x,y,k,math.cos((i+j)*math.pi*.5)*.75+.25,col)
def horse(s,x,y,k,p,col='#08070C'):
    c=s.c; c.save(); c.translate(x,y); c.scale(k,k)
    c.move_to(-34,-34); c.curve_to(-20,-44,10,-40,22,-44); c.curve_to(30,-58,34,-70,44,-74); c.line_to(47,-80); c.line_to(50,-73); c.line_to(62,-60); c.line_to(59,-54); c.line_to(48,-58); c.curve_to(42,-48,40,-34,30,-26); c.curve_to(10,-18,-18,-18,-30,-22); c.curve_to(-40,-26,-40,-32,-34,-34); c.close_path(); s.fill(col)
    c.move_to(-34,-33); c.curve_to(-48,-34,-50,-18,-46,-10); s.stroke(col,4)
    for b,(q,dx) in enumerate(((0,24),(1.6,18),(3.1,-24),(4.7,-30))):
        a=math.sin(p+q)*.6; kx=dx+13*math.sin(a); ky=-24+13*math.cos(a); a2=a-.5*max(0,math.cos(p+q)); c.move_to(dx,-26); c.line_to(kx,ky); c.line_to(kx+13*math.sin(a2),min(0,ky+13*math.cos(a2))); s.stroke(col,4.4)
    c.restore()
def coach(s,x,y,k,p):
    B='#08070C'; horse(s,x+100*k,y,k,p); horse(s,x+122*k,y,k*.97,p+2); s.line(x+20*k,y-24*k,x+90*k,y-34*k,B,3*k); s.line(x+34*k,y-62*k,x+118*k,y-52*k,B,1.2*k)
    s.poly([(x-52*k,y-70*k),(x-44*k,y-28*k),(x+18*k,y-28*k),(x+26*k,y-70*k)],B); s.poly([(x-58*k,y-70*k),(x-40*k,y-80*k),(x+14*k,y-80*k),(x+32*k,y-70*k)],B); s.rr(x-28*k,y-64*k,22*k,20*k,4*k); s.fill('#FFC25E'); gl(s,x-17*k,y-54*k,34*k,'#FFB040',.5); s.line(x-17*k,y-64*k,x-17*k,y-44*k,B,2*k)
    s.poly([(x+20*k,y-54*k),(x+26*k,y-86*k),(x+38*k,y-86*k),(x+42*k,y-54*k)],B); s.disc(x+32*k,y-92*k,6*k,B); s.rect(x+24*k,y-107*k,16*k,11*k,B); s.rect(x+20*k,y-98*k,24*k,3*k,B); s.line(x+36*k,y-74*k,x+62*k,y-100*k,B,1.5*k); gl(s,x+48*k,y-48*k,30*k,'#FFC060',.8); s.disc(x+48*k,y-48*k,3*k,'#FFF0C0')
    for wx,r in((-32,20),(20,16)):
        s.ring(x+wx*k,y-r*k,r*k-2,B,3.6*k)
        for i in range(8): a=p*1.0+i*math.pi/4; s.line(x+wx*k,y-r*k,x+wx*k+(r-3)*k*math.cos(a),y-r*k+(r-3)*k*math.sin(a),B,1.7*k)
def embers(s,i,n,col,box,m=34,seed=2):
    for j in range(m):
        r=random.Random(seed*99+j); t=(i/n+r.random())%1; x=box[0]+box[2]*r.random()+18*math.sin(t*6+j); y=box[1]+box[3]*(1-t); a=math.sin(t*math.pi); z=r.uniform(1.6,4.2); gl(s,x,y,z*4,col,.5*a); s.disc(x,y,z*.7,('#FFF0C8',a))
def ambient(d,i,n):
    w,h=SZ[d]; s=S(w,h)
    if d=='clock': flock(s,[(700,190,-60,90,2.0),(690,300,-60,210,1.4),(660,120,-60,260,1.1)],i,n)
    elif d=='street':
        for j in range(95): r=random.Random(j); y=(r.random()*h+i*h/n*(1+j%2))%h; x=r.random()*w-(y*.12); L=r.uniform(18,44); s.line(x,y,x-L*.13,y+L,('#CFE0F4',r.uniform(.15,.5)),r.uniform(1.2,2.2))
        for j,x in enumerate((330,870,455,745)): gl(s,x,(235 if j<2 else 318),(120 if j<2 else 70),'#FFC868',(.18,.42,.28,.5,.22,.36)[(i+j*2)%6])
    elif d=='bottles':
        for b,(cx,col) in enumerate(((200,'#FF9A8A'),(600,'#A8FFE0'),(1000,'#FFE09A'))):
            for j in range(13):
                r=random.Random(b*40+j); t=(i/n+r.random())%1; q=r.choice((-1,1)); x=cx+q*r.uniform(126,140)*(1 if t<.75 else .8)+3*math.sin(t*12); y=520-t*290; z=r.uniform(3,7)
                if t>.8: x=cx+r.uniform(-105,105)
                s.ring(x,y,z,(col,.85*math.sin(t*math.pi)),1.8); s.disc(x-z*.3,y-z*.3,z*.25,('#FFFFFF',.8))
            gl(s,cx,238,120,col,.12+.14*math.sin(i*2*math.pi/n+b*2)**2)
    elif d=='rose':
        for k in range(12):
            a=k*math.pi/6; v=max(0,math.cos(a-i*2*math.pi/n))**3; x,y=500+318*math.sin(a),500-318*math.cos(a)
            if v>.03: gl(s,x,y,110,'#FFF2D8',.62*v)
        for j in range(10): r=random.Random(j); t=(i/n+r.random())%1; s.disc(80+840*r.random(),60+880*t,2.4,('#FFE8C0',.7*math.sin(t*math.pi)))
    elif d=='gate':
        t=S(w,h); n0=noise(w*2,h,77,(3,6,12)); sh=int(i*w/n); nn=np.concatenate([n0[:,:w],n0[:,:w][:,::-1]],1); x=nn[:,(np.arange(w)+int(i*2*w/n))%(2*w)]; y=np.linspace(0,1,h,dtype=np.float32)[:,None]; m=np.interp(y,[.5,.78,.88],[0,1,0]); a=np.clip((x-.42)*2.6,0,1)*m*.55; s.put((np.stack([a*.86,a*.92,a*.88,a],2)*255).astype(np.uint8)); flock(s,[(760,250,220,150,1.6),(250,200,780,120,1.2)],i,n)
    elif d.startswith('card'): embers(s,i,n,('#FF9A3A','#8AA8FF','#C8FF8A')[int(d[-1])-1],(60,40,1090,640),46,int(d[-1]))
    elif d=='gazette': flock(s,[(80,640,300,600,1.9),(430,720,120,660,1.3)],i,n,'#23160E')
    elif d=='bridge': flock(s,[(1040,180,-40,120,2.6),(1040,300,-40,240,1.8),(-40,140,1040,90,1.4),(1040,460,-40,420,1.6)],i,n); embers(s,i,n,'#FF7A3A',(40,600,920,360),18)
    elif d=='carriage': coach(s,-170+1500*i/n,286,1.12,i*1.25)
    elif d=='candles':
        for j,(x,hh,ww) in enumerate(CAND):
            b=318-hh-6; r=random.Random(i*10+j); q=r.uniform(-7,7); H=r.uniform(40,54); gl(s,x,b-18,r.uniform(60,84),'#FFA040',.6); c=s.c
            for k,col in((1,'#FF8A1E'),(.68,'#FFD060'),(.36,'#FFF8E0')): c.move_to(x,b+5); c.curve_to(x-13*k,b-3,x-11*k,b-H*k*.55,x+q*k,b-H*k); c.curve_to(x+11*k,b-H*k*.55,x+13*k,b-3,x,b+5); c.close_path(); s.fill((col,.95))
    save(s,'%s_a%02d'%(d,i))
def bolt(s,x,y,x1,y1,seed,w):
    r=random.Random(seed); P=[(x,y)]; n=9
    for k in range(1,n+1): P.append((x+(x1-x)*k/n+r.uniform(-34,34)*(k<n),y+(y1-y)*k/n+r.uniform(-8,8)))
    for col,ww in((('#8FB4FF',.3),w*5),(('#CFE0FF',.7),w*2.2),('#FFFFFF',w)):
        s.c.move_to(*P[0]); [s.c.line_to(*q) for q in P[1:]]; s.stroke(col,ww)
    for k in(3,5): 
        q=P[k]; e=(q[0]+r.choice((-1,1))*r.uniform(60,130),q[1]+r.uniform(50,120)); m=((q[0]+e[0])/2+r.uniform(-20,20),(q[1]+e[1])/2); s.c.move_to(*q); s.c.line_to(*m); s.c.line_to(*e); s.stroke(('#DCE8FF',.85),w*.7)
def strike(d,i,n):
    w,h=SZ[d]; s=S(w,h); t=i/(n-1); f=1-t
    if d in('street','gate','bridge','carriage'):
        v=(1,.35,.9,.5,.2,.55,.25,.08)[i]; s.rect(0,0,w,h,(('#FF9A70' if d=='bridge' else '#C4D6FF'),.42*v))
        if i in(0,2,3,5): x=w*(.18 if i<4 else .8); bolt(s,x,-10,x+(70 if i<4 else -60),h*.68,i//2*3+len(d),4 if h>400 else 2.6)
    elif d in('clock','card1'):
        cx,cy,m=(915,300,640) if d=='clock' else (1066,215,620)
        for k in range(4):
            r=(t+k*.16)*m
            if r>10: a=max(0,1-r/m); s.ring(cx,cy,r,('#FFD890',.85*a),3+9*a)
        gl(s,cx,cy,m*.55,'#FFC060',.6*f)
    elif d=='card2':
        a=min(1,t*2.2); g=1 if t<.5 else 2*(1-t); c=s.c; c.move_to(1130,70); c.curve_to(900,120,760,340,740-60*a,350+270*a); c.curve_to(800,420,960,210,1130,70); s.fill(('#FFF2C8',.95*g)); gl(s,900,330,380,'#FFC868',.55*g)
        for j in range(34): r=random.Random(j); q=r.random()*6.28; e=(60+420*t)*r.uniform(.4,1.1); x,y=930+math.cos(q)*e,330+math.sin(q)*e*.8; z=r.uniform(7,18); s.poly([(x+z*math.cos(q+b)*(1 if b else .6),y+z*math.sin(q+b)) for b in(0,2,4)],(r.choice(('#FFD070','#8AC0FF','#FFFFFF','#C89AFF')),f))
    elif d=='card3':
        for j in range(5):
            u=max(0,min(1,t*1.5-j*.1)); P=lambda v:(1010-960*v,260-(200-j*26)*math.sin(v*math.pi)*1.0+j*60*v)
            for k in range(14):
                v=u-k*.018
                if 0<v<1: x,y=P(v); s.disc(x,y,7*(1-k/14),('#E4FFB0',(1-k/14)*.9)); 
            if 0<u<1: x,y=P(u); gl(s,x,y,60,'#C8FF7A',.8); s.poly([(x-24,y),(x+4,y-9),(x+4,y+9)],'#FFFFFF')
        gl(s,1040,260,240*(1-t)+10,'#D9FF9E',.7*f)
    elif d in('bottles','rose','candles'):
        C0=[(200,330),(600,330),(1000,330)] if d=='bottles' else [(500,500)] if d=='rose' else [(x,300-hh) for x,hh,_ in CAND]; M=(330 if d=='bottles' else 620 if d=='rose' else 190)
        for b,(cx,cy) in enumerate(C0):
            gl(s,cx,cy,M*(.35+.65*t),('#FFB060' if d!='rose' else '#FFF0D0'),.7*f)
            for j in range(60 if d=='rose' else 20): r=random.Random(b*100+j); q=r.random()*6.28; e=M*t*r.uniform(.3,1); x=cx+math.cos(q)*e; y=cy+math.sin(q)*e-(M*.25*t if d=='candles' else 0); z=r.uniform(3,9)*(.4+f); col=r.choice(('#FFE0A0','#FF7A5A','#8AF0D0','#9AB8FF','#FFFFFF') if d!='candles' else ('#FFD070','#FF8A2A','#FFF4D0')); s.poly([(x,y-z*2),(x+z*.5,y-z*.5),(x+z*2,y),(x+z*.5,y+z*.5),(x,y+z*2),(x-z*.5,y+z*.5),(x-z*2,y),(x-z*.5,y-z*.5)],(col,f))
    else:
        for j in range(26): r=random.Random(j); q=r.uniform(-2.9,-.2); e=1000*t*r.uniform(.5,1.1); raven(s,280+math.cos(q)*e,740+math.sin(q)*e,r.uniform(1.6,4.6),math.cos((i+j)*1.7)*.8+.2,'#1A100A')
    save(s,'%s_f%02d'%(d,i))
AN=dict(clock=12,street=6,bottles=8,rose=12,gate=12,card1=8,card2=8,card3=8,gazette=8,bridge=12,carriage=20,candles=6)
if __name__=='__main__':
    for d in SZ:
        for i in range(AN[d]): ambient(d,i,AN[d])
        for i in range(8): strike(d,i,8)
    from PIL import Image
    T=[]
    for d in SZ:
        w,h=SZ[d]; b=Image.open('out/%s.jpg'%d).convert('RGBA').resize((w//2,h//2))
        for k in('a01','a04','f02','f04'): x=b.copy(); o=Image.open('fr/%s_%s.png'%(d,k)).convert('RGBA'); x.alpha_composite(o); T.append(x.convert('RGB').resize((330,int(330*h/w))))
    H=[max(t.size[1] for t in T[i:i+4]) for i in range(0,len(T),4)]; sh=Image.new('RGB',(1320*2,max(sum(H[:6]),sum(H[6:])))); 
    for i,t in enumerate(T): r=i//4; col=r//6; sh.paste(t,(col*1320+(i%4)*330,sum(H[col*6:r])))
    sh.save('p3.jpg',quality=85)
