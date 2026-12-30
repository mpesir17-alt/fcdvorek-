import numpy as np, wave, subprocess
from timing import *
SR=48000; rng=np.random.default_rng(5); mus=sfx=None
def add(b,x,t,g=1):
    i=int(t*SR); 
    if i>=len(b):return
    n=min(len(x),len(b)-i); b[i:i+n]+=x[:n]*g
def tone(f,d,dec,h=(1,.35,.12)):
    t=np.arange(int(d*SR))/SR; x=sum(a*np.sin(2*np.pi*f*(k+1)*t) for k,a in enumerate(h)); return x*np.exp(-t*dec)*np.minimum(1,t/.004)
m=lambda n:440*2**((n-69)/12)
bell=lambda f,d=.7:tone(f,d,6,(1,.05,.4,.02,.18))
def brass(f,d,g=1):
    x=np.arange(int(d*SR))/SR; e=np.minimum(1,x/.03)*np.minimum(1,(d-x)/.05); return sum(np.sin(2*np.pi*f*(k+1)*x)/(k+1)**1.15 for k in range(7))*e*g*.5
def snare(d=.12):
    n=int(d*SR); x=np.arange(n)/SR; return (np.diff(rng.standard_normal(n+1))*.6+np.sin(2*np.pi*190*x)*.5)*np.exp(-x*32)
def kick():
    x=np.arange(9600)/SR; return np.sin(2*np.pi*(48*x+5*(1-np.exp(-x*38))))*np.exp(-x*13)
def thud(f=70,d=.3): 
    t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*t+f*.08*(1-np.exp(-t*30))))*np.exp(-t*14)
def swoosh(d=.6):
    n=int(d*SR); x=np.convolve(rng.standard_normal(n),np.ones(24)/24,'same'); return x*np.sin(np.pi*np.arange(n)/n)**2
def boom():
    n=int(1.1*SR); x=np.convolve(rng.standard_normal(n),np.ones(60)/60,'same'); return x*np.exp(-np.arange(n)/SR*5)
def slide(a,z,d,g=1):
    x=np.arange(int(d*SR))/SR; f=a*(z/a)**(x/d); f=f*(1+.012*np.sin(2*np.pi*7*x)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*np.minimum(1,x/d))**.4*g
def pop(f=600): return slide(f,f*2.2,.07)
def clack(): 
    t=np.arange(2400)/SR; return np.sin(2*np.pi*1500*t)*np.exp(-t*120)
def boing(t,g=.2): 
    x=np.arange(int(.5*SR))/SR; add(sfx,np.sin(2*np.pi*np.cumsum(190+130*np.sin(2*np.pi*9*x)*np.exp(-x*5))/SR)*np.exp(-x*7),t,g)
def squeak(t,g=.13): add(sfx,slide(900,1500,.09),t,g); add(sfx,slide(1500,800,.12),t+.09,g)
def pops(t,n=5):
    for i in range(n): add(sfx,pop(420+i*60),t+i*.06,.16)
def snore(t,g=.5):
    n=int(.75*SR); x=np.arange(n)/SR; w=np.convolve(rng.standard_normal(n),np.ones(40)/40,'same')*(.5+.5*np.sign(np.sin(2*np.pi*31*x))); add(sfx,w*np.sin(np.pi*x/.75)**1.5,t,g)
    add(sfx,slide(700,1150,.55),t+.8,.05)
def steps(t,d,g=.25,r=.105):
    for k in range(int(d/r)): add(sfx,thud(230+(k%2)*70,.07),t+k*r,g); add(sfx,clack(),t+k*r,.07*g*4)
def wake(t): add(sfx,pop(520),t,.3); add(sfx,pop(760),t+.09,.3); add(sfx,slide(700,1300,.28),t+.16,.14)
def whoof(t,d,g=.5):
    n=int(d*SR); x=np.arange(n)/SR; w=np.convolve(rng.standard_normal(n),np.ones(30)/30,'same')*(.75+.25*np.sin(2*np.pi*17*x)); add(sfx,w*np.minimum(1,x/.08)*np.minimum(1,(d-x)/.2),t,g*2.2)
