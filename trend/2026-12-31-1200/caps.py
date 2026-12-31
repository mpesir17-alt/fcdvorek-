from PIL import ImageFont
FN=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',104)
from timing import *
C={'cs':[(.1,"V TOMHLE *MĚSTĚ*"),(.75,"TI CELÝ *NOVÝ ROK*"),(1.42,"VYBERE *KULIČKA!*"),(2.6,"*STAROSTA?*"),(3.6,"*ZLATÝ HRAD!*"),(4.7,"*TETA?*"),(5.3,"HORA *KOBLIH!*"),(6.12,"*HONZA?*"),(6.82,"ŽIVÝ *SLON!*"),(7.8,"A *VÍTEK?*"),(8.64,"*DÍRA.*"),(9.42,"OBYČEJNÁ *DÍRA.*"),(10.72,"VŠICHNI SE *SMÁLI.*"),
(11.92,"JENŽE PAK SI"),(12.4,"PŘIŠEL HODIT"),(12.95,"I *OBR.*"),(13.37,"A JEHO *KOULE*"),(14.02,"BYLA *VĚTŠÍ*"),(14.55,"NEŽ *RADNICE!*"),(15.21,"VALILA SE"),(15.85,"ROVNOU *NA MĚSTO!*"),(16.98,"*HRAD?*"),(17.79,"*PLACKA.*"),(18.62,"*KOBLIHY?*"),(19.36,"*PLACKA.*"),(19.97,"*SLON?*"),(20.98,"TEN RADŠI *UTEKL.*"),(22.1,"ZBYLA JENOM *DÍRA.*"),
(23.3,"VÍTEK JI *POLOŽIL*"),(24.05,"NA *SILNICI...*"),(24.86,"A *ZAVŘEL OČI.*"),(25.7,"*ŽBLUŇK!*"),(26.61,"*TREFA!*"),(27.28,"OBR SKÁKAL"),(27.9,"*RADOSTÍ.*"),(28.61,"*VYHRÁL!*"),(29.31,"*A CO?*"),(29.94,"*KAMARÁDA*"),(30.45,"NA *CELÝ ROK.*"),(31.23,"JENŽE *VÍŠ,*"),(32.07,"KDE TA KOULE"),(32.6,"*VYPADLA?*"),(33.49,"CO BY PADLO *TOBĚ?*")],
'en':[(.08,"IN THIS *TOWN,*"),(1.0,"A LITTLE *BALL*"),(1.82,"PICKS YOUR"),(2.32,"*WHOLE NEW YEAR!*"),(3.9,"THE *MAYOR?*"),(4.81,"A *GOLDEN CASTLE!*"),(6.31,"*AUNTIE?*"),(7.15,"A MOUNTAIN"),(7.75,"OF *DONUTS!*"),(9.01,"*JACK?*"),(10.01,"A LIVE *ELEPHANT!*"),(11.85,"AND *LEO?*"),(13.1,"*A HOLE.*"),(14.18,"JUST A *HOLE.*"),(15.67,"EVERYONE *LAUGHED.*"),
(17.11,"THEN A *GIANT*"),(18.1,"CAME TO PLAY, TOO."),(19.68,"AND HIS *BALL*"),(20.55,"WAS *BIGGER*"),(21.12,"THAN THE *TOWN HALL!*"),(22.66,"IT ROLLED"),(23.2,"STRAIGHT AT"),(23.95,"*THE TOWN!*"),(25.08,"THE *CASTLE?*"),(26.12,"*FLAT.*"),(27.13,"THE *DONUTS?*"),(28.26,"*FLAT.*"),(29.26,"THE *ELEPHANT?*"),(30.4,"*RAN AWAY.*"),(31.59,"ONLY *THE HOLE*"),(32.42,"WAS *LEFT.*"),
(33.4,"LEO *PUT IT DOWN*"),(34.3,"ON *THE ROAD...*"),(35.36,"AND *CLOSED HIS EYES.*"),(36.95,"*PLOP!*"),(37.91,"*HOLE IN ONE!*"),(39.33,"THE *GIANT*"),(39.92,"*JUMPED FOR JOY.*"),(41.37,"*HE WON!*"),(42.51,"HIS *PRIZE?*"),(43.79,"*A FRIEND*"),(44.45,"FOR THE *WHOLE YEAR.*"),(46.06,"BUT DO YOU KNOW"),(46.6,"WHERE THE BALL"),(47.02,"*CAME OUT?*"),(47.97,"WHAT WOULD"),(48.2,"*YOUR BALL* PICK?")]}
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
        p=x.split('*'); w=FN.getlength(''.join(p)); fs=122; fs=int(min(122,122*930/max(1,w*122/104))); x=''.join((r'{\c&H3FD2FF&}'+q+r'{\c&HFFFFFF&}') if k%2 else q for k,q in enumerate(p))
        o+=f"Dialogue: 5,{f(a)},{f(e-.01)},C,{{\\fs{fs}\\fscx82\\fscy82\\t(0,90,\\fscx100\\fscy100)}}{x}\n"
    open(l+'.ass','w').write(o)
