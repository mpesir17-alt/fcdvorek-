from PIL import ImageFont
FN=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',104)
from timing import *
C={'cs':[(33.25,"V TOMHLE *MĚSTĚ*"),(34.4,"TI NAD HLAVOU"),(34.95,"SVÍTÍ *TVŮJ VĚK.*"),(36.26,"A KAŽDÝ TI HO"),(36.9,"MŮŽE *PŘEPSAT!*"),(3.88,"*STAROSTA?*"),(4.78,"*JEDEN ROK!*"),(5.66,"*TETA?*"),(6.16,"*PĚT LET!*"),(7.0,"*HONZA?*"),(7.69,"*STO DVACET!*"),
(8.61,"JENOM *S OLDOU*"),(9.25,"TO *NIC NEDĚLÁ.*"),(10.09,"DEJ MU,"),(10.7,"*KOLIK CHCEŠ.*"),(11.69,"POŘÁD MÁ *DUDLÍK!*"),(12.9,"CELÉ MĚSTO"),(13.45,"SE MU *SMÁLO.*"),(14.34,"JENŽE PAK PŘIŠEL"),(15.05,"*OBŘÍ DINOSAURUS.*"),(16.16,"*66 MILIONŮ LET!*"),
(17.67,"TAK MU TO PŘEPSALI"),(18.6,"*NA JEDNIČKU.*"),(19.36,"A BYLO Z NĚJ"),(19.85,"*OBŘÍ MIMINO!*"),(20.71,"A ZAČALO *BREČET.*"),(21.67,"*CHRASTÍTKO?*"),(22.52,"*NIC.*"),(23.1,"*MEDVÍDEK?*"),(23.89,"*NIC!*"),(24.66,"A *OLDA?*"),(25.48,"TEN MU PŮJČIL"),(26.12,"SVŮJ *DUDLÍK.*"),
(26.99,"A BYLO *TICHO.*"),(28.32,"A *OLDA?*"),(29.43,"BEZ DUDLÍKU"),(30.22,"KONEČNĚ *DOSPĚL!*"),(31.4,"A *KOLIK LET*"),(31.95,"BY SIS *NASTAVIL TY?*")],
'en':[(.05,"IN THIS *TOWN,*"),(1.2,"*YOUR AGE* FLOATS"),(2.5,"ABOVE *YOUR HEAD.*"),(3.9,"AND *ANYONE*"),(4.7,"CAN *CHANGE IT!*"),(6.08,"*THE MAYOR?*"),(7.3,"*ONE YEAR OLD!*"),(8.62,"*AUNTIE?*"),(9.47,"*FIVE!*"),(10.72,"*JACK?*"),(11.78,"*120!*"),
(13.54,"ONLY *OLIVER*"),(14.5,"*NEVER CHANGES.*"),(15.83,"PICK *ANY NUMBER*"),(16.8,"YOU WANT."),(17.95,"HE STILL HAS"),(18.75,"HIS *PACIFIER!*"),(20.4,"THE WHOLE TOWN"),(21.3,"*LAUGHED* AT HIM."),(22.67,"BUT THEN"),(23.05,"A *GIANT DINOSAUR*"),(24.4,"SHOWED UP."),(25.43,"*66 MILLION*"),(26.9,"*YEARS OLD!*"),
(28.2,"SO THEY CHANGED IT"),(29.2,"*TO ONE.*"),(30.23,"AND GOT"),(30.8,"A *GIANT BABY!*"),(32.67,"AND IT *STARTED*"),(33.5,"*CRYING.*"),(34.68,"*A RATTLE?*"),(35.87,"*NOPE.*"),(36.88,"*A TEDDY BEAR?*"),(38.24,"*NOPE!*"),(39.28,"AND *OLIVER?*"),(40.66,"HE GAVE IT"),(41.25,"*HIS PACIFIER.*"),
(42.88,"AND IT *WENT QUIET.*"),(44.68,"AND *OLIVER?*"),(45.99,"*WITHOUT IT,*"),(46.88,"HE FINALLY"),(47.7,"*GREW UP!*"),(48.83,"SO, *WHAT AGE*"),(49.8,"WOULD *YOU* PICK?")]}
TP=r'\an8\pos(540,250)'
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
Style: C,Poppins,104,&H00FFFFFF,&H00201418,&H80000000,-1,1,11,3,2,60,60,400
Style: K,Poppins,84,&H002C2022,&H00FFFFFF,&H00000000,-1,1,0,0,5,0,0,0
Style: X,Poppins,40,&H00F4FDFF,&H00201418,&H70000000,0,1,0,0,7,0,0,0

[Events]
Format: Layer,Start,End,Style,Text
"""
    T=[at(l,t) for t,_ in cs]
    for i,(t,x) in enumerate(cs):
        a,s=T[i]; e=T[i+1][0] if i+1<len(cs) else ST[-1]
        if i+1<len(cs) and T[i+1][1]!=s: e=min(e,ST[s+1])
        if x is None: continue
        p=x.split('*'); w=FN.getlength(''.join(p)); fs=int(min(146,104*1.45*860/w)); x=''.join((r'{\c&H3FD2FF&}'+q+r'{\c&HFFFFFF&}') if k%2 else q for k,q in enumerate(p))
        o+=f"Dialogue: 5,{f(a)},{f(e-.01)},C,{{{""}\\fs{fs}\\fscx82\\fscy82\\t(0,90,\\fscx100\\fscy100)}}{x}\n"
    open(l+'.ass','w').write(o)
