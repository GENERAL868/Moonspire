# five original pieces and four seamless weather loops, all synthesised here
import numpy as np,subprocess,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R=44100; mf=lambda m:440*2**((m-69)/12)
class Sc:
    def __init__(s,D,seed): s.D=D; s.L=np.zeros((2,int((D+7)*R))); s.g=np.random.default_rng(seed)
    def add(s,t,x,p=0.,v=1.):
        i=int(max(0,t)*R); n=min(len(x),s.L.shape[1]-i)
        if n>0: a=(p+1)*np.pi/4; s.L[0,i:i+n]+=x[:n]*np.cos(a)*v; s.L[1,i:i+n]+=x[:n]*np.sin(a)*v
    def piano(s,m,v,d=4.):
        t=np.arange(int(d*R))/R; f=mf(m); x=0
        for n in range(1,10):
            fn=n*f*np.sqrt(1+.0004*n*n)
            if fn>7000: break
            for dt in(-.18,.21): x=x+np.sin(2*np.pi*(fn+dt)*t+s.g.uniform(0,6))*np.exp(-n*(1.05-.28*v))*np.exp(-t*(.55+.42*n)*(f/260)**.45)
        return x*v*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.3)
    def pluck(s,m,v,d=2.4,br=.35):   # harp and plucked strings
        t=np.arange(int(d*R))/R; f=mf(m); x=0
        for n in range(1,14):
            if n*f>9000: break
            x=x+np.sin(2*np.pi*n*f*t)*abs(np.sin(np.pi*n*.23))/n**(1.25-br)*np.exp(-t*(1.3+.55*n)*(f/220)**.35)
        return x*v*np.minimum(1,t/.003)*np.minimum(1,(d-t)/.2)
    def bow(s,m,v,d,at=1.4,bright=1.35):
        t=np.arange(int(d*R))/R; vib=1+.0038*np.sin(2*np.pi*(5+s.g.uniform(-.3,.3))*t)*np.clip((t-.35)/1.1,0,1); x=0
        for dt in(-.4,0,.37):
            ph=2*np.pi*np.cumsum((mf(m)+dt)*vib)/R
            for n in range(1,13): x=x+np.sin(n*ph+n)*(1/n**bright)*(1.5 if 250<n*mf(m)<520 else .8)
        return x*np.minimum(1,t/at)*np.minimum(1,(d-t)/min(1.6,d*.4))*v*.33
    def choir(s,m,v,d):
        t=np.arange(int(d*R))/R; x=0
        for q in range(5):
            ph=2*np.pi*np.cumsum(mf(m)*(1+.004*np.sin(2*np.pi*(4.3+q*.21)*t+q)+s.g.uniform(-.0025,.0025)))/R
            for n in range(1,11): fr=n*mf(m); x=x+np.sin(n*ph+q)*(np.exp(-((fr-480)/210)**2)+.55*np.exp(-((fr-860)/190)**2)+.10*np.exp(-((fr-2500)/400)**2)+.06/n)
        return x*np.minimum(1,t/2.2)*np.minimum(1,(d-t)/2.4)*v*.3
    def bell(s,m,v,d=6.):
        t=np.arange(int(d*R))/R; f=mf(m); return sum(np.sin(2*np.pi*f*r*t+r)*a*np.exp(-t*k) for r,a,k in((.5,.5,.35),(1,1,.55),(1.19,.6,.8),(1.5,.3,1.),(2,.5,1.3),(2.74,.25,2.),(3.76,.15,3.)))*v*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.4)
    def organ(s,m,v,d):
        t=np.arange(int(d*R))/R; return sum(np.sin(2*np.pi*mf(m)*r*t*(1+.0003*r)+r)*a for r,a in((.5,.5),(1,1),(2,.55),(3,.18),(4,.22),(6,.06),(8,.08)))*v*.5*np.minimum(1,t/.9)*np.minimum(1,(d-t)/1.4)
    def out(s,name,wet=.34,tail=2.1):
        def rev(x,q):
            g=np.random.default_rng(q); n=int(3.4*R); t=np.arange(n)/R; h=g.normal(0,1,n)*np.exp(-t*tail); h=np.convolve(h,np.ones(9)/9,'same'); h[:int(.018*R)]=0; h/=np.sqrt((h**2).sum()); M=1<<int(np.ceil(np.log2(len(x)+n))); return np.fft.irfft(np.fft.rfft(x,M)*np.fft.rfft(h,M),M)[:len(x)]
        y=np.stack([s.L[c]*.8+rev(s.L[c],c+1)*wet for c in(0,1)],1); F=1; y/=np.percentile(abs(y),99.95); n=int((s.D+5)*R); y=np.tanh(y[:n]*.95); e=np.arange(n)/R; y*=(np.minimum(1,e/.6)*np.clip((s.D+5-e)/4.5,0,1))[:,None]; rms=np.sqrt((y**2).mean()); y*=min(.155/rms,.9/abs(y).max())
        (y*32767).astype('<i2').tofile('/tmp/%s.raw'%name); subprocess.run('ffmpeg -loglevel error -y -f s16le -ar 44100 -ac 2 -i /tmp/%s.raw -c:a libvorbis -q:a 4 ../app/res/raw/%s.ogg'%(name,name),shell=True,check=True); print(name,round(n/R,1),'s rms %.3f peak %.2f'%(np.sqrt((y**2).mean()),abs(y).max()),flush=True)
