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
CH=[[41,60,65,69],[38,57,62,65],[46,58,62,65],[48,60,64,67]]
ME=[[77,None,81,77,None,84,None,81],[74,None,77,74,None,81,79,77],[70,74,77,None,82,None,81,77],[79,None,76,79,None,84,82,79]]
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
    tune(0,ST[3],.21); tune(ST[3],Hh(4)-1.0 if True else 0,.21,.8,0)
    for k in range(12): add(mus,snare(),Hh(4)-.95+k*.075,.05+.012*k)
    add(mus,brass(m(53),.22),Hh(4)+.42,.18); add(mus,brass(m(52),.35),Hh(4)+.66,.18)
    tune(ST[5],E(5)-.1,.21,.75)
    dark(ST[6]+.05,ST[8],.28,1); dark(ST[8],ST[10],.25,1.05); dark(ST[10],ST[11],.36,.5); dark(ST[11],Hh(11)-.05,.18,1)
    # pizzicato sneaking while the duck tickles
    for k in range(int((D[l][12])/.14)): add(mus,mar(m([65,72,68,75,66,73,69,76][k%8]+k//4),.25),ST[12]+k*.14,.16)
    tune(ST[13],ST[15]-.03,.18,1.15,0)
    for k,(a,b_,c_) in enumerate(((60,65,69),(58,62,67),(57,60,65),(55,60,64),(57,60,65),(58,62,65))):
        for n in(a,b_,c_): add(mus,bell(m(n+12),1.3),ST[15]+.35+k*.6 if ST[15]+.35+k*.6<ST[16] else 1e6,.08)
    for k in range(int(H[l][16]/.3)): add(mus,bell(m([72,76,79,76][k%4]),.7),ST[16]+k*.3,.1)
    for i,n in enumerate((65,69,72,77)): add(mus,brass(m(n),.16 if i<3 else .5),Hh(16)+.05+i*.1,.15)
    for k in range(9): add(mus,bell(m([77,72,69,72,76,72,67,72][k%8]),.8),ST[17]+k*.22,.09 if ST[17]+k*.22<Hh(17) else 0)
    for k in range(5): add(mus,brass(m(38+k%2),.3),ST[17]+.5+k*.3 if ST[17]+.5+k*.3<ST[18]-.2 else 1e6,.13)
    tune(ST[18]+.03,TOT,.21,.8)
    # effects
    def app(t,g=1): add(sfx,slide(260,1300,.28),t-.12,.2*g); add(sfx,swoosh(.4),t-.15,.6*g); magic(t,g)
    def gulp(t): add(sfx,slide(420,90,.2),t,.55); add(sfx,thud(70,.3),t+.05,1.3); add(sfx,boom(),t+.05,.7); add(sfx,pop(260),t+.2,.3)
    def suckn(t,d,g=.5):
        n=int(d*SR); x=np.arange(n)/SR; add(sfx,np.convolve(rng.standard_normal(n),np.ones(10)/10,'same')*(x/d)**1.6,t,g*1.6); add(sfx,slide(220,1100,d),t,.14)
    for i in range(1,19):
        if i not in(13,): add(sfx,swoosh(.3),ST[i]-.13,.28)
    magic(.03,.9)
    for t in(.45,.85): app(t,.6)
    app(Hh(1)-.18); roar(Hh(1)-.05,.75,.42)
    app(Hh(2)-.3,.8); add(sfx,slide(300,900,.5),Hh(2)-.42,.12); splash(Hh(2)-.1) if False else None; whoof(Hh(2)-.42,.7,.4)
    app(Hh(3)-.25); stomp(Hh(3)-.2,1.3)
    x=np.arange(int(.7*SR))/SR; f=430+260*np.sin(np.pi*x/.7); add(sfx,np.tanh(2.5*sum(np.sin(2*np.pi*k*np.cumsum(f)/SR)/k for k in(1,2,3)))*np.sin(np.pi*x/.7)**.5,Hh(3)+.05,.12)
    add(sfx,slide(120,900,.95),Hh(4)-1.0,.18); add(sfx,pop(700),Hh(4),.5); quack(Hh(4)+.33,.26)
    for i,(q,f_) in enumerate(((.05,300),(.18,390),(.33,240),(.5,450),(.72,330),(.9,270),(1.1,410))): ha(ST[5]+q,f_,.1)
    quack(ST[5]+1.2,.08)
    for k in range(3): stomp(ST[6]+.15+k*(H[l][6]-.05)/3,.6+.2*k)
    stomp(Hh(6)+.12,1.6); roar(Hh(6)+.1,.7,.4)
    suckn(ST[7]+.05,1.4,.4); steps(ST[7],1.4,.3,.1); roar(ST[7]+.2,1.1,.3)
    for h in(Hh(8),ST[8]+H[l][80]): suckn(h-.62,.62,.5); gulp(h)
    G0=ST[9]+min(H[l][9]+.55,D[l][9]-.55); suckn(ST[9]+.1,G0-ST[9]-.1,.6); gulp(G0); stomp(G0+.03,1.2); add(sfx,np.tanh(3*slide(95,70,.45)),G0+.42,.2)
    quack(ST[10]+.5,.1); 
    for k in range(3): add(sfx,thud(60,.2),ST[10]+k*.45,.9); add(sfx,thud(55,.2),ST[10]+k*.45+.13,.6)
    suckn(Hh(11)-.45,.45,.5); gulp(Hh(11)+.05)
    for k in range(4): quack(ST[12]+.12+k*.38,.15)
    for k in range(7): add(sfx,slide(300+k*45,420+k*60,.09),ST[12]+.3+k*.19 if ST[12]+.3+k*.19<ST[13] else 1e6,.12)
    for k,q in enumerate(np.arange(0,D[l][13]+D[l][14]-.7,.68)): ha(ST[13]+.02+q,120 if k%2 else 135,.3); ha(ST[13]+.05+q,240,.1)
    stomp(ST[14]+.02,1.2); app(ST[14]+.03,1)
    for q in(.16,.34,.55): app(ST[14]+q,.5)
    quack(ST[14]+.95,.2)
    add(sfx,boom(),ST[15]+.05,1.4); add(sfx,slide(700,120,.6),ST[15],.14)
    for k in range(30): add(sfx,thud(rng.uniform(90,240),.12),ST[15]+.1+rng.uniform(0,.75),rng.uniform(.15,.4))
    add(sfx,slide(500,800,.2),Hh(16)-.3,.1); add(sfx,pop(420),Hh(16),.6); quack(Hh(16)+.12,.16); magic(Hh(16)+.05,1)
    grind(ST[17]+.4,1.4,.3); add(sfx,slide(90,330,1.3),ST[17]+.45,.16)
    for q in(0,.1,.17): add(sfx,clack(),Hh(17)+.08+q,.7); add(sfx,thud(200,.1),Hh(17)+.08+q,.6)
    add(sfx,pop(300),Hh(17)+.24,.4); add(sfx,pop(380),Hh(17)+.62,.3)
    for k in range(int(D[l][18]/.3)): add(sfx,swoosh(.16),ST[18]+k*.3-.06,.35); add(sfx,pop(420+60*(k%6)),ST[18]+k*.3,.2)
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
