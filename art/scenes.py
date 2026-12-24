from lib import *
import json,sys
from svgelements import Path as SP, Move,Line,CubicBezier,QuadraticBezier,Close,Arc
R=random.Random
def svg(s,d):
    c=s.c
    for e in SP(d):
        if isinstance(e,Move): c.move_to(e.end.x,e.end.y)
        elif isinstance(e,Line): c.line_to(e.end.x,e.end.y)
        elif isinstance(e,CubicBezier): c.curve_to(e.control1.x,e.control1.y,e.control2.x,e.control2.y,e.end.x,e.end.y)
        elif isinstance(e,QuadraticBezier):
            a,q,b=e.start,e.control,e.end; c.curve_to(a.x+2/3*(q.x-a.x),a.y+2/3*(q.y-a.y),b.x+2/3*(q.x-b.x),b.y+2/3*(q.y-b.y),b.x,b.y)
        elif isinstance(e,Arc):
            for b in e.as_cubic_curves(): c.curve_to(b.control1.x,b.control1.y,b.control2.x,b.control2.y,b.end.x,b.end.y)
        elif isinstance(e,Close): c.close_path()
def corner(s,x,y,k,fx,fy,col,w=2.4):   # wrought scroll for a corner
    c=s.c; c.save(); c.translate(x,y); c.scale(fx*k,fy*k)
    c.move_to(0,60); c.curve_to(0,20,20,0,60,0); c.move_to(8,70); c.curve_to(2,40,34,30,34,46); c.curve_to(34,58,18,56,20,46); c.move_to(70,8); c.curve_to(40,2,30,34,46,34); c.curve_to(58,34,56,18,46,20); c.move_to(12,12); c.line_to(26,26); c.restore(); s.stroke(col,w)