def fog1():   # أول الضباب : a slow choir, a harp in three
    s=Sc(100,3); bt=60/54.; b3=bt*3; ch=[(38,[62,65,69]),(43,[62,67,70]),(36,[60,64,67]),(41,[60,65,69]),(34,[58,62,65]),(43,[58,62,67]),(33,[57,61,64]),(38,[57,62,65])]
    mel={2:[(0,74),(2,72)],3:[(0,69)],4:[(0,70),(1,69),(2,65)],5:[(0,67)],6:[(0,69),(2,73)],7:[(0,74)]}
    for k in range(int(100/b3)):
        lo,tr=ch[k%8]; t=k*b3; s.add(t,s.choir(tr[k%3]-(0 if k%2 else 12),.34,b3+2.4),-.3); s.add(t,s.bow(lo,.36,b3+1.4),.3)
        if k>=4: s.add(t,s.choir(tr[(k+1)%3],.22,b3+2.4),.4)
        for i,m in enumerate([lo+12,tr[0],tr[1],tr[2],tr[1]+12,tr[2]]): s.add(t+i*bt/2+s.g.normal(0,.01),s.pluck(m,.34 if i==0 else .22,3.),-.25+.1*i)
        if 8<=k:
            for q,m in mel.get(k%8,[]): s.add(t+q*bt,s.piano(m+(12 if k>=16 and k%8 in(4,5) else 0),.36,4.5),.1)
    s.out('t0',.42,1.8)
def rain():   # ما قاله المطر
    s=Sc(96,11); bar=4.; ch=[(38,[57,62,65]),(34,[58,62,65]),(41,[57,60,65]),(36,[55,60,64]),(38,[57,62,65]),(43,[58,62,67]),(33,[57,61,64]),(33,[55,61,64])]*3
    mel=[(0,.0,74),(0,2.,69),(0,3.,72),(1,.0,70),(1,2.5,69),(2,0,65),(2,2.,69),(2,3,72),(3,0,76),(3,1.5,74),(3,3,72),(4,0,69),(4,2,74),(4,3,77),(5,0,79),(5,1.5,77),(5,3,74),(6,0,73),(6,2,76),(7,0,69)]
    for b,(lo,tr) in enumerate(ch):
        t=b*bar; s.add(t,s.piano(lo+(0 if lo>34 else 12),.5,5),-.25)
        for i,m in enumerate([tr[0],tr[1],tr[2],tr[1],tr[0],tr[2],tr[1],tr[2]]): s.add(t+i*.5+s.g.normal(0,.012)+.02,s.piano(m,.23+.06*(i%4==0)+s.g.uniform(0,.05),3.2),-.1+.04*i)
        if b>=4: s.add(t+.05,s.bow(lo+12 if lo<38 else lo,.30 if b<8 else .42,bar+1.2),.35)
        if b>=12: s.add(t+.1,s.bow(tr[2],.2,bar+1.2),-.4)
    for r in(0,1,2):
        for b,q,m in mel: s.add((b+8*r)*bar+q+.03,s.piano(m+(12 if r==1 and b in(4,5) else 0),.42+.08*(r==1),4.8),.15)
    s.out('t1')
