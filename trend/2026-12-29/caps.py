from timing import *
C={'cs':[(.1,"V TOMHLE *MĚSTĚ*"),(.75,"STAČÍ *VYMĚNIT*"),(1.33,"JEDNO *PÍSMENO*"),(2.38,"A Z *LESA*"),(3.1,"JE *PES!*"),(3.7,"Z *OSLA*"),(4.32,"JE *OREL!*"),(5.06,"A Z *MÍČE?*"),(6.05,"*MEČ!*"),
(6.93,"KAŽDÉ DÍTĚ"),(7.52,"DOSTANE"),(7.85,"JEDNO *PÍSMENO*"),(8.88,"*VAŠEK*"),(9.2,"DOSTAL *M*"),(10.4,"A TO SE"),(10.78,"NEHODILO"),(11.2,"*VŮBEC K NIČEMU*"),
(12.3,"JENŽE PAK"),(12.72,"PŘILETĚL"),(13.08,"*OBŘÍ DRAK!*"),(14.2,"*PES?*"),(14.85,"SCHOVAL SE"),(15.88,"*OREL?*"),(16.55,"ULETĚL"),(17.25,"A PAK SI *VAŠEK*"),(17.9,"VŠIML *CEDULKY*"),(18.6,"NA JEHO *KRKU*"),
(19.37,"*ROZBĚHL* SE,"),(20.36,"*VYSKOČIL*"),(21.15,"A *PŘILEPIL*"),(21.75,"TAM *M!*"),(22.74,"A Z *DRAKA*"),(23.15,"BYL *MRAK!*"),(23.98,"*VAŠEK*"),(24.3,"BYL *HRDINA*"),(24.8,"A CELÉ *MĚSTO*"),(25.48,"TANCOVALO"),(26.0,"*V DEŠTI*"),
(26.8,"JENŽE *V NOCI*"),(27.42,"SE TO *PÍSMENO*"),(28.0,"*ODLEPILO*"),(28.85,"JAKÉ *PÍSMENO*"),(29.7,"BYS TAM DAL"),(30.2,"*TY?*")],
'en':[(.1,"IN THIS *TOWN,*"),(.9,"YOU ONLY HAVE"),(1.55,"TO SWAP"),(2.0,"*ONE LETTER*"),(3.16,"AND A *HOUSE*"),(3.72,"BECOMES"),(4.08,"A *MOUSE!*"),(4.99,"A *BOAT*"),(5.42,"BECOMES"),(5.82,"A *GOAT!*"),(6.91,"AND A *CAR?*"),(8.1,"A *CAT!*"),
(9.22,"EVERY *KID*"),(9.92,"GETS"),(10.2,"*ONE LETTER*"),(11.23,"*MAX*"),(11.6,"GOT A *P*"),(12.73,"AND IT WAS"),(13.2,"TOTALLY"),(13.6,"*USELESS*"),(14.81,"BUT THEN,"),(15.6,"A *GIANT BEAR*"),(16.6,"SHOWED UP!"),
(17.69,"THE *MOUSE?*"),(18.8,"HID"),(19.7,"THE *GOAT?*"),(20.7,"RAN AWAY"),(22.01,"THEN *MAX*"),(22.5,"SPOTTED"),(22.9,"THE *NAME TAG*"),(23.62,"ON ITS *NECK*"),(24.79,"HE *RAN,*"),(25.6,"HE *JUMPED,*"),(26.42,"AND HE STUCK"),(27.1,"ON THE *P!*"),
(28.33,"AND THE *BEAR*"),(28.9,"BECAME"),(29.28,"A *PEAR!*"),(30.4,"*MAX*"),(30.8,"WAS A *HERO*"),(31.8,"AND THE"),(32.0,"WHOLE *TOWN*"),(32.8,"*DANCED*"),(33.2,"AROUND THE *PEAR*"),(34.57,"BUT THAT *NIGHT,*"),(35.58,"THE *LETTER*"),(36.0,"*FELL OFF*"),
(37.12,"WHICH *LETTER*"),(37.72,"WOULD"),(37.9,"*YOU* PUT"),(38.2,"*THERE?*")]}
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
    open(l+'.ass','w').write(o)
