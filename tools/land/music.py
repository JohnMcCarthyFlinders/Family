"""The opening music: an original slow air in D dorian for harp, low whistle, strings, voices and bodhran. 64 seconds."""
import numpy as np, wave, sys
SR=44100; LEN=66; n=SR*LEN; rng=np.random.default_rng(7)
dry=np.zeros((n,2)); wet=np.zeros((n,2))
f=lambda m:440*2**((m-69)/12)
def put(x,t,g,pan=0,send=.4):
    i=int(t*SR); x=x[:max(0,n-i)]; a=np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*g
    dry[i:i+len(x)]+=x[:,None]*a; wet[i:i+len(x)]+=x[:,None]*a*send
def env(L,a,r): 
    e=np.ones(L); A=int(a*SR); R=int(r*SR); e[:A]=np.sin(np.linspace(0,np.pi/2,A))**2; e[-R:]*=np.cos(np.linspace(0,np.pi/2,R))**2; return e
def lp(x,fc):                                   # smooth low-pass in the frequency domain
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/np.sqrt(1+(q/fc)**6),len(x))
def band(x,lo,hi):
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/np.sqrt(1+(q/hi)**6)*(q**2/(q**2+lo**2)),len(x))
def harp(m,d=3.2,b=.5):                         # plucked string, built from decaying partials
    t=np.arange(int(d*SR))/SR; x=np.zeros_like(t); F=f(m)
    for k in range(1,14):
        fk=F*k*np.sqrt(1+.00035*k*k); 
        if fk>9000: break
        x+=np.sin(2*np.pi*fk*t+k)*np.sin(np.pi*k*.19)/k**(1.15+(.5-b))*np.exp(-t*(1.1+.35*k)*(F/300)**.45)
    x[:60]*=np.linspace(0,1,60); x[-800:]*=np.linspace(1,0,800); return x*.5
def whistle(notes,t0,g,octv=0):                 # one breath per phrase: pitch glides, vibrato grows on long notes
    L=int(sum(d for _,d in notes)*SR)+int(.25*SR); F=np.zeros(L); A=np.zeros(L); i=0
    for m,d in notes:
        k=int(d*SR); 
        if m is None: i+=k; continue
        tt=np.arange(k)/SR; v=np.clip((tt-.28)/.5,0,1)*.0085; F[i:i+k]=f(m+12*octv)*(1+v*np.sin(2*np.pi*5.1*tt)); A[i:i+k]=.72+.28*np.minimum(1,tt/.12); i+=k
    F[F==0]=f(62); w=int(.022*SR); ker=np.hanning(w); ker/=ker.sum(); F=np.convolve(np.pad(F,w,'edge'),ker,'same')[w:-w]; w2=int(.05*SR); k2=np.hanning(w2); k2/=k2.sum(); A=np.convolve(A,k2,'same')
    ph=2*np.pi*np.cumsum(F)/SR; nz=band(rng.standard_normal(L),900,3400)*.05
    x=(np.sin(ph)+.26*np.sin(2*ph+.4)+.10*np.sin(3*ph)+nz)*A; put(x,t0,g,.12,.85)
def strings(ms,t0,d,g,a=1.6,r=2.2,fc=1500):
    L=int(d*SR); t=np.arange(L)/SR; e=env(L,a,r)
    for j,m in enumerate(ms):
        for c in range(5):
            F=f(m)*2**((rng.random()-.5)*.16/12); vib=1+.0032*np.sin(2*np.pi*(4.6+rng.random())*t+rng.random()*6); ph=np.cumsum(F*vib)/SR+rng.random()
            x=sum(np.sin(2*np.pi*ph*k)/k for k in range(1,9)); put(lp(x,fc)*e,t0,g*.05,(rng.random()-.5)*1.3,.6)
def voices(ms,t0,d,g):
    L=int(d*SR); t=np.arange(L)/SR; e=env(L,2.2,3.)
    for m in ms:
        for c in range(6):
            F=f(m)*2**((rng.random()-.5)*.22/12); ph=np.cumsum(F*(1+.005*np.sin(2*np.pi*(5+rng.random()*.7)*t+rng.random()*6)))/SR+rng.random()
            x=np.zeros(L)
            for k in range(1,22):
                q=F*k; 
                if q>4200: break
                fm=np.exp(-((q-620)/170)**2)+.55*np.exp(-((q-1080)/200)**2)+.16*np.exp(-((q-2600)/350)**2)+.03; x+=np.sin(2*np.pi*ph*k)*fm/k**.3
            put(x*e,t0,g*.06,(rng.random()-.5)*1.7,1.)
def drum(t0,g,low=74,rim=False):
    t=np.arange(int(.9*SR))/SR; x=np.sin(2*np.pi*(low*t+ (34 if not rim else 90)*(1-np.exp(-t*22))/22))*np.exp(-t*(6.5 if not rim else 22)); x+=band(rng.standard_normal(len(t)),200,1500)*np.exp(-t*55)*.35; x[:40]*=np.linspace(0,1,40); put(x,t0,g,-.08,.45)
def drone(t0,d,g):
    L=int(d*SR); t=np.arange(L)/SR; x=np.zeros(L)
    for m,w in((26,1),(38,.8),(45,.55),(50,.25)):
        for dt in(-.05,.04):
            F=f(m+dt); x+=w*sum(np.sin(2*np.pi*F*k*t+k*dt*40)/k**1.25 for k in range(1,12))
    x=lp(x,520)*(1+.18*np.sin(2*np.pi*.11*t)); put(x*env(L,3.5,5),t0,g*.05,0,.35)
