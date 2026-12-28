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
# toy-army march: snare, tuba, piccolo-like lead in D; turns dark for the robot, stops for the big breath (own tune)
mus=np.zeros(N); beat=60/126
m=lambda n:440*2**((n-69)/12)
bell=lambda f,d=.7:tone(f,d,6,(1,.05,.4,.02,.18))
def brass(f,d,g=1):
    x=np.arange(int(d*SR))/SR; e=np.minimum(1,x/.03)*np.minimum(1,(d-x)/.05); return sum(np.sin(2*np.pi*f*(k+1)*x)/(k+1)**1.15 for k in range(7))*e*g*.5
def snare(d=.12):
    n=int(d*SR); x=np.arange(n)/SR; return (np.diff(rng.standard_normal(n+1))*.6+np.sin(2*np.pi*190*x)*.5)*np.exp(-x*32)
def kick():
    x=np.arange(9600)/SR; return np.sin(2*np.pi*(48*x+5*(1-np.exp(-x*38))))*np.exp(-x*13)
def march(t0,t1,ch,mel,g=1,dark=False):
    b=0
    while t0+b*beat<t1-.02:
        t=t0+b*beat; c=ch[(b//4)%len(ch)]
        add(mus,tone(m(c[0] if b%2==0 else c[0]+(6 if dark else 7)),.36,8,(1,.7,.4,.2)),t,.34*g)
        if b%2 or dark:
            for n in c[1:]: add(mus,brass(m(n),.16),t+beat/2,.06*g)
        for k,v in((0,.9),(.5,.5),(.75,.45)): add(mus,snare(),t+k*beat,.17*v*g)
        if b%2==0 or dark: add(mus,kick(),t,.55*g)
        for k in range(2):
            n=mel[(b//4)%len(mel)][(b%4)*2+k]
            if n: add(mus,brass(m(n),.2) if dark else tone(m(n),.3,7,(1,.15,.3,.05)),t+k*beat/2,(.1 if dark else .17)*g)
        b+=1
CH=[[38,57,62,66],[43,55,59,62],[45,57,61,64],[38,57,62,66]]
ME=[[74,None,74,78,81,None,78,None],[79,None,78,76,74,None,71,None],[73,None,76,None,81,79,76,73],[74,None,78,None,74,None,None,None]]
DK=[[38,53,57,62],[39,55,58,63],[38,53,57,62],[37,52,56,61]]
DM=[[50,None,50,53,None,50,56,None],[51,None,51,55,None,51,58,None],[50,None,50,53,None,57,56,None],[49,None,52,None,56,None,58,None]]
march(0,ST[4],CH,ME); march(ST[4],ST[6]-.1,CH,ME,.55)
march(ST[6]+.45,ST[10],DK,DM,1.05,True)
for k in range(9): add(mus,kick(),ST[10]+k*.36,.5)
march(ST[13],ST[15]-.05,CH,ME,1.05)
for k in range(12): add(mus,tone(m([50,57,56,53][k%4]+12),.7,5,(1,.05,.4)),ST[15]+k*.4,.13); add(mus,tone(m(26),.5,5,(1,.5)),ST[15]+k*.8,.3 if k<7 else 0)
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
def whoof(t,d,g=.5):
    n=int(d*SR); x=np.arange(n)/SR; w=np.convolve(rng.standard_normal(n),np.ones(30)/30,'same')*(.75+.25*np.sin(2*np.pi*17*x)); add(sfx,w*np.minimum(1,x/.08)*np.minimum(1,(d-x)/.2),t,g*2.2)
def zap(t,d,g=.22):
    n=int(d*SR); x=np.arange(n)/SR; add(sfx,np.sign(np.sin(2*np.pi*np.cumsum(95+60*np.repeat(rng.random(n//600+1),600)[:n])/SR))*(rng.random(n//300+1).repeat(300)[:n]>.35)*np.minimum(1,(d-x)/.1)*.6+np.diff(rng.standard_normal(n+1))*.25,t,g)
def stomp(t,g=1): add(sfx,thud(42,.6),t,1.5*g); add(sfx,boom(),t,1.1*g)
def grind(t,d,g=.4):
    n=int(d*SR); x=np.arange(n)/SR; add(sfx,np.convolve(rng.standard_normal(n),np.ones(110)/110,'same')*(.6+.4*np.sin(2*np.pi*23*x))*np.sin(np.pi*x/d),t,g*5)
def power(t,f): add(sfx,slide(f,f*3,.35),t,.22); [add(sfx,bell(f*r),t+.3,.1) for r in(3,3.78,4.5)]
def hic(t,g=1): add(sfx,slide(420,1080,.13),t,.5*g); add(sfx,thud(140,.15),t,.6*g)
def ha(t,f,g=.12):
    for k in range(4): x=np.arange(int(.1*SR))/SR; add(sfx,sum(np.sin(2*np.pi*f*(1-.05*k)*h*x)*w for h,w in((1,.6),(2,.8),(3,.5),(4,.3)))*np.sin(np.pi*x/.1),t+k*.17,g)
for i in range(1,17):
    if i not in(12,): add(sfx,swoosh(.32),ST[i]-.13,.33)
for t,f in((.12,260),(.75,330),(1.4,390)): power(t,f)
whoof(ST[1]+.1,1.4,.55); zap(ST[2]+.05,1.35,.2)
add(sfx,slide(110,520,1.1),ST[3]+.35,.25); stomp(ST[3]+1.45,.9)
hic(ST[4]+1.28,.6); hic(ST[4]+2.12); hic(ST[4]+2.5)
for i,(o,f) in enumerate(((.05,300),(.15,390),(.3,240),(.5,450),(.75,330),(.95,270),(1.1,410))): ha(ST[5]+o,f)
for k in range(3): stomp(ST[6]+.02+k*.62*.76,.75+.2*k)
for k in range(3): stomp(ST[6]+1.6+k*.5,1.2)
whoof(ST[7]+.05,1.05,.6); boing(ST[7]+1.25,.16); grind(ST[7]+1.5,.6,.4)
zap(ST[8]+.05,.9,.22); add(sfx,slide(90,900,.7),ST[8]+1.0,.25); zap(ST[8]+1.1,1.2,.12); add(sfx,boom(),ST[8]+1.0,.8)
grind(ST[9]+.05,.8,.4); add(sfx,slide(500,1500,.5),ST[9]+1.0,.16); add(sfx,slide(1500,500,.7),ST[9]+1.35,.09); stomp(ST[9]+1.0,.6)
for i,n in enumerate((93,98)): add(sfx,bell(m(n)),ST[9]+2.0+i*.07,.2)
grind(ST[10]+.1,1.4,.3)
n=int(1.4*SR); x=np.arange(n)/SR; add(sfx,np.convolve(rng.standard_normal(n),np.ones(8)/8,'same')*(x/1.4)**1.5,ST[11]+.15,.45); add(sfx,slide(180,700,1.4),ST[11]+.15,.1)
HB=ST[12]+.55; hic(HB,1.6); stomp(HB+.1,1.7); add(sfx,swoosh(1.1),HB,1.3)
for k in range(34): 
    q=HB+.25+rng.uniform(0,1.45)**1.0; add(sfx,thud(rng.uniform(80,210),.16),q,rng.uniform(.2,.6))
for i,n in enumerate((74,78,81,86)): add(sfx,brass(m(n),.22 if i<3 else .5),ST[13]+.02+i*.1,.16)
for q in range(14): add(sfx,pop(500+(q*97)%400),ST[14]+rng.uniform(0,2),.05)
hic(ST[14]+1.6); boing(ST[14]+1.63,.12)
grind(ST[15]+.3,1.9,.35); 
for k in range(7): add(sfx,thud(150+k*13,.1),ST[15]+.5+k*.23,.35)
add(sfx,slide(70,150,.6),ST[15]+1.45,.4); add(sfx,tone(m(38),.9,3,(1,.8,.6,.4)),ST[15]+1.45,.25)
grind(ST[16]+.05,1.4,.4); stomp(ST[16]+1.85,1.1); hic(ST[16]+1.95,.9)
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