def clocktower():
    s=S(1200,600); s.bg([(0,'#0A0D16'),(.55,'#2A2230'),(1,'#7A4530')]); fog(s,5,'#B8785A',.45,.35,1.1); moon(s,250,150,62,'#F4E4C4','#C8A37A','#C98A5A',.45)
    city(s,560,11,12,(120,250),(26,50),'#241C24','#3A2C30','#E8963E',.25,0,820); fog(s,8,'#8A5A48',.6,.6,1.1); city(s,620,4,8,(110,260),(38,64),'#0F0C11','#241B1E','#FFB24A',.5,0,760)
    x=915; c='#17121A'; e='#33272A'   # the tower that carries the dial
    s.glow(x,300,480,'#C8703A',.32); s.rect(x-265,60,530,560,c); s.rect(x-265,60,34,560,e)
    for q in(-1,1):
        s.poly([(x+q*265,620),(x+q*265,70),(x+q*300,30),(x+q*335,70),(x+q*335,620)],c); s.poly([(x+q*262,72),(x+q*300,-60),(x+q*338,72)],c)
        for y in range(120,600,120): lancet(s,x+q*300,y+80,24,74,e); s.rect(x+q*300-42,y+92,84,7,e)
        s.line(x+q*300-34 if q<0 else x+q*300-34,70,x+q*300-34,620,e,5)
    s.poly([(x-300,64),(x,-190),(x+300,64)],c)
    for i in range(13): lancet(s,x-240+i*40,600,20,46,'#FFB24A' if i%3==1 else e); 
    s.rect(x-275,540,550,8,e)
    for r,col,w in((262,'#4A3428',26),(262,'#8A5E36',3),(248,'#C89048',2.5),(276,'#C89048',2.5)): s.ring(x,300,r,col,w)
    for i in range(24): a=i*math.pi/12; s.disc(x+262*math.cos(a),300+262*math.sin(a),5 if i%2 else 8,'#D9A050')
    s.disc(x,300,244,'#1C1518'); finish(s,'out/clock.jpg',.5)
    d=S(720,720); g=C.RadialGradient(360,360,30,360,360,350); [g.add_color_stop_rgba(t,*hexc(h)) for t,h in((0,'#FFE9B8'),(.45,'#F2C070'),(.85,'#C07A34'),(1,'#7A4620'))]; d.disc(360,360,350,g)
    d.ring(360,360,338,'#3A2214',14); d.ring(360,360,252,'#4A2C18',4); d.ring(360,360,268,'#4A2C18',2); d.ring(360,360,120,('#4A2C18',.7),3)
    for i in range(12):   # tracery petals behind, wedge strokes as numerals
        a=i*math.pi/6-math.pi/2; c=d.c; c.save(); c.translate(360,360); c.rotate(a+math.pi/2); c.move_to(0,-122); c.curve_to(-34,-160,-26,-215,0,-244); c.curve_to(26,-215,34,-160,0,-122); c.restore(); d.stroke(('#5A3218',.55),4)
    R2=['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI']
    for i,t in enumerate(R2):
        c=d.c; c.save(); c.translate(360,360); c.rotate(i*math.pi/6); c.select_font_face('DejaVu Serif',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD); c.set_font_size(50); m=c.text_extents(t); k=min(1,92/m[2]); c.translate(0,-281); c.scale(k,1); c.move_to(-m[2]/2-m[0],0); c.text_path(t); c.restore(); d.fill('#2A160C')
    for i in range(60): a=i*math.pi/30; r0=322 if i%5 else 316; d.line(360+r0*math.cos(a),360+r0*math.sin(a),360+331*math.cos(a),360+331*math.sin(a),'#E9C07A',2 if i%5 else 6)
    d.s.write_to_png('out/dial.png')
    for n,L,W in(('hour',168,17),('minute',268,12)):
        h=S(720,720); c=h.c
        def hand(t,col): 
            c=t.c; c.move_to(360-W,400); c.line_to(360-W*.7,360-L*.45); c.curve_to(360-W*2.6,360-L*.6,360-W*2.2,360-L*.76,360,360-L); c.curve_to(360+W*2.2,360-L*.76,360+W*2.6,360-L*.6,360+W*.7,360-L*.45); c.line_to(360+W,400); c.close_path(); t.fill(col); t.disc(360,360,26,col)
        h.c.translate(5,7); h.blurlayer(lambda t:hand(t,('#1A0C04',.6)),5); h.c.identity_matrix(); hand(h,'#160C0A'); c.new_sub_path(); c.arc(360,360-L*.62,W*.9,0,7); h.fill('#C08040'); h.disc(360,360,11,'#D9A050'); h.s.write_to_png('out/%s.png'%n)
def street():
    s=S(1200,600); s.bg([(0,'#070B14'),(.6,'#26344A'),(1,'#C07A4A')]); moon(s,600,210,150,'#F6E7C9','#D8A878','#D89A6A',.55); fog(s,2,'#A8B0C0',.35,.05,.8)
    city(s,520,21,14,(140,330),(34,60),'#263044','#3A465C','#E8A050',.25); fog(s,3,'#D09468',.7,.5,1.05)
    for q,seed in((0,5),(1,9)):   # house walls that close in on both sides
        X=(lambda v:v) if q==0 else (lambda v:1200-v); s.poly([(X(0),0),(X(150),40),(X(300),230),(X(395),330),(X(430),470),(X(0),700)],'#100E14')
        for t,wd in((30,46),(120,38),(205,28),(275,20),(335,14)):
            for r in range(2):
                y=170+r*125-(t*.12)*(1 if r else -1)+t*.35*(1-r*.7)
                on=R(t*7+r+seed).random()<.55
                if on: s.glow(X(t+wd/2),y,wd*2,'#FFA940',.32)
                lancet(s,X(t+wd/2),y+wd*.9,wd*.6,wd*1.8,'#FFBE5C' if on else '#231E26')
        s.line(X(150),40,X(300),230,'#2C2630',5); s.line(X(300),230,X(395),330,'#2C2630',4)
    s.poly([(0,600),(420,470),(780,470),(1200,600)],'#15131A'); s.poly([(430,600),(560,470),(640,470),(770,600)],('#D98A4C',.28))
    for i in range(12): y=474+i*i*.95; s.c.move_to(0,y+26); s.c.curve_to(400,y,800,y,1200,y+26); s.stroke(('#5A4A48',.45),1.3+i*.12)
    for x,b,h in((455,490,190),(745,490,190),(330,535,330),(870,535,330)): s.glow(x,b,h*.35,'#FFA940',.25); lamp(s,x,b,h)
    fog(s,14,'#C88A62',.5,.72,1.15); finish(s,'out/street.jpg',.5)
