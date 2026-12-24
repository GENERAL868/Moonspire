from PIL import Image,ImageDraw,ImageFont,features
import os
os.makedirs('pv',exist_ok=True); print('raqm',features.check('raqm'))
V=dict(day='الثلاثاء',date='22 ديسمبر',temp='9°C',wx='9°C  غيوم متفرقة',wx2='غيوم متفرقة',cond='غيوم متفرقة',city='بغداد',wxc='9°C  غيوم متفرقة  بغداد',dayc='الثلاثاء 22 ديسمبر',hilo='20° / 7°')
F='ruqaa.ttf'; TF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def txt(d,t,cx,y,size,mw,col,sh=0):
    f=ImageFont.truetype(F,size,layout_engine=ImageFont.Layout.RAQM); w=d.textlength(t,f)
    if w>mw: size=int(size*mw/w); f=ImageFont.truetype(F,size,layout_engine=ImageFont.Layout.RAQM)
    if sh: d.text((cx+2,y+3),t,font=f,anchor='ms',fill='#000000')
    d.text((cx,y),t,font=f,anchor='ms',fill=col)
def icon(d,k,x,y,r,c):
    q=r*.45
    if k==0: d.polygon([(x-q*.6,y-q),(x+q,y),(x-q*.6,y+q)],fill=c)
    if k==1: d.polygon([(x-q,y-q),(x,y),(x-q,y+q)],fill=c); d.polygon([(x,y-q),(x+q,y),(x,y+q)],fill=c)
    if k==2: d.arc((x-q,y-q,x+q,y+q),40,330,fill=c,width=5)
    if k==3: [d.line((x-q,y+j*q*.7,x+q,y+j*q*.7),fill=c,width=5) for j in(-1,0,1)]
cur=None; ims={}
for l in open('spec.txt'):
    p=l.split()
    if not p or p[0]=='#': continue
    if p[0]=='D':
        n=p[1]; im=Image.open('out/%s.jpg'%n).convert('RGBA'); a=Image.open('fr/%s_a03.png'%n).convert('RGBA').resize(im.size); im.alpha_composite(a); ims[n]=im; d=ImageDraw.Draw(im)
    if p[0]=='A':
        x,y,s=map(int,p[1:]); 
        for k in('dial','hour','minute'):
            o=Image.open('out/%s.png'%k).convert('RGBA'); o=o.rotate(dict(dial=0,hour=-303,minute=-60)[k],Image.BICUBIC).resize((s,s)); im.alpha_composite(o,(x,y))
    if p[0]=='T': f=ImageFont.truetype(TF,int(int(p[3])*.92)); d.text((int(p[1]),int(p[2])),'10:10',font=f,anchor='mm',fill=p[4])
    if p[0]=='t': txt(d,V[p[1]],*map(int,p[2:6]),p[6],int(p[7]))
    if p[0]=='b':
        for k,q in enumerate(p[1].split(',')):
            x,y=(map(int,q.split(':')) if ':' in q else (int(q),int(p[2]))); r=int(p[3]); b=p[5]; o=Image.new('RGBA',im.size); ImageDraw.Draw(o).ellipse((x-r,y-r,x+r,y+r),fill='#'+b[3:]+b[1:3],outline=p[4],width=3); im.alpha_composite(o); icon(d,k,x,y,r,p[4])
for n,i in ims.items(): j=i.convert('RGB'); j.resize((480,int(480*j.height/j.width)),Image.LANCZOS).save('pv/%s.jpg'%n,quality=86)
G=[['clock','street'],['bottles','card1'],['card2','card3'],['carriage','candles']]
def sheet(G,w,o):
    rows=[]; 
    for g in G: rows.append([ims[n].convert('RGB').resize((w,int(w*ims[n].height/ims[n].width)),Image.LANCZOS) for n in g])
    H=[max(i.height for i in r)+12 for r in rows]; S=Image.new('RGB',((w+12)*len(G[0])+12,sum(H)+12),'#202028'); y=12
    for r,h in zip(rows,H): [S.paste(i,(12+k*(w+12),y)) for k,i in enumerate(r)]; y+=h
    S.save(o,quality=90)
sheet(G,700,'s1.jpg'); sheet([['rose','gate'],['gazette','bridge']],640,'s2.jpg')
