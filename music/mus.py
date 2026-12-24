import numpy as np,subprocess,sys
SR=32000; rng=np.random.default_rng(4)
f=lambda m:440*2**((m-69)/12)
def lp(x,a): # one-pole low pass by FFT
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(q/a)**2),len(x)).astype(np.float32)
def bp(x,lo,hi): X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X*np.exp(-((np.log(np.maximum(q,1))-np.log((lo*hi)**.5))/(np.log(hi/lo)/2))**2),len(x)).astype(np.float32)
def env(n,a,r): e=np.ones(n,np.float32); A=int(a*SR); Q=int(r*SR); e[:A]=np.sin(np.linspace(0,np.pi/2,A))**2; e[-Q:]*=np.cos(np.linspace(0,np.pi/2,Q))**2; return e
def T(d): return np.arange(int(d*SR),dtype=np.float32)/SR
def choir(m,d,v=1):
    t=T(d); o=0
    for k in range(4):
        ph=2*np.pi*f(m)*(1+(k-1.5)*.0028)*t+ .35*np.sin(2*np.pi*(4.6+k*.3)*t+k)
        o=o+sum(np.sin(h*ph+k)*g for h,g in((1,1),(2,.5),(3,.34),(4,.16),(5,.1),(6,.05)))
    return o*env(len(t),d*.3,d*.35)*v*.1
def organ(m,d,v=1):
    t=T(d); p=2*np.pi*f(m)*t; return sum(np.sin(h*p)*g for h,g in((.5,.6),(1,1),(2,.55),(3,.2),(4,.25),(6,.1),(8,.08)))*env(len(t),.12,.5)*v*.16
def cello(m,d,v=1,a=.04):
    t=T(d); p=2*np.pi*f(m)*t+.012*f(m)/5*np.sin(2*np.pi*5.2*t)*np.minimum(1,t*2); o=sum(np.sin(h*p)/h**1.15*(1+.5*(h in(3,4))) for h in range(1,13)); return o*env(len(t),a,min(.2,d*.4))*v*.17
def bell(m,d=6,v=1):
    t=T(d); return sum(np.sin(2*np.pi*f(m)*r*t+r)*g*np.exp(-t*k) for r,g,k in((.5,.6,.5),(1,1,.8),(1.19,.6,1.1),(1.5,.35,1.5),(2,.6,1.8),(2.52,.3,2.6),(3.01,.25,3.4),(4.2,.15,5)))*np.minimum(1,t*400)*v*.2
def box(m,d=2.6,v=1):
    t=T(d); return sum(np.sin(2*np.pi*f(m)*r*t)*g*np.exp(-t*k) for r,g,k in((1,1,2.2),(2,.35,3.5),(3.93,.3,7),(6.8,.12,14)))*np.minimum(1,t*900)*v*.2
def drum(v=1,lo=48): t=T(1.4); return (np.sin(2*np.pi*(lo*t+22*(1-np.exp(-t*18))/6))*np.exp(-t*4.2)+lp(rng.normal(0,1,len(t)),160)*np.exp(-t*12)*1.4)*v*.6
class Mix:
    def __init__(s,d): s.n=int(d*SR); s.b=np.zeros((2,s.n),np.float32)
    def add(s,x,t,pan=0):
        i=(int(t*SR)+np.arange(len(x)))%s.n; l=np.cos((pan+1)*np.pi/4); r=np.sin((pan+1)*np.pi/4); np.add.at(s.b[0],i,x*l); np.add.at(s.b[1],i,x*r)
    def out(s,name,wet=.4,dec=3.2,cut=3800):
        n=s.n; o=[]
        for c in range(2):   # a hall, wrapped so that the loop has no seam
            m=int(dec*SR); ir=np.zeros(n,np.float32); ir[:m]=np.random.default_rng(c+9).normal(0,1,m)*np.exp(-np.arange(m)/SR*6.9/dec); ir[:int(.02*SR)]=0; q=np.fft.rfftfreq(n,1/SR); H=np.fft.rfft(ir)/(1+(q/cut)**2); H/=np.sqrt((ir**2).sum()); o.append(s.b[c]+wet*np.fft.irfft(np.fft.rfft(s.b[c])*H,n))
        save(np.stack(o),name)
def save(o,name,q=3,peak=.86):
    o=np.tanh(o/np.abs(o).max()*1.25); o=o/np.abs(o).max()*peak; p=(o.T*32767).astype('<i2').tobytes(); subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac',str(o.shape[0]),'-i','-','-c:a','libvorbis','-q:a',str(q),name],input=p,check=True)
def wind(d,v): x=bp(rng.normal(0,1,int(d*SR)),180,900); t=T(d); return x/x.std()*.02*v*(1.2+np.sin(2*np.pi*t*2/d)+.6*np.sin(2*np.pi*t*5/d+1))
# 1. ash mass: slow choir and organ, F sharp minor, a falling line of its own
M=Mix(80); ch=[(42,[61,66,69]),(38,[62,66,69]),(47,[62,66,71]),(37,[61,65,68]),(42,[61,66,73]),(45,[61,64,69]),(44,[59,64,68]),(37,[59,65,68])]
for i,(b,c) in enumerate(ch):
    t=i*10
    for j,m in enumerate(c): M.add(choir(m,12,.9),t-1,(j-1)*.6)
    M.add(organ(b,10.4,.55),t); M.add(organ(b-12,10.4,.4),t); M.add(cello(b,9.8,.35,1.5),t,-.3)