def bottles():
    s=S(1200,600); s.bg([(0,'#1A100B'),(1,'#2C1A10')]); 
    for i in range(9): s.rect(0,i*68,1200,64,('#2A1810',.9)); s.line(0,i*68+66,1200,i*68+66,'#0D0705',4)
    n=noise(1200,600,4,(6,20,60),8); a=(n*70).astype(np.uint8); z=np.zeros_like(a); s.put(np.stack([z,z,z,a],2)); s.glow(600,40,620,'#D07A30',.35)
    cols=[('#7A1218','#E8403A'),('#1C5A4A','#58E0A8'),('#7A4A10','#FFB83A')]
    for i,(dk,lt) in enumerate(cols):
        x=200+i*400; s.glow(x,360,330,lt,.4); c=s.c; sh=i%3
        def body(m=0):
            c=s.c; w=150-m
            if sh==0: c.move_to(x-38+m*.5,118+m); c.line_to(x-38+m*.5,170); c.curve_to(x-60,205,x-w,200,x-w,270); c.line_to(x-w,505-m); c.curve_to(x-w,535-m,x-w+20,540-m,x-w+34,540-m); c.line_to(x+w-34,540-m); c.curve_to(x+w-20,540-m,x+w,535-m,x+w,505-m); c.line_to(x+w,270); c.curve_to(x+w,200,x+60,205,x+38-m*.5,170); c.line_to(x+38-m*.5,118+m); c.close_path()
            elif sh==1: c.move_to(x-30+m*.5,112+m); c.line_to(x-30+m*.5,165); c.curve_to(x-w*1.08,215,x-w*1.2,345,x-w*1.08,440); c.curve_to(x-w,530-m,x-70,540-m,x-60,540-m); c.line_to(x+60,540-m); c.curve_to(x+70,540-m,x+w,530-m,x+w*1.08,440); c.curve_to(x+w*1.2,345,x+w*1.08,215,x+30-m*.5,165); c.line_to(x+30-m*.5,112+m); c.close_path()
            else: c.move_to(x-36+m*.5,116+m); c.line_to(x-36+m*.5,172); c.line_to(x-w*.75,205); c.line_to(x-w,260); c.line_to(x-w,500); c.line_to(x-w*.8,540-m); c.line_to(x+w*.8,540-m); c.line_to(x+w,500); c.line_to(x+w,260); c.line_to(x+w*.75,205); c.line_to(x+36-m*.5,172); c.line_to(x+36-m*.5,116+m); c.close_path()
        s.blurlayer(lambda t:(t.c.save(),t.c.translate(x,545),t.c.scale(1,.12),t.disc(0,0,190,('#000000',.8)),t.c.restore()),14)
        body(); s.fill(('#0E0A0A',.75)); body(9); c.save(); c.clip(); s.rect(x-200,215,400,340,s.grad([(0,lt),(.35,dk),(1,'#120607')],0,205,0,560)); s.glow(x,300,190,lt,.6); c.save(); c.translate(x,216); c.scale(1,.1); c.arc(0,0,170,0,7); c.restore(); s.fill((lt,.9))
        for k in range(26): r=R(i*50+k); s.disc(x+r.uniform(-135,135),r.uniform(235,530),r.uniform(2,7),('#FFFFFF',r.uniform(.08,.3)))
        c.restore(); body(4); s.stroke(('#FFE8C8',.5),4)
        c.move_to(x-122,275); c.curve_to(x-128,350,x-128,430,x-120,500); s.stroke(('#FFFFFF',.35),9)
        s.poly([(x-40,122),(x-32,62),(x+32,62),(x+40,122)],'#7A4E2A'); s.rect(x-40,110,80,14,'#3A2212'); s.rect(x-32,62,14,48,'#9A683A'); s.disc(x+26,150,16,'#A8201E'); s.disc(x+26,150,9,'#D8403A')
        s.rr(x-118,300,236,178,10); s.fill(('#000000',.35)); s.rr(x-122,292,236+4,178,10); s.fill(s.grad([(0,'#F1DFB8'),(1,'#D2B27E')],0,292,0,470)); s.rr(x-112,302,220,158,6); s.stroke('#7A5230',2.5); s.rr(x-106,308,208,146,4); s.stroke('#7A5230',1)
    s.rect(0,540,1200,60,s.grad([(0,'#6A4022'),(.2,'#3A2012'),(1,'#120906')],0,540,0,600)); s.line(0,541,1200,541,'#B0743C',3); finish(s,'out/bottles.jpg',.45)
