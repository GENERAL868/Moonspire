from m import *
import m
EO=C.FILL_RULE_EVEN_ODD
def eo(s,src): s.c.set_fill_rule(EO); s.fill(src); s.c.set_fill_rule(C.FILL_RULE_WINDING)
def petal(s,cx,cy,a,r1,r2,wi,wo):
    c=s.c; c.save(); c.translate(cx,cy); c.rotate(a); k=r2-wo*.85; c.move_to(-wi/2,-r1); c.line_to(-wo/2,-k); c.curve_to(-wo/2,-k-wo*.42,-wo*.2,-k-wo*.7,0,-r2); c.curve_to(wo*.2,-k-wo*.7,wo/2,-k-wo*.42,wo/2,-k); c.line_to(wi/2,-r1); c.curve_to(wi*.3,-r1+wi*.35,-wi*.3,-r1+wi*.35,-wi/2,-r1); c.close_path(); c.restore()
def quat(s,x,y,r,rot=0):
    c=s.c
    for i in range(4): a=rot+i*pi/2; c.new_sub_path(); c.arc(x+r*.5*cos(a),y+r*.5*sin(a),r*.5,a-pi*.75,a+pi*.75) if i==0 else c.arc(x+r*.5*cos(a),y+r*.5*sin(a),r*.5,a-pi*.75,a+pi*.75)
    c.close_path()
def quatf(s,x,y,r,col,rot=0): [s.disc(x+r*.46*cos(rot+i*pi/2),y+r*.46*sin(rot+i*pi/2),r*.46,col) for i in range(4)]; s.disc(x,y,r*.4,col)
def rosep(s,cx,cy,R,n,r1=.36,small=True):
    for i in range(n): petal(s,cx,cy,i*2*pi/n,R*r1,R*.93,R*r1*2*pi/n*.74,R*.68*2*pi/n*.80)
    if small: [ (s.c.new_sub_path(),s.c.arc(cx+R*.885*sin((i+.5)*2*pi/n),cy-R*.885*cos((i+.5)*2*pi/n),R*.30/n*2.2,0,7)) for i in range(n)]
def stone(s,x0,y0,x1,y1,a='#6A655C',b='#2E2C29'): return s.grad([(0,a),(1,b)],x0,y0,x1,y1)
def tex(s,seed,amt=60): grain(s,seed,amt,(8,30,120),1)
def arch(s,x,y,w,h,rise):
    c=s.c; sp=y-h+rise; c.move_to(x-w/2,y); c.line_to(x-w/2,sp); c.curve_to(x-w/2,sp-rise*.55,x-w*.22,sp-rise*.80,x,y-h); c.curve_to(x+w*.22,sp-rise*.80,x+w/2,sp-rise*.55,x+w/2,sp); c.line_to(x+w/2,y); c.close_path()
def night(s,H,seed=5,a='#0C1220',b='#33404F',mo=None):
    s.bg([(0,a),(1,b)]); 
    if mo: moon(s,*mo)
    fog(s,seed,'#8FA3B5',.35,.4,1.1)
def d29():  # sand gathers into a rose window
    s=sq(); s.bg([(0,'#4A463F'),(1,'#1E1C1A')]); tex(s,4); cx,cy,R=300,252,236; [quatf(s,x,y,34,'#141210',pi/4) for x,y in((52,46),(548,46),(52,458),(548,458))]
    s.blurlayer(lambda q:q.disc(cx+4,cy+8,R+14,('#000000',.7)),10); s.disc(cx,cy,R+12,brass(s,60,0,540,500)); s.disc(cx,cy,R+2,'#0C1518'); H=1200; y,x=np.mgrid[0:H,0:H].astype(np.float32); X=(x/2-cx)/R; Y=(y/2-cy)/R; r=np.hypot(X,Y); th=np.arctan2(Y,X)
    z=np.cos(8*th)*np.sin(np.pi*r*1.55)**2*1.1+.75*np.cos(2*np.pi*r*1.75)+.1; gy,gx=np.gradient(z); d=np.abs(z)/(np.hypot(gx,gy)+.0016); p=(np.exp(-(d/8)**2)*.62+.006)*(r<.965); g=np.random.default_rng(3); a=(g.random((H,H))<p*.6).astype(np.float32); a=np.clip(cv2.GaussianBlur(a,(0,0),.85)*2.2,0,1); w=(a*g.uniform(.75,1,(H,H))*255).astype(np.uint8); s.put(np.dstack([(w*.62).astype(np.uint8),(w*.84).astype(np.uint8),w,w]))
    s.rect(0,508,600,92,'#0E0D0C'); s.rect(0,508,600,4,BR); T(s,'رقصة الرمل',552,572,54,IV,al=1); icons(s,'pause',68,555,20,AM); out(s,'29',.25)
