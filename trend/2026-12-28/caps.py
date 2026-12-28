from timing import *
C={'cs':[(.2,"V TOMHLE *MĚSTĚ*"),(.72,"MUSÍŠ JÍST"),(1.2,"ÚPLNĚ *POTICHU!*"),(2.3,"JINAK TI JÍDLO"),(2.9,"*UTEČE!*"),
(3.94,"TOM KOUSL"),(4.35,"DO *BRAMBŮRKU*"),(5.3,"*KŘUP!*"),(6.08,"A *HAMBURGER*"),(6.62,"VZAL *NOHY*"),(7.02,"*NA RAMENA!*"),
(7.9,"BELA JENOM"),(8.42,"MALIČKO *SRKLA*"),(9.27,"A *ŠPAGETY*"),(9.92,"ODJELY"),(10.3,"*I S TALÍŘEM!*"),
(11.25,"STAROSTA"),(11.72,"BYL *OPATRNÝ,*"),(12.78,"A TAK JEDL JENOM"),(13.4,"*CUKROVOU VATU*"),(14.42,"JENŽE PAK"),(14.92,"*ŠKYTL!*"),(15.68,"A *UTEKLO* JÍDLO"),(16.5,"Z *CELÉHO MĚSTA!*"),
(17.75,"JENOM *EMA*"),(18.22,"KŘUPALA *SCHVÁLNĚ,*"),(19.28,"JAK *NEJHLASITĚJI*"),(20.02,"MOHLA"),(20.53,"MĚLA TOTIŽ"),(21.18,"K OBĚDU"),(21.52,"*BROKOLICI!*"),
(22.42,"JAKÉ *JÍDLO*"),(23.0,"BYS NECHAL"),(23.42,"*UTÉCT TY?*")],
'en':[(.1,"IN THIS *TOWN,*"),(1.03,"YOU HAVE TO EAT"),(1.98,"IN *TOTAL SILENCE*"),(3.85,"OR YOUR FOOD"),(4.4,"*RUNS AWAY!*"),
(5.62,"TOM BIT INTO"),(6.4,"ONE *POTATO CHIP*"),(8.16,"*CRUNCH!*"),(9.2,"AND HIS *BURGER*"),(10.1,"RAN FOR"),(10.75,"*ITS LIFE!*"),
(12.05,"BELLA MADE"),(12.7,"ONE TINY *SLURP*"),(14.6,"AND HER *SPAGHETTI*"),(15.4,"*DROVE OFF*"),(16.1,"WITH THE *PLATE!*"),
(17.34,"THE MAYOR"),(17.75,"PLAYED IT *SAFE*"),(18.73,"AND ONLY ATE"),(19.6,"*COTTON CANDY*"),(21.02,"BUT THEN,"),(21.92,"HE *HICCUPED!*"),(23.29,"AND *ALL THE FOOD*"),(24.2,"IN TOWN"),(24.6,"*ESCAPED!*"),
(25.74,"ONLY *EMMA*"),(26.5,"CRUNCHED"),(27.0,"*ON PURPOSE,*"),(27.92,"AS *LOUD*"),(28.5,"AS SHE COULD"),(29.72,"BECAUSE HER"),(30.1,"LUNCH WAS"),(30.7,"*BROCCOLI!*"),
(31.86,"WHICH *FOOD*"),(32.4,"WOULD YOU LET"),(32.9,"*RUN AWAY?*")]}
K={'cs':("HLUK","TICHO","MOC NAHLAS!"),'en':("NOISE","QUIET","TOO LOUD!")}
# noise level shown by the meter at the top
EV=[(2.62,1.4),(ST[1]+1.8,1.6),(ST[2]+1.25,2.6),(ST[3]+4.1,2.5)]
def lev(t):
    v=.1+.05*np.sin(t*7)+.04*np.sin(t*17)
    for e,d in EV:
        if t>=e: 
            sc=max(i for i in range(6) if ST[i]<=e); end=ST[sc+1]
            if t<end: v=max(v,1.0+.06*np.sin(t*31) if t<e+d else 1.0-(t-e-d)*.25)
    if ST[4]+.12<=t<ST[4]+3.2: v=.93+.12*np.sin(t*2.6*6.283)
    elif ST[4]+3.2<=t<ST[5]: v=.8+.1*np.sin(t*19)
    return v