def rose():
    s=S(1000,1000); s.bg([(0,'#0B0A10'),(1,'#1A1416')]); x=y=500
    for i in range(14):
        for j in range(17): r=R(i*31+j); s.rect(j*62-(31 if i%2 else 0),i*74,59,71,('#3A3236',r.uniform(.25,.6)))
    s.glow(x,y,640,'#A83A3A',.35); s.disc(x,y,478,'#141014'); s.ring(x,y,470,'#5A4A44',22); s.ring(x,y,482,'#8A7464',3); s.ring(x,y,457,'#8A7464',3)
    P=['#B8202A','#1F4FA8','#D98A1E','#1E7A66','#6A2A8A','#C8421E']
    def petal(r0,r1,w,col,a):
        c=s.c; c.save(); c.translate(x,y); c.rotate(a); c.move_to(0,-r0); c.curve_to(-w*.6,-(r0+(r1-r0)*.3),-w,-(r0+(r1-r0)*.55),-w,-(r0+(r1-r0)*.72)); c.curve_to(-w,-(r1-8),-w*.4,-r1,0,-r1-w*.18); c.curve_to(w*.4,-r1,w,-(r1-8),w,-(r0+(r1-r0)*.72)); c.curve_to(w,-(r0+(r1-r0)*.55),w*.6,-(r0+(r1-r0)*.3),0,-r0); c.close_path(); g=C.RadialGradient(0,-(r0+r1)*.52,5,0,-(r0+r1)*.52,(r1-r0)*.62); g.add_color_stop_rgba(0,*[min(1,v*1.55+.16) for v in hexc(col)[:3]],1); g.add_color_stop_rgba(1,*hexc(col)); s.c.set_source(g); s.c.fill_preserve(); s.c.restore(); s.stroke('#0D090C',9)
    for i in range(24): a=i*math.pi/12+math.pi/24; qx,qy=x+418*math.sin(a),y-418*math.cos(a); s.glow(qx,qy,58,P[i%6],.7); s.disc(qx,qy,24,P[(i*5)%6]); s.disc(qx-5,qy-6,10,('#FFF0D0',.35)); s.ring(qx,qy,25,'#0D090C',7)
    for i in range(12): petal(228,382,50,P[i%6],i*math.pi/6)
    for i in range(12): petal(205,262,20,P[(i+3)%6],i*math.pi/6+math.pi/12)
    s.disc(x,y,222,'#120D12'); s.disc(x,y,210,s.grad([(0,'#2B1A2A'),(1,'#120B14')],0,290,0,710)); s.ring(x,y,216,'#B8925A',7); s.ring(x,y,200,('#B8925A',.6),2)
    for q in((0,0,1,1),(1000,0,-1,1),(0,1000,1,-1),(1000,1000,-1,-1)): corner(s,q[0]+18*q[2],q[1]+18*q[3],1.9,q[2],q[3],'#8A6A44',5)
    finish(s,'out/rose.jpg',.35)
