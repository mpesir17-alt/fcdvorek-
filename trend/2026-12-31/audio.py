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
for l in('cs','en'):
    ST=STL[l];Hh=lambda s:ST[s]+H[l][s];TOT=ST[-1];N=int(TOT*SR);mus=np.zeros(N);sfx=np.zeros(N);cs=l=='cs'
    E=lambda s:ST[s+1]
    # music: cheerful verse, stops, ticking and dark for the yeti, music box for the feather, full tune at midnight
    tune(0,ST[1]-.05,.19)
    for a_,up in((1,0),(2,2),(3,4)):
        tune(ST[a_],Hh(a_)-.2,.19,.55,up); tune(Hh(a_),E(a_)-.03,.19,1,up)
    for k in range(int((Hh(4)-ST[4])/.2)): add(mus,mar(m(62+(k%2)*5),.3),ST[4]+k*.2,.14)
    tune(ST[5],E(5)-.03,.17,.8,-2)
    dark(Hh(6)+.1,ST[9]-.03,.25,.95); dark(ST[9],Hh(9)-.1,.22,.8); dark(ST[10],Hh(10)-.1,.22,.8); dark(ST[11],Hh(11)-.1,.22,.9); tune(Hh(11),E(11)-.05,.13,.7,3)
    for k in range(int((Hh(14)-ST[12])/.29)): add(mus,bell(m([74,79,83,79,76,79,84,79][k%8]),1.0),ST[12]+k*.29,.09); 
    for k in range(int((Hh(14)-ST[12])/1.16)): add(mus,tone(m([43,48][k%2]),1.4,1.6),ST[12]+k*1.16,.16)
    tune(ST[16]+D[l][16]*.42+.25,E(16)-.03,.19,.6,0)
    for i,n in enumerate((67,71,74,79,83,86)): add(mus,brass(m(n),.18 if i<5 else .9),ST[17]-.3+i*.06,.14)
    tune(ST[17]+.2,ST[18]-.03,.165,1.2,0)
    for k in range(int((Hh(18)-ST[18])/.3)): add(mus,mar(m([67,74,71,74][k%4]),.4),ST[18]+k*.3,.2)
    tune(ST[19],TOT,.18,.85)
    for i in range(1,20): add(sfx,swoosh(.3),ST[i]-.13,.28)
    dd=D[l][0]
    popbox(.08); popbox(dd*.34+.06); [popbox(dd*.62+.05+k*.09,.5) for k in range(5)]; boing(.12,.15)
    for q in(1,2,3): rattle(ST[q]+.05,H[l][q]-.15,.22); popbox(Hh(q))
    for k in range(5): add(sfx,brass(m(67+[0,4,7,12,12][k]),.16),Hh(1)+.08+k*.09,.14)
    spark(Hh(1)+.5,.09); whoof(Hh(2),D[l][2]-H[l][2],.6); add(sfx,slide(200,900,.9),Hh(2),.08)
    stomp(Hh(3)+.32,1.2); roar(Hh(3)+.5,D[l][3]-H[l][3]-.5,.8)
    add(sfx,np.tanh(2*slide(260,140,.35)),ST[4]+.12,.1); add(sfx,pop(700),Hh(4),.3); feather(Hh(4)+.1,.7)
    for k in range(5): ha(ST[5]+.02+k*.2,[150,290,210,330,120][k],.16)
    for k in range(int((Hh(6)-ST[6])/.3333)): add(sfx,clack(),ST[6]+k/3,.8); add(sfx,bell(1900 if k%2 else 1500,.1),ST[6]+k/3,.08)
    stomp(Hh(6),1.6); add(sfx,np.tanh(3*slide(700,180,.5)),Hh(6)+.03,.13); add(sfx,bell(140,1.2),Hh(6),.3)
    stomp(ST[7]+.05,.8); roar(ST[7]+.7,1.1,1.0); 
    for k in range(3): ha(ST[8]+.15+k*.55,95,.25)
    add(sfx,slide(500,1300,H[l][9]),ST[9],.1); add(sfx,bell(520,.8),Hh(9)-.05,.5); add(sfx,thud(120,.3),Hh(9)-.05,1.3); boing(Hh(9),.25)
    whoof(ST[10],H[l][10],.7); add(sfx,slide(300,1100,H[l][10]),ST[10],.09)
    for k in range(4): munch(Hh(10)-.03+k*.19) if False else (add(sfx,shk(.08),Hh(10)-.03+k*.17,.5),add(sfx,thud(180,.1),Hh(10)-.03+k*.17,.6))
    add(sfx,np.tanh(2*slide(130,85,.3)),E(10)-.35,.2)
    roar(ST[11]+.05,.55,.5); roar(Hh(11)-.32,.6,1.3); add(sfx,np.tanh(2*slide(400,900,.35)),Hh(11)+.05,.16); steps(Hh(11)+.1,D[l][11]-H[l][11]-.1,.5,.11)
    steps(ST[12],.6,.12,.25)
    n=int(.75*SR); x=np.arange(n)/SR; add(sfx,np.convolve(rng.standard_normal(n),np.ones(8)/8,'same')*np.sin(np.pi*x/.75)**1.2,ST[13]+.15,.55)
    feather(Hh(13)-.1,D[l][13]-H[l][13]+.1)
    for k in range(5): add(sfx,pop(500+k*40),Hh(14)+.12+k*.1,.12)
    inhale(Hh(14)+.3,D[l][14]-H[l][14]-.3); sneeze(Hh(15)-.02)
    c=ST[16]+D[l][16]*.42; add(sfx,slide(1500,350,c-ST[16]),ST[16],.16); add(sfx,swoosh(.8),ST[16],.6); add(sfx,thud(60,.5),c+.24,1.6); add(sfx,swoosh(.5),c+.2,.7); boing(c+.27,.3); [add(sfx,bell(m(96+k%3*2),.3),c+.4+k*.12,.06) for k in range(6)]
    bong(ST[17]-.02,1.1); bong(ST[17]+1.05,.8)
    for a_ in(0,.25,.55,.8,1.05,1.35,1.6): firew(ST[17]+a_+.08,.55)
    for q in(.45,1.35,2.35): 
        if q<D[l][18]-.2: firew(ST[18]+q,.22)
    rattle(Hh(18)-.5,1.0,.32); add(sfx,np.tanh(2*slide(320,520,.3)),Hh(18)+.05,.14); [add(sfx,shk(.05),Hh(18)+.5+k*.13,.22) for k in range(4)]
    rattle(ST[19]+.1,.5,.14); firew(ST[19]+.35,.25); firew(ST[19]+.85,.25); spark(TOT-.55,.09)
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