f=lambda t:f"0:00:{t:05.2f}"
for l,cs in C.items():
    o="""[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: C,Poppins,116,&H00FFFFFF,&H00201418,&H80000000,-1,1,11,3,2,60,60,455
Style: K,Poppins,84,&H002C2022,&H00FFFFFF,&H00000000,-1,1,0,0,5,0,0,0
Style: X,Poppins,40,&H00F4FDFF,&H00201418,&H70000000,0,1,0,0,7,0,0,0

[Events]
Format: Layer,Start,End,Style,Text
"""
    T=[at(l,t) for t,_ in cs]
    for i,(t,x) in enumerate(cs):
        a,s=T[i]; e=T[i+1][0] if i+1<len(cs) else ST[-1]
        if i+1<len(cs) and T[i+1][1]!=s: e=min(e,ST[s+1])
        p=x.split('*'); x=''.join((r'{\c&H3FD2FF&}'+q+r'{\c&HFFFFFF&}') if k%2 else q for k,q in enumerate(p))
        o+=f"Dialogue: 5,{f(a)},{f(e-.01)},C,{{\\fscx82\\fscy82\\t(0,90,\\fscx100\\fscy100)}}{x}\n"
    def rr(w,h,r=30): return f"m {r} 0 l {w-r} 0 b {w} 0 {w} 0 {w} {r} l {w} {h-r} b {w} {h} {w} {h} {w-r} {h} l {r} {h} b 0 {h} 0 {h} 0 {h-r} l 0 {r} b 0 0 0 0 {r} 0"
    lab,q,loud=K[l]; Z=ST[5]-.03; X,Y,Wd,Hd=150,205,780,205
    o+=f"Dialogue: 1,{f(0)},{f(Z)},X,{{\\pos({X+8},{Y+12})\\c&H000000&\\alpha&HA8&\\p1}}{rr(Wd,Hd,36)}\n"
    o+=f"Dialogue: 2,{f(0)},{f(Z)},X,{{\\pos({X},{Y})\\c&HFFFFFF&\\p1}}{rr(Wd,Hd,36)}\n"
    o+=f"Dialogue: 4,{f(0)},{f(Z)},K,{{\\an4\\pos({X+40},{Y+62})\\fs88}}{lab}\n"
    n=10; w=62; gap=9; x0=X+40; st=.1; tt=np.arange(0,Z,st); on=[min(n,max(1,int(round(lev(t)*n)))) for t in tt]
    def runs(v):
        i=0
        while i<len(v):
            j=i
            while j<len(v) and v[j]==v[i]: j+=1
            yield v[i],tt[i],min(Z,j*st); i=j
    for k in range(n):
        col='&H5AC43F&' if k<5 else '&H20B8FF&' if k<7 else '&H3A35E8&'
        for v,a,z in runs([k<c for c in on]):
            o+=f"Dialogue: 3,{f(a)},{f(z)},X,{{\\pos({x0+k*(w+gap)},{Y+112})\\c{col if v else '&HEAE2DE&'}\\p1}}{rr(w,62,12)}\n"
    for v,a,z in runs([c>=8 for c in on]) :
        o+=f"Dialogue: 4,{f(a)},{f(z)},K,{{\\an6\\pos({X+Wd-40},{Y+62})\\fs{84 if v else 80}\\c{'&H3A35E8&' if v else '&H4AA030&'}{chr(92)+'fscx135'+chr(92)+'fscy135'+chr(92)+'t(0,130,'+chr(92)+'fscx100'+chr(92)+'fscy100)' if v else ''}}}{loud if v else q}\n"
    open(l+'.ass','w').write(o)
