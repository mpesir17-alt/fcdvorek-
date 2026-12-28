from timing import *
C={'cs':[(.1,"V TOMHLE *HRADĚ*"),(.7,"MAJÍ DNESKA"),(1.0,"VŠICHNI *VOLNO!*"),(2.0,"RYTÍŘ *CHRÁPE*"),(3.2,"*KOUZELNÍK*"),(3.72,"SE *KOUPE*"),(4.05,"V *KOTLI*"),
(4.8,"A *KUCHAŘ*"),(5.2,"STAVÍ *SNĚHULÁKA*"),(6.03,"Z *KNEDLÍKŮ!*"),(6.9,"JENOM *EMA*"),(7.4,"POŘÁD *LEŠTÍ*"),(8.0,"*PODLAHU*"),(8.7,"VŠICHNI SE JÍ"),(9.3,"*SMĚJOU*"),
(10.1,"JENŽE PAK"),(10.5,"PŘILETĚL"),(10.9,"*OBŘÍ DRAK!*"),(11.9,"*RYTÍŘ?*"),(12.64,"TOHO DRAK"),(13.0,"*ODFOUKL!*"),(13.87,"*KOUZELNÍK?*"),(14.83,"VYČAROVAL"),(15.3,"*KACHNIČKU!*"),
(16.2,"DRAK SE *ROZBĚHL*"),(16.85,"PŘÍMO NA *EMU*"),(17.71,"A *ŠLÁPL*"),(18.1,"NA JEJÍ *PODLAHU*"),(19.13,"*UJELY* MU NOHY,"),(20.0,"PROJEL"),(20.3,"CELÝM *HRADEM*"),(20.93,"A SPADL"),(21.22,"DO *RYBNÍKA!*"),
(22.1,"TEĎ LEŠTÍ PODLAHU"),(22.9,"ÚPLNĚ *VŠICHNI*"),(24.1,"JENŽE *V NOCI*"),(24.62,"NĚKDO *ZABOUCHAL*"),(25.3,"NA *BRÁNU*"),(25.98,"BYL TO *DRAK!*"),(26.95,"A PŘINESL SI"),(27.6,"VLASTNÍ *MOP!*"),
(28.73,"KDO U VÁS *MAKÁ,*"),(29.88,"KDYŽ MAJÍ"),(30.2,"VŠICHNI *VOLNO?*")],
'en':[(.1,"IN THIS *CASTLE,*"),(1.2,"EVERYONE HAS"),(2.1,"THE *DAY OFF!*"),(3.73,"THE *KNIGHT*"),(4.32,"IS *SNORING*"),(5.75,"THE *WIZARD*"),(6.42,"IS TAKING *A BATH*"),(7.6,"IN HIS *CAULDRON*"),
(9.2,"AND THE *COOK*"),(9.9,"IS BUILDING"),(10.5,"A *SNOWMAN*"),(11.3,"OUT OF *DUMPLINGS!*"),(12.98,"ONLY *EMMA*"),(13.8,"IS STILL *POLISHING*"),(14.9,"THE *FLOOR*"),(16.07,"EVERYONE"),(16.6,"*LAUGHS* AT HER"),
(17.92,"BUT THEN,"),(18.9,"A *GIANT DRAGON*"),(20.4,"SHOWED UP!"),(21.62,"THE *KNIGHT?*"),(22.68,"*BLOWN AWAY!*"),(24.08,"THE *WIZARD?*"),(25.17,"HE CONJURED UP"),(26.1,"A *RUBBER DUCK!*"),
(27.72,"THE *DRAGON*"),(28.4,"*CHARGED* STRAIGHT"),(29.7,"AT *EMMA*"),(30.62,"AND *STEPPED*"),(31.3,"ON HER *FLOOR*"),(32.75,"HIS FEET *SLIPPED,*"),(34.32,"HE SLID THROUGH"),(35.1,"THE WHOLE *CASTLE*"),(36.6,"AND FELL"),(37.4,"INTO THE *POND!*"),
(38.88,"NOW *EVERYBODY*"),(39.8,"*POLISHES* THE FLOOR"),(41.72,"BUT THAT *NIGHT,*"),(42.88,"SOMEONE *KNOCKED*"),(43.8,"ON THE *GATE*"),(45.05,"IT WAS"),(45.8,"THE *DRAGON!*"),(47.37,"AND HE BROUGHT"),(48.1,"HIS OWN *MOP!*"),
(49.9,"WHO KEEPS *WORKING*"),(50.9,"WHEN EVERYONE ELSE"),(52.0,"HAS THE *DAY OFF?*")]}
K={'cs':(["RYTÍŘ","KOUZELNÍK","KUCHAŘ","EMA"],"VOLNO","MAKÁ!","LESK PODLAHY"),'en':(["KNIGHT","WIZARD","COOK","EMMA"],"DAY OFF","LOCKED IN","FLOOR SHINE")}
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
    nm,off,on,sh=K[l]; BS=chr(92); pc=" %" if l=='cs' else "%"
    def box(a,z,x,y,w,h,c,lay=2,al='',an=''): return f"Dialogue: {lay},{f(a)},{f(z)},X,{{{an or f'{BS}pos({x},{y})'}{BS}c{c}{al}{BS}p1}}{rr(w,h,min(30,h//2))}\n"
    def txt(a,z,x,y,t,fs,c,an=5,ex=''): return f"Dialogue: 6,{f(a)},{f(z)},K,{{{BS}an{an}{ex or f'{BS}pos({x},{y})'}{BS}fs{fs}{BS}c{c}}}{t}\n"
    cols=['&H6A5CE0&','&HE06A4A&','&H4E9A50&','&H2A9CF5&']; hit=[0,.35,.55,.75,.6]
    for n in range(4):
        s=n+1; a,z=ST[s]+.03,ST[s+1]-.03; h=ST[s]+hit[s]
        o+=box(a,z,208,212,680,240,'&H000000&',1,BS+'alpha&HA8&')+box(a,z,200,200,680,240,cols[n])+box(a,z,200,302,680,138,'&HFFFFFF&',3)
        o+=txt(a,z,540,252,nm[n],82,'&HFFFFFF&')
        o+=txt(a,h,540,372,"?",104,'&HB09A90&')
        o+=txt(h,z,540,372,on if n==3 else off,112,'&H2060E8&' if n==3 else '&H2C2022&',5,f"{BS}pos(540,372){BS}fscx170{BS}fscy170{BS}t(0,130,{BS}fscx100{BS}fscy100)")
    # floor shine bar: 98 -> 99 while everyone laughs, 99 before the charge, 100 when the dragon steps on it
    def bar(a,z,v,c,big=False):
        r=box(a,z,158,212,780,200,'&H000000&',1,BS+'alpha&HA8&')+box(a,z,150,200,780,200,'&HFFFFFF&')+box(a,z,190,308,700,60,'&HE2DAD6&',3)+box(a,z,190,308,int(700*v/100),60,c,4)
        r+=txt(a,z,190,256,sh,76,'&H2C2022&',4)+txt(a,z,890,256,str(v)+pc,92 if big else 84,c,6,f"{BS}pos(890,256){BS}fscx150{BS}fscy150{BS}t(0,140,{BS}fscx100{BS}fscy100)" if big else '')
        return r
    m5=ST[5]+.7; hit10=ST[10]+.5
    o+=bar(ST[5]+.03,m5,98,'&HE0A030&')+bar(m5,ST[6]-.03,99,'&HE0A030&',True)+bar(ST[9]+.03,hit10,99,'&HE0A030&')+bar(hit10,ST[11]-.03,100,'&H4AA030&',True)
    open(l+'.ass','w').write(o)