def ravens():   # غربان الأسلاك : a crooked waltz, plucked
    s=Sc(92,21); bt=60/126.; ch=[(43,[62,67,70]),(38,[62,66,69]),(43,[62,67,70]),(41,[60,65,68]),(39,[63,67,70]),(36,[60,63,67]),(38,[62,66,72]),(43,[62,67,70])]; r=[(0,2,79),(2,1,78),(3,1.5,79),(4.5,.5,82),(5,1,81),(6,2,79),(8,1,75),(9,3,74),(12,2,75),(14,1,79),(15,1,78),(16,1,75),(17,1,72),(18,2,74),(20,1,69),(21,3,67)]
    n=int(92/(bt*3))
    for k in range(n):
        lo,tr=ch[k%8]; t=k*bt*3; dyn=1 if 8<=k<n-4 else .7; s.add(t,s.pluck(lo,.75*dyn,2.,.2),-.2); s.add(t,s.pluck(lo-12 if lo>40 else lo,.4*dyn,2.,.1),-.2)
        for q in(1,2): [s.add(t+q*bt+s.g.normal(0,.006),s.pluck(m,.26*dyn,1.1,.4),.25) for m in tr]
        if (k//8)%3==1: s.add(t,s.bow(tr[1],.2,bt*3+.7,.5),.4)
        if (k//8)%3==2: s.add(t,s.bow(lo+12,.26,bt*3+.7,.4),-.4)
    for p in range(1,n//8):
        for q,d,m in r:
            t=(p*24+q)*bt
            if p%2: s.add(t,s.pluck(m,.62,2.2,.5),.05); s.add(t+.012,s.bell(m+12,.05,2.),.1)
            else: s.add(t,s.bow(m-12,.46,d*bt+.35,.12,1.25),0.)
    s.out('t2',.28,2.6)
def wings():   # أجنحة بلا ريح : a cello alone over a harp
    s=Sc(104,31); bt=60/66.; ch=[(40,[59,64,67]),(36,[60,64,67]),(43,[59,62,67]),(38,[57,62,66]),(45,[57,60,64]),(40,[59,64,67]),(42,[57,60,66]),(35,[59,63,66])]
    mel=[(0,3,59),(3,1,64),(4,3,67),(7,1,66),(8,2.5,62),(10.5,1.5,59),(12,4,57),(16,3,60),(19,1,64),(20,3,71),(23,1,69),(24,2,66),(26,2,64),(28,4,63)]
    n=int(104/(bt*4))
    for k in range(n):
        lo,tr=ch[k%8]; t=k*bt*4; seq=[lo,tr[0]-12,tr[0],tr[1],tr[2],tr[1]+0,tr[0]+12,tr[2]]
        for i,m in enumerate(seq): s.add(t+i*bt/2+s.g.normal(0,.012),s.pluck(m,.42 if i==0 else .24,3.2),.35-.09*i)
        if k>=16: s.add(t,s.choir(tr[1],.2,bt*4+2),-.4); s.add(t,s.bow(lo,.22,bt*4+1.2),.4)
    for p in range(1,(n+7)//8):
        for q,d,m in mel:
            t=(p*32-24+q)*bt if 0 else (p*32-28+q)*bt
            if t<100: s.add(t,s.bow(m+(12 if p==3 and 16<=q<26 else 0),.62,d*bt+.45,.28,1.2),-.05)
    s.out('t3',.36)
def dawn():   # آخر ساعة قبل الفجر : organ and far bells, turning to a major light
    s=Sc(108,41); b=5.4; ch=[(36,[60,63,67]),(32,[60,63,68]),(39,[58,63,67]),(34,[58,62,65]),(41,[60,65,68]),(36,[60,63,67]),(43,[59,62,67]),(43,[60,62,67])]; end=[(41,[60,65,69]),(43,[59,62,67]),(36,[60,64,67]),(36,[60,64,72])]
    seq=ch+ch+end; mel=[(0,.5,67),(1,0,68),(1,.6,67),(2,.2,70),(3,0,65),(4,.3,72),(4,.8,68),(5,.2,67),(6,0,65),(6,.5,62),(7,.3,60)]
    for k,(lo,tr) in enumerate(seq):
        t=k*b; s.add(t,s.organ(lo,.34,b+1.3),0); [s.add(t,s.organ(m,.13+.03*(k>=8),b+1.3),p) for m,p in zip(tr,(-.4,.0,.4))]
        if k%4==0: s.add(t+.02,s.bell(48 if k<16 else 60,.30,7),-.5)
        if k>=8: s.add(t,s.choir(tr[2],.24,b+2.4),.3)
        if k>=16: s.add(t+b*.5,s.bell(tr[2]+12,.10,5),.5)
    for p in(0,1):
        for k,q,m in mel: s.add((k+8*p)*b+q*b,s.piano(m+12,.36+.1*p,5.),.12)
    for i,m in enumerate((69,72,76,79)): s.add((16+i)*b+.5,s.piano(m,.4,6),.1)
    s.out('t4',.46,1.5)
def loops():
    Q=22050; n=Q*18; F=np.fft.rfftfreq(n,1/Q); g=np.random.default_rng(5); lg=np.log2(F+1)
    def nz(c,w): x=np.fft.irfft(np.fft.rfft(g.normal(0,1,n))*np.exp(-((lg-np.log2(c))/w)**2),n); return x/x.std()
    def slow(k,ph): t=np.arange(n)/n*2*np.pi; return sum(np.sin(t*q+ph*q)*a for q,a in k)
    def put(d,p,x): i=(p+np.arange(len(x)))%n; np.add.at(d,i,x)
    r=nz(2400,1.3)*.5+nz(500,1.)*.18; d=np.zeros(n)
    for i in range(520): t=np.arange(1400)/Q; put(d,g.integers(n),np.sin(2*np.pi*g.uniform(1300,4000)*t*(1+t*6))*np.exp(-t*g.uniform(130,320))*g.uniform(.05,1)**2.5*3)
    A=dict(l_rain=r+d,l_wind=nz(260,.75)*(.55+.32*slow([(1,.6),(2,.5),(3,.3)],1.1))+nz(620,.35)*(.16+.15*slow([(1,.5),(3,.6),(5,.3)],2.3)))
    f=nz(110,.8)*.45*(.8+.2*slow([(2,.6),(5,.5)],.4))+nz(1200,1.2)*.07
    for i in range(260): m=g.integers(60,420); put(f,g.integers(n),g.normal(0,1,m)*np.exp(-np.arange(m)/(m*.22))*g.uniform(.1,1)**3*5)
    A['l_fire']=f; b=np.zeros(n)
    for t0,m,v in((.6,55,.8),(5.4,50,.7),(9.8,58,.45),(13.3,53,.65)):
        t=np.arange(int(8.5*Q))/Q; fr=mf(m); put(b,int(t0*Q),sum(np.sin(2*np.pi*fr*q*t+q)*a*np.exp(-t*k) for q,a,k in((.5,.6,.32),(1,1,.5),(1.19,.55,.7),(1.5,.3,.9),(2,.4,1.2),(2.74,.15,2.)))*v*np.minimum(1,t/.02)*np.minimum(1,(8.5-t)/1.))
    h=g.normal(0,1,int(2.6*Q))*np.exp(-np.arange(int(2.6*Q))/Q*2.2); H=np.zeros(n); H[:len(h)]=h; w=np.fft.irfft(np.fft.rfft(b)*np.fft.rfft(H),n); A['l_bells']=b*.5+w/w.std()*b.std()*.8
    import wave
    for k,x in A.items(): x=x/np.percentile(abs(x),99.9)*.72; x=np.clip(x,-.95,.95); w=wave.open('../app/res/raw/%s.wav'%k,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(Q); w.writeframes((x*32767).astype('<i2').tobytes()); w.close(); print(k,'seam %.3f'%abs(x[0]-x[-1]))
dict(a=lambda:(fog1(),rain()),b=lambda:(ravens(),dawn()),c=lambda:(wings(),loops()))[sys.argv[1]]()
