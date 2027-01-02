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
# new for the beat town (2027-01-02)
def bok(t,g=.2,f=1,long=0):
    for o,d,a,z in((0,.07,430,520),(.11,.07,430,540),(.23,.3 if long else .16,520,820)):
        x=np.arange(int(d*SR))/SR; fr=(a+(z-a)*np.sin(np.pi*np.minimum(1,x/d*.8)))*f; p=2*np.pi*np.cumsum(fr)/SR; add(sfx,np.tanh(2.2*(np.sin(p)+.6*np.sin(2*p)+.35*np.sin(3*p)))*np.sin(np.pi*x/d)**.6,t+o,g)
def puffc(t,g=1): add(sfx,pop(300),t,.5*g); add(sfx,swoosh(.35),t-.05,1.0*g); add(sfx,boom(),t,.55*g); bok(t+.1,.17*g)
def hit(t,k=0,g=1): add(sfx,mar(m(72+[0,4,7,12][k%4]),.5),t,.6*g); add(sfx,bell(m(84+[0,4,7,12][k%4]),.6),t,.2*g); add(sfx,clap(),t,.7*g); add(mus,kick(),t,.9*g)
def buzz(t,g=1):
    x=np.arange(int(.3*SR))/SR; add(sfx,np.tanh(4*np.sin(2*np.pi*118*x))*np.exp(-x*6)*np.minimum(1,x/.004),t,.2*g); add(sfx,slide(330,150,.28),t,.14*g)
def tom(t,f=90,g=1): add(sfx,thud(f,.28),t,.9*g); add(sfx,thud(f*2.1,.1),t,.35*g)
# new for the age town (2027-01-02-1200)
def ticks(t0,t1,n=12,up=1):
    for k in range(n):
        q=1-(1-k/n)**.6; t=t0+(t1-t0)*q; add(sfx,clack(),t,.4); add(sfx,bell(m((72 if up>0 else 92)+up*k*1.6),.18),t,.1)
def change(t,g=1): puff(t-.02,.8*g); add(sfx,boom(),t,.7*g); [add(sfx,bell(m(n),.6),t+.03+i*.045,.13*g) for i,n in enumerate((74,78,81,86,90))]
def suck(t,g=1):
    for k in range(2): squeak(t+k*.17,.07*g); add(sfx,pop(260),t+k*.17+.05,.2*g)
def waa(t,d,f=330,g=.3):
    x=np.arange(int(d*SR))/SR; fr=f*(1+.28*np.sin(np.pi*np.minimum(1,x/d))**.7+.025*np.sin(2*np.pi*13*x)); p=2*np.pi*np.cumsum(fr)/SR
    w=sum(np.sin(k*p)*a for k,a in((1,.5),(2,.9),(3,1),(4,.55),(5,.3),(6,.15))); add(sfx,np.tanh(w*.9)*np.minimum(1,x/.05)*np.minimum(1,(d-x)/.14),t,g)
def water(t,d,g=1):
    n=int(d*SR); x=np.arange(n)/SR; w=np.convolve(rng.standard_normal(n),np.ones(12)/12,'same')*(.6+.4*np.sin(2*np.pi*1.7*x)); add(sfx,w*np.minimum(1,x/.3)*np.minimum(1,(d-x)/.2),t,.32*g)
    for k in range(int(d*9)): add(sfx,pop(rng.uniform(300,800)),t+rng.uniform(0,d),.05*g)
def shaker(t,d,g=.6):
    for k in range(int(d/.13)): add(sfx,shk(.07),t+k*.13,g); add(sfx,clack(),t+k*.13,.1)
