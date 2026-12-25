from k import *
sin,cos,pi=math.sin,math.cos,math.pi
def pill(s,x,y,r,c,ink,k='pause'): s.disc(x,y,r,c); icons(s,k,x,y,r*.40,ink)
def side(s,x,y,g,q,c): icons(s,'prev',x-g,y,q,c); icons(s,'next',x+g,y,q,c)
def env(i,n,seed=4): r=random.Random(seed*999+i); t=i/n; return (.35+.65*abs(sin(t*9.2)*cos(t*3.1+.4)))*(r.uniform(.72,1))*min(1,t*7+.15,(1-t)*7+.15)
def d29():  # sand on a sounding plate
    s=sq(); s.bg([(0,'#1D3438'),(1,'#0E1D20')]); H=1200; y,x=np.mgrid[0:H,0:H].astype(np.float32); u=(x-600)/560; v=(y-506)/560
    f=lambda n,m:np.cos(n*pi*u)*np.cos(m*pi*v)+np.cos(m*pi*u)*np.cos(n*pi*v)
    z=f(1,3)+.55*f(2,4)-.35*f(5,1); gy,gx=np.gradient(z); d=np.abs(z)/(np.hypot(gx,gy)+.0016); p=np.exp(-(d/8.5)**2)*.62+.006; p*=1.
    g=np.random.default_rng(3); a=np.zeros((H,H),np.float32); a[(g.random((H,H))<p*.55)]=1; a=np.clip(cv2.GaussianBlur(a,(0,0),.85)*2.1,0,1); m=(a*g.uniform(.75,1,(H,H))*255).astype(np.uint8)
    s.rr(38,-4+0,524,0,0); s.c.new_path(); sh=np.roll(m,(4,3),(0,1)); s.put(np.dstack([m*0]*3+[(sh*.6).astype(np.uint8)])); s.put(np.dstack([(m*.72).astype(np.uint8),(m*.90).astype(np.uint8),m,m]))
    s.rect(0,506,600,94,'#0A1517'); T(s,'رقصة الرمل',556,572,54,'#F2E4BE',al=1); icons(s,'pause',66,553,20,'#F2E4BE'); out(s,'29',.2)
def d30():  # a fern printed in sunlight: its leaves are the loudness
    s=wide(); s.bg([(0,'#12487E'),(1,'#0C3462')]); s.put((lambda n:np.dstack([np.zeros_like(n)]*3+[n]))(np.clip((noise(1200,600,8,(4,9,40),1)-.42)*230,0,90).astype(np.uint8))); n=64
    P=lambda t:(80+1040*t,250+34*sin(t*pi*1.1)-26*t)
    def leaf(q,x,y,a,L,w,c):
        ex,ey=x+L*cos(a),y+L*sin(a); nx,ny=-sin(a),cos(a); k=q.c; k.move_to(x,y); k.curve_to(x+L*.3*cos(a)+nx*w,y+L*.3*sin(a)+ny*w,x+L*.7*cos(a)+nx*w*.6,y+L*.7*sin(a)+ny*w*.6,ex,ey); k.curve_to(x+L*.7*cos(a)-nx*w*.6,y+L*.7*sin(a)-ny*w*.6,x+L*.3*cos(a)-nx*w,y+L*.3*sin(a)-ny*w,x,y); k.close_path(); q.fill(c)
    def fern(q,al):
        for i in range(n):
            t=(i+.5)/n; x,y=P(t); on=t<.44; c=('#F2F8FF',al*(1. if on else .30)); L=205*env(i,n); k=max(4,int(L/11))
            for sg in(-1,1):
                a=sg*(1.18)-.05; q.line(x,y,x+L*cos(a),y+L*sin(a),c,2)
                for j in range(1,k): f=j/k; l=16*(1-f)**.6+4; X,Y=x+L*f*cos(a),y+L*f*sin(a); leaf(q,X,Y,a-.85,l,2.6,c); leaf(q,X,Y,a+.85,l,2.6,c)
        for i in range(80): a,b=P(i/80),P((i+1)/80); q.line(*a,*b,('#F2F8FF',al*(1 if i/80<.44 else .35)),5-2.4*i/80)
    s.blurlayer(lambda q:fern(q,.55),5); fern(s,.95)
    s.rr(18,18,1164,564,56); s.stroke(('#F2F8FF',.55),2.5); T(s,'ما قاله المطر',1120,546,92,'#F4F9FF',al=1); pill(s,140,514,46,'#F4F9FF','#0C3462'); icons(s,'next',246,514,22,'#F4F9FF'); out(s,'30',.22)