def stomp(t,g=1): add(sfx,thud(42,.6),t,1.5*g); add(sfx,boom(),t,1.1*g)
def grind(t,d,g=.4):
    n=int(d*SR); x=np.arange(n)/SR; add(sfx,np.convolve(rng.standard_normal(n),np.ones(110)/110,'same')*(.6+.4*np.sin(2*np.pi*23*x))*np.sin(np.pi*x/d),t,g*5)
def ha(t,f,g=.12):
    for k in range(4): x=np.arange(int(.1*SR))/SR; add(sfx,sum(np.sin(2*np.pi*f*(1-.05*k)*h*x)*w for h,w in((1,.6),(2,.8),(3,.5),(4,.3)))*np.sin(np.pi*x/.1),t+k*.17,g)
def dark(t0,t1,e=.3,g=1):
    b=0
    while t0+b*e<t1-.03:
        t=t0+b*e; add(mus,kick(),t,.8*g); add(mus,thud(62,.35),t,.5*g); add(mus,brass(m([38,38,41,38,38,39,38,44][b%8]),e*.8),t,.24*g)
        if b%2: add(mus,snare(),t,.2*g); add(mus,brass(m(50+[0,3,6,3][b//2%4]),e*.7),t,.1*g)
        b+=1
def splash(t):
    n=int(1.6*SR); x=np.arange(n)/SR; w=np.convolve(rng.standard_normal(n),np.ones(7)/7,'same'); add(sfx,w*np.exp(-x*3.2)*np.minimum(1,x/.01),t,1.0); add(sfx,boom(),t,1.6); add(sfx,thud(48,.6),t,1.3)
    for k in range(22): add(sfx,pop(rng.uniform(300,900)),t+.25+rng.uniform(0,1),.09)
def spark(t,g=.1):
    for i,n in enumerate((93,98,102)): add(sfx,bell(m(n)),t+i*.05,g)
def roar(t,d=1.0,g=.55):
    n=int(d*SR); x=np.arange(n)/SR; f=105-28*x/d+9*np.sin(2*np.pi*27*x); p=2*np.pi*np.cumsum(f)/SR; w=sum(np.sin(k*p)/k**.7 for k in range(1,9))*.35+np.convolve(rng.standard_normal(n),np.ones(18)/18,'same')*1.6
    add(sfx,np.tanh(w*1.3)*np.minimum(1,x/.06)*np.minimum(1,(d-x)/.3),t,g)
def quack(t,g=.2):
    for q in(0,.19): x=np.arange(int(.14*SR))/SR; f=620-900*x; add(sfx,np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*x/.14)**.6,t+q,g)
def knock(t): add(sfx,thud(95,.3),t,1.6); add(sfx,clack(),t,.5); add(sfx,boom(),t,.5)

def mar(f,d=.4): return tone(f,d,11,(1,.02,.02,.3))+tone(f,d,30,(0,0,0,0,0,0,0,0,0,.25))
def shk(d=.05):
    n=int(d*SR); return np.diff(rng.standard_normal(n+1))*np.sin(np.pi*np.arange(n)/n)**2
def clap():
    n=int(.12*SR); x=np.arange(n)/SR; w=np.convolve(rng.standard_normal(n),np.ones(5)/5,'same'); return w*(np.exp(-x*30)+.6*np.exp(-np.abs(x-.014)*400))
# bouncy marimba tune in F (own): one bar per chord, 8 eighths
CH=[[41,60,65,69],[45,60,64,69],[46,58,62,65],[48,58,64,67]]
ME=[[84,None,81,None,77,79,81,None],[84,None,81,None,76,None,72,None],[82,None,79,None,74,77,79,None],[76,77,79,None,82,None,79,76]]
def tune(t0,t1,e=.215,g=1,up=0):
    b=0
    while t0+b*e<t1-.03:
        t=t0+b*e; c=CH[(b//8)%4]; k=b%8
        if k in(0,3,4,7): add(mus,tone(m(c[0]+(0 if k<4 else 7 if k==4 else 0)),.34,7,(1,.6,.25,.1)),t,.4*g)
        if k in(2,6): 
            for n in c[1:]: add(mus,mar(m(n+up)),t,.11*g)
            add(mus,clap(),t,.16*g)
        if k in(0,4): add(mus,kick(),t,.5*g)
        add(mus,shk(),t,(.05 if k%2 else .09)*g)
        n=ME[(b//8)%4][k]
        if n: add(mus,mar(m(n+up),.5),t,.22*g); add(mus,bell(m(n+12+up),.3),t,.03*g)
        b+=1
def stick(t,g=1): add(sfx,swoosh(.32),t-.3,.5*g); add(sfx,thud(120,.2),t,1.1*g); add(sfx,clack(),t,.5*g)
def magic(t,g=1):
    for i,n in enumerate((77,81,84,89,93,96)): add(sfx,bell(m(n),.6),t+.03+i*.045,.13*g)
    add(sfx,boom(),t,.5*g); add(sfx,pop(420),t,.35*g)
def rd(f,sp=1):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',(f'atempo={sp},' if sp!=1 else '')+'highpass=f=80,loudnorm=I=-16:TP=-2:LRA=7','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
for l in('cs','en'):
    ST=STL[l];Hh=lambda s:ST[s]+H[l][s];TOT=ST[-1];N=int(TOT*SR);mus=np.zeros(N);sfx=np.zeros(N);cs=l=='cs'
    E=lambda s:ST[s+1]
    tune(0,ST[4],.2); tune(ST[4],Hh(4)-.15,.2,.55,-12); tune(Hh(4)-.12,Hh(5)-.05,.2,.9); tune(Hh(5)-.05,E(5),.2,.8,2)
    tune(ST[6],E(7),.18,1.1,5)
    tune(ST[8],Hh(8)-.3,.18,.7,5)
    for k in range(int((D[l][8]-H[l][8]+.05)/.16)): add(mus,mar(m([53,54,55,56,57,58,59,60,61,62][k%10]+12),.25),Hh(8)+k*.16,.2); add(mus,snare(),Hh(8)+k*.16,.04+.012*k)
    add(mus,mar(m(65)),ST[9]+.1,.2); add(mus,mar(m(64)),ST[9]+.45,.2); 
    for q,n in((-.05,41),(.35,44),(.75,40)):
        if Hh(9)+q<E(9): add(mus,brass(m(n),.6),Hh(9)+q,.42); add(mus,brass(m(n+12),.6),Hh(9)+q,.3); add(mus,brass(m(n+15),.6),Hh(9)+q,.2)
    dark(ST[10]+.03,ST[11],.24,1); dark(ST[11],ST[12],.24,.6); dark(ST[12],Hh(13)-.02,.15,1.05)
    for k,(p,b_,c_) in enumerate(((53,57,60),(52,55,60),(50,53,57),(48,52,55),(53,57,60),(52,55,60))):
        t=ST[13]+.75+k*.55
        if t<ST[15]-.3:
            for n in(p,b_,c_): add(mus,bell(m(n+24),1.4),t,.07); add(mus,tone(m(n-(12 if n==p else 0)),.6,4,(1,.2)),t,.12)
    tune(ST[15],ST[16]-.03,.18,1.15,0)
    for k in range(int(D[l][16]/.2)): 
        add(mus,mar(m([65,72,68,72,66,73,69,75][k%8]),.3),ST[16]+k*.2,.17); 
        if k%4==0: add(mus,kick(),ST[16]+k*.2,.5); add(mus,tone(m(41),.4,6),ST[16]+k*.2,.35)
        if k%4==2: add(mus,clap(),ST[16]+k*.2,.12)
    # effects
    def rev(t,g=1): add(sfx,slide(260,1400,.32),t-.2,.2*g); add(sfx,swoosh(.5),t-.2,.8*g); magic(t+.05,g)
    def oink(t,g=.3):
        for q in(0,.24):
            n=int(.17*SR); x=np.arange(n)/SR; w=np.tanh(3*np.sin(2*np.pi*np.cumsum(150+420*x)/SR)*(.6+.4*np.sign(np.sin(2*np.pi*38*x))))+np.convolve(rng.standard_normal(n),np.ones(8)/8,'same'); add(sfx,w*np.sin(np.pi*x/.17)**.6,t+q,g)
    def bounce(t,g=.16): x=np.arange(int(.35*SR))/SR; add(sfx,np.sin(2*np.pi*np.cumsum(170+260*x*2)/SR)*np.exp(-x*6)*np.minimum(1,x/.005),t,g*1.6); add(sfx,thud(90,.15),t,g*2)
    def beep(t0,t1): 
        t=t0
        while t<t1: add(sfx,tone(1050,.16,2,(1,0,.25))*.6,t,.09); t+=.36
    for i in range(1,17):
        if i!=13: add(sfx,swoosh(.3),ST[i]-.13,.25)
    for t in(.35,.8,1.25): add(sfx,clack(),t,.28); add(sfx,squeak and slide(500,640,.07),t,.12)
    for t in(1.1,1.95): add(sfx,swoosh(.22),t,.8)
    rev(Hh(1)); oink(Hh(1)+.3,.32)
    rev(Hh(2)); roar(Hh(2)+.35,.6,.2)
    rev(Hh(3)); stomp(Hh(3)+.95,.7); add(sfx,clack(),Hh(3)+.95,1); 
    for k in range(8): add(sfx,clack(),ST[4]+.15+k*.11,.14)
    ring_=Hh(4)-.1; magic(ring_,.6); beep(ring_+.05,ST[5]+.7); steps(ring_,.9,.25,.2)
    steps(ST[5],.7,.25,.2); add(sfx,thud(100,.3),ST[5]+.72,1.5); boing(ST[5]+.74,.2); add(sfx,swoosh(.6),ST[5]+.8,1.1); add(sfx,thud(65,.4),ST[5]+1.0,1.3)
    for i in range(14): ha(Hh(5)+.02+i*.11,[300,390,240,450,330,270,410][i%7],.085)
    magic(ST[6]+.03,1); conf_=[bounce(t) for t in np.arange(ST[6]+.1,E(7)-.1,.27)]
    beep(Hh(7)-.05,Hh(8)-.1); steps(Hh(7)-.1,D[l][7]-H[l][7],.25,.2); steps(ST[8],H[l][8],.25,.2)
    add(sfx,slide(900,260,.5),Hh(8)+.15,.14)
    stomp(Hh(9)-.08,1.9); add(sfx,swoosh(.9),Hh(9)-.45,1.4); roar(Hh(9)+.05,1.3,.35)
    grind(ST[10],D[l][10],.55); roar(ST[10]+.05,1.2,.25)
    for i in range(6): add(sfx,slide(900+i*60,1300,.18),ST[10]+.1+i*.2,.06)
    add(sfx,slide(300,900,.18),Hh(11)-.12,.2)
    grind(ST[12],D[l][12],.6); steps(ST[12],D[l][12],.4,.075); beep(ST[12]+.05,ST[13])
    h=Hh(13); stomp(h,2.2); add(sfx,clack(),h,1.6); add(sfx,thud(150,.2),h,1.4); add(sfx,swoosh(.7),h+.03,1.2)
    for k in range(6): add(sfx,thud(120+k*15,.12),h+.42+k*.05,.5)
    snore(ST[14]+.1,.6); add(sfx,pop(420),Hh(14)+.15,.4); add(sfx,pop(420),Hh(14)+.35,.35); add(sfx,slide(240,130,.8),Hh(14)+.4,.2)
    beep(ST[15],E(15)-.1); steps(ST[15],D[l][15],.3,.2); oink(ST[15]+.9,.14); magic(ST[15]+.02,.8)
    grind(ST[16]+.2,.9,.16); grind(ST[16]+1.4,.9,.16); add(sfx,slide(300,520,.25),Hh(16)-.3,.14); add(sfx,pop(700),Hh(16),.35)
    sp=SP[l]; v=rd(l+'.wav',sp); vo=np.zeros(N)
    for i,(sc,o,a,z) in enumerate(P[l]):
        x=v[int(a/sp*SR):int(z/sp*SR)].copy(); f=360; x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); add(vo,x,ST[sc]+o)
        e=ST[sc]+o+len(x)/SR; nx=ST[P[l][i+1][0]]+P[l][i+1][1] if i+1<len(P[l]) else TOT
        if nx-e<0: print('OVERLAP',l,i,round(nx-e,2))
    env=np.convolve(np.abs(vo),np.ones(9600)/9600,'same'); duck=1-.5*np.clip(env/.05,0,1)
    out=vo+mus*.42*duck+sfx*.42*(1-.25*np.clip(env/.05,0,1)); fo=int(.3*SR); out[-fo:]*=np.linspace(1,0,fo)
    print(l,'rms voice/mus/sfx',[round(float(np.sqrt((q**2).mean())),3) for q in(vo,mus*.42*duck,sfx*.42)])
    st=np.stack([out,out],1).astype(np.float32)
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',f'mix_{l}.wav'],input=st.tobytes())
