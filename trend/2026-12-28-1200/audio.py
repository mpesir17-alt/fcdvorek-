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
# castle dance in 6/8: plucked lute, tambourine, recorder (own tune); low drums for the dragon, a gallop for the slide
mus=np.zeros(N)
m=lambda n:440*2**((n-69)/12)
bell=lambda f,d=.7:tone(f,d,6,(1,.05,.4,.02,.18))
def brass(f,d,g=1):
    x=np.arange(int(d*SR))/SR; e=np.minimum(1,x/.03)*np.minimum(1,(d-x)/.05); return sum(np.sin(2*np.pi*f*(k+1)*x)/(k+1)**1.15 for k in range(7))*e*g*.5
def snare(d=.12):
    n=int(d*SR); x=np.arange(n)/SR; return (np.diff(rng.standard_normal(n+1))*.6+np.sin(2*np.pi*190*x)*.5)*np.exp(-x*32)
def kick():
    x=np.arange(9600)/SR; return np.sin(2*np.pi*(48*x+5*(1-np.exp(-x*38))))*np.exp(-x*13)
def lute(f,d=.55): return tone(f,d,6.5,(1,.7,.45,.3,.18,.1))
def rec(f,d):
    x=np.arange(int(d*SR))/SR; v=1+.006*np.sin(2*np.pi*5.5*x); p=2*np.pi*np.cumsum(f*v)/SR; return (np.sin(p)+.18*np.sin(2*p)+.1*np.sin(3*p))*np.minimum(1,x/.03)*np.minimum(1,(d-x)/.05)
def tamb(d=.1):
    n=int(d*SR); x=np.arange(n)/SR; return (np.diff(rng.standard_normal(n+1))*.5+.3*np.sin(2*np.pi*6300*x)+.25*np.sin(2*np.pi*8100*x))*np.exp(-x*40)