# own tune in B flat, 2027-01-02-1200
CH=[[46,62,65,70],[43,62,65,70],[39,63,67,70],[41,60,65,69]]
ME=[[82,None,77,82,None,86,84,82],[79,None,82,None,86,None,84,79],[87,None,84,None,82,79,None,82],[81,84,None,81,None,77,79,81]]
LUL=[82,None,86,None,89,None,86,None,87,None,84,None,82,None,None,None]
for l in('cs','en'):
    ST=STL[l];TOT=ST[-1];N=int(TOT*SR);mus=np.zeros(N);sfx=np.zeros(N);h=H[l];d=D[l]
    E=lambda s:ST[s+1]; Hh=lambda s,i=0:ST[s]+h[s][i]
    tune(0.04,Hh(0,1)-.1,.18,1); tune(Hh(0,1)-.05,E(3)-.03,.172,1,0); tune(ST[4],E(4)-.05,.165,.9,2)
    for k in range(int(d[5]/.22)): add(mus,mar(m([65,64][k%2]),.3),ST[5]+k*.22,.24)
    tune(ST[6],E(6)-.05,.2,.7,-3)
    dark(ST[7]+.02,E(7)-.02,.24,1); dark(ST[8],E(8)-.02,.2,1.1)
    for k in range(int((Hh(9)-ST[9])/.07)): add(mus,snare(),ST[9]+k*.07,.04+.014*k)
    for k in range(int((d[10]-.3)/.3)): add(mus,mar(m([70,69,68,67,66,65][k%6]),.5),ST[10]+.3+k*.3,.28)
    dark(ST[11],E(13)-.02,.19,.62)
    for k in range(int(h[14][0]/.3)): add(mus,mar(m([58,57][k%2]),.3),ST[14]+k*.3,.3)
    land=Hh(14)+1.23
    for k in range(int(1.15/.06)): add(mus,snare(),Hh(14)+.05+k*.06,.03+.014*k)
    k=0
    while land+.1+k*.2<Hh(16)-.1:
        n=LUL[k%16]; t=land+.1+k*.2; (n and add(mus,bell(m(n),1.1),t,.3)); (k%8==0 and add(mus,tone(m([46,51][k//8%2]),1.4,2.5),t,.3)); k+=1
    for k in range(int((Hh(16,1)-Hh(16))/.05)): add(mus,snare(),Hh(16)+k*.05,.03+.012*k)
    t=Hh(16,1); sbrass((58,62,65,70,74),t,.5,.2); sbrass((63,67,70,75),t+.5,.16,.16); sbrass((65,69,72,77),t+.68,.4,.18)
    tune(ST[17],TOT,.165,1.05,2)
    for i in range(1,18): add(sfx,swoosh(.3),ST[i]-.13,.22)
    for k in range(5): peg(ST[0]+.1+k*.13,k,.12)
    c=Hh(0,1)-.12; r2=min(.95,ST[1]-c-.45); ticks(c+.12,c+r2,10,-1); change(c+r2)
    for s in(1,2,3): ticks(ST[s]+.06,Hh(s)-.02,9,1 if s==3 else -1); change(Hh(s)-.02)
    waa(Hh(1)+.35,.3,420,.06); boing(Hh(2)+.2,.12); [knock(Hh(3)+.3+k*.35) for k in range(2)]
    ticks(ST[4]+.1,E(4)-.25,24,1); [puff(ST[4]+h[4][0]*.28+i*(d[4]-.5)/4.4,.5) for i in range(4)]; buzz(E(4)-.22,.9)
    [suck(ST[5]+.05+k*.48,1) for k in range(3)]
    for k in range(7): ha(ST[6]+.05+k*.2,[290,210,330,250,390][k%5],.085)
    for k in range(5): t=ST[7]+.05+k*.42; (t<E(7)-.1 and stomp(t,1.05))
    roar(ST[8]+.05,d[8]-.1,.5)
    ticks(ST[9]+.08,Hh(9),18,-1); change(Hh(9),1.1)
    t=ST[10]+.1; change(t,1.3); stomp(t+.05,1); add(sfx,slide(300,1100,.35),t+.25,.12); spark(t+.5,.08)
    t=ST[11]+.15; k=0
    while t<Hh(14)+1.1:
        waa(t,.62,[330,350,320][k%3],.15 if k else .24); t+=.72; k+=1
    splash(ST[11]+.45); water(ST[11]+.3,land-ST[11]-.3,1)
    shaker(ST[12]+.05,d[12]-.25,.55); buzz(Hh(12),.9); [squeak(ST[13]+.1+k*.3,.14) for k in range(3)]; buzz(Hh(13),.9)
    add(sfx,pop(420),Hh(14)-.12,.5); add(sfx,slide(400,1500,1.05),Hh(14)+.15,.13); [add(sfx,swoosh(.22),Hh(14)+.15+k*.25,.5) for k in range(4)]; plop(land-.02,.9); add(sfx,thud(80,.3),land,1.1); spark(land+.1,.1)
    t=land+.3
    while t<Hh(15)+.05: suck(t,1); t+=.6
    snore(Hh(15)+.35,.4); add(sfx,bell(m(94),.8),Hh(15)+.15,.12)
    ticks(Hh(16),Hh(16,1)-.05,8,1); change(Hh(16,1),1.2); boing(Hh(16,1)+.05,.24); stomp(Hh(16,1)+.38,.6)
    add(sfx,pop(520),Hh(17)-.1,.4); ticks(Hh(17)+.1,E(17)-.35,16,1); snore(ST[17]+.3,.16); spark(E(17)-.4,.08)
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
