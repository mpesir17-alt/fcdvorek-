from PIL import ImageFont
FN=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',104)
from timing import *
C={'cs':[(.13,"V TOMHLE *MĚSTĚ*"),(.85,"TI NA *SILVESTRA*"),(1.5,"VYLETÍ *Z KRABIČKY*"),(2.3,"*CELÝ TVŮJ ROK!*"),(3.46,"*STAROSTA?*"),(4.51,"OBŘÍ *ZLATÝ POHÁR!*"),(5.93,"*TETA?*"),(6.72,"OPRAVDOVÁ *RAKETA!*"),(8.1,"*HONZA?*"),(9.03,"ŽIVÝ *DINOSAURUS!*"),
(10.3,"A *EMA?*"),(11.44,"JEDNO MALÉ *PÍRKO.*"),(12.62,"VŠICHNI SE *SMÁLI.*"),(13.8,"JENŽE *MINUTU*"),(14.3,"PŘED *PŮLNOCÍ*"),(14.9,"SE *ZASTAVILY HODINY.*"),(16.36,"NA *VĚŽ* VYLEZL"),(17.0,"OBŘÍ *YETI*"),(17.85,"A *DRŽEL RUČIČKY!*"),(19.15,"DOKUD JE *NEPUSTÍ,*"),(20.25,"NOVÝ ROK *NEPŘIJDE.*"),
(21.51,"*POHÁR?*"),(22.38,"*NIC.*"),(23.18,"*RAKETA?*"),(24.04,"*NIC.*"),(24.8,"*DINOSAURUS?*"),(26.01,"TEN RADŠI *UTEKL.*"),(27.15,"ZBYLO JENOM *PÍRKO.*"),(28.4,"EMA *FOUKLA...*"),(29.31,"A PÍRKO LETĚLO"),(29.97,"*NAHORU...*"),(30.73,"ROVNOU YETIMU"),(31.4,"*DO NOSU!*"),(32.12,"*HEPČÍ!*"),
(32.97,"YETI *ODLETĚL*"),(33.72,"AŽ DO *PŘÍŠTÍHO ROKU.*"),(34.79,"A ODBILA *PŮLNOC!*"),(36.09,"EMA UŽ MÁ *KRABIČKU*"),(37.1,"NA *DALŠÍ ROK.*"),(37.94,"A NĚCO"),(38.4,"SE V NÍ *HÝBE...*"),(39.38,"CO BY *VYLETĚLO*"),(40.0,"*Z TÉ TVOJÍ?*")],
'en':[(.08,"IN THIS *TOWN,*"),(.85,"ON *NEW YEAR'S EVE,*"),(1.94,"YOUR *WHOLE YEAR*"),(3.0,"*JUMPS OUT* OF A BOX!"),(4.73,"THE *MAYOR?*"),(5.83,"A *GIANT*"),(6.6,"*GOLDEN TROPHY!*"),(8.4,"*AUNTIE?*"),(9.33,"A REAL *ROCKET!*"),(11.17,"*JACK?*"),(11.99,"A LIVE *DINOSAUR!*"),
(14.06,"AND *EMMA?*"),(15.14,"ONE LITTLE *FEATHER.*"),(16.72,"EVERYONE *LAUGHED.*"),(18.22,"BUT *ONE MINUTE*"),(18.9,"BEFORE *MIDNIGHT,*"),(20.03,"THE CLOCK *STOPPED.*"),(21.64,"A GIANT *YETI*"),(22.7,"HAD CLIMBED"),(23.3,"*THE TOWER,*"),(24.14,"AND HE WAS HOLDING"),(24.9,"THE *CLOCK'S HANDS!*"),(26.56,"UNTIL HE *LETS GO,*"),(27.79,"THERE'S *NO NEW YEAR.*"),
(29.59,"THE *TROPHY?*"),(30.87,"*NOTHING.*"),(31.93,"THE *ROCKET?*"),(33.08,"*NOTHING.*"),(34.2,"THE *DINOSAUR?*"),(35.52,"*RAN AWAY.*"),(37.0,"ONLY THE *FEATHER*"),(37.7,"WAS *LEFT.*"),(38.85,"EMMA *BLEW...*"),(39.98,"AND THE FEATHER"),(40.7,"*FLOATED UP...*"),(42.0,"RIGHT INTO"),(42.55,"THE YETI'S *NOSE!*"),(44.12,"*ACHOO!*"),
(45.49,"THE YETI *FLEW*"),(46.4,"ALL THE WAY"),(47.0,"INTO *NEXT YEAR.*"),(48.42,"AND THE CLOCK"),(49.0,"STRUCK *MIDNIGHT!*"),(50.45,"EMMA ALREADY"),(51.1,"HAS *HER BOX*"),(51.9,"FOR *NEXT YEAR.*"),(53.25,"AND SOMETHING *INSIDE*"),(54.3,"IS *MOVING...*"),(55.67,"WHAT WOULD"),(56.0,"*JUMP OUT* OF YOURS?")]}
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
        p=x.split('*'); w=FN.getlength(''.join(p)); fs=122; x=''.join((r'{\c&H3FD2FF&}'+q+r'{\c&HFFFFFF&}') if k%2 else q for k,q in enumerate(p))
        o+=f"Dialogue: 5,{f(a)},{f(e-.01)},C,{{\\fs{fs}\\fscx82\\fscy82\\t(0,90,\\fscx100\\fscy100)}}{x}\n"
    open(l+'.ass','w').write(o)