def jig(t0,t1,ch,mel,e=.165,g=1,lead=1,oct=0):
    b=0
    while t0+b*e<t1-.03:
        t=t0+b*e; bar=(b//6)%len(ch); k=b%6; c=ch[bar]
        if k in(0,3): add(mus,lute(m(c[0]-(12 if k==0 else 5)),.6),t,.42*g); add(mus,kick(),t,.42*g)
        else: add(mus,lute(m(c[1+k%3])),t,.16*g)
        add(mus,tamb(),t,(.2 if k in(0,3) else .09)*g)
        n,l=mel[bar][k] if mel[bar][k] else (None,0)
        if n and lead: add(mus,rec(m(n+oct),l*e*.95),t,.15*g*lead)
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
CH=[[50,57,62,65],[48,55,60,64],[50,57,62,65],[45,57,61,64]]
ME=[[(74,2),0,(77,1),(81,2),0,(79,1)],[(76,2),0,(72,1),(76,2),0,(79,1)],[(77,1),(76,1),(74,1),(81,2),0,(77,1)],[(76,1),(73,1),(76,1),(74,3),0,0]]
jig(0,ST[6]-.02,CH,ME)
def dark(t0,t1,e=.3,g=1):
    b=0
    while t0+b*e<t1-.03:
        t=t0+b*e; add(mus,kick(),t,.8*g); add(mus,thud(62,.35),t,.5*g); add(mus,brass(m([38,38,41,38,38,39,38,44][b%8]),e*.8),t,.24*g)
        if b%2: add(mus,snare(),t,.2*g); add(mus,brass(m(50+[0,3,6,3][b//2%4]),e*.7),t,.1*g)
        b+=1
add(mus,brass(m(38),1.1,.6),ST[6]+.05,.3); add(mus,brass(m(44),1.0,.6),ST[6]+.15,.22)
dark(ST[6]+1.55,ST[9],.3); dark(ST[9],ST[10]+.45,.2,1.1)
jig(ST[11]+.05,ST[12]+.7,[[50,57,62,65],[53,57,60,65]],[[(86,1),(84,1),(81,1),(86,1),(84,1),(81,1)],[(89,1),(86,1),(84,1),(81,1),(84,1),(86,1)]],.115,1.05)
jig(ST[13],ST[14]-.05,CH,ME,.155,1.1)
for k in range(8): add(mus,tone(m([50,57,56,53][k%4]+12),.7,5,(1,.05,.4)),ST[14]+k*.28,.12)
jig(ST[15]+1.15,TOT,CH,ME,.165,.8)
def splash(t):
    n=int(1.6*SR); x=np.arange(n)/SR; w=np.convolve(rng.standard_normal(n),np.ones(7)/7,'same'); add(sfx,w*np.exp(-x*3.2)*np.minimum(1,x/.01),t,1.0); add(sfx,boom(),t,1.6); add(sfx,thud(48,.6),t,1.3)
    for k in range(22): add(sfx,pop(rng.uniform(300,900)),t+.25+rng.uniform(0,1),.09)
def scrubs(t,d,r,g=.16):
    k=0
    while k*r<d-.1:
        n=int(r*.85*SR); x=np.arange(n)/SR; w=np.diff(rng.standard_normal(n+1))*np.sin(np.pi*x/x[-1])**2; add(sfx,w,t+k*r,g); add(sfx,slide(1300+(k%2)*250,1700+(k%2)*250,r*.5),t+k*r+.03,.03); k+=1
def spark(t,g=.1):
    for i,n in enumerate((93,98,102)): add(sfx,bell(m(n)),t+i*.05,g)
def roar(t,d=1.0,g=.55):
    n=int(d*SR); x=np.arange(n)/SR; f=105-28*x/d+9*np.sin(2*np.pi*27*x); p=2*np.pi*np.cumsum(f)/SR; w=sum(np.sin(k*p)/k**.7 for k in range(1,9))*.35+np.convolve(rng.standard_normal(n),np.ones(18)/18,'same')*1.6
    add(sfx,np.tanh(w*1.3)*np.minimum(1,x/.06)*np.minimum(1,(d-x)/.3),t,g)
def quack(t,g=.2):
    for q in(0,.19): x=np.arange(int(.14*SR))/SR; f=620-900*x; add(sfx,np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))*np.sin(np.pi*x/.14)**.6,t+q,g)
def knock(t): add(sfx,thud(95,.3),t,1.6); add(sfx,clack(),t,.5); add(sfx,boom(),t,.5)
for i in range(1,17):
    if i not in(12,): add(sfx,swoosh(.32),ST[i]-.13,.3)
scrubs(.05,2.3,.37,.12); spark(.02,.13)
snore(ST[1]+.05,.6); snore(ST[1]+.95,.35)
for k in range(12): add(sfx,pop(260+(k*83)%300),ST[2]+.1+k*.18,.13)
scrubs(ST[2]+.2,2.0,.24,.05)
add(sfx,thud(130,.2),ST[3]+.85,1.0); boing(ST[3]+.87,.2); add(sfx,pop(700),ST[3]+1.35,.2)
scrubs(ST[4],2.0,.24,.2); spark(ST[4]+.5); spark(ST[4]+1.3)
for i,(o,f) in enumerate(((.02,300),(.1,390),(.25,240),(.42,450),(.6,330),(.75,270))): ha(ST[5]+o,f)
add(sfx,bell(m(98)),ST[5]+.7,.15)
for k in range(4): add(sfx,swoosh(.34),ST[6]+.15+k*.27,.5+.12*k)
stomp(ST[6]+1.57,1.4); roar(ST[6]+1.72,.85,.5)
steps(ST[7],.7,.2,.12); add(sfx,swoosh(.6)[::-1],ST[7]+.05,.5); whoof(ST[7]+.68,.9,.9); add(sfx,slide(420,1500,.8),ST[7]+.74,.17)
for k in range(9): add(sfx,bell(m([81,84,88,91,93,96,98,100,103][k]),.35),ST[8]+.08+k*.095,.07)
add(sfx,boom(),ST[8]+.95,.5); add(sfx,pop(500),ST[8]+.95,.4); quack(ST[8]+1.4); squeak(ST[8]+1.82,.12)
for k in range(9): stomp(ST[9]+.08+k*.235,.3+.07*k)
roar(ST[9]+.05,1.1,.22)
H=ST[10]+.5; stomp(H,1.0); spark(H+.03,.22); add(sfx,slide(1700,2500,.5),H+.25,.08)
add(sfx,slide(700,1900,.4),ST[11],.14); add(sfx,slide(1900,900,2.6),ST[11]+.3,.06); whoof(ST[11],3.0,.4); boing(ST[11]+.25,.12); boing(ST[11]+1.5,.12); add(sfx,slide(330,250,1.6),ST[11]+.5,.1)
add(sfx,slide(1300,380,.5),ST[12]+.28,.15); splash(ST[12]+.75)
scrubs(ST[13],1.8,.37,.22); spark(ST[13]+.1,.14); spark(ST[13]+1.1)
scrubs(ST[14],1.0,.5,.12)
for h in(1.0,1.27,1.54): knock(ST[14]+h)
grind(ST[15],.6,.35); add(sfx,slide(160,330,.55),ST[15]+.02,.06)
squeak(ST[15]+1.25,.12); spark(ST[15]+1.4,.13)
for k in range(5): add(sfx,thud(120,.12),ST[15]+1.4+k*.32,.35)
scrubs(ST[16],2.5,.42,.13); spark(ST[16]+2.3,.15)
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
