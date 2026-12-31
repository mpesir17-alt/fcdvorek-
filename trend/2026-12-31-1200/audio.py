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
# bouncy marimba tune in F (own, 2027-01): one bar per chord, 8 eighths
CH=[[36,64,67,72],[41,65,69,72],[45,64,69,72],[43,62,67,71]]
ME=[[79,None,76,79,None,84,None,83],[81,None,77,None,81,84,81,None],[76,79,None,81,None,84,83,None],[79,None,74,79,83,None,86,83]]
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

def feather(t0,d,up=1):
    ns=[74,79,81,83,86,88,91,93,95,98]; 
    if not up: ns=ns[::-1]
    for i,n in enumerate(ns): add(sfx,bell(m(n),.8),t0+d*i/len(ns),.09)
def firew(t,g=1): 
    add(sfx,slide(500,1500,.33),t-.35,.05*g); add(sfx,boom(),t,1.3*g); add(sfx,thud(70,.4),t,.8*g)
    for k in range(14): add(sfx,shk(.03),t+.12+rng.uniform(0,.55),.12*g)
def bong(t,g=1):
    x=np.arange(int(2.2*SR))/SR; add(sfx,sum(np.sin(2*np.pi*f*x)*w*np.exp(-x*q) for f,w,q in((196,1,1.6),(392,.6,2.2),(470,.45,2.6),(588,.35,3),(980,.2,5)))*np.minimum(1,x/.003),t,.2*g)
def popbox(t,g=1): add(sfx,pop(330),t-.03,.5*g); add(sfx,boom(),t,.7*g); add(sfx,clack(),t,.5*g); [add(sfx,bell(m(n),.5),t+.04+i*.04,.09*g) for i,n in enumerate((79,83,86,91))]
def rattle(t,d,g=.3):
    for k in range(int(d/.075)): add(sfx,thud(150+(k%3)*40,.06),t+k*.075,g); add(sfx,clack(),t+k*.075,.06)
def inhale(t,d,g=.6):
    n=int(d*SR); x=np.arange(n)/SR; w=np.diff(np.convolve(rng.standard_normal(n+1),np.ones(9)/9,'same')); w2=np.convolve(rng.standard_normal(n),np.ones(20)/20,'same'); add(sfx,(w+w2)*(x/d)**1.6,t,g*1.5)
    for k in range(3): add(sfx,np.tanh(2*slide(170+k*50,240+k*70,.22)),t+d*k/3,.12+.03*k)
def sneeze(t):
    n=int(1.0*SR); x=np.arange(n)/SR; w=np.convolve(rng.standard_normal(n),np.ones(6)/6,'same'); add(sfx,w*np.exp(-x*3.2)*np.minimum(1,x/.005),t,1.5); add(sfx,boom(),t,2.2); add(sfx,thud(46,.7),t,1.8); f=230*np.exp(-x*2)+60; add(sfx,np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-x*5),t,.3)

def peg(t,k,g=.16): add(sfx,bell(m([84,88,91,86,93,89,96,91,98][k%9]),.35),t,g); add(sfx,clack(),t,.35)
def roll(t,d,g0=.2,g1=.8):
    n=int(d*SR); x=np.arange(n)/SR; w=np.convolve(rng.standard_normal(n),np.ones(200)/200,'same')*(.6+.4*np.sin(2*np.pi*5.5*x))*np.linspace(g0,g1,n)*np.minimum(1,(d-x)/.06); add(sfx,w,t,9)
    for k in range(int(d/.2)): add(sfx,thud(52,.22),t+k*.2,mix(g0,g1,k*.2/d)*.7)
mix=lambda a,b,u:a+(b-a)*u
def trumpet(t,g=.22):
    for a,z,d,o in((330,520,.22,0),(520,640,.45,.2)):
        x=np.arange(int(d*SR))/SR; f=a+(z-a)*x/d+14*np.sin(2*np.pi*24*x); add(sfx,np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*np.minimum(1,x/d))**.4,t+o,g)
def plop(t,g=1): add(sfx,slide(700,130,.32),t,.5*g); add(sfx,slide(160,620,.16),t+.34,.5*g); add(sfx,pop(300),t+.5,.4*g)
def drops(t0,d,n=8,p0=.0,p1=1.):
    for k in range(1,n+1):
        p=k/n
        if p0<p<=p1: peg(t0+(p-p0)/(p1-p0)*d,k)
