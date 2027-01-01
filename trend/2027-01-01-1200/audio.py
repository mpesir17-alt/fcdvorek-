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
def slurp(t,d,g=.5):
    n=int(d*SR); x=np.arange(n)/SR; w=np.convolve(rng.standard_normal(n),np.ones(14)/14,'same')*(.55+.45*np.sign(np.sin(2*np.pi*(18+14*x/d)*x))); add(sfx,w*np.minimum(1,x/.03)*np.minimum(1,(d-x)/.05),t,g*2.4); add(sfx,slide(260,820,d),t,.13*g)
def burp(t,g=.3):
    x=np.arange(int(.42*SR))/SR; f=105-45*x+16*np.sin(2*np.pi*31*x); add(sfx,np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*x/.42)**.5,t,g)
def squish(t,g=.5):
    n=int(.2*SR); x=np.arange(n)/SR; add(sfx,np.convolve(rng.standard_normal(n),np.ones(30)/30,'same')*np.exp(-x*16)*np.sin(2*np.pi*40*x),t,g*5); add(sfx,slide(380,150,.16),t,.3*g)
def portal(t,g=1): add(sfx,swoosh(.5),t-.22,1.0*g); add(sfx,slide(300,1500,.34),t-.26,.12*g); [add(sfx,bell(m(n),.6),t+.02+i*.04,.09*g) for i,n in enumerate((76,81,85,88,93))]
def splat(t,g=1): squish(t,g); add(sfx,boom(),t,.8*g); add(sfx,thud(85,.25),t,.9*g)
def deeper(t,d,up=0):
    for k in range(10): add(sfx,bell(m([62,65,69,74,77,81,86,89,93,98][k]+up),.5),t+d*k/10,.085)
    add(sfx,swoosh(d*.8),t+d*.25,.9)
def shutter(t): add(sfx,clack(),t,.9); add(sfx,shk(.05),t+.05,.3); add(sfx,clack(),t+.09,.7)
# own tune in D, 2027-01-01b
CH=[[38,62,66,69],[43,62,67,71],[40,64,67,71],[45,61,64,69]]
ME=[[78,None,81,None,86,85,81,None],[79,None,83,None,86,None,83,79],[76,79,83,None,88,None,86,83],[81,None,85,81,76,None,79,81]]
# new for the candle town (2027-01-01-1200)
def blow(t,d,g=1):
    n=int(d*SR); x=np.arange(n)/SR; w=np.convolve(rng.standard_normal(n),np.ones(16)/16,'same')*(.7+.3*np.sin(2*np.pi*11*x))+np.convolve(rng.standard_normal(n),np.ones(90)/90,'same')*2; e=np.minimum(1,x/.07)*np.minimum(1,(d-x)/.18); add(sfx,w*e,t,1.5*g); add(sfx,slide(300,210,d)*e,t,.05*g)
def puff(t,g=1): n=int(.3*SR); x=np.arange(n)/SR; add(sfx,np.convolve(rng.standard_normal(n),np.ones(8)/8,'same')*np.exp(-x*14),t,1.1*g); add(sfx,slide(500,160,.16),t,.16*g)
def light(t,k=0,g=1): add(sfx,pop(500+k*60),t,.25*g); add(sfx,bell(m(84+[0,4,7,12,11,16,19][k%7]),.6),t,.16*g); add(sfx,shk(.07),t,.3*g)
def freeze(t,g=1):
    for k in range(12): add(sfx,bell(m(96+rng.integers(0,14)),.25),t+k*.022,.07*g); add(sfx,clack(),t+k*.022,.16*g)
    add(sfx,thud(140,.15),t+.05,.8*g)
def fire(t,d,g=1):
    n=int(d*SR); x=np.arange(n)/SR; w=np.convolve(rng.standard_normal(n),np.ones(120)/120,'same'); add(sfx,w*np.minimum(1,x/.25)*np.minimum(1,(d-x)/.2),t,4*g)
    for k in range(int(d*22)): add(sfx,shk(.012),t+rng.uniform(0,d),.3*g)
