import numpy as np, wave, subprocess
from timing import *
SR=48000; TOT=ST[-1]; N=int(TOT*SR)
rng=np.random.default_rng(3)
def add(b,x,t,g=1):
    i=int(t*SR); 
    if i>=len(b):return
    n=min(len(x),len(b)-i); b[i:i+n]+=x[:n]*g
def tone(f,d,dec,h=(1,.35,.12)):
    t=np.arange(int(d*SR))/SR; x=sum(a*np.sin(2*np.pi*f*(k+1)*t) for k,a in enumerate(h)); return x*np.exp(-t*dec)*np.minimum(1,t/.004)
# quirky pizzicato + clave, own tune
mus=np.zeros(N); beat=60/126
m=lambda n:440*2**((n-69)/12)
ch=[[53,57,60,65],[50,53,57,62],[58,62,65,70],[48,52,55,60]]
mel=[72,None,69,72,None,74,72,None,70,None,69,67,None,65,None,None]
def pz(f,d=.3): return tone(f,d,13,(1,.55,.3,.12))
def clave():
    t=np.arange(2400)/SR; return np.sin(2*np.pi*1900*t)*np.exp(-t*110)
b=0
while b*beat<TOT:
    c=ch[(b//4)%4]; t=b*beat
    add(mus,tone(m(c[0]-12 if b%2==0 else c[2]-12),.5,6,(1,.5,.2)),t,.3)
    for n in c[1:]: add(mus,pz(m(n)),t+beat/2,.08)
    for k in range(2):
        n=mel[(b*2+k)%16]
        if n and (b//16)%2==0: add(mus,pz(m(n),.45),t+k*beat/2,.17)
        elif n: add(mus,tone(m(n+12),.3,9,(1,.1)),t+k*beat/2,.1)
    if b%4 in(1,2): add(mus,clave(),t+beat/2,.09)
    nz=np.diff(rng.standard_normal(2600))*np.exp(-np.arange(2599)/350); add(mus,nz,t+beat/2,.02)
    b+=1
def thud(f=70,d=.3): 
    t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*t+f*.08*(1-np.exp(-t*30))))*np.exp(-t*14)
def swoosh(d=.6):
    n=int(d*SR); x=np.convolve(rng.standard_normal(n),np.ones(24)/24,'same'); return x*np.sin(np.pi*np.arange(n)/n)**2
def boom():
    n=int(1.1*SR); x=np.convolve(rng.standard_normal(n),np.ones(60)/60,'same'); return x*np.exp(-np.arange(n)/SR*5)
sfx=np.zeros(N)
def slide(a,z,d,g=1):
    x=np.arange(int(d*SR))/SR; f=a*(z/a)**(x/d); f=f*(1+.012*np.sin(2*np.pi*7*x)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*np.minimum(1,x/d))**.4*g
def pop(f=600): return slide(f,f*2.2,.07)
def stampfx(t):
    add(sfx,swoosh(.35),t-.33,.5); add(sfx,thud(75,.35),t,1.0); add(sfx,boom()[:9000]*np.linspace(1,0,9000),t,.5)
    for i,n in enumerate((84,88,91,96)): add(sfx,tone(m(n),.5,9),t+.08+i*.06,.1)
def bark(t):
    n=int(.13*SR);x=np.arange(n)/SR;f=620*np.exp(-x*5);s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.5+np.sin(4*np.pi*np.cumsum(f)/SR)*.5;s=np.convolve(s,np.ones(9)/9,'same');add(sfx,s*np.sin(np.pi*x/.13),t,.16)
for s_,h in((0,3.2),(1,2.3),(2,2.45),(3,1.75),(4,2.55)): stampfx(ST[s_]+h)
for i in range(1,6): add(sfx,swoosh(.5),ST[i]-.2,.45)
add(sfx,slide(180,760,1.25),ST[1]+3.45,.2); add(sfx,thud(48,.6),ST[1]+4.7,.9)
for k in range(8): add(sfx,clave(),ST[1]+3.2+k*.17,.14)
for i in range(6): add(sfx,pop(500+i*60),ST[2]+.25+i*.42,.16)
add(sfx,slide(320,1250,1.7),ST[2]+2.7,.12)
for j in range(10): add(sfx,thud(130+j*9,.14),ST[2]+4.95+j*.13+.74,.4)
for i in range(5): add(sfx,slide(200+i*25,420+i*40,.4),ST[3]+1.95+i*.13,.1)
k=1
while True:
    t=3.25+(np.pi/2+(k-1)*np.pi)/5.5
    if t>5.2: break
    add(sfx,thud(95,.2),ST[3]+t,.7); k+=1
add(sfx,pop(700),ST[4]+3.0,.25); bark(ST[4]+3.2)
for k in range(16): add(sfx,clave()*.7,ST[4]+3.65+k*.13+rng.random()*.03,.1)
for k in range(16): add(sfx,slide(260+rng.random()*120,150,.1),ST[4]+5.95+k*.15,.13)
bark(ST[4]+7.0); bark(ST[4]+8.15); bark(ST[5]+1.85); bark(ST[5]+2.05)
def rd(f,sp=1):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',(f'atempo={sp},' if sp!=1 else '')+'highpass=f=80,loudnorm=I=-16:TP=-2:LRA=7','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
for l in('cs','en'):
    sp=SP[l]; v=rd(l+'.wav',sp); vo=np.zeros(N)
    for i,(sc,o,a,z) in enumerate(P[l]):
        x=v[int(a/sp*SR):int(z/sp*SR)].copy(); f=360; x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); add(vo,x,ST[sc]+o)
        e=ST[sc]+o+len(x)/SR; nx=ST[P[l][i+1][0]]+P[l][i+1][1] if i+1<len(P[l]) else TOT
        print(l,i,round(nx-e,2))
    env=np.convolve(np.abs(vo),np.ones(9600)/9600,'same'); duck=1-.5*np.clip(env/.05,0,1)
    out=vo+mus*.42*duck+sfx*.42*(1-.25*np.clip(env/.05,0,1)); fo=int(.35*SR); out[-fo:]*=np.linspace(1,0,fo)
    st=np.stack([out,out],1).astype(np.float32)
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',f'mix_{l}.wav'],input=st.tobytes())
