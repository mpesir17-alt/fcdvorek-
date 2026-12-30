from timing import *
C={'cs':[(.12,"V TOMHLE *MĚSTĚ*"),(.8,"TI NAD *HLAVOU*"),(1.3,"*SVÍTÍ,*"),(1.84,"CO *DOOPRAVDY*"),(2.45,"*DĚLÁŠ!*"),(3.47,"*HONZA* VOLÁ:"),(4.43,"„UŽ JSEM"),(4.7,"*NA CESTĚ!*“"),(5.41,"A *CEDULE?*"),(6.3,"JEŠTĚ LEŽÍ"),(6.8,"*V POSTELI.*"),
(7.53,"*TETA* ŘÍKÁ:"),(8.54,"„VŮBEC SE"),(8.9,"*NEZLOBÍM.*“"),(9.55,"A *CEDULE?*"),(10.45,"ZLOBÍ SE"),(10.9,"*OD ÚTERÝ.*"),(11.71,"A *STAROSTA?*"),(12.53,"„MÁM *DŮLEŽITOU*"),(13.1,"*PORADU!*“"),(13.76,"*CEDULE:*"),(14.43,"JÍ UŽ"),(14.7,"*TŘETÍ DORT.*"),
(15.68,"VŠICHNI"),(16.0,"TY *CEDULE*"),(16.42,"*NENÁVIDĚLI.*"),(17.27,"AŽ JEDNOU"),(17.75,"SE *ZATŘÁSLA ZEM...*"),(18.67,"A PŘIŠLA"),(19.12,"*OBŘÍ PŘÍŠERA!*"),(20.07,"*ZAŘVALA* TAK,"),(21.0,"ŽE VŠICHNI"),(21.5,"*UTEKLI!*"),(22.12,"*VŠICHNI.*"),(22.78,"JENOM *HONZA* NE."),
(23.73,"TEN PŘIŠEL"),(24.2,"*ZASE POZDĚ.*"),(25.06,"PODÍVAL SE"),(25.5,"*NAHORU...*"),(26.29,"A NAD *PŘÍŠEROU*"),(26.92,"*SVÍTILO:*"),(27.73,"CHCE JENOM"),(28.3,"*KAMARÁDA.*"),(29.17,"TAK JI *OBJAL.*"),(29.99,"A KDYŽ TEĎ"),(30.5,"*HONZA* VOLÁ:"),(31.18,"„UŽ JSEM"),(31.5,"*NA CESTĚ!*“"),
(32.25,"CEDULE *SVÍTÍ:*"),(33.2,"*FAKT UŽ JEDE!*"),(34.13,"CO BY *SVÍTILO*"),(34.7,"NAD *TEBOU?*")],
'en':[(.1,"IN THIS *TOWN,*"),(1.13,"A *SIGN* ABOVE"),(1.82,"*YOUR HEAD*"),(2.42,"SHOWS WHAT YOU'RE"),(3.2,"*REALLY DOING!*"),(4.69,"*JACK* CALLS:"),(6.05,"“I'M *ON MY WAY!*”"),(7.5,"HIS *SIGN?*"),(8.76,"STILL *IN BED.*"),
(10.19,"*AUNTIE* SAYS:"),(11.32,"“I'M *NOT MAD.*”"),(12.76,"HER *SIGN?*"),(13.97,"MAD SINCE"),(14.6,"*TUESDAY.*"),(15.73,"AND THE *MAYOR?*"),(16.95,"“I'M IN A"),(17.3,"*BIG MEETING!*”"),(18.6,"HIS *SIGN?*"),(19.86,"EATING *CAKE*"),(20.6,"*NUMBER THREE.*"),
(22.1,"EVERYONE *HATED*"),(23.0,"THOSE *SIGNS.*"),(24.33,"UNTIL ONE DAY,"),(25.3,"THE *GROUND SHOOK...*"),(26.84,"AND A *GIANT*"),(27.6,"*MONSTER* SHOWED UP!"),(29.25,"IT *ROARED*"),(29.9,"SO LOUD,"),(30.6,"EVERYONE"),(31.1,"*RAN AWAY!*"),(32.42,"*EVERYONE...*"),(33.5,"EXCEPT *JACK.*"),
(34.8,"HE WAS *LATE.*"),(36.02,"*AGAIN.*"),(37.14,"HE LOOKED *UP...*"),(38.42,"AND ABOVE"),(38.95,"THE *MONSTER,*"),(39.62,"THE *SIGN* SAID:"),(41.13,"JUST WANTS"),(41.8,"*A FRIEND.*"),(42.94,"SO HE GAVE IT"),(43.65,"*A HUG.*"),
(44.71,"AND NOW, WHEN"),(45.4,"*JACK* CALLS:"),(46.85,"“I'M *ON MY WAY!*”"),(48.5,"HIS *SIGN* SAYS:"),(49.94,"HE *ACTUALLY IS!*"),(51.78,"WHAT WOULD"),(52.15,"*YOUR SIGN* SAY?")]}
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