def d31():  # the paper roll that a piano reads
    s=strip(); s.bg([(0,'#E4D2A6'),(.12,'#F1E4C2'),(.88,'#EADAB2'),(1,'#CDB785')]); r=random.Random(12); y0=26
    for row in range(17):
        x=-20
        while x<830:
            w=r.choice([12,12,26,44,90,130]); 
            if r.random()<.36: s.rr(x,y0+row*14.4,w,8.4,4.2); s.fill('#3A2214' if x>300 else ('#3A2214',.55))
            x+=w+r.choice([16,40,80,130])
    s.rect(0,8,840,3,('#8A6A3A',.5)); s.rect(0,279,840,3,('#8A6A3A',.5)); s.blurlayer(lambda q:q.rect(286,0,36,290,('#000000',.4)),8); s.rect(292,0,22,290,s.grad([(0,'#F4DDA4'),(.5,'#B98A45'),(1,'#7A5426')],292,0,314,0))
    s.blurlayer(lambda q:q.rect(810,0,60,290,('#000000',.55)),14); s.rect(830,0,370,290,'#1E2F2B'); T(s,'آخر ساعة قبل الفجر',1015,118,58,'#F1E4C2',fit=320); pill(s,1015,206,44,'#E9C67E','#1E2F2B'); side(s,1015,206,106,18,'#F1E4C2'); out(s,'31',.12,2.4)
def bell(s,x,y,k,a,c1,c2,c3,clap):
    c=s.c; c.save(); c.translate(x,y); c.rotate(a)
    s.rect(-7*k,-10*k,14*k,22*k,'#1A1410')
    if 1: c.save(); c.rotate(-a*.7); s.line(0,40*k,0,150*k,'#1A1410',7*k); s.disc(0,150*k,13*k,clap); c.restore()
    c.move_to(-24*k,16*k); c.curve_to(-46*k,34*k,-40*k,92*k,-72*k,126*k); c.line_to(-72*k,136*k); c.line_to(72*k,136*k); c.line_to(72*k,126*k); c.curve_to(40*k,92*k,46*k,34*k,24*k,16*k); c.close_path(); s.fill(s.grad([(0,c1),(.45,c2),(1,c3)],-60*k,0,60*k,0)); s.rect(-62*k,112*k,124*k,4*k,('#1A1410',.35)); s.rect(-36*k,44*k,72*k,3*k,('#1A1410',.35)); c.restore()
def d32():  # five bells, five pieces: ring one
    s=strip(); s.bg([(0,'#5C6B8C'),(1,'#A99AA6')]); s.rect(0,0,1200,34,'#2A2026'); s.rect(0,34,1200,5,'#4A3A40'); xs=[1110,960,790,600,420][::-1]; ks=[1.5,1.33,1.15,1.0,.86]
    for i,(x,k) in enumerate(zip(xs,ks)):
        on=i==1
        if on:
            for q,al in((-.2,.18),(-.14,.3)): s.blurlayer(lambda t:bell(t,x,36,k,q,'#C99A50','#C99A50','#C99A50','#C99A50'),5) if al>.2 else None
        bell(s,x,36,k,.25 if on else 0,*(('#FFE7AE','#E0A94E','#8A5A20','#F4D58E') if on else ('#8C8492','#5E5868','#38343F','#4A4550')))
    T(s,'ما قاله المطر',190,130,62,'#FFF6E2',fit=330,sh=4); pill(s,190,212,44,'#FFF6E2','#3A3450'); out(s,'32',.2)
def fhole(s,x,y,k,rot,flip=1):
    c=s.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k*flip); 
    p=[]; 
    for i in range(61): t=i/60; X=(t-.5)*300; Y=46*sin((t-.5)*2*pi*.98)*(.35+1.1*abs(t-.5)); p.append((X,Y,4+11*sin(t*pi)**1.4))
    c.move_to(p[0][0],p[0][1]-p[0][2]); [c.line_to(a,b-w) for a,b,w in p]; [c.line_to(a,b+w) for a,b,w in p[::-1]]; c.close_path(); s.fill('#160603')
    s.disc(-150,14,17,'#160603'); s.disc(150,-14,17,'#160603'); s.line(-8,-22,-8,-12,'#160603',4); s.line(8,12,8,22,'#160603',4); c.restore()
