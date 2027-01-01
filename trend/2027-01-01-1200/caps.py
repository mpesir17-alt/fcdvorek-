from PIL import ImageFont
FN=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',104)
from timing import *
C={'cs':[(.1,"V TOMHLE *MĚSTĚ*"),(.8,"DOSTANEŠ"),(1.2,"NA NOVÝ ROK *DORT!*"),(2.4,"A NA NĚM *SVÍČKU*"),(3.1,"ZA KAŽDÝ *PRŮŠVIH!*"),(4.41,"*STAROSTA?*"),(5.49,"*JEDNA* SVÍČKA."),(6.49,"*TETA?*"),(7.05,"*TŘI.*"),(7.66,"*HONZA?*"),(8.37,"*SEDM!*"),(9.02,"A *MATĚJ?*"),(9.97,"*365!*"),(11.34,"VŠICHNI SE *SMÁLI.*"),
(12.43,"JENŽE V NOCI"),(13.0,"PŘIŠEL *OBŘÍ*"),(13.5,"*SNĚHULÁK.*"),(14.25,"JEDNOU *FOUKNUL,*"),(15.2,"A *CELÉ MĚSTO*"),(15.8,"*ZAMRZLO!*"),(16.5,"STAROSTOVA *SVÍČKA?*"),(17.86,"*ZHASLA.*"),(18.69,"*TETINY?*"),(19.42,"*ZHASLY.*"),(20.28,"*HONZOVY?*"),(21.06,"*TAKY.*"),(21.63,"SVÍTIL UŽ JENOM"),(22.4,"*MATĚJŮV DORT.*"),
(23.37,"SNĚHULÁK *FOUKAL.*"),(24.46,"A *FOUKAL.*"),(25.31,"A *FOUKAL!*"),(26.27,"JENŽE"),(26.52,"*365 PRŮŠVIHŮ*"),(28.0,"JEN TAK *NESFOUKNEŠ!*"),(29.47,"MĚSTO *ROZMRZLO.*"),(30.82,"A *SNĚHULÁK?*"),(31.87,"TEN *ROZTÁL.*"),(32.84,"ZBYL Z NĚJ JENOM"),(33.5,"TAKOVÝHLE *PRCEK.*"),
(34.84,"A TAK DOSTAL"),(35.3,"*TAKY DORT.*"),(36.12,"S *JEDNOU SVÍČKOU,*"),(37.32,"ZA SVŮJ"),(37.6,"*PRVNÍ PRŮŠVIH.*"),(38.91,"*TAK DOBŘE.*"),(39.82,"*DVĚ.*"),(40.63,"KOLIK *SVÍČEK*"),(41.2,"BYS MĚL NA DORTU *TY?*")],
'en':[(.05,"IN THIS *TOWN,*"),(1.0,"YOU GET *A CAKE*"),(1.82,"ON *NEW YEAR'S DAY!*"),(3.3,"WITH *ONE CANDLE*"),(4.3,"FOR *EVERY FLOP!*"),(6.08,"THE *MAYOR?*"),(7.18,"*ONE* CANDLE."),(8.47,"*AUNTIE?*"),(9.62,"*THREE.*"),(10.6,"*JACK?*"),(11.6,"*SEVEN!*"),(12.6,"AND *TOBY?*"),(13.83,"*365!*"),(15.95,"EVERYONE *LAUGHED.*"),
(17.41,"BUT *THAT NIGHT,*"),(18.3,"A *GIANT SNOWMAN*"),(19.5,"SHOWED UP."),(20.51,"HE BLEW *ONCE,*"),(21.5,"AND THE *WHOLE TOWN*"),(22.58,"*FROZE!*"),(23.76,"THE MAYOR'S *CANDLE?*"),(25.31,"*OUT.*"),(26.26,"*AUNTIE'S?*"),(27.38,"*OUT.*"),(28.34,"*JACK'S?*"),(29.48,"*OUT, TOO.*"),(30.7,"ONLY *TOBY'S CAKE*"),(31.8,"WAS *STILL GLOWING.*"),
(33.25,"THE SNOWMAN *BLEW.*"),(35.07,"AND *BLEW.*"),(36.46,"AND *BLEW!*"),(37.84,"BUT YOU CAN'T"),(38.4,"JUST BLOW OUT"),(39.25,"*365 FLOPS!*"),(41.82,"THE TOWN *THAWED.*"),(43.5,"AND THE *SNOWMAN?*"),(44.94,"HE *MELTED.*"),(46.1,"*THIS LITTLE GUY*"),(46.95,"WAS ALL THAT WAS *LEFT.*"),
(48.79,"SO HE GOT"),(49.3,"*A CAKE, TOO.*"),(50.75,"WITH *ONE CANDLE,*"),(51.88,"FOR HIS"),(52.2,"*VERY FIRST FLOP.*"),(53.97,"*OKAY, FINE.*"),(55.35,"*TWO.*"),(56.35,"HOW MANY *CANDLES*"),(57.2,"WOULD BE ON *YOUR CAKE?*")]}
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
        p=x.split('*'); w=FN.getlength(''.join(p)); fs=int(min(146,104*1.45*860/w)); x=''.join((r'{\c&H3FD2FF&}'+q+r'{\c&HFFFFFF&}') if k%2 else q for k,q in enumerate(p))
        o+=f"Dialogue: 5,{f(a)},{f(e-.01)},C,{{{""}\\fs{fs}\\fscx82\\fscy82\\t(0,90,\\fscx100\\fscy100)}}{x}\n"
    open(l+'.ass','w').write(o)
