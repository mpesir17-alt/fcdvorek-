from timing import *
C={'cs':[(.1,"V TOMHLE *MĚSTĚ*"),(.7,"JE VIDĚT *AURA*"),(1.12,"KAŽDÉHO *ČLOVĚKA*"),(2.4,"*BÁRA*"),(2.72,"MÁ *LVA!*"),(3.47,"*MAREK*"),(3.75,"MÁ *ŽRALOKA!*"),(4.72,"A *STAROSTA?*"),(5.71,"CELÉHO *MAMUTA!*"),
(6.87,"A *FILIP?*"),(7.75,"FILIP MÁ..."),(9.0,"*KACHNIČKU*"),(9.95,"CELÉ *MĚSTO*"),(10.52,"SE MU *SMÁLO*"),(11.53,"JENŽE PAK"),(11.85,"PŘIŠEL"),(12.2,"*OBŘÍ STÍN!*"),(13.08,"A VŠECHNY *AURY*"),(13.72,"CHTĚL *SEŽRAT!*"),
(14.47,"*LEV?*"),(15.16,"PRYČ."),(15.75,"*ŽRALOK?*"),(16.57,"PRYČ."),(17.15,"*MAMUTA*"),(17.52,"SLUPL JAKO"),(18.05,"*MALINU!*"),(18.6,"ZBYLA JENOM"),(19.07,"*KACHNIČKA*"),(19.88,"STÍN JI"),(20.3,"*SPOLKL...*"),(20.92,"A ONA HO"),(21.22,"*V BŘIŠE*"),(21.54,"ZAČALA *LECHTAT!*"),
(22.39,"STÍN *VYBUCHL*"),(23.1,"*SMÍCHY*"),(23.48,"A VŠECHNY *AURY*"),(24.12,"*VYLETĚLY VEN!*"),(24.86,"A *UVNITŘ?*"),(25.88,"MALÝ *SMUTNÝ*"),(26.65,"*KLUK,*"),(27.22,"KTERÝ *ŽÁDNOU*"),(27.9,"*AURU* NEMĚL"),
(29.06,"TAK MU"),(29.32,"*KACHNIČKA*"),(29.82,"SNESLA *VAJÍČKO*"),(30.95,"JENŽE *V NOCI*"),(31.45,"TO *VAJÍČKO*"),(31.85,"ZAČALO *RŮST!*"),(32.75,"JAKÉ *ZVÍŘE*"),(33.4,"BY BYLA"),(33.72,"*TVOJE AURA?*")],
'en':[(.1,"IN THIS *TOWN,*"),(.85,"YOU CAN SEE"),(1.59,"*EVERYONE'S AURA!*"),(3.45,"*BELLA*"),(3.92,"HAS A *LION!*"),(5.19,"*MARCUS*"),(5.72,"HAS A *SHARK!*"),(6.97,"AND THE *MAYOR?*"),(8.12,"A WHOLE"),(8.6,"*MAMMOTH!*"),
(9.93,"AND *FINN?*"),(11.18,"FINN HAS..."),(12.79,"A *DUCKLING*"),(14.13,"THE WHOLE *TOWN*"),(14.9,"*LAUGHED* AT HIM"),(16.24,"BUT THEN,"),(16.97,"A *GIANT*"),(17.65,"*SHADOW*"),(18.18,"SHOWED UP!"),(19.25,"AND IT WANTED"),(19.95,"TO *EAT*"),(20.45,"*EVERY AURA!*"),
(22.11,"THE *LION?*"),(23.35,"GONE."),(24.28,"THE *SHARK?*"),(25.51,"GONE."),(26.63,"THE *MAMMOTH*"),(27.25,"WENT DOWN"),(27.88,"LIKE A *SNACK!*"),(29.27,"ONLY THE"),(29.75,"*DUCKLING*"),(30.2,"WAS LEFT"),(31.31,"THE *SHADOW*"),(31.82,"*SWALLOWED* IT..."),(33.19,"AND IT STARTED"),(34.0,"*TICKLING* HIM"),(34.6,"*FROM THE INSIDE!*"),
(36.26,"THE *SHADOW*"),(36.82,"BURST OUT"),(37.4,"*LAUGHING*"),(38.35,"AND ALL THE"),(39.0,"*AURAS*"),(39.42,"*FLEW RIGHT OUT!*"),(41.05,"AND *INSIDE?*"),(42.4,"A *SAD*"),(42.9,"LITTLE *BOY*"),(43.91,"WHO *NEVER*"),(44.42,"HAD AN *AURA*"),
(45.81,"SO THE *DUCKLING*"),(46.6,"LAID HIM"),(47.02,"*AN EGG*"),(48.01,"BUT THAT *NIGHT,*"),(49.05,"THE *EGG*"),(49.6,"STARTED"),(50.0,"*GROWING!*"),(51.21,"WHAT *ANIMAL*"),(51.92,"WOULD"),(52.12,"*YOUR AURA* BE?")]}
f=lambda t:f"0:00:{t:05.2f}"
for l,cs in C.items():
    ST=STL[l]
    o="""[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: C,Poppins,116,&H00FFFFFF,&H00201418,&H80000000,-1,1,11,3,2,60,60,400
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
    # aura cards on top
    BS=chr(92)
    def rr(w,h,r=36): return f"m {r} 0 l {w-r} 0 b {w} 0 {w} 0 {w} {r} l {w} {h-r} b {w} {h} {w} {h} {w-r} {h} l {r} {h} b 0 {h} 0 {h} 0 {h-r} l 0 {r} b 0 0 0 0 {r} 0"
    def card(a,z,w,left,right,col,bg='&HFFFFFF&',lc='&H2C2022&'):
        global o
        x=540-w//2; an=f"{BS}org(540,290){BS}fscx60{BS}fscy60{BS}t(0,110,{BS}fscx100{BS}fscy100)"
        r=''
        r+=f"Dialogue: 1,{f(a)},{f(z)},X,{{{BS}pos({x+8},{225}){BS}c&H000000&{BS}alpha&HA0&{BS}p1}}{rr(w,150)}\n"
        r+=f"Dialogue: 2,{f(a)},{f(z)},X,{{{BS}pos({x},{215}){BS}c{bg}{BS}p1}}{rr(w,150)}\n"
        pop=f"{BS}fscx135{BS}fscy135{BS}t(0,130,{BS}fscx100{BS}fscy100)"
        if right:
            r+=f"Dialogue: 6,{f(a)},{f(z)},K,{{{BS}an4{BS}pos({x+45},292){BS}fs106{BS}c{lc}}}{left}\n"
            r+=f"Dialogue: 6,{f(a)},{f(z)},K,{{{BS}an6{BS}pos({x+w-45},292){BS}fs106{BS}c{col}{pop}}}{right}\n"
        else: r+=f"Dialogue: 6,{f(a)},{f(z)},K,{{{BS}an5{BS}pos(540,292){BS}fs112{BS}c{lc}}}{left}\n"
        return r
    c=l=='cs'; h=H[l]; e=lambda s:ST[s+1]-.02
    N=("LEV","ŽRALOK","MAMUT","KACHNIČKA","STÍN") if c else ("LION","SHARK","MAMMOTH","DUCKLING","SHADOW"); G='&H3CA02C&'; X_=(lambda q:q.replace(',',' ')) if c else (lambda q:q)
    o+=card(0,e(0),820,"DEFINUJ AURU" if c else "DEFINE AURA",'','','&H3FD2FF&')
    o+=card(ST[1]+h[1]-.1,e(1),760,N[0],X_("+1,000"),G)
    o+=card(ST[2]+h[2]-.1,e(2),880,N[1],X_("+5,000"),G)
    o+=card(ST[3]+h[3]-.1,e(3),940,N[2],X_("+10,000"),G)
    o+=card(ST[4]+h[4]+.25,e(4),900,N[3],"+1",'&H2A2AE0&')
    o+=card(ST[6]+h[6]+.15,e(6),900,N[4],"AURA 0",'&HF08CFF&','&H40182A&','&HFFFFFF&')
    o+=card(ST[16]+h[16]+.05,e(16),560,"AURA","+1",G)
    open(l+'.ass','w').write(o)