def d33():  # four strings: the one that sounds trembles
    s=wide(); s.bg([(0,'#8E3414'),(.5,'#C4571F'),(1,'#7A2A10')]); n=noise(1200,600,21,(3,7,30),9); s.put((lambda a:np.dstack([a*0]*3+[a]))(np.clip(np.abs(n-.5)*300,0,95).astype(np.uint8))); s.glow(520,240,560,'#FFB05A',.35)
    fhole(s,520,72,1.12,-.02); fhole(s,520,418,1.12,.02,-1)
    ys=[170,215,262,310]; s.blurlayer(lambda q:[q.line(-10,y+9,1210,y+9,('#1A0502',.6),5) for y in ys],4)
    for i,y in enumerate(ys):
        w=6.5-i*1.3
        if i==2:
            for h in range(9):
                A=26*(h-4)/4; s.c.move_to(-10,y); [s.c.line_to(X,y+A*sin(pi*X/1200)*abs(sin(pi*3*X/1200))**.9*(1 if int(3*X/1200)%2 else -1)) for X in range(0,1201,6)]; s.stroke(('#FFF3D8',.75 if h in(0,8) else .22),2.6)
        else: s.line(-10,y,1210,y,['#D8C7A8','#E4D6BA','','#F4EBD8'][i],w)
    s.rect(0,476,1200,124,('#1C0803',.9)); T(s,'أجنحة بلا ريح',1130,562,80,'#FFEBCB',al=1); pill(s,120,538,40,'#FFCF8A','#3A1206'); side(s,120,538,0,0,'#FFCF8A'); icons(s,'next',214,538,20,'#FFEBCB'); T(s,'1:52',330,556,50,'#E8A873'); out(s,'33',.3)
def d34(op=1.,nm='34'):  # a paper stage: the curtain opens with the music
    s=wide(); s.bg([(0,'#F3D9A0'),(.6,'#F0B577'),(1,'#D9825A')]); s.disc(660,190,104,'#FFF3D2'); r=random.Random(3)
    def layer(y,a,l,ph,col,sh=.35):
        def p(q): q.c.move_to(-20,640); [q.c.line_to(x,y+a*sin(x/l+ph)+a*.4*sin(x/l*2.3+ph*2)) for x in range(-20,1230,8)]; q.c.line_to(1230,640); q.c.close_path()
        s.blurlayer(lambda q:(p(q),q.fill(('#3A1420',sh))),9); p(s); s.fill(col)
    layer(300,14,190,1,'#C9727A'); 
    def boat(q,c,d=0):
        q.poly([(500+d,344+d),(716+d,344+d),(676+d,392+d),(536+d,392+d)],c); q.line(606+d,344+d,606+d,176+d,c,7); q.poly([(616+d,184+d),(616+d,330+d),(706+d,330+d)],c); q.poly([(596+d,206+d),(596+d,330+d),(526+d,330+d)],c)
    s.blurlayer(lambda q:boat(q,('#3A1420',.4),7),7); boat(s,'#4A1F3A'); layer(372,20,120,2,'#A34E6B'); layer(430,22,95,.3,'#70345C'); layer(486,18,130,1.4,'#452549')
    s.disc(884,120,0.1,'#452549')
    for sd in(0,1):
        W=600*(1-op)+op*150; n=int(5 if op>.5 else 11)
        for i in range(n):
            a=W*i/n; w=W/n+1; x=a if sd==0 else 1200-a-w; s.rect(x,0,w,600,s.grad([(0,'#5A0E1C'),(.45,'#B3263A'),(1,'#5A0E1C')],x,0,x+w,0))
        if op>.5: X=W if sd==0 else 1200-W; s.blurlayer(lambda q:q.rect(X-(0 if sd==0 else 26),0,26,600,('#1A0508',.6)),12)
    for i in range(9): x=i*150; s.c.new_sub_path(); s.c.save(); s.c.translate(x,0); s.c.scale(1,.72); s.c.arc(0,0,84,0,pi); s.c.restore(); s.fill('#8E1A2C'); s.c.save(); s.c.translate(x,0); s.c.scale(1,.72); s.c.new_sub_path(); s.c.arc(0,0,84,0,pi); s.c.restore(); s.stroke('#E9B65C',7)
    s.rect(0,500,1200,100,'#2A1220'); s.rect(0,500,1200,6,'#E9B65C'); T(s,'أول الضباب',1130,574,72,'#FCE9C6',al=1); pill(s,110,553,36,'#E9B65C','#2A1220','pause' if op>.5 else 'play'); icons(s,'next',198,553,18,'#FCE9C6'); out(s,nm,.18)