def gate():
    s=S(1000,1000); s.bg([(0,'#0A1216'),(.6,'#274048'),(1,'#7C9A8C')]); moon(s,500,330,175,'#F3F0DC','#B9C4AE','#A8C8B8',.5); fog(s,7,'#BFD4CC',.45,.15,.95); city(s,760,31,9,(170,360),(44,72),'#1C2E34','#2C444A','#FFC860',.25,200,800); fog(s,9,'#C8DCD0',.85,.55,1.02)
    s.poly([(330,1000),(460,740),(540,740),(670,1000)],('#DCE8D8',.25)); I='#0A0B0E'; E='#2C3034'
    for q in(0,1):
        X=(lambda v:v) if q==0 else (lambda v:1000-v); s.rect(min(X(0),X(112)),150,112,850,'#15171B'); s.rect(min(X(100),X(112)),150,12,850,E)
        for yy in range(210,1000,86): s.line(X(0),yy,X(112),yy,'#23272B',4)
        s.rect(min(X(-10),X(128)),130,138,30,E); s.poly([(X(0),132),(X(56),20),(X(112),132)],'#15171B'); s.disc(X(56),20,20,'#15171B')
        for i in range(4):   # bars rise to the middle
            bx=150+i*52; top=330-i*i*13; s.rect(X(bx)-6,top,12,700,I); s.line(X(bx)-3,top+30,X(bx)-3,1000,E,1.6)
            s.poly([(X(bx)-17,top+4),(X(bx),top-58),(X(bx)+17,top+4),(X(bx),top+18)],I); s.disc(X(bx),top+24,11,I)
            if i<3: 
                m=X(bx+26); s.ring(m,560,19,I,7); s.ring(m,812,19,I,7); c=s.c; c.move_to(m-14,640); c.curve_to(m-30,690,m+30,720,m+14,770); s.stroke(I,6); c.move_to(m+14,640); c.curve_to(m+30,690,m-30,720,m-14,770); s.stroke(I,6)
        for yy in(536,586,786,838): s.rect(min(X(112),X(318)),yy,206,11,I)
        for y0 in(210,): lamp(s,X(56),150,150)
    s.rr(182,868,636,112,14); s.fill('#0B0C0F'); s.rr(190,876,620,96,10); s.stroke('#A8874E',3); fog(s,17,'#C8DCD0',.4,.75,1.02); s.rr(182,868,636,112,14); s.fill(('#0B0C0F',.8)); s.rr(190,876,620,96,10); s.stroke('#C8A25A',3); finish(s,'out/gate.jpg',.45)
def card(k,name,sky,frame,pal):
    s=S(1200,700); s.bg([(0,pal[0]),(1,pal[1])]); n=noise(1200,700,k+3,(5,14,40),1.5); z=np.zeros((700,1200),np.uint8); s.put(np.stack([z,z,z,(n*110).astype(np.uint8)],2)); s.glow(935,350,430,frame,.35)
    x0,y0,w,h=705,28,450,644; s.blurlayer(lambda t:(t.rr(x0+10,y0+14,w,h,26),t.fill(('#000000',.8))),18); s.rr(x0,y0,w,h,26); s.fill(s.grad([(0,frame),(.5,'#3A2A1A'),(1,frame)],x0,y0,x0+w,y0+h)); s.rr(x0+9,y0+9,w-18,h-18,20); s.fill('#120D0C'); s.rr(x0+20,y0+20,w-40,h-40,14); s.c.save(); s.c.clip()
    s.rect(x0,y0,w,h,s.grad([(0,sky[0]),(1,sky[1])],0,y0,0,y0+h)); s.c.translate(x0+22,y0+30); s.c.scale(4.06,4.32)
    H=json.load(open('figures.json'))[k-1]
    for p,col,*r in H:
        wd=r[0] if r else 0; al=r[1] if len(r)>1 else 1; svg(s,p); (s.stroke((col,al),wd) if wd else s.fill((col,al)))
    s.c.identity_matrix(); fog(s,20+k,'#E8D8C0',.28,.62,1.05); s.glow(x0+w*.78,y0+130,300,sky[2],.3); s.c.restore(); s.rr(x0+20,y0+20,w-40,h-40,14); s.stroke(frame,3)
    for a,b,fx,fy in((x0+26,y0+26,1,1),(x0+w-26,y0+26,-1,1),(x0+26,y0+h-26,1,-1),(x0+w-26,y0+h-26,-1,-1)): corner(s,a,b,1.05,fx,fy,frame,3)
    s.rr(x0+75,y0+h-92,w-150,58,12); s.fill('#120D0C'); s.rr(x0+75,y0+h-92,w-150,58,12); s.stroke(frame,2.5); s.text(name,x0+w/2,y0+h-52,36,frame)
    for a,b,fx,fy in((24,24,1,1),(24,676,1,-1)): corner(s,a,b,1.7,fx,fy,(frame,.8),4)
    finish(s,'out/card%d.jpg'%k,.3)
