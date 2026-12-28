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
# sneaky tiptoe tune: pizzicato bass + marimba in A minor, gallops when the food runs (own tune)
mus=np.zeros(N); beat=60/132
m=lambda n:440*2**((n-69)/12)
bell=lambda f,d=.7:tone(f,d,6,(1,.05,.4,.02,.18))
mar=lambda f,d=.3:tone(f,d,13,(1,.02,.0,.3))
ch=[[45,57,60,64],[45,57,60,64],[50,57,62,65],[40,56,59,64]]
mel=[[69,None,72,None,76,75,76,None],[69,None,72,None,77,76,72,None],[74,None,77,None,81,80,81,None],[80,None,76,None,71,74,72,None]]
RUN=[(ST[0]+3.1,ST[1]),(ST[1]+2.4,ST[2]),(ST[2]+2.1,ST[3]),(ST[3]+4.4,ST[4]),(ST[4]+3.6,TOT)]
b=0
while b*beat<TOT:
    c=ch[(b//4)%4]; t=b*beat; run=any(x-.1<=t<y-.1 for x,y in RUN)
    add(mus,tone(m(c[0] if b%2==0 else c[0]+7),.4,8,(1,.6,.25,.1)),t,.32)
    if run or b%2:
        for n in c[1:]: add(mus,tone(m(n),.2,18,(1,.5,.25,.1)),t+beat/2,.08)
    for k in range(2):
        n=mel[(b//4)%4][(b%4)*2+k]
        if n: add(mus,mar(m(n)),t+k*beat/2,.17); 
        if n and run: add(mus,bell(m(n+12),.4),t+k*beat/2,.07)
    if run:
        for k in range(4):
            nz=np.diff(rng.standard_normal(1500))*np.exp(-np.arange(1499)/240); add(mus,nz,t+k*beat/4,.02+.016*(k==2))
        x=np.arange(9600)/SR; add(mus,np.sin(2*np.pi*(50*x+4*(1-np.exp(-x*40))))*np.exp(-x*16),t,.5)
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
def crunch(t,g=1):
    for k in range(7):
        n=int(rng.uniform(.012,.04)*SR); x=np.diff(rng.standard_normal(n+1))*np.exp(-np.arange(n)/n*3); add(sfx,x,t+k*.028+rng.uniform(0,.01),.3*g*rng.uniform(.6,1))
    add(sfx,thud(150,.12),t,.5*g)
def clang(t):
    for f,a in((1430,1),(2210,.8),(3370,.6),(4790,.4)): add(sfx,tone(f,.9,6,(1,)),t,.17*a)
    for f,a in((1510,1),(2390,.7)): add(sfx,tone(f,.5,10,(1,)),t+.4,.08*a)
def slurp(t,d=.75,g=.4):
    n=int(d*SR); x=np.arange(n)/SR; w=np.convolve(rng.standard_normal(n),np.ones(14)/14,'same')*(.55+.45*np.sin(2*np.pi*(26*x+14*x*x))); add(sfx,w*np.sin(np.pi*x/d)**.6,t,g); add(sfx,slide(380,1500,d),t,.09)
def steps(t,d,g=.25,r=.105):
    for k in range(int(d/r)): add(sfx,thud(230+(k%2)*70,.07),t+k*r,g); add(sfx,clack(),t+k*r,.07*g*4)
def wake(t): add(sfx,pop(520),t,.3); add(sfx,pop(760),t+.09,.3); add(sfx,slide(700,1300,.28),t+.16,.14)
def hic(t): add(sfx,slide(420,1050,.13),t,.5); add(sfx,thud(140,.15),t,.6)
for i in range(1,6): add(sfx,swoosh(.5),ST[i]-.2,.4)
for s,o in((1,2.7),(2,2.15),(3,4.65)): add(sfx,swoosh(.35),ST[s]+o-.15,.4)
clang(2.62); wake(2.72); steps(3.2,1.1,.3)
crunch(ST[1]+1.8,1.3); wake(ST[1]+1.95); steps(ST[1]+2.5,1.9,.3); 
slurp(ST[2]+.95); wake(ST[2]+1.6); engine(ST[2]+2.1,1.9,.11); horn(ST[2]+2.95)
hic(ST[3]+4.1); boing(ST[3]+4.15,.2); wake(ST[3]+4.25)
for q in range(3): steps(ST[3]+4.5+q*.037,2.05,.24,.098+q*.008)
add(sfx,boom(),ST[3]+4.7,.6)
for k in range(8): crunch(ST[4]+(k+.42)/2.6,.62 if k%2 else .8)
add(sfx,slide(400,1250,.4),ST[4]+3.15,.14); add(sfx,tone(1900,.8,6,(1,.4,.3)),ST[4]+3.2,.08)
wake(ST[4]+3.76); steps(ST[4]+4.45,1.0,.3)
for i,n in enumerate((81,84,88,93)): add(sfx,bell(m(n)),ST[4]+4.0+i*.08,.12)
add(sfx,swoosh(.4),ST[5]+.75,.5); add(sfx,thud(90,.3),ST[5]+1.15,.9); boing(ST[5]+1.17,.25)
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