def swift(s,x,y,k,rot,f,c):
    q=s.c; q.save(); q.translate(x,y); q.rotate(rot); q.scale(k,k); u=-34*f
    q.move_to(30,0); q.curve_to(18,-9,-10,-9,-26,-3); q.line_to(-48,-9); q.line_to(-40,0); q.line_to(-48,9); q.line_to(-26,4); q.curve_to(-8,10,18,9,30,0); q.close_path(); s.fill(c)
    q.move_to(12,-4); q.curve_to(4,u*.8-6,-14,u*1.25,-34,u*1.5); q.curve_to(-22,u*.7,-18,u*.2,-14,0); q.close_path(); s.fill(c); q.restore()
def d35():  # the spinning disc of moving pictures
    s=sq(); s.bg([(0,'#D9472B'),(1,'#B93620')]); cx=cy=300; s.blurlayer(lambda q:q.disc(cx+5,cy+12,268,('#3A0A04',.55)),12); s.disc(cx,cy,268,'#F6EBD0'); s.ring(cx,cy,258,'#1E4A52',5)
    for i in range(12):
        a=i*pi/6-pi/2; c=s.c; c.save(); c.translate(cx,cy); c.rotate(a); s.rr(212,-5,38,10,5); s.fill('#B93620'); c.restore(); f=sin(i*pi/6*1)*1.0; swift(s,cx+168*cos(a+pi/12),cy+168*sin(a+pi/12),.95,a+pi/12+pi/2,f if abs(f)>.15 else .15,'#1E4A52')
        s.disc(cx+108*cos(a),cy+108*sin(a),5+3*(i%3),'#E0A23A')
    s.disc(cx,cy,84,'#1E4A52'); icons(s,'pause',cx,cy,34,'#F6EBD0'); out(s,'35',.12)
def bird(s,x,y,k,c,d=1):
    q=s.c; q.save(); q.translate(x,y); q.scale(k*d,k); q.move_to(26,-34); q.line_to(40,-30); q.line_to(27,-25); q.curve_to(26,-8,10,2,-8,2); q.line_to(-40,16); q.line_to(-34,4); q.curve_to(-26,-18,-8,-26,6,-30); q.curve_to(8,-46,24,-46,26,-34); q.close_path(); s.fill(c); q.restore()