for t,m,d in((4,73,3),(7,71,3),(10,69,5),(16,66,4),(24,74,3),(27,73,3),(30,68,6),(44,78,3),(47,76,3),(50,73,5),(56,69,4),(62,71,4),(66,68,4),(71,65,6)): M.add(choir(m,d+2,.8),t,.25)
for t in(0,20,40,60): M.add(bell(42,9,.8),t,.4)
M.add(wind(80,1),0); M.out('m1.ogg',.75,4.5)
# 2. the broken music box: a limping waltz in B minor
b=.46; M=Mix(b*3*48); L=[(47,54,59),(43,50,59),(45,52,57),(42,49,58),(47,54,62),(40,47,55),(42,49,57),(42,46,52)]
mel=[(83,2),(81,1),(78,3),(79,2),(74,1),(76,3),(73,1),(76,1),(81,1),(78,3),(82,1),(79,1),(73,1),(74,3),(83,1),(86,1),(85,1),(83,3),(79,1),(83,1),(88,1),(85,2),(81,1),(78,1),(76,1),(73,1),(70,3),(71,3)]
t=0
for r in range(3):
    t=r*16*3*b+(0 if r<2 else 0)
    for m,d in mel: 
        lim=rng.uniform(-.02,.05); M.add(box(m-(12 if r==1 else 0),3,.95),max(0,t+lim),rng.uniform(-.3,.3)); 
        if r==2: M.add(box(m-3 if m%2 else m-4,2.4,.3),max(0,t+lim+.03),.5)
        t+=d*b
for k in range(48):
    x,y,z=L[(k%16)//2]; t=k*3*b; M.add(cello(x-12,b*2.8,.42,.1),t,-.3)
    for j in(1,2): M.add(box(y+12,1.4,.32),t+j*b,.4); M.add(box(z+12,1.4,.28),t+j*b,.2)
    if k%4==0 and k>=16: M.add(choir(z,b*13,.55),t,0)
M.add(wind(b*3*48,1.2),0); M.out('m2.ogg',.5,3)
# 3. the chase: low strings in six, drums, brass-like swells
b=.215; bars=48; M=Mix(b*6*bars); root=[36,36,39,34,36,41,43,43]
for k in range(bars):
    t=k*6*b; r=root[(k//2)%8]; pat=[0,12,7,0,8,7] if k%2==0 else [0,12,3,0,11,8]
    for j,p in enumerate(pat): M.add(cello(r+p,b*.92,.62 if j%3 else .95,.012),t+j*b,-.35); 
    if k>=8: [M.add(cello(r+12+p,b*.9,.34,.012),t+j*b,.4) for j,p in enumerate(pat)]
    M.add(drum(1),t); 
    if k>=8: M.add(drum(.55,62),t+3*b,.2); M.add(drum(.4,70),t+5*b,-.2)
    if k%4==0: [M.add(choir(r+24+q,b*26,.75),t,(q-4)*.1) for q in(0,3,7)]
    if k%16==0: M.add(bell(48,7,.8),t,.3)
for r in(16,32):
    for x,m,d in((0,67,6),(6,68,3),(9,63,3),(12,65,9),(21,62,3),(24,60,8),(36,72,6),(42,71,3),(45,67,3),(48,68,9),(57,65,3),(60,67,10)): M.add(cello(m,d*b,.8,.06),(r*6+x)*b,.1)
M.out('m3.ogg',.4,2.4)
# strikes
def s(x,n): save(np.stack([x,x]),n,3,.8)
t=T(3); s(bell(49,3)+.5*bell(56,3),'s_bell.ogg')
g=np.zeros(int(1.8*SR),np.float32); g[:len(T(.4))]+=bp(rng.normal(0,1,len(T(.4))),1200,6000)*np.sin(np.pi*T(.4)/.4)**2*3
for k in range(22): x=box(rng.integers(92,112),.9,rng.uniform(.3,.9)); i=int((.24+.9*rng.random()**2)*SR); x=x[:len(g)-i]; g[i:i+len(x)]+=x
s(g,'s_glass.ogg')
n=rng.normal(0,1,int(3.2*SR)); t=T(3.2); cr=lp(n,2600)*np.exp(-t*9)*4+lp(n,130)*7*np.exp(-t*1.1)*(1+.6*np.sin(17*t)*np.exp(-t))*np.minimum(1,t*30); s(cr,'s_thunder.ogg')
t=T(1.5); w=sum(np.roll(bp(rng.normal(0,1,len(t)),900,4200)*np.exp(-((t-.12)/.06)**2)*4,int(k*.09*SR)) for k in range(5)); w+=np.sin(2*np.pi*118*t)*np.exp(-t*9)*.9; s(w,'s_arrow.ogg')
t=T(1.6); s(lp(rng.normal(0,1,len(t)),900)*np.sin(np.pi*np.minimum(1,t/1.6))**1.5*np.exp(-t*1.4)*3+bp(rng.normal(0,1,len(t)),2000,7000)*(rng.random(len(t))>.997)*9*np.exp(-t),'s_flame.ogg')
t=T(1.9); fl=bp(rng.normal(0,1,len(t)),300,1800)*np.maximum(0,np.sin(2*np.pi*11*t))**3*np.exp(-t*1.3)*2.4
for a,p in((.15,430),(.6,395),(1.05,450)):
    d=T(.28); c=np.sign(np.sin(2*np.pi*p*(1-.25*d)*d))*np.sin(np.pi*d/.28)*(1+.6*np.sin(2*np.pi*70*d)); c=bp(c+rng.normal(0,.6,len(d)),700,2600); i=int(a*SR); fl[i:i+len(c)]+=c*1.5
s(fl,'s_raven.ogg')
x=np.zeros(int(2.6*SR),np.float32)
for k,m in enumerate((78,81,85,90,93)): y=bell(m,2,.7); i=int(k*.09*SR); y=y[:len(x)-i]; x[i:i+len(y)]+=y
s(x,'s_chime.ogg')
