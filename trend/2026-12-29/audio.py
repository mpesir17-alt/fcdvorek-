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
    # music
    tune(0,Hh(5)-.05); add(mus,brass(m(53),.22),Hh(5)+.34,.2); add(mus,brass(m(52),.22),Hh(5)+.58,.2); 
    tune(ST[6]+.05,Hh(6)-.02,.215,.7)
    for i,n in enumerate((60,59,58)): add(mus,brass(m(n),.26 if i<2 else .6),Hh(6)+.62+i*.27,.17)
    LN=.55 if cs else 1.0
    dark(ST[7]+LN,ST[10],.3); dark(ST[10],ST[11],.3,.6); dark(ST[11],Hh(12)-.42,.2,1.05)
    x=np.arange(int(H[l][13]*SR))/SR; add(mus,brass(m(41),H[l][13],.6),ST[13],.2)
    for i,n in enumerate((65,69,72,77)): add(mus,brass(m(n),.16 if i<3 else .6),Hh(13)+i*.1,.17)
    tune(ST[14],ST[15]-.05,.195,1.12)
    for k in range(8): add(mus,bell(m([77,72,69,72,76,72,67,72][k]),.8),ST[15]+k*.24,.09 if ST[15]+k*.24<Hh(15) else 0)
    for k in range(3): add(mus,brass(m(38+k%2),.5),Hh(15)+.55+k*.3,.13)
    tune(ST[16]+.05,TOT,.215,.75)
    # effects
    for i in range(1,17):
        if i not in(12,13): add(sfx,swoosh(.3),ST[i]-.13,.28)
    for k in range(5): add(sfx,thud(230+(k%2)*60,.07),.05+k*.15,.25)
    add(sfx,bell(m(96)),.05,.12); add(sfx,pop(520),1.05,.2)
    for s in(1,2,3): stick(Hh(s)); magic(Hh(s))
    if cs:
        for q in(.33,.5): add(sfx,np.tanh(3*slide(330,210,.12)),Hh(1)+q,.22)
        add(sfx,slide(2100,1500,.5),Hh(2)+.2,.14)
        for f,a in((1870,1),(2790,.7),(4130,.5)): add(sfx,tone(f,1.1,5,(1,)),Hh(3)+.17,.13*a)
        for q in(.1,.75): boing(ST[3]+q,.12)
    else:
        squeak(Hh(1)+.3,.18); squeak(Hh(1)+.55,.14)
        x=np.arange(int(.5*SR))/SR; add(sfx,np.tanh(2.5*np.sin(2*np.pi*np.cumsum(430+35*np.sign(np.sin(2*np.pi*13*x)))/SR))*np.sin(np.pi*x/.5)**.5,Hh(2)+.2,.12)
        for f in(392,494): add(sfx,tone(f,.2,3,(1,.7,.5)),ST[3]+.25,.08)
        add(sfx,slide(620,900,.25),Hh(3)+.25,.13); add(sfx,slide(900,520,.3),Hh(3)+.48,.13)
    for i in range(3): add(sfx,pop(480+i*130),ST[4]+.14+i*.16,.4)
    spark(ST[5]+.15,.12); add(sfx,pop(300),Hh(5),.45); add(sfx,slide(600,250,.5),Hh(5)+.35,.14)
    stick(Hh(6)); add(sfx,slide(700,220,.4),Hh(6)+.62,.16); add(sfx,thud(170,.2),Hh(6)+1.33,.8); add(sfx,clack(),Hh(6)+1.33,.4)
    for i,(q,f) in enumerate(((.6,300),(.7,390),(.85,240),(1.0,450))): ha(Hh(6)+q,f,.08)
    if cs:
        for k in range(3): add(sfx,swoosh(.3),ST[7]+k*.17,.6)
    else:
        for k in range(4): stomp(ST[7]+.14+k*.285,.45+.15*k)
    stomp(ST[7]+LN,1.4); roar(Hh(7)-.4,1.1,.5)
    add(sfx,slide(300,900,.25),Hh(8)-.12,.25); add(sfx,thud(110,.25),Hh(8)+.15,.8)
    for k in range(8): add(sfx,clack(),Hh(8)+.35+k*.07,.12)
    if cs:
        for k in range(6): add(sfx,swoosh(.2),Hh(9)-.1+k*.12,.55)
        add(sfx,slide(2200,1500,.45),Hh(9)-.05,.13)
    else: steps(Hh(9)-.08,.95,.4,.09); add(sfx,slide(400,1300,.4),Hh(9)-.1,.12)
    ching=Hh(10)
    for i,n in enumerate((93,98,105)): add(sfx,bell(m(n)),ching+i*.06,.2)
    roar(ST[10]+.05,.7,.18)
    steps(ST[11],H[l][11]-.05,.45,.11); add(sfx,slide(260,1100,.7),Hh(11)-.05,.22); whoof(Hh(11)-.05,.7,.4)
    n=int(.7*SR); x=np.arange(n)/SR; add(sfx,np.convolve(rng.standard_normal(n),np.ones(9)/9,'same')*(x/.7)**2,Hh(12)-.75,.5)
    stick(Hh(12),1.3); stomp(Hh(12),1.3); magic(Hh(12)+.05,.9)
    for k in range(14): add(sfx,bell(m(72+k*2),.3),ST[13]+k*H[l][13]/15,.05+.004*k)
    add(sfx,slide(200,1500,H[l][13]),ST[13],.12); stomp(Hh(13)-.06,1.5); magic(Hh(13),1.3)
    if cs:
        d=ST[15]-ST[14]; n=int(d*SR); x=np.arange(n)/SR; add(sfx,np.diff(rng.standard_normal(n+1))*np.minimum(1,x/.2)*np.minimum(1,(d-x)/.2),ST[14],.05)
        for k in range(26): add(sfx,pop(rng.uniform(700,1500)),ST[14]+rng.uniform(0,d-.1),.06)
    else:
        for k in range(16): add(sfx,pop(rng.uniform(400,900)),ST[14]+rng.uniform(0,3),.07)
    snore(ST[15]+.05,.35)
    add(sfx,slide(1200,300,.6),Hh(15),.13); add(sfx,thud(180,.2),Hh(15)+.62,.9); add(sfx,clack(),Hh(15)+.62,.5)
    add(sfx,slide(70,150,.5),Hh(15)+.55,.5); add(sfx,pop(520),Hh(16),.2); spark(ST[16]+.1,.1)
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