def d30():
    s=wide(); s.bg([(0,'#0F3F72'),(1,'#081F40')]); s.put((lambda n:np.dstack([np.zeros_like(n)]*3+[n]))(np.clip((noise(1200,600,8,(4,9,40),1)-.42)*260,0,110).astype(np.uint8))); W='#EAF3FF'
    for i in range(9):   # the shadow of an arcade
        x=60+i*135; lancetP(s,x,424,118,380); s.stroke((W,.30),3); lancetP(s,x-28,424,52,250); s.stroke((W,.22),2); lancetP(s,x+28,424,52,250); s.stroke((W,.22),2); s.ring(x,150,24,(W,.26),2.4); quatf(s,x,150,15,(W,.13))
    n=64; P=lambda t:(80+1040*t,250+34*sin(t*pi*1.1)-26*t)
    def fern(q,al):
        for i in range(n):
            t=(i+.5)/n; x,y=P(t); c=(W,al*(1. if t<.44 else .34)); L=190*env(i,n); k=max(4,int(L/11))
            for sg in(-1,1):
                a=sg*1.18-.05; q.line(x,y,x+L*cos(a),y+L*sin(a),c,2)
                for j in range(1,k): f=j/k; l=17*(1-f)**.6+4; X,Y=x+L*f*cos(a),y+L*f*sin(a); q.line(X,Y,X+l*cos(a-.85),Y+l*sin(a-.85),c,3.6); q.line(X,Y,X+l*cos(a+.85),Y+l*sin(a+.85),c,3.6)
        for i in range(80): A,b=P(i/80),P((i+1)/80); q.line(*A,*b,(W,al*(1 if i/80<.44 else .4)),5-2.4*i/80)
    s.blurlayer(lambda q:fern(q,.6),6); fern(s,.96); s.rr(18,18,1164,564,56); s.stroke((W,.6),2.5); s.rect(20,430,1160,2,(W,.5))
    T(s,'ما قاله المطر',1120,540,90,W,al=1); pill(s,140,508,46,W,'#0A2A52'); icons(s,'next',246,508,22,W); out(s,'30',.35)
def d31():
    s=strip(); s.bg([(0,'#9C8558'),(.14,'#CDB682'),(.86,'#C2A971'),(1,'#7E6840')]); grain(s,6,24,(6,20,90),2); r=random.Random(12)
    for row in range(17):
        x=-20
        while x<830:
            w=r.choice([12,12,26,44,90,130])
            if r.random()<.36: s.rr(x,26+row*14.4,w,8.4,4.2); s.fill('#1E100A' if x>300 else ('#1E100A',.6))
            x+=w+r.choice([16,40,80,130])
    s.blurlayer(lambda q:q.rect(284,0,40,290,('#000000',.5)),9); s.rect(288,0,28,290,brass(s,288,0,316,0)); [quatf(s,302,y,11,'#2A180C',pi/4) for y in range(24,290,48)]
    s.blurlayer(lambda q:q.rect(790,0,70,290,('#000000',.7)),14); s.rect(820,0,380,290,s.grad([(0,'#3A2216'),(1,'#160B07')],0,0,0,290))
    for i in range(4): lancetP(s,872+i*94,282,78,262); s.fill(('#0A0403',.65)); lancetP(s,872+i*94,282,78,262); s.stroke(('#8A6238',.7),3)
    T(s,'آخر ساعة قبل الفجر',1012,122,58,'#F6E6C2',fit=330,sh=6); pill(s,1012,212,44,AM,'#1A0D07'); side(s,1012,212,108,18,'#F6E6C2'); out(s,'31',.25,2.4)
