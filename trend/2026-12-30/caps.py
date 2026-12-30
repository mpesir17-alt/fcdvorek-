from timing import *
C={'cs':[(.06,"V TOMHLE *MĚSTĚ*"),(.7,"VIDÍŠ"),(.98,"Z KAŽDÉ *VĚCI*"),(1.6,"JENOM *KOUSEK*"),(2.58,"*ZBYTEK*"),(2.95,"SE *UKÁŽE,*"),(3.72,"AŽ KDYŽ"),(4.1,"*COUVNEŠ!*"),(4.92,"DVA *KOPEČKY?*"),(5.84,"*VELBLOUD!*"),(6.6,"BÍLÝ *PLOT?*"),(7.51,"*KROKODÝL!*"),
(8.29,"JENŽE *COUVAT*"),(8.95,"SE TADY"),(9.25,"*VŠICHNI BOJÍ*"),(10.16,"JENOM *TONÍK* NE"),(11.29,"*TONÍK* COUVÁ"),(11.95,"*POŘÁD*"),(12.6,"A CELÉ *MĚSTO*"),(13.3,"SE MU *SMĚJE*"),(14.12,"JEDNOU RÁNO"),(14.8,"MAJÍ NOVÉ"),(15.3,"*NÁMĚSTÍ*"),(16.0,"JE *RŮŽOVÉ*"),(16.85,"A KRÁSNĚ"),(17.4,"*MĚKKÉ!*"),
(18.12,"*VŠICHNI* SKÁČOU,"),(19.22,"JENOM *TONÍK*"),(19.85,"*COUVÁ*"),(20.57,"*COUVÁ...*"),(21.3,"A *COUVÁ...*"),(22.1,"A NAJEDNOU"),(22.65,"TO *VIDÍ*"),(23.4,"TO *NENÍ* NÁMĚSTÍ."),(24.52,"TO JE *JAZYK!*"),(25.37,"A *OBŘÍ PUSA*"),(25.95,"SE *ZAVÍRÁ!*"),
(26.82,"*TONÍK* ZAKŘIČÍ:"),(27.88,"*VŠICHNI COUVAT!*"),(28.74,"A CELÉ *MĚSTO*"),(29.5,"COUVÁ *VEN!*"),(30.15,"*CVAK!*"),(30.68,"JEN *TAK TAK!*"),(31.44,"A TEN *OBR?*"),(32.4,"TEN SI"),(32.62,"JENOM *ZÍVNUL*"),(33.57,"OD TÉ *DOBY*"),(34.0,"TADY *COUVAJÍ*"),(34.55,"*ÚPLNĚ VŠICHNI*"),(35.42,"A CO JE *TOHLE?*"),(36.2,"*NAPIŠ,*"),(36.9,"CO *VIDÍŠ TY!*")],
'en':[(.06,"IN THIS *TOWN,*"),(1.0,"YOU ONLY SEE"),(1.85,"A *TINY PIECE*"),(3.05,"OF *EVERYTHING*"),(4.46,"THE *REST*"),(4.8,"SHOWS UP"),(5.3,"WHEN YOU *BACK UP!*"),(6.64,"TWO *HILLS?*"),(7.9,"A *CAMEL!*"),(9.06,"A WHITE *FENCE?*"),(10.46,"A *CROCODILE!*"),
(11.8,"BUT *EVERYONE* HERE"),(12.6,"IS *SCARED*"),(13.2,"TO *BACK UP*"),(14.31,"EXCEPT *TONY*"),(15.67,"*TONY* WALKS"),(16.4,"*BACKWARDS*"),(17.2,"ALL DAY"),(18.44,"AND THE"),(18.7,"*WHOLE TOWN*"),(19.6,"*LAUGHS* AT HIM"),(20.92,"ONE MORNING,"),(21.45,"THEY GET A"),(21.85,"NEW *TOWN SQUARE*"),(23.46,"IT'S *PINK*"),(24.38,"AND *SUPER BOUNCY!*"),
(26.14,"EVERYBODY *JUMPS*"),(27.44,"*TONY* JUST"),(28.1,"*BACKS UP*"),(29.12,"HE *BACKS UP...*"),(29.9,"AND *BACKS UP...*"),(30.91,"AND *SUDDENLY*"),(31.6,"HE *SEES IT*"),(32.9,"THAT'S *NOT*"),(33.4,"A *SQUARE.*"),(34.34,"THAT'S A *TONGUE!*"),(35.83,"AND THE *GIANT*"),(36.6,"*MOUTH* IS"),(37.1,"*CLOSING!*"),
(38.2,"*TONY* YELLS:"),(39.36,"*EVERYBODY,*"),(40.0,"*BACK UP!*"),(41.27,"AND THE"),(41.5,"*WHOLE TOWN*"),(42.4,"BACKS *RIGHT OUT!*"),(43.68,"*SNAP!*"),(44.8,"THAT WAS *CLOSE!*"),(46.09,"AND THE *GIANT?*"),(47.4,"HE WAS JUST"),(48.1,"*YAWNING*"),(49.19,"NOW *EVERYONE* HERE"),(50.3,"WALKS *BACKWARDS*"),(51.78,"SO WHAT IS *THIS?*"),(53.04,"TELL ME"),(53.4,"WHAT *YOU SEE!*")]}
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
    c=l=='cs'; h=H[l]; e=lambda s:ST[s+1]-.02; Y='&H3FD2FF&'
    def br(a,z):
        "viewfinder corners while we only see a piece"
        global o
        for (x,y,sx,sy) in((70,430,1,1),(1010,430,-1,1),(70,1330,1,-1),(1010,1330,-1,-1)):
            pts=[(0,0),(120,0),(120,16),(16,16),(16,120),(0,120)]
            for lay,dx,col,al in((1,6,'&H000000&','&H90&'),(2,0,'&HFFFFFF&','&H00&')):
                o+=f"Dialogue: {lay},{f(a)},{f(z)},X,{{{BS}pos(0,0){BS}c{col}{BS}alpha{al}{BS}p1}}m "+' l '.join(f"{x+sx*px+dx} {y+sy*py+dx}" for px,py in pts)+"\n"
    W=[("ZÁSUVKA?","PRASE!"),("KOPEČKY?","VELBLOUD!"),("PLOT?","KROKODÝL!"),("NÁMĚSTÍ?","JAZYK!"),"CO JE TOHLE?","JEN ZÍVAL"] if c else [("OUTLET?","A PIG!"),("HILLS?","A CAMEL!"),("A FENCE?","A CROCODILE!"),("A SQUARE?","A TONGUE!"),"WHAT IS THIS?","JUST A YAWN"]
    for k,(a,s) in enumerate(((0,1),(ST[2],2),(ST[3],3),(ST[9],9))):
        H_=ST[s]+h[s]+(0 if s<9 else -.1); w=lambda q:max(560,len(q)*76+110)
        o+=card(a,H_,w(W[k][0]),W[k][0],'','','&HFFFFFF&'); 
        if s<9: br(a,H_-.05)
        o+=card(H_,e(s),w(W[k][1]),W[k][1],'','',Y)
    o+=card(ST[14]+h[14]+.1,e(14),w(W[5]),W[5],'','',Y)
    o+=card(ST[16]+.05,ST[-1],min(1000,w(W[4])),W[4],'','','&HFFFFFF&'); br(ST[16],ST[-1])
    open(l+'.ass','w').write(o)