def d36():  # birds on the wires are the notes
    s=wide(); s.bg([(0,'#BFD3D6'),(.55,'#F2DDC0'),(1,'#F0B9A0')]); ink='#27323F'
    Y=lambda i,x:78+i*62+26*(1-((x-600)/600)**2)
    for i in range(5): s.c.move_to(-10,Y(i,-10)); [s.c.line_to(x,Y(i,x)) for x in range(0,1211,20)]; s.stroke(ink,3.2)
    r=random.Random(9); 
    for x,i in zip(range(120,1130,72),[3,2,2,1,0,1,3,2,4,2,1,0,2,3,1]):
        if x<430: r2=(430-x)/300; swift(s,x+20,Y(i,x)-40-50*r2,.95-.2*r2,-.5,1.0,ink)
        else: bird(s,x,Y(i,x)-2,1.0,ink,1 if (x//72)%3 else -1)
    s.rect(0,450,1200,150,ink); T(s,'طيور الأسلاك',1130,552,92,'#FBEBD3',al=1); pill(s,130,525,46,'#F2B79A',ink); icons(s,'next',238,525,22,'#FBEBD3'); T(s,'0:48',350,544,52,'#BFD3D6'); out(s,'36',.1)
def d37():  # the wheel of the night, and the weather you mix yourself
    s=big(); s.bg([(0,'#10182B'),(1,'#1A2138')]); cx,cy,R=600,640,560; c=s.c; W=[('الغروب','#D9704A','#F2B27A'),('الضباب','#6D8794','#A9BDC4'),('المنتصف','#2C3F8C','#5468B8'),('السَّحَر','#8E5A8C','#D79AA8')]
    for i,(n,a,b) in enumerate(W):
        a0=-(i+1)*pi/4; a1=a0+pi/4; on=i==1; r=R if not on else R+22
        c.new_path(); c.arc(cx,cy,r,a0+.012,a1-.012); c.arc_negative(cx,cy,300,a1-.02,a0+.02); c.close_path(); s.fill((a,1. if on else .55)); m=(a0+a1)/2; X,Y=cx+438*cos(m),cy+438*sin(m)-34
        ink='#FFFFFF' if on else '#E8DCCB'
        if i==0: s.disc(X,Y+10,34,b); s.rect(X-60,Y+12,120,26,(a,1)); s.line(X-56,Y+16,X+56,Y+16,ink,4)
        if i==1: [s.rr(X-52+q*14,Y-30+q*20,104-q*10,10,5) or s.fill(ink) for q in range(4)]
        if i==2: wx(s,'moon',X+4,Y,1.5,ink,ink)
        if i==3: [s.line(X+0,Y+q,X+0,Y-q,ink,5) for q in(34,)]; s.line(X-34,Y,X+34,Y,ink,5); s.line(X-14,Y-14,X+14,Y+14,ink,3); s.line(X-14,Y+14,X+14,Y-14,ink,3)
        T(s,n,X,Y+92,50,ink)
    T(s,'أول الضباب',600,520,92,'#F6EEDC',fit=440); pill(s,600,602,50,'#F2B27A','#10182B'); side(s,600,602,130,22,'#F6EEDC')
    for i,(n,l,col) in enumerate([('مطر',4,'#7FB4D6'),('ريح',2,'#A9BDC4'),('نار',3,'#F09A5A'),('أجراس',1,'#E9C67E')]):
        x=1020-i*280; s.rr(x-120,720,240,430,48); s.fill('#232C48'); [s.rr(x-84,1000-q*62,168,48,16) or s.fill(col if q<l else '#36415F') for q in range(5)]; T(s,n,x,1116,60,'#F6EEDC',ar='am')
    out(s,'37',.2)
def d38():  # a moth whose wings are the sound
    s=sq(); s.bg([(0,'#DCE0D0'),(1,'#C4CBB8')]); cx,cy=300,262; r=random.Random(6)
    def wings(q,dx=0,dy=0,sh=None):
        for sd in(-1,1):
            for part,(a0,a1,L0,n,cols) in enumerate([(-1.02,.30,270,46,('#3B2A4A','#7A4A6E','#D98E5A')),(.36,1.30,190,34,('#4A3040','#A05A54','#E3B06A'))]):
                for i in range(n):
                    t=i/(n-1); a=a0+(a1-a0)*t; L=L0*(.62+.38*sin(pi*min(1,t*1.15+.12))**.6)*(.86+.14*env(i,n,7+part)); w=L*(a1-a0)/n*.62
                    for f0,f1,col in((.10,.55,cols[0]),(.57,.84,cols[1]),(.865,1.,cols[2])):
                        q.line(cx+dx+sd*L*f0*cos(a),cy+dy+L*f0*sin(a),cx+dx+sd*L*f1*cos(a),cy+dy+L*f1*sin(a),sh or col,max(1.6,w*(f0+f1)/2))
    s.blurlayer(lambda q:wings(q,6,14,('#2A2A20',.5)),9); wings(s)
    for sd in(-1,1): x,y=cx+sd*142,cy-62; s.disc(x,y,27,'#E3B06A'); s.disc(x,y,19,'#2A1E36'); s.disc(x+5,y-5,6,'#F6EBD0'); s.c.move_to(cx+sd*5,cy-72); s.c.curve_to(cx+sd*14,cy-120,cx+sd*44,cy-146,cx+sd*70,cy-152); s.stroke('#2A1E26',4)
    s.c.save(); s.c.translate(cx,cy+14); s.c.scale(1,3.7); s.disc(0,0,22,'#2E2230'); s.c.restore(); s.disc(cx,cy-66,20,'#2E2230'); [s.line(cx-17,cy+6+q*17,cx+17,cy+6+q*17,('#C98A62',.8),4) for q in range(4)]
    s.line(cx,cy-10,cx+3,cy-6,'#FFFFFF',3); s.disc(cx,cy-14,8,'#F4F4F0')
    s.blurlayer(lambda q:q.rect(64,500,472,78,('#2A2A20',.4)),6); s.rect(62,492,476,80,'#F8F3E2'); T(s,'فراشة المنتصف',512,550,50,'#2E2230',al=1,fit=330); icons(s,'pause',112,532,19,'#A0403A'); out(s,'38',.16)
