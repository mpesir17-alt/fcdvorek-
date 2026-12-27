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
# warm winter bounce: bells, plucked bass, soft shaker, own tune in F
mus=np.zeros(N); beat=60/124
m=lambda n:440*2**((n-69)/12)
ch=[[53,57,60,65],[58,62,65,70],[55,58,62,67],[48,55,60,64]]
mel=[[77,77,None,81,None,84,81,None],[82,None,81,79,None,77,None,74],[79,79,None,82,None,86,82,None],[84,None,82,79,None,76,79,None]]
bell=lambda f,d=.7:tone(f,d,6,(1,.05,.4,.02,.18))
b=0
while b*beat<TOT:
    c=ch[(b//4)%4]; t=b*beat
    add(mus,tone(m(c[0]-12 if b%2==0 else c[2]-12),.45,7,(1,.6,.25,.1)),t,.3)
    for n in c[1:]: add(mus,tone(m(n),.28,14,(1,.5,.25,.1)),t+beat/2,.085)
    for k in range(2):
        n=mel[(b//4)%4][(b%4)*2+k]
        if n and ((b//16)%2==0 or k==0): add(mus,bell(m(n)),t+k*beat/2,.13)
    for k in range(2):
        nz=np.diff(rng.standard_normal(1500))*np.exp(-np.arange(1499)/260); add(mus,nz,t+k*beat/2,.012+.012*k)
    if b%4==3: add(mus,bell(m(c[3]+24),.4),t+beat*.75,.05)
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
def clack(): 
    t=np.arange(2400)/SR; return np.sin(2*np.pi*1500*t)*np.exp(-t*120)
def pinfx(t): add(sfx,swoosh(.4),t-.4,.4); add(sfx,thud(190,.12),t,.8); add(sfx,clack(),t,.3)
def crash(t,g=1): add(sfx,slide(900,170,.45),t-.45,.14*g); add(sfx,thud(52,.7),t,1.2*g); add(sfx,boom(),t,1.3*g)
def ching(t,g=1):
    for f,a in((1870,1),(2790,.7),(4130,.5),(5320,.3)): add(sfx,tone(f,1.1,5,(1,)),t,.12*a*g)
def horn(t):
    for f in(392,494): add(sfx,tone(f,.22,3,(1,.7,.5,.35)),t,.11); add(sfx,tone(f,.34,3,(1,.7,.5,.35)),t+.28,.11)
def engine(t,d,g=.1):
    x=np.arange(int(d*SR))/SR; w=np.sin(2*np.pi*52*x)+.6*np.sin(2*np.pi*104*x+.4)+.4*np.sin(2*np.pi*156*x); add(sfx,w*(.6+.4*np.sin(2*np.pi*13*x))*np.minimum(1,x/.2)*np.minimum(1,(d-x)/.35),t,g)
def boing(t,g=.2): 
    x=np.arange(int(.5*SR))/SR; add(sfx,np.sin(2*np.pi*np.cumsum(190+130*np.sin(2*np.pi*9*x)*np.exp(-x*5))/SR)*np.exp(-x*7),t,g)
def squeak(t,g=.13): add(sfx,slide(900,1500,.09),t,g); add(sfx,slide(1500,800,.12),t+.09,g)
def land(t): add(sfx,slide(1000,260,.5),t-.5,.13); add(sfx,thud(75,.4),t,1.0); add(sfx,boom(),t,.5); squeak(t+.03)
def pops(t,n=5):
    for i in range(n): add(sfx,pop(420+i*60),t+i*.06,.16)
def snore(t,g=.5):
    n=int(.75*SR); x=np.arange(n)/SR; w=np.convolve(rng.standard_normal(n),np.ones(40)/40,'same')*(.5+.5*np.sign(np.sin(2*np.pi*31*x))); add(sfx,w*np.sin(np.pi*x/.75)**1.5,t,g)
    add(sfx,slide(700,1150,.55),t+.8,.05)
for i in range(1,6): add(sfx,swoosh(.5),ST[i]-.2,.45)
for s,o in((1,2.15),(2,1.95),(3,2.8),(4,2.95)): add(sfx,swoosh(.35),ST[s]+o-.15,.35)
add(sfx,slide(300,900,.8),.0,.12)
for k in range(5): add(sfx,swoosh(.3),.5+k*.55,.22)
land(3.7); pops(4.14,6)
land(ST[1]+1.1); pops(ST[1]+1.5,4)
for k in range(15): add(sfx,thud(170+(k%3)*35,.09),ST[1]+2.2+k*.16,.35)
land(ST[2]+1.1); pops(ST[2]+1.5,4); engine(ST[2]+1.95,2.5,.11); horn(ST[2]+3.55)
add(sfx,slide(900,1400,.4),ST[3]+.75,.12); add(sfx,tone(660,.9,5,(1,.2,.6,.1,.4)),ST[3]+1.2,.25); squeak(ST[3]+1.25)
for k in range(4): add(sfx,slide(420,330,.3),ST[3]+1.55+k*.5,.05)
for k in range(4): boing(ST[3]+2.95+k*.59,.12)
add(sfx,slide(250,1100,.6),ST[4]+1.35,.16); add(sfx,swoosh(.6),ST[4]+1.3,.6); add(sfx,thud(90,.35),ST[4]+2.1,1.0); boing(ST[4]+2.12,.25)
for i,n in enumerate((79,83,86,91)): add(sfx,bell(m(n)),ST[4]+2.3+i*.08,.12)
snore(ST[4]+3.1,.35); snore(ST[4]+4.55,.6)
for k in range(6): add(sfx,pop(450+(k%3)*110),ST[5]+k*.5+.0,.22); add(sfx,thud(130,.12),ST[5]+k*.5+.3,.4)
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