for l in('cs','en'):
    ST=STL[l];Hh=lambda s:ST[s]+H[l][s];TOT=ST[-1];N=int(TOT*SR);mus=np.zeros(N);sfx=np.zeros(N);cs=l=='cs'
    E=lambda s:ST[s+1]; d=D[l]
    # music
    tune(0,E(0)-.05,.185)
    for a_,up in((1,0),(2,2),(3,4)): tune(ST[a_],Hh(a_)-.2,.185,.5,up); tune(Hh(a_),E(a_)-.03,.185,1,up)
    for k in range(int((Hh(4)-ST[4])/.2)): add(mus,mar(m(60+(k%2)*7),.3),ST[4]+k*.2,.16)
    tune(ST[5],Hh(5)-.05,.24,.5,-3); tune(Hh(5),E(5)-.03,.17,.8,0)
    dark(ST[6]+.05,E(6)-.05,.3,.75); dark(ST[7]+.35,E(8)-.03,.24,.95)
    for q in(9,10): dark(ST[q],Hh(q)-.08,.2,.8)
    dark(ST[11],Hh(11)-.05,.2,.8); tune(Hh(11),E(11)-.05,.13,.7,3)
    for k in range(int((E(13)-ST[12]-.2)/.29)): add(mus,bell(m([72,76,79,84,81,79,76,79][k%8]),1.0),ST[12]+k*.29,.1)
    for k in range(int((E(13)-ST[12])/1.16)): add(mus,tone(m([45,41][k%2]),1.4,1.6),ST[12]+k*1.16,.16)
    for i,n in enumerate((60,64,67,72,76,79)): add(mus,brass(m(n+12),.14 if i<5 else .7),Hh(14)-.05+i*.055,.13)
    tune(ST[15],E(15)-.03,.16,1.15,0)
    for k in range(int((Hh(16)-ST[16])/.25)): add(mus,mar(m([72,76,79,76][k%4]),.4),ST[16]+k*.25,.2)
    tune(Hh(16),E(16)-.03,.19,.9,0)
    for k in range(int((Hh(17)-ST[17]-.05)/.24)): add(mus,mar(m([69,72,76,72][k%4]-12),.3),ST[17]+k*.24,.22)
    tune(Hh(17)+.05,E(17)-.03,.165,1.0,5); tune(ST[18],TOT,.185,.85)
    for i in range(1,19): add(sfx,swoosh(.3),ST[i]-.13,.26)
    # effects
    c=d[0]*.56; drops(0.02,c,8,.05,.67); drops(ST[0]+c,d[0]-c-.06,8,.62,1.); spark(E(0)-.2,.1)
    for q in(1,2,3,4):
        drops(ST[q],H[l][q]-.2,8,.1,1.); add(sfx,slide(1500,500,.24),Hh(q)-.24,.09)
        if q<4: stomp(Hh(q)+.03,.9); boing(Hh(q)+.08,.12); [add(sfx,bell(m(n),.5),Hh(q)+.1+i*.05,.09) for i,n in enumerate((84,88,91,96))]
    trumpet(Hh(3)+.32); add(sfx,thud(80,.4),Hh(4),1.2); add(sfx,np.tanh(2*slide(260,130,.5)),Hh(4)+.25,.12); pops(Hh(4)+.02,3)
    for k in range(6): ha(Hh(5)+.0+k*.16,[150,290,210,330,120,250][k],.15)
    for k in range(int(d[6]/.604)+1):
        t=ST[6]+k*.604+.1
        if t<E(6)-.1: stomp(t,1.0+.15*k)
    add(sfx,slide(1400,300,.32),ST[7],.14); stomp(ST[7]+.32,2.0); boing(ST[7]+.4,.25)
    roll(ST[8],d[8],.35,1.0); steps(ST[8]+.05,d[8]-.1,.3,.09)
    for q in(9,10): add(sfx,slide(1200,250,.36),Hh(q)-.38,.13); stomp(Hh(q),1.7); add(sfx,np.tanh(2*slide(420,70,.3)),Hh(q)+.02,.25); roll(Hh(q)+.25,max(.2,E(q)-Hh(q)-.25),.5,.3)
    for k in range(6): add(sfx,pop(400+k*70),Hh(10)+.12+k*.07,.14)
    steps(ST[11]+.05,H[l][11]-.2,.4,.2); roll(ST[11],d[11],.3,.7); trumpet(Hh(11),.26); steps(Hh(11)+.12,d[11]-H[l][11]-.15,.6,.1)
    roll(ST[12],d[12],.12,.25); spark(ST[12]+.35,.1); roll(ST[13],d[13]-.05,.25,1.0); add(sfx,thud(90,.3),ST[13]+.6,1.2); pops(ST[13]+.62,3)
    for k in range(int((d[13]-H[l][13])/.24)): add(sfx,thud(62,.14),Hh(13)+k*.24,.9); 
    boing(ST[14]+.04,.35); plop(ST[14]+.16,1.2); stomp(ST[14]+.62,.7)
    add(sfx,slide(300,1200,.16),Hh(14)-.1,.2); add(sfx,bell(m(96),1.2),Hh(14)+.05,.2); spark(Hh(14)+.12,.12); [add(sfx,shk(.04),Hh(14)+.2+rng.uniform(0,.5),.15) for _ in range(14)]
    k=0
    while k/1.55<d[15]-.1: stomp(ST[15]+k/1.55,1.2); k+=1
    for k in range(3): ha(ST[15]+.1+k*.5,95,.2)
    firew(Hh(15)+.05,.6); firew(Hh(15)+.35,.5)
    for i,n in enumerate((79,84,88,91)): add(sfx,bell(m(n),.8),Hh(16)+i*.07,.12)
    for q in range(3): squeak(ST[17]+.15+q*.35,.05)
    add(sfx,slide(200,900,.3),Hh(17)-.28,.14); stomp(Hh(17),1.5); plop(Hh(17)-.02,.7); [quack(Hh(17)+.15+k*.2,.1) for k in range(3)]; boing(Hh(17)+.62,.3)
    drops(ST[18],d[18]-.15,8,.1,1.); spark(TOT-.35,.09)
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