def sbrass(ns,t,d,g=.13): [add(mus,brass(m(n),d),t,g) for n in ns]
# own tune in G, 2027-01-01-1200
CH=[[43,59,62,67],[40,59,64,67],[36,60,64,67],[38,57,62,66]]
ME=[[83,None,86,83,79,None,83,86],[88,None,86,83,79,None,76,None],[79,84,None,88,None,86,84,79],[81,None,86,None,90,88,86,81]]
for l in('cs','en'):
    ST=STL[l];Hh=lambda s:ST[s]+H[l][s];TOT=ST[-1];N=int(TOT*SR);mus=np.zeros(N);sfx=np.zeros(N)
    E=lambda s:ST[s+1]; d=D[l]
    tune(0,E(0)-.05,.18)
    for q_,up in((1,0),(2,2),(3,4)): tune(ST[q_],Hh(q_)-.2,.18,.5,up); tune(Hh(q_),E(q_)-.03,.18,1,up)
    for k in range(int((Hh(4)-ST[4])/.16)): add(mus,snare(),ST[4]+k*.16,.04+.025*k)
    tune(Hh(4),E(4)-.03,.145,1,5); tune(ST[5],E(5)-.05,.22,.55,-2)
    dark(ST[6]+.05,E(6)-.05,.27,.85)
    for k in range(int((Hh(7)-ST[7])/.1)): add(mus,snare(),ST[7]+k*.1,.03+.02*k)
    dark(Hh(7),E(7)-.05,.24,1.0)
    for q_ in(8,9,10):
        for k in range(int((Hh(q_)-ST[q_]-.05)/.14)): add(mus,mar(m([62,63][k%2]),.2),ST[q_]+k*.14,.22)
        sbrass([38,44,50],Hh(q_),.35,.22)
    for k in range(int(d[11]/.28)): add(mus,bell(m([79,83,86,91,86,83][k%6]),1.1),ST[11]+k*.28,.12); add(mus,tone(m(43 if k<4 else 40),.6,3),ST[11]+k*.28,.1)
    L4=[0]+X[l]+[d[12]]
    for k in range(3): dark(ST[12]+L4[k],ST[12]+L4[k+1]-.1,.19-.02*k,.7+.15*k)
    for i,n in enumerate((55,59,62,67,71,74,79)): add(mus,brass(m(n),.12 if i<6 else .8),ST[13]+.1+i*.06,.16)
    tune(ST[13]+.55,E(13)-.05,.14,1.2,0)
    tune(ST[14],Hh(14)-.05,.15,1.1,5)
    for k in range(int((d[14]-H[l][14]-.1)/.2)): add(mus,mar(m(84-k*2),.35),Hh(14)+k*.2,.24)
    for k in range(int(d[15]/.24)): add(mus,mar(m([79,None,83,79,86,None,83,None][k%8] or 67),.35),ST[15]+k*.24,.2)
    BL=E(16)-1.02
    tune(ST[16],Hh(16)-.05,.21,.7,0)
    for k in range(int((BL-Hh(16)-.05)/.25)): add(mus,bell(m([91,86,83,86][k%4]),.9),Hh(16)+k*.25,.1); add(mus,mar(m([55,59][k%2]),.4),Hh(16)+k*.25,.16)
    for k in range(int((Hh(17)-ST[17]-.1)/.24)): add(mus,mar(m([67,66][k%2]),.3),ST[17]+k*.24,.2)
    tune(Hh(17),E(17)-.03,.15,1,5); tune(ST[18],TOT,.18,.95)
    for i in range(1,19): add(sfx,swoosh(.3),ST[i]-.13,.26)
    # effects
    for k,q_ in enumerate((.16,.42,.68,.9)): add(sfx,slide(1300,500,.25),max(0,q_-.25),.07); add(sfx,thud(105,.22),q_,1.2); add(sfx,pop(380+k*60),q_,.25)
    c=ST[0]+H[l][0]-.05; squeak(c+.18,.1); add(sfx,slide(500,1400,.25),c+.2,.1); stomp(c+.54,.7); light(c+.62,0,1.2); light(c+1.1,2,1.2)
    for q_,n,w in((1,1,0),(2,3,.12),(3,7,.071)): [light(Hh(q_)-.03+k*w,k,1.1) for k in range(n)]
    boing(Hh(1)+.1,.12); rattle(ST[3],.25,.15); add(sfx,clack(),ST[3]+.03,.8)
    R0=(d[4]-H[l][4])*.68
    for k in range(34): light(Hh(4)+R0*k/34,k%7,.35)
    add(sfx,slide(250,1300,R0),Hh(4),.12); spark(Hh(4)+R0,.14); stomp(Hh(4)+R0,.6)
    for k in range(6): ha(ST[5]+.05+k*.16,[150,290,210,330,120,250][k],.15)
    for k in range(int(d[6]/.5)): stomp(ST[6]+.03+k*.5,1.0+.15*k)
    add(sfx,np.tanh(2*slide(95,70,.6)),ST[6]+.9,.25)
    te=H[l][7]; inhale(ST[7]+.02,te*.58,.6); blow(ST[7]+te*.62,d[7]-te*.62,1.1); [freeze(Hh(7)+.05+k*.11,.8) for k in range(5)]
    for q_,n,w in((8,1,0),(9,3,.1),(10,7,.045)):
        blow(ST[q_],H[l][q_]+.25,.45); [puff(Hh(q_)+k*w,.8) for k in range(n)]; freeze(Hh(q_)+.12,1.1)
    add(sfx,slide(700,1500,.35),Hh(10)+.4,.07); add(sfx,swoosh(.5),Hh(10)+.38,.8)
    fire(ST[11],d[11],.3)
    for k in range(3):
        a_=ST[12]+L4[k]-(.06 if k else 0); z_=ST[12]+L4[k+1]-.08
        if k==0: inhale(a_,.26,.5); a_+=.28
        blow(a_,z_-a_,[.9,.8,1.25][k])
    squeak(ST[12]+L4[1]+.2,.06)
    blow(ST[13],.35,.8); fire(ST[13]+.3,d[13]-.3,1.1); stomp(ST[13]+.55,1.3); add(sfx,slide(200,1100,.5),ST[13]+.3,.18); spark(ST[13]+.75,.14)
    for k in range(7): freeze(ST[14]+.15+k*.05,.3)
    for k in range(5): add(sfx,pop(420+k*80),ST[14]+.18+k*.05,.3); ha(ST[14]+.35+k*.1,[290,210,330,250,310][k],.08)
    add(sfx,slide(420,70,d[14]-H[l][14]-.55),Hh(14)+.5,.2)
    for k in range(20): add(sfx,pop(rng.uniform(500,1100)),Hh(14)+.3+rng.uniform(0,d[14]-H[l][14]-.4),.08)
    plop(ST[15]+.2,.8); add(sfx,thud(150,.2),ST[15]+.78,1.1); add(sfx,bell(m(74),.6),ST[15]+.78,.2); boing(ST[15]+.8,.2); squeak(ST[15]+1.15,.06)
    for k in range(3): squeak(ST[16]+.1+k*.3,.05)
    light(Hh(16),3,1.4); spark(Hh(16)+.05,.09)
    inhale(BL,.16,.3); blow(BL+.14,.3,.7); add(sfx,slide(400,1200,.24),BL+.2,.14); squish(BL+.44,.9); stomp(BL+.44,1.0); add(sfx,pop(260),BL+.47,.4); squish(BL+.75,.3)
    light(Hh(17),5,1.5); spark(Hh(17)+.05,.11); squeak(Hh(17)+.3,.06)
    for k in range(14): light(ST[18]+.1+k/9,k%7,.4)
    sp=SP[l]; v=rd(l+'.wav',sp); vo=np.zeros(N)
    for i,(sc,o,a,z) in enumerate(P[l]):
        x=v[int(a/sp*SR):int(z/sp*SR)].copy(); f=360; x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); add(vo,x,ST[sc]+o)
        e=ST[sc]+o+len(x)/SR; nx=ST[P[l][i+1][0]]+P[l][i+1][1] if i+1<len(P[l]) else TOT
        if nx-e<0: print('OVERLAP',l,i,round(nx-e,2))
    env=np.convolve(np.abs(vo),np.ones(9600)/9600,'same'); duck=1-.5*np.clip(env/.05,0,1)
    out=vo+mus*.42*duck+sfx*.42*(1-.5*np.clip(env/.05,0,1)); fo=int(.3*SR); out[-fo:]*=np.linspace(1,0,fo)
    print(l,'rms voice/mus/sfx',[round(float(np.sqrt((q**2).mean())),3) for q in(vo,mus*.42*duck,sfx*.42)])
    # keep the voice at least 7 dB above music + effects in every phrase
    bg=out-vo; gg=np.ones(N); rr=lambda q:float(np.sqrt((q**2).mean()))+1e-9; rep=[]
    for sc,o,a_,z_ in P[l]:
        i0,i1=int((ST[sc]+o)*SR),int((ST[sc]+o+(z_-a_)/sp)*SR); w=rr(vo[i0:i1])/rr(bg[i0:i1])/10**(7/20); gg[max(0,i0-1500):i1]=np.minimum(gg[max(0,i0-1500):i1],min(1,w))
    gg=np.convolve(np.pad(gg,1200,'edge'),np.ones(2400)/2400,'same')[1200:-1200]; out=vo+bg*gg
    print(l,'min dB',min(round(20*np.log10(rr(vo[int((ST[sc]+o)*SR):int((ST[sc]+o+(z_-a_)/sp)*SR)])/rr((bg*gg)[int((ST[sc]+o)*SR):int((ST[sc]+o+(z_-a_)/sp)*SR)])),1) for sc,o,a_,z_ in P[l]))
    st=np.stack([out,out],1).astype(np.float32)
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',f'mix_{l}.wav'],input=st.tobytes())
