from timing import *
C={'cs':[(.1,"V TÉHLE *ARMÁDĚ*"),(.85,"DOSTANE"),(1.2,"KAŽDÝ *VOJÁK*"),(1.95,"JEDNU"),(2.2,"*SUPERSCHOPNOST!*"),
(3.3,"PRVNÍ DOSTAL"),(3.95,"*OHEŇ!*"),(4.7,"DRUHÝ"),(5.05,"*BLESKY!*"),(5.86,"A TŘETÍ"),(6.32,"*VYROSTL*"),(6.65,"JAKO *PANELÁK!*"),
(8.15,"A *KUBA?*"),(9.0,"KUBA DOSTAL"),(9.45,"*ŠKYTAVKU!*"),(10.27,"CELÁ *ARMÁDA*"),(10.95,"SE MU *SMÁLA*"),
(11.8,"JENŽE PAK"),(12.25,"PŘIŠEL *OBŘÍ*"),(12.8,"*KAMENNÝ ROBOT!*"),(13.74,"OHEŇ?"),(14.48,"*NIC.*"),(15.2,"BLESKY?"),(16.2,"TY HO JENOM"),(16.65,"*NABILY!*"),
(17.32,"A OBRA"),(17.65,"*ZAHODIL*"),(17.95,"JAKO *PAPÍROVOU*"),(18.65,"*KULIČKU!*"),(19.5,"ZBÝVAL UŽ"),(20.05,"JENOM *KUBA*"),(20.9,"ZHLUBOKA SE"),(21.52,"*NADECHL*"),(22.1,"A *ŠKYTL!*"),
(23.1,"Z ROBOTA ZBYLA"),(23.75,"*HROMADA KOSTEK*"),(24.86,"A Z KUBY JE"),(25.35,"*GENERÁL ŠKYT!*"),(26.53,"JENŽE *V NOCI*"),(27.15,"SE TY *KOSTKY*"),(27.75,"ZASE *POHNULY!*"),
(28.85,"JAKOU *SCHOPNOST*"),(29.62,"BYS DOSTAL"),(30.15,"*TY?*")],
'en':[(.1,"IN THIS *ARMY,*"),(1.22,"EVERY *SOLDIER*"),(2.12,"GETS ONE"),(2.8,"*SUPERPOWER!*"),
(4.22,"THE FIRST ONE"),(4.95,"GOT *FIRE!*"),(6.21,"THE SECOND"),(6.9,"GOT *LIGHTNING!*"),(8.2,"AND THE THIRD"),(9.0,"GREW *AS TALL*"),(9.95,"AS A *BUILDING!*"),
(11.14,"AND *COOPER?*"),(12.38,"COOPER GOT"),(13.1,"*THE HICCUPS!*"),(14.34,"THE WHOLE *ARMY*"),(15.12,"*LAUGHED* AT HIM"),
(16.4,"BUT THEN,"),(17.1,"A *GIANT*"),(17.8,"*STONE ROBOT*"),(18.7,"SHOWED UP!"),(19.86,"FIRE?"),(20.95,"*NOTHING.*"),(22.0,"LIGHTNING?"),(23.13,"THAT JUST"),(23.72,"*CHARGED IT UP!*"),
(25.08,"AND THE *GIANT*"),(25.85,"GOT *TOSSED*"),(26.62,"LIKE A"),(26.9,"*PAPER BALL!*"),(28.28,"ONLY *COOPER*"),(29.12,"WAS LEFT"),(30.31,"HE TOOK A"),(30.75,"*DEEP BREATH*"),(32.29,"AND *HICCUPED!*"),
(33.76,"THE ROBOT"),(34.32,"BECAME *A PILE*"),(35.2,"*OF BLOCKS*"),(36.29,"AND COOPER"),(37.0,"BECAME"),(37.5,"*GENERAL HICCUP!*"),(39.08,"BUT THAT *NIGHT,*"),(40.12,"THE *BLOCKS*"),(40.72,"*MOVED AGAIN!*"),
(42.07,"WHICH *SUPERPOWER*"),(43.22,"WOULD"),(43.42,"*YOU GET?*")]}
K={'cs':("SCHOPNOST",["OHEŇ","BLESKY","OBR","ŠKYTAVKA"],"OBŘÍ ROBOT","ŽIVOTY"),'en':("POWER",["FIRE","LIGHTNING","GIANT","HICCUPS"],"GIANT ROBOT","HEALTH")}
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
    lab,pw,rob,hp=K[l]; BS=chr(92)
    def box(a,z,x,y,w,h,c,lay=2,al='',an=''): return f"Dialogue: {lay},{f(a)},{f(z)},X,{{{an or f'{BS}pos({x},{y})'}{BS}c{c}{al}{BS}p1}}{rr(w,h,min(30,h//2))}\n"
    def txt(a,z,x,y,t,fs,c,an=5,ex=''): return f"Dialogue: 6,{f(a)},{f(z)},K,{{{BS}an{an}{ex or f'{BS}pos({x},{y})'}{BS}fs{fs}{BS}c{c}}}{t}\n"
    cols=['&H2A5AF0&','&H20B8F0&','&H50A83C&','&HE08A3A&']; hit=[.3,.1,.45,1.0]
    for n in range(4):
        s=n+1; a,z=ST[s]+.03,ST[s+1]-.03; h=ST[s]+hit[n]
        o+=box(a,z,208,212,680,240,'&H000000&',1,BS+'alpha&HA8&')+box(a,z,200,200,680,240,cols[n])+box(a,z,200,292,680,148,'&HFFFFFF&',3)
        o+=txt(a,z,540,248,lab,78,'&HFFFFFF&')
        if h>a+.15: o+=txt(a,h,540,368,"?",110,'&HB09A90&')
        o+=txt(h,z,540,368,pw[n],118,'&H2C2022&',5,f"{BS}pos(540,368){BS}fscx170{BS}fscy170{BS}t(0,130,{BS}fscx100{BS}fscy100)")
    # robot health bar: 100 % -> 100 % -> 150 % -> 0 %
    a0,zz=ST[6]+1.4,ST[13]-.03; CH=ST[8]+1.0; HB=ST[12]+.62
    o+=box(a0,zz,158,212,780,200,'&H000000&',1,BS+'alpha&HA8&')+box(a0,zz,150,200,780,200,'&HFFFFFF&')+box(a0,zz,190,308,700,60,'&HE2DAD6&',3)
    o+=txt(a0,zz,190,254,rob,82,'&H2C2022&',4)
    o+=box(a0,CH,190,308,700,60,'&H3A35E8&',4)+box(CH,HB,190,308,850,60,'&H20C8FF&',4)
    for i in range(8): o+=box(HB+i*.05,HB+(i+1)*.05,190,308,max(62,int(700*(1-(i+1)/8.5))),60,'&H3A35E8&',4)
    o+=txt(a0,CH,890,254,"100 %" if l=='cs' else "100%",84,'&H3A35E8&',6)
    o+=txt(CH,HB,890,254,"150 %" if l=='cs' else "150%",92,'&H109CF0&',6,f"{BS}pos(890,254){BS}fscx160{BS}fscy160{BS}t(0,160,{BS}fscx100{BS}fscy100)")
    o+=txt(HB,zz,890,254,"0 %" if l=='cs' else "0%",92,'&H4AA030&',6,f"{BS}pos(890,254){BS}fscx160{BS}fscy160{BS}t(0,160,{BS}fscx100{BS}fscy100)")
    open(l+'.ass','w').write(o)