def d32():  # a belfry of five pointed openings
    s=strip(); s.bg([(0,'#141C30'),(1,'#4A5A74')]); fog(s,5,'#9FB2C8',.4,.3,1.1); xs=[1118,962,806,650,494]
    a=3; s.glow(xs[a],170,170,'#F2A24A',.75)
    for i,x in enumerate(xs): bell(s,x,58,.98-.0*i-(4-i)*.0-i*0-.07*(4-a if 0 else i)*-1*0-.06*i*0-(.07*i if 0 else .055*(4-i)*-1*0) if 0 else .64+.035*i,.24 if i==a else 0,*(('#FFE7AE','#E0A94E','#8A5A20','#F4D58E') if i==a else ('#57525A','#2C2930','#161419','#3A363E')))
    def wall(q): q.c.rectangle(-20,-20,1240,330); [lancetP(q,x,276,132,262) for x in xs]
    s.blurlayer(lambda q:(wall(q),eo(q,('#000000',.7))),9); wall(s); eo(s,stone(s,0,0,0,290,'#5E5950','#34312D'))
    for x in xs: lancetP(s,x,278,142,270); s.stroke('#8C8474',4)
    [quatf(s,(x+xs[i+1])/2,34,13,'#1A1816') for i,x in enumerate(xs[:-1])]; s.rect(0,276,1200,14,'#7A7364'); T(s,'أول الضباب',212,124,64,IV,fit=340,sh=5); pill(s,212,206,44,AM,'#1A1816'); side(s,212,206,106,18,IV); out(s,'32',.25)
def d33():  # strings over a carved gothic rose
    s=wide(); s.bg([(0,'#3A150A'),(.5,'#6E2E14'),(1,'#2A0E07')]); n=noise(1200,600,21,(3,7,30),9); s.put((lambda a:np.dstack([a*0]*3+[a]))(np.clip(np.abs(n-.5)*330,0,120).astype(np.uint8))); cx,cy,R=600,238,196
    s.glow(cx,cy,420,'#E08A3A',.35); s.disc(cx,cy,R+22,'#1A0804'); s.ring(cx,cy,R+18,BR,5); s.disc(cx,cy,R+4,'#8A4A22'); s.ring(cx,cy,R+4,'#C98A4A',2); rosep(s,cx,cy,R,12); s.fill('#120402'); rosep(s,cx,cy,R,12); s.stroke('#C98A4A',2.4); quatf(s,cx,cy,52,'#120402',pi/4); s.ring(cx,cy,62,'#C98A4A',3)
    ys=[166,214,262,310]; s.blurlayer(lambda q:[q.line(-10,y+10,1210,y+10,('#000000',.7),6) for y in ys],4)
    for i,y in enumerate(ys):
        if i==2:
            for h in range(9): A=28*(h-4)/4; s.c.move_to(-10,y); [s.c.line_to(X,y+A*sin(pi*3*X/1200)*sin(pi*X/1200)**.4) for X in range(0,1200,6)]; s.stroke(('#FFE9BC',.85 if h in(0,8) else .25),2.6)
        else: s.line(-10,y,1210,y,['#BFA77E','#D8C296','','#F0E0BC'][i],6.5-i*1.3)
    s.rect(0,470,1200,130,'#120402'); s.rect(0,470,1200,5,BR); T(s,'أجنحة بلا ريح',1130,560,80,IV,al=1); pill(s,120,536,42,AM,'#120402'); icons(s,'next',216,536,20,IV); T(s,'1:52',330,554,50,AM); out(s,'33',.35)
