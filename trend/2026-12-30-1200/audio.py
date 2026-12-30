import numpy as np, wave, subprocess
from timing import *
SR=48000; rng=np.random.default_rng(5); mus=sfx=None
def add(b,x,t,g=1):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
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
CH=[[43,59,62,67],[40,59,64,67],[36,60,64,67],[38,60,62,66]]
ME=[[74,79,None,83,None,79,81,None],[76,None,79,None,83,81,None,79],[84,None,83,79,None,76,79,None],[78,None,81,84,None,81,78,74]]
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
    def ding(t,g=1):
        for i,n in enumerate((79,86,91)): add(sfx,bell(m(n),.7),t+i*.05,.17*g)
        n=int(.22*SR); x=np.arange(n)/SR; add(sfx,np.sign(np.sin(2*np.pi*98*x))*(np.sin(2*np.pi*23*x)>0)*np.exp(-x*9),t,.07*g); add(sfx,clack(),t,.5*g); add(sfx,swoosh(.3),t-.2,.4*g)
    def munch(t):
        add(sfx,shk(.07),t,.35); add(sfx,shk(.06),t+.09,.28); add(sfx,thud(210,.08),t,.4)
    def dial(t):
        for i,(p,q) in enumerate(((697,1209),(770,1336),(852,1477))): x=np.arange(int(.07*SR))/SR; add(sfx,(np.sin(2*np.pi*p*x)+np.sin(2*np.pi*q*x))*np.sin(np.pi*x/.07)**.5,t+i*.09,.07)
    def sad(t0,ns,e,g=.12):
        for k,n in enumerate(ns): add(mus,bell(m(n),1.4),t0+k*e,g); add(mus,tone(m(n-24),e*1.5,3),t0+k*e,g*.8)
    # music: silly verse with a stop before each sign, dark for the monster, soft for the friend, full tune for the ride
    tune(0,ST[1]-.05,.2)
    for a,b_,up in((1,2,0),(3,4,0),(5,6,2)):
        tune(ST[a],Hh(b_)-.32,.2,.62,up); add(mus,brass(m(50),.16),Hh(b_)-.3,.13); add(mus,brass(m(49),.24),Hh(b_)-.14,.13)
        tune(Hh(b_)+.12,E(b_)-.03,.2,.95,up)
    tune(ST[7],E(7)-.05,.17,.95,0)
    dark(ST[8]+.9,Hh(9)-.3,.2,.6); dark(Hh(9)+.12,ST[11]-.02,.24,1.05)
    for k in range(int((ST[13]-ST[11])/.3)): add(mus,mar(m([55,62,58,61][k%4]),.4),ST[11]+k*.3,.22)
    for k in range(int((Hh(14)-ST[13]-.1)/.24)): add(mus,brass(m(43+k//3),.2),ST[13]+k*.24,.07); add(mus,mar(m(62+k),.3),ST[13]+k*.24,.1)
    sad(Hh(14)+.05,(83,79,86,83,79,74,79),.27,.12)
    for i,n in enumerate((67,71,74,79,83)): add(mus,brass(m(n),.2 if i<4 else .8),Hh(15)-.05+i*.07,.13); 
    tune(Hh(15)+.35,ST[16],.2,.8)
    tune(ST[16],ST[18]-.03,.165,1.15,0); tune(ST[18],TOT,.2,.8)
    # effects
    for i in range(1,19): add(sfx,swoosh(.3),ST[i]-.13,.28)
    dd=D[l][0]/3
    ding(.04,.8); ding(dd-.02,.7); ding(2*dd-.02,.7); steps(.1,dd,.16,.22); steps(dd,dd,.16,.12); snore(2*dd+.1,.35)
    dial(ST[1]+.02); squeak(ST[2]+.05,.08)
    for s in(2,4,6): ding(Hh(s)-.12,1.15)
    for k in range(int((E(2)-Hh(2)-.35)/.07)): add(sfx,bell(2100+300*(k%2),.1),Hh(2)+.4+k*.07,.028)
    for k in range(3): add(sfx,pop(240),Hh(4)+.1+k*.22,.18)
    n=int(.7*SR); x=np.arange(n)/SR; add(sfx,(np.diff(rng.standard_normal(n+1))*.5+np.sin(2*np.pi*2300*x)*.25)*np.sin(np.pi*x/.7),Hh(4)+.25,.13); stomp(Hh(4)-.02,.5)
    for k in range(int((E(6)-Hh(6))/.38)): munch(Hh(6)+.25+k*.38)
    for k in range(6): add(sfx,shk(.05),ST[5]+.1+k*.22,.12)
    for k in range(4): ha(ST[7]+.05+k*.33,[190,150,240,170][k],.12); ding(ST[7]+.02+k*.12,.35)
    for q in(.05,.5,.95,1.4):
        if q<D[l][8]-.05: stomp(ST[8]+q,1.0+q*.4); grind(ST[8]+q,.4,.25)
    add(sfx,slide(1400,180,H[l][9]+.05),ST[9],.2); stomp(Hh(9),2.2); splash(Hh(9)) if False else None; grind(Hh(9),.8,.5)
    for k in range(22): add(sfx,thud(rng.uniform(90,240),.12),Hh(9)+.15+rng.uniform(0,.6),rng.uniform(.15,.4))
    roar(ST[10]+.05,D[l][10]-.35,1.0); whoof(ST[10]+.1,D[l][10]-.3,.5); steps(ST[10]+.2,D[l][10]-.3,.28,.09)
    for k,f_ in enumerate((520,640,460)): add(sfx,slide(f_*1.2,f_*1.7,.5)*(1+.0),ST[10]+.3+k*.17,.07)
    whoof(ST[11],.9,.18); steps(Hh(11)-.3,1.1,.22,.24)
    # whistling Honza
    for k,n in enumerate((79,83,86,83)): add(sfx,slide(m(n)*.98,m(n),.14),Hh(11)-.25+k*.16,.06)
    ding(ST[12]+.12,.9); add(sfx,clack(),ST[12]+.35,.4); add(sfx,clack(),ST[12]+.6,.4)
    add(sfx,np.tanh(2*slide(150,260,.4)),ST[12]+D[l][12]-.45,.16)
    add(sfx,slide(300,900,.35),ST[13]+.05,.12)
    ding(Hh(14)-.12,1.3); add(sfx,np.tanh(2*slide(330,210,.8)),Hh(14)+.75,.14); add(sfx,np.tanh(2*slide(300,190,.6)),Hh(14)+1.5,.1)
    add(sfx,slide(300,900,.3),ST[15]+.02,.14); add(sfx,thud(80,.3),Hh(15),1.4); boing(Hh(15)+.03,.35); spark(Hh(15)+.1,.13); spark(Hh(15)+.4,.09)
    add(sfx,np.tanh(2.2*slide(190,330,.55)),Hh(15)+.25,.2)
    dial(ST[16]+.02)
    for k in range(int((ST[18]-ST[16])/.2417)): stomp(ST[16]+k*.2417,.42)
    ding(Hh(17)-.12,1.3); magic(Hh(17)+.05,.7); ha(Hh(17)+.35,130,.2); ha(Hh(17)+.4,300,.1)
    ding(ST[18]+.02,.7); magic(ST[18]+D[l][18]-.6,.5)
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
