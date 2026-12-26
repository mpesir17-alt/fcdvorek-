import numpy as np, wave, subprocess
SR=48000; D=[4.4,4.9,4.5,5.7,5.3,2.9]; ST=np.cumsum([0]+D); TOT=ST[-1]; N=int(TOT*SR)
rng=np.random.default_rng(3)
def add(b,x,t,g=1):
    i=int(t*SR); 
    if i>=len(b):return
    n=min(len(x),len(b)-i); b[i:i+n]+=x[:n]*g
def tone(f,d,dec,h=(1,.35,.12)):
    t=np.arange(int(d*SR))/SR; x=sum(a*np.sin(2*np.pi*f*(k+1)*t) for k,a in enumerate(h)); return x*np.exp(-t*dec)*np.minimum(1,t/.004)
mus=np.zeros(N); beat=60/112
ch=[[60,64,67,71],[57,60,64,67],[65,69,72,76],[55,59,62,67]]
m=lambda n:440*2**((n-69)/12)
b=0
while b*beat<TOT:
    c=ch[(b//4)%4]
    for k in range(2): add(mus,tone(m(c[(b*2+k)*3%4]+12),1.2,5),(b+k*.5)*beat,.16)
    if b%2==0: add(mus,tone(m(c[0]-24),.9,3.5,(1,.5,.2)),b*beat,.3)
    if b%2==1:
        for n in c[:3]: add(mus,tone(m(n),.35,10),b*beat,.09)
    nz=np.diff(rng.standard_normal(3000))*np.exp(-np.arange(2999)/500); add(mus,nz,(b+.5)*beat,.018)
    b+=1
def thud(f=70,d=.3): 
    t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*t+f*.08*(1-np.exp(-t*30))))*np.exp(-t*14)
def swoosh(d=.6):
    n=int(d*SR); x=np.convolve(rng.standard_normal(n),np.ones(24)/24,'same'); return x*np.sin(np.pi*np.arange(n)/n)**2
def boom():
    n=int(1.1*SR); x=np.convolve(rng.standard_normal(n),np.ones(60)/60,'same'); return x*np.exp(-np.arange(n)/SR*5)
sfx=np.zeros(N)
for t in (.6,1.7,2.9): add(sfx,boom(),t,.5)
def ring(t,d,g):
    n=int(d*SR); x=np.arange(n)/SR; add(sfx,(np.sin(2*np.pi*2100*x)+.6*np.sin(2*np.pi*2730*x))*(np.sin(2*np.pi*22*x)>0)*np.minimum(1,(d-x)/.1),t,g)
ring(ST[1]+2.35,.8,.07)
for i in range(1,5):
    if i<4: add(sfx,swoosh(.8),ST[i]+[0,2.15,1.9,2.7][i],.55)
for k in range(9):
    t=ST[1]+2.3+k*.28
    if t<ST[2]-.1: add(sfx,tone(520+90*(k%3),.12,28),t,.12)
k=0
while k/1.7<D[2]-.1:
    t=k/1.7
    if t>2.2: add(sfx,thud(58,.4),ST[2]+t,.75)
    k+=1
for i in range(28):
    add(sfx,thud(150+rng.random()*90,.09),ST[3]+2.7+i*.045+rng.random()*.02,.28)
def bark(t):
    n=int(.13*SR);x=np.arange(n)/SR;f=620*np.exp(-x*5);s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.5+np.sin(4*np.pi*np.cumsum(f)/SR)*.5;s=np.convolve(s,np.ones(9)/9,'same');add(sfx,s*np.sin(np.pi*x/.13),t,.16)
bark(ST[4]+4.72);bark(ST[4]+4.92)
for t in (.1,.8,1.5,2.2): add(sfx,boom(),ST[5]+t,.55)
def rd(f,sp=1):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',(f'atempo={sp},' if sp!=1 else '')+'highpass=f=80,loudnorm=I=-16:TP=-2:LRA=7','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
SEG={'cs':(1,[(0,4.22),(4.22,8.62),(8.62,12.88),(12.88,17.55),(17.55,22.42),(22.42,24)]),
     'en':(1.12,[(0,4.75),(4.9,10.45),(10.6,15.25),(15.4,21.8),(21.95,27.85),(28.1,30.03)])}
for l,(sp,sg) in SEG.items():
    v=rd(l+'.wav',sp); vo=np.zeros(N)
    for i,(a,z) in enumerate(sg):
        x=v[int(a/sp*SR):int(z/sp*SR)].copy(); f=240; x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); add(vo,x,ST[i]+.1); print(l,i,round(len(x)/SR,2),D[i])
    env=np.convolve(np.abs(vo),np.ones(9600)/9600,'same'); duck=1-.5*np.clip(env/.05,0,1)
    out=vo+mus*.42*duck+sfx*.42*(1-.25*np.clip(env/.05,0,1)); fo=int(.35*SR); out[-fo:]*=np.linspace(1,0,fo)
    st=np.stack([out,out],1).astype(np.float32)
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',f'mix_{l}.wav'],input=st.tobytes())