def d34(op=1.,nm='34'):  # a paper cathedral city behind a pointed stage arch
    s=wide(); s.bg([(0,'#1B1730'),(.55,'#6A2E3E'),(1,'#D07A48')]); moon(s,640,250,92)
    for b,sd,hr,wr,col,ed in((420,4,(150,270),(26,44),'#7A3E4C','#8A4C58'),(476,9,(130,250),(34,54),'#4C2438','#5C3044'),(530,21,(90,190),(44,70),'#241226','#34203A')):
        s.blurlayer(lambda q:city(q,b+6,sd,20,hr,wr,'#0A0410','#0A0410','#0A0410',0.),9); city(s,b,sd,20,hr,wr,col,ed,'#FFC060',.16 if b>500 else 0.)
    for sd in(0,1):
        W=600*(1-op)+op*205; n=6 if op>.5 else 11
        for i in range(n): a=W*i/n; w=W/n+1; x=a if sd==0 else 1200-a-w; s.rect(x,0,w,520,s.grad([(0,'#2E0510'),(.45,'#8A1428'),(1,'#2E0510')],x,0,x+w,0))
        if op>.5: X=W if sd==0 else 1200-W; s.blurlayer(lambda q:q.rect(X-(0 if sd==0 else 26),0,26,520,('#000000',.7)),12)
    def fr(q): q.c.rectangle(-20,-20,1240,540); arch(q,600,530,1010,506,250)
    s.blurlayer(lambda q:(fr(q),eo(q,('#000000',.8))),14); fr(s); eo(s,s.grad([(0,'#4A3020'),(1,'#1C100A')],0,0,0,520)); arch(s,600,530,1010,506,250); s.stroke(BR,7); arch(s,600,530,1046,524,262); s.stroke(('#B98F4E',.5),3)
    for sg in(-1,1): X=600+sg*500; s.ring(X,86,54,BR,4); quatf(s,X,86,42,'#0C0604',pi/4); quatf(s,600+sg*376,42,20,'#0C0604',pi/4)
    s.rect(0,492,1200,108,'#120A08'); s.rect(0,492,1200,5,BR); T(s,'أول الضباب',1130,570,72,IV,al=1); pill(s,110,548,37,AM,'#120A08','pause' if op>.5 else 'play'); icons(s,'next',198,548,18,IV); out(s,nm,.25)
def d35():  # ravens in a turning rose
    s=sq(); s.bg([(0,'#2A1016'),(1,'#0E0508')]); cx=cy=300; tex(s,8,40); [quatf(s,x,y,34,('#8A1C2C',.8),pi/4) for x in(46,554) for y in(46,554)]; s.blurlayer(lambda q:q.disc(cx+5,cy+12,270,('#000000',.8)),12); s.disc(cx,cy,270,'#D8C9A2'); s.ring(cx,cy,262,'#1A1012',6); ink='#1A1012'
    for i in range(12):
        a=i*pi/6; petal(s,cx,cy,a,112,246,46,88); s.stroke(ink,4); f=sin(a); q=a+0; swift(s,cx+182*sin(q),cy-182*cos(q),.86,q,f if abs(f)>.15 else .15,ink); s.disc(cx+240*sin(a+pi/12),cy-240*cos(a+pi/12),9,'#8A1C2C')
    s.disc(cx,cy,100,ink); s.ring(cx,cy,90,BR,3); icons(s,'pause',cx,cy,36,'#F1E7D2'); out(s,'35',.3)