def gazette():
    s=S(1000,1000); s.bg([(0,'#E9D8B2'),(1,'#CDB07C')]); n=noise(1000,1000,6,(4,12,50,160),1); al=(np.clip(n-.38,0,1)*200).astype(np.uint8); c1=(al*.35).astype(np.uint8); s.put(np.stack([(al*.12).astype(np.uint8),(al*.25).astype(np.uint8),c1,al//2],2)); K='#23160E'
    for x,y,r in((120,880,90),(900,120,120),(780,760,60)): s.blurlayer(lambda t:t.ring(x,y,r,('#7A4A1E',.28),9),3)
    s.rr(28,28,944,944,3); s.stroke(K,7); s.rr(42,42,916,916,2); s.stroke(K,2); s.text('جريدة منتصف الليل',500,142,96,K)
    for y,w in((176,6),(186,2),(238,2),(246,2)): s.line(60,y,940,y,K,w)
    for y,w in((520,5),(529,1.6)): s.line(60,y,940,y,K,w)
    s.line(500,545,500,935,K,2)   # the engraving at the left foot
    x,y,w,h=72,556,404,372; s.rect(x,y,w,h,'#23160E'); s.c.save(); s.c.rectangle(x+5,y+5,w-10,h-10); s.c.clip(); s.rect(x,y,w,h,'#E0CB9C'); s.disc(x+270,y+120,70,'#F6EBCB')
    for i in range(62):
        yy=y+i*6; s.c.move_to(x,yy)
        for j in range(0,w+20,20): d=math.hypot(x+j-x-270,yy-y-120); s.c.line_to(x+j,yy+3*math.sin(j*.05+i*.5)+(0 if d>80 else 0))
        s.stroke(('#23160E',.62 if i<40 else .3),1.1+2.4*max(0,1-i/42))
    s.disc(x+270,y+120,70,'#F6EBCB'); s.ring(x+270,y+120,78,'#23160E',1.5); city(s,y+h,77,6,(130,250),(34,56),K,'#5A4430','#F6EBCB',.5,x,x+w); [raven(s,x+a,y+b,k,g,K) for a,b,k,g in((110,80,1.5,1),(175,130,1,.4),(330,60,1.1,.9))]; s.c.restore()
    for y in(640,840): s.line(530,y,928,y,K,1.6)
    s.poly([(500,176),(508,181),(500,186),(492,181)],K); finish(s,'out/gazette.jpg',.32,9)
def bridge():
    s=S(1000,1000); s.bg([(0,'#120507'),(.55,'#4A0F12'),(1,'#A83A22')]); fog(s,41,'#E06A40',.35,0,.8); moon(s,500,400,300,'#FF8A5A','#B8241C','#E83A20',.55,8); fog(s,42,'#5A1412',.5,.3,.75)
    city(s,800,51,8,(150,300),(40,62),'#3A0D10','#5A1A18','#FFB24A',.2); fog(s,43,'#C84A2A',.65,.55,.95); B='#14070A'; E='#3A1614'
    s.rect(0,742,1000,56,B); s.line(0,744,1000,744,E,4)
    for i in range(6):   # the bridge on pointed arches
        x=i*200; s.rect(x-24,742,48,258,B); s.rect(x-24,742,7,258,E); c=s.c; c.move_to(x+24,1000); c.line_to(x+24,900); c.curve_to(x+24,840,x+70,806,x+100,790); c.curve_to(x+130,806,x+176,840,x+176,900); c.line_to(x+176,1000); c.line_to(x+200,1000); c.line_to(x+200,790); c.line_to(x,790); c.line_to(x,1000); c.close_path(); s.fill(B)
    for i in range(41): s.rect(i*25-3,712,6,32,B)
    s.rect(0,706,1000,9,B)
    for x in(100,900): lamp(s,x,712,190)
    for x in(300,700): s.poly([(x-20,712),(x-14,640),(x,596),(x+14,640),(x+20,712)],B); s.disc(x,592,9,B)
    s.rect(0,940,1000,60,('#D85A30',.25)); fog(s,44,'#E06A40',.5,.82,1.1); finish(s,'out/bridge.jpg',.5)
def carriage():
    s=S(1200,340); s.bg([(0,'#0C0E1A'),(.6,'#2E2A46'),(1,'#8A5A6A')]); moon(s,905,100,64,'#F2E8DC','#C8B0C0','#B090C0',.5); fog(s,61,'#C0A0C0',.4,.1,1); city(s,290,62,22,(70,170),(20,36),'#221E34','#38304A','#F0A850',.3); fog(s,63,'#B08898',.7,.5,1.05)
    s.rect(0,284,1200,60,'#0C0A12'); s.line(0,285,1200,285,'#4A3A4A',2.5); [lamp(s,x,288,170) for x in(60,560)]
    for i in range(30): r=R(i); x=r.uniform(0,1200); s.poly([(x-3,286),(x-3,262),(x,252),(x+3,262),(x+3,286)],'#0C0A12')
    s.line(0,268,1200,268,'#0C0A12',3); finish(s,'out/carriage.jpg',.35)
def candles():
    s=S(1200,340); s.bg([(0,'#140A0A'),(1,'#2A100E')])
    for i in range(12): x=50+i*100; lancet(s,x,360,86,350,'#1E0E0E'); lancet(s,x,360,70,330,'#120808')
    s.glow(600,330,700,'#B8481E',.35)
    for x,h,w in CAND: 
        b=318; s.glow(x,b-h-20,150,'#FF9A3A',.45); s.rr(x-w/2,b-h,w,h,5); s.fill(s.grad([(0,'#FFE2B0'),(.25,'#E0B47E'),(1,'#7A4630')],0,b-h,0,b)); s.rect(x+w*.22,b-h+6,w*.28,h-6,('#5A2A1A',.35)); r=R(int(x))
        for k in range(4): dx=r.uniform(-.45,.35)*w; s.rr(x+dx,b-h-2,w*.16,r.uniform(.15,.55)*h,w*.08); s.fill('#F6D3A0')
        s.line(x,b-h,x,b-h-9,'#1A0A06',3)
    s.rect(0,316,1200,30,'#0C0506'); s.line(0,317,1200,317,'#7A3A22',2.5); finish(s,'out/candles.jpg',.3)
CAND=[(50,150,34),(100,210,38),(150,120,34),(196,175,32),(1004,165,32),(1050,115,34),(1100,205,38),(1150,140,34)]
if __name__=='__main__':
    todo=sys.argv[1:] or ['clocktower','street','bottles','rose','gate','cards','gazette','bridge','carriage','candles']
    for t in todo:
        if t=='cards':
            card(1,'حارس الجرس',('#0A1719','#7A3B1E','#FFC060'),'#D08A48',('#1F2A28','#0A0E0E')); card(2,'مبارزة الزجاج',('#0D1230','#4655A0','#FFC860'),'#9DB4F0',('#1B2145','#090B1C')); card(3,'رامية الضباب',('#0E1714','#587A64','#D8FFB0'),'#B4C48A',('#20302A','#0A110E'))
        else: globals()[t]()