B=2.0; q=B/6                                       # a bar of 6/8 lasts two seconds
CH={'Dm':(38,50,57,62,65),'C':(36,48,55,60,64),'G':(43,50,55,59,62),'Am':(45,52,57,60,64),'F':(41,48,53,57,60),'Bb':(46,53,58,62,65),'D5':(38,50,57,62,69)}
seq=['Dm','Dm','C','Dm','Dm','C','G','Am','Dm','F','C','G','Dm','F','Bb','C','Dm','G','F','C','G','Am','Dm','F','C','G','D5','D5','D5']
drone(0,57,1.0)
for b,c in enumerate(seq):
    ch=CH[c]; t=b*B
    if b<27:
        pat=[0,2,3,4,3,2] if b%2==0 else [0,2,4,3,2,3]; g=.17 if b<8 else .15
        for k,p in enumerate(pat):
            if b<1 and k%2: continue
            put(harp(ch[p]+12,b=.5 if b<21 else .62),t+k*q+rng.normal(0,.008),g*(1 if k in(0,3) else .72),(-.45+k*.16),.7)
# the air: eighth notes, D dorian (no C sharp, B natural)
A1=[(69,2),(67,1),(65,2),(64,1),(62,3),(60,1),(62,1),(64,1),(65,2),(67,1),(69,2),(65,1),(64,5),(None,1)]
A2=[(69,2),(72,1),(74,2),(72,1),(69,2),(67,1),(65,2),(67,1),(69,1),(67,1),(64,1),(60,2),(64,1),(62,5),(None,1)]
whistle([(m,d*q) for m,d in A1],4*B,.115); whistle([(m,d*q) for m,d in A2],8*B,.125); whistle([(m,d*q) for m,d in A1],13*B,.10); whistle([(m and m-12,d*q) for m,d in A2],17*B,.085)
for b,c in list(enumerate(seq))[6:22]:
    ch=CH[c]; strings([ch[1],ch[2],ch[3]],b*B-.35,B+1.5,.5+.031*(b-6),.8,1.2,900+62*(b-6))
for b in range(7,22):                              # the bodhran: a heartbeat, then a gathering
    g=.16+.0155*(b-7); drum(b*B,g); drum(b*B+3*q,g*.62)
    if b>16: [drum(b*B+k*q,g*.33,96,True) for k in(1,2,4,5)]
for k in range(12): drum(21.5*B+k*q/2*.5+0,.10+.02*k,88,True)
# the oak rises
T=22*B
drum(T,.62,58); drum(T+.02,.4,46)
for b,c in list(enumerate(seq))[22:26]:
    ch=CH[c]; strings([ch[0],ch[1],ch[2],ch[3]],b*B-.25,B+1.4,1.15,.5,1.2,2300); strings([ch[3]+12,ch[4]+12],b*B-.25,B+1.4,.55,.6,1.2,2600); voices([ch[3],ch[4],ch[2]+12],b*B-.3,B+1.9,.8)
    drum(b*B,.42,64); drum(b*B+3*q,.27); [drum(b*B+k*q,.12,96,True) for k in(1,2,4,5)]
C1=[(74,2),(72,1),(69,2),(67,1),(69,2),(72,1),(74,2),(77,1),(76,2),(74,1),(72,2),(71,1),(74,2),(71,1),(67,2),(69,1)]
whistle([(m,d*q) for m,d in C1],T,.15); whistle([(m-12,d*q) for m,d in C1],T,.06)
# the title: an open fifth, then only the harp
T=26*B; drum(T,.55,55); strings([38,50,57,62],T-.1,9.5,1.1,.4,7.5,1900); strings([69,74],T-.1,9,.5,.8,7,2300); voices([62,69,74],T-.2,9,.75)
whistle([(74,5*q),(72,q),(69,8*q)],T+.4,.10)
for k,m in enumerate([50,57,62,69,74,69,62,57,50]): put(harp(m,5),T+6.2+k*.42,.15*(1-.04*k),-.4+.1*k,.9)
put(harp(38,6),T+10.2,.2,0,.8)
# a stone church
L=int(3.6*SR); ir=rng.standard_normal((L,2))*np.exp(-np.arange(L)/SR*1.9)[:,None]; ir[:int(.018*SR)]*=.1
for c in(0,1): ir[:,c]=band(ir[:,c],160,4200)
ir/=np.sqrt((ir**2).sum(0)); N2=1<<int(np.ceil(np.log2(n+L)))
rev=np.column_stack([np.fft.irfft(np.fft.rfft(wet[:,c],N2)*np.fft.rfft(ir[:,c],N2),N2)[:n] for c in(0,1)])
x=dry+rev*.55; x*=.89/np.abs(np.tanh(x*1.1)).max() if 0 else 1; x=np.tanh(x/np.abs(x).max()*1.5)*.86; x[-3*SR:]*=np.cos(np.linspace(0,np.pi/2,3*SR))[:,None]
w=wave.open('/tmp/w/air.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
r=[round(float(20*np.log10(np.sqrt((x[i*SR*4:(i+1)*SR*4]**2).mean())+1e-9)),1) for i in range(LEN//4)]; print('level every 4 s (dB):',r,'peak',np.abs(x).max())