def d36():  # ravens on the wires, spires under the moon
    s=wide(); s.bg([(0,'#1A2233'),(.6,'#51586E'),(1,'#A77E70')]); moon(s,960,190,120); city(s,470,41,18,(130,270),(30,52),'#2B2E40','#383B50','#F2B65C',.22); fog(s,12,'#A9B2C4',.35,.5,.85)
    Y=lambda i,x:70+i*60+26*(1-((x-600)/600)**2); ink='#0B0D14'
    for i in range(5): s.c.move_to(-10,Y(i,-10)); [s.c.line_to(x,Y(i,x)) for x in range(0,1211,20)]; s.stroke(ink,3.4)
    for x,i in zip(range(120,1130,72),[3,2,2,1,0,1,3,2,4,2,1,0,2,3,1]):
        if x<430: q=(430-x)/300; swift(s,x+20,Y(i,x)-34-40*q,1.05-.2*q,-.5,1.,ink)
        else: bird(s,x,Y(i,x)-2,1.08,ink,1 if (x//72)%3 else -1)
    s.rect(0,450,1200,150,ink); s.rect(0,450,1200,4,BR); T(s,'غربان الأسلاك',1130,552,92,IV,al=1); pill(s,130,526,46,AM,ink); icons(s,'next',238,526,22,IV); T(s,'0:48',350,545,52,'#A9B2C4'); out(s,'36',.25)
def d37():  # half a rose window: the watches of the night
    s=big(); s.bg([(0,'#35322D'),(1,'#191715')]); tex(s,14); cx,cy,R=600,636,556; c=s.c; G=[('الغروب','#C8542E','#F0A050'),('الضباب','#4E7C86','#A8D0CE'),('المنتصف','#23357E','#5A74CC'),('السَّحَر','#6E3470','#C07AA0')]
    c.new_sub_path(); c.arc(cx,cy,R+22,pi,2*pi); c.close_path(); s.fill('#0A0908'); c.new_sub_path(); c.arc(cx,cy,R+22,pi,2*pi); s.stroke('#8C8474',8)
    for i,(n,a,b) in enumerate(G):
        m=-(i+.5)*pi/4; on=i==1
        for j in(-1,0,1):
            g=m+j*pi/12; petal(s,cx,cy,g+pi/2,262,R,62,132); q=C.RadialGradient(cx,cy,260,cx,cy,R); q.add_color_stop_rgba(0,*hexc(b,1. if on else .55)); q.add_color_stop_rgba(1,*hexc(a,1. if on else .5)); c.set_source(q); c.fill_preserve(); s.stroke('#8C8474' if not on else '#E9C67E',6)
        if on: s.glow(cx+430*cos(m),cy+430*sin(m),190,'#DFF6F2',.35)
        X,Y=cx+405*cos(m),cy+405*sin(m); T(s,n,X,Y+18,62,'#FFFFFF' if on else '#E6DCCB',sh=9,shc=('#000000',.95))
    c.new_sub_path(); c.arc(cx,cy,262,pi,2*pi); c.close_path(); s.fill('#12100E'); c.new_sub_path(); c.arc(cx,cy,262,pi,2*pi); s.stroke('#8C8474',6); T(s,'أول الضباب',600,520,88,IV,fit=390); pill(s,600,592,44,AM,'#12100E'); side(s,600,592,112,20,IV); s.rect(0,640,1200,14,'#7A7364')
    for i,(n,l,col) in enumerate([('مطر',4,'#5FA0D0'),('ريح',2,'#9FC4C0'),('نار',3,'#F08A3A'),('أجراس',1,'#E9C67E')]):
        x=1032-i*288; lancetP(s,x,1050,216,376); s.fill('#0A0908'); c.save(); lancetP(s,x,1042,196,358); c.clip()
        for q in range(5):
            y=1042-(q+1)*71.6; s.rect(x-98,y,196,71.6,(col,1.-.07*q) if q<l else '#26242A'); s.rect(x-98,y,196,5,'#0A0908')
        s.rect(x-2.5,640,5,410,'#0A0908'); s.line(x-98,1042,x+98,684,('#0A0908',.55),3); s.line(x+98,1042,x-98,684,('#0A0908',.55),3); c.restore(); lancetP(s,x,1050,216,376); s.stroke('#8C8474',6); T(s,n,x,1134,64,IV,ar='am')
    out(s,'37',.3)
def d38():
    s=sq(); s.bg([(0,'#1C2A26'),(1,'#0A100E')]); tex(s,3,30); s.glow(300,250,300,'#4E7C68',.35); arch(s,300,488,520,470,250); s.stroke(BR,6); arch(s,300,488,496,452,238); s.stroke(('#B98F4E',.45),2.5); [quatf(s,x,58,30,('#B98F4E',.55),pi/4) for x in(58,542)]; cx,cy=300,280
    def wings(q,dx=0,dy=0,sh=None):
        for sd in(-1,1):
            for part,(a0,a1,L0,n,cols) in enumerate([(-1.02,.30,226,46,('#5A1424','#C9A25A','#F1E1B8')),(.36,1.30,158,34,('#5A1424','#A8323E','#E3B06A'))]):
                for i in range(n):
                    t=i/(n-1); a=a0+(a1-a0)*t; L=L0*(.62+.38*sin(pi*min(1,t*1.15+.12))**.6)*(.86+.14*env(i,n,7+part)); w=L*(a1-a0)/n*.62
                    for f0,f1,col in((.10,.55,cols[0]),(.57,.84,cols[1]),(.865,1.,cols[2])): q.line(cx+dx+sd*L*f0*cos(a),cy+dy+L*f0*sin(a),cx+dx+sd*L*f1*cos(a),cy+dy+L*f1*sin(a),sh or col,max(1.6,w*(f0+f1)/2))
    s.blurlayer(lambda q:wings(q,4,14,('#000000',.7)),10); wings(s)
    for sd in(-1,1): x,y=cx+sd*119,cy-52; s.disc(x,y,24,'#F1E1B8'); s.disc(x,y,17,'#12080C'); s.disc(x+4,y-4,5,'#F6EBD0'); s.c.move_to(cx+sd*5,cy-62); s.c.curve_to(cx+sd*12,cy-104,cx+sd*36,cy-124,cx+sd*58,cy-130); s.stroke('#D8BE8A',3.6)
    s.c.save(); s.c.translate(cx,cy+12); s.c.scale(1,3.6); s.disc(0,0,19,'#1A0C10'); s.c.restore(); s.disc(cx,cy-56,17,'#1A0C10'); [s.line(cx-14,cy+6+q*15,cx+14,cy+6+q*15,('#D8A05A',.9),3.6) for q in range(4)]; s.disc(cx,cy-12,7,'#F4F4F0')
    s.blurlayer(lambda q:q.rect(64,496,472,78,('#000000',.7)),6); s.rr(62,490,476,80,10); s.fill(brass(s,62,480,538,600)); T(s,'فراشة المنتصف',512,547,50,'#22120A',al=1,fit=330); icons(s,'pause',112,530,19,'#22120A'); out(s,'38',.3)
def d39():  # a wrought-iron gate under the moon
    s=wide(); night(s,600,7,'#0E1626','#4E5C70'); moon(s,600,236,196,'#8E8494','#564E66','#8088A8',.45); city(s,600,15,12,(100,240),(26,46),'#1B2432','#253142','#F2B65C',.12); I='#07080B'; c=s.c
    for x in list(range(60,400,42))+list(range(1140,800,-42)):
        d=abs(x-600); y=60+ (520-d)*.42 if 0 else 250-(540-d)*.0-((d-200)*.0)-(d-200)*.42; s.line(x,y,x,600,I,9); s.poly([(x-13,y+6),(x,y-40),(x+13,y+6)],I); s.disc(x,y+14,8,I)
    for sg in(-1,1):
        for yy in(400,520): s.line(600+sg*200,yy,600+sg*560,yy,I,10)
        for i in range(4): X=600+sg*(240+i*84); s.ring(X,460,34,I,7); quatf(s,X,460,20,I,pi/4)
        s.rect(600+sg*575-34,150,68,450,I); s.poly([(600+sg*575-44,150),(600+sg*575+44,150),(600+sg*575,50)],I)
    T(s,'10:47',600,312,240,IV,sh=14); T(s,'الثلاثاء 22 ديسمبر',600,430,74,AM,sh=8,fit=370); T(s,'9° غيوم',600,520,60,IV,ar='am',sh=7); out(s,'39',.3)
def d40():  # a cathedral front: the rose is the clock, the windows are the days
    s=big(); night(s,1200,3,'#0C1424','#46556A',(1010,170,84)); st=stone(s,0,100,0,1200,'#6E685D','#2C2A27'); dk='#121110'
    for x in(170,1030): s.rect(x-130,360,260,860,st); s.poly([(x-140,364),(x+140,364),(x,30)],s.grad([(0,'#3C424C'),(1,'#1C2027')],0,30,0,364)); s.line(x,34,x,4,dk,6); s.rect(x-140,356,280,14,'#8C8474'); lancetP(s,x,640,100,220); s.fill(dk); lancetP(s,x,640,100,220); s.stroke('#8C8474',5)
    s.poly([(290,420),(910,420),(600,110)],st); s.rect(290,418,620,800,st); s.line(290,420,600,110,'#8C8474',9); s.line(910,420,600,110,'#8C8474',9); tex(s,22,40)
    cx,cy,R=600,480,212; s.blurlayer(lambda q:q.disc(cx,cy+10,R+30,('#000000',.7)),14); s.disc(cx,cy,R+26,'#8C8474'); s.disc(cx,cy,R+14,dk); s.glow(cx,cy,R*1.5,'#F2A24A',.4); rosep(s,cx,cy,R,12); s.fill('#E89A3C'); rosep(s,cx,cy,R,12); s.stroke('#3A1E0C',3); s.disc(cx,cy,66,'#5A1622')
    for a,l,w in(((10+47/60)*pi/6,112,17),(47*pi/30,176,11)): X,Y=cx+l*sin(a),cy-l*cos(a); s.line(cx,cy,X,Y,dk,w+7); s.line(cx,cy,X,Y,'#FFF6E0',w)
    s.disc(cx,cy,17,'#FFF6E0'); s.rect(0,712,1200,488,s.grad([(0,'#1A1815'),(1,'#0E0D0C')],0,712,0,1200)); s.rect(0,708,1200,8,'#8C8474'); T(s,'الثلاثاء 22 ديسمبر',1130,800,78,AM,al=1); T(s,'9° غيوم',70,800,76,IV,ar='am',al=0)
    from ex import pane
    for i,(d,dt,w,hi) in enumerate([('الأربعاء','23','rain',21),('الخميس','24','cloud',19),('الجمعة','25','sun',17),('السبت','26','part',18),('الأحد','27','sun',20)]): x=1080-i*240; pane(s,x,1050,142,206,w); T(s,d,x-0,1110,50,IV,ar='am',fit=200); T(s,'%d°'%hi,x+5,1174,58,AM)
    out(s,'40',.25)
def d41():  # the month as a rose window; today is lit
    s=big(); s.bg([(0,'#35322D'),(1,'#171513')]); tex(s,31); cx,cy,R=600,560,520; s.disc(cx,cy,R+16,'#8C8474'); s.disc(cx,cy,R+4,'#0A0908'); n=31; pal=['#23357E','#6E1C2E','#2E6A5E','#8A5A1C']
    for i in range(n):
        a=i*2*pi/n; on=i==21; past=i<21; petal(s,cx,cy,a,300,R-6,52,92); s.fill('#FFC766' if on else (pal[i%4],.95 if not past else .42)); petal(s,cx,cy,a,300,R-6,52,92); s.stroke('#FFF2D0' if on else '#8C8474',5 if on else 3); T(s,str(i+1),cx+438*sin(a),cy-438*cos(a)+17,50 if not on else 58,'#2A1206' if on else ('#F1E7D2' if not past else '#8E8678'))
    a=21*2*pi/n; s.glow(cx+420*sin(a),cy-420*cos(a),170,'#FFC766',.5); s.disc(cx,cy,288,'#12100E'); s.ring(cx,cy,284,BR,5); T(s,'10:47',cx,536,168,IV); T(s,'الثلاثاء',cx,650,86,AM); T(s,'9° غيوم',cx,746,62,'#C9C0B0',ar='am'); T(s,'ديسمبر 2026',cx,1164,74,IV); out(s,'41',.3)
def d42():  # a chandelier: its flames are the battery
    s=sq(); s.bg([(0,'#1E1820'),(1,'#0A0709')]); I='#0A0808'; E_='#5A4A38'; lancetP(s,300,620,470,600); s.fill(('#2E2430',.8)); s.glow(300,210,330,'#F09A3C',.5); s.line(300,0,300,120,E_,7); s.ring(300,124,14,E_,6)
    for sg in(-1,1): s.line(300,136,300+sg*220,286,E_,4); s.line(300,136,300+sg*110,298,E_,4)
    s.c.save(); s.c.translate(300,296); s.c.scale(1,.22); s.c.new_sub_path(); s.c.arc(0,0,234,0,7); s.c.restore(); s.stroke(BR,14); quatf(s,300,352,20,BR,pi/4)
    for i,x in enumerate((74,150,225,300,375,450,526)):
        y=296+46*math.sqrt(max(0,1-((x-300)/236)**2)) if 0 else 292+(34 if 1<=i<=5 else 0)+(12 if 2<=i<=4 else 0); on=i>=2; s.rect(x-9,y-66,18,60,'#E8DCC0'); s.rr(x-18,y-10,36,14,6); s.fill(BR)
        if on:
            s.glow(x,y-92,60,'#FFB850',.9); c=s.c
            for q,col in((1,'#FF9A2E'),(.6,'#FFF0C0')): c.move_to(x,y-66); c.curve_to(x-13*q,y-70,x-11*q,y-94*1+(1-q)*20,x+1,y-66-46*q); c.curve_to(x+11*q,y-94+(1-q)*20,x+13*q,y-70,x,y-66); c.close_path(); s.fill(col)
        else: s.line(x,y-66,x+3,y-80,'#6A6058',4)
    T(s,'72%',300,492,130,IV); T(s,'البطارية',300,566,58,AM); out(s,'42',.3)
