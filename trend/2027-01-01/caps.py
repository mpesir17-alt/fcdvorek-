from PIL import ImageFont
FN=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',104)
from timing import *
C={'cs':[(37.1,"V TOMHLE *MĚSTĚ*"),(38.25,"MŮŽEŠ *VLÉZT*"),(38.8,"DO *KAŽDÉ FOTKY!*"),(2.36,"*STAROSTA?*"),(3.33,"TEN VLEZL *K MOŘI.*"),(4.33,"*TETA?*"),(5.09,"ROVNOU *DO DORTU!*"),(6.18,"*HONZA?*"),(6.92,"AŽ *NA MĚSÍC!*"),(7.9,"A *NELA?*"),(8.74,"TA MĚLA JENOM *FOTKU,*"),(9.86,"NA KTERÉ *DRŽÍ FOTKU.*"),(11.14,"VŠICHNI SE *SMÁLI.*"),
(12.3,"JENŽE PAK PŘILEZLA"),(13.0,"*OBŘÍ CHOBOTNICE.*"),(14.07,"A LEZLA DO FOTEK *TAKY!*"),(15.62,"*MOŘE?*"),(16.37,"*VYPILA.*"),(17.02,"*DORT?*"),(17.62,"*SNĚDLA.*"),(18.4,"*MĚSÍC?*"),(19.28,"TEN SI VZALA"),(19.75,"*JAKO ČEPICI.*"),(20.56,"A TEĎ CHTĚLA"),(21.2,"*CELÉ MĚSTO!*"),
(22.24,"NELA *ZVEDLA*"),(22.8,"SVOJI *FOTKU.*"),(23.72,"A CHOBOTNICE"),(24.2,"SKOČILA *DOVNITŘ!*"),(25.29,"JENŽE V TÉ FOTCE"),(26.0,"BYLA *DALŠÍ FOTKA.*"),(27.14,"A V NÍ *DALŠÍ.*"),(28.32,"A *DALŠÍ.*"),(29.43,"A *DALŠÍ!*"),(39.88,"LEZE TAM *DODNES!*"),(31.82,"*NELA VYHRÁLA!*"),(32.86,"JENŽE *VÍŠ,*"),(33.72,"KDO DRŽÍ *TUHLE FOTKU?*"),(35.21,"DO KTERÉ FOTKY"),(35.8,"BYS VLEZL *TY?*")],
'en':[(.08,"IN THIS *TOWN,*"),(.8,"YOU CAN *CLIMB*"),(1.4,"INTO *ANY PHOTO!*"),(3.04,"THE *MAYOR?*"),(4.16,"HE CLIMBED"),(4.8,"INTO *THE SEA.*"),(6.14,"*AUNTIE?*"),(6.95,"STRAIGHT INTO *A CAKE!*"),(8.57,"*JACK?*"),(9.57,"ALL THE WAY"),(10.0,"TO *THE MOON!*"),(11.21,"AND *NELL?*"),(12.4,"SHE ONLY HAD"),(13.0,"*A PHOTO* OF HERSELF"),(13.88,"*HOLDING A PHOTO.*"),(15.3,"EVERYONE *LAUGHED.*"),
(16.69,"THEN A *GIANT*"),(17.66,"*OCTOPUS* SHOWED UP."),(19.31,"AND IT CLIMBED"),(20.0,"INTO PHOTOS, *TOO!*"),(21.71,"*THE SEA?*"),(22.83,"IT *DRANK IT.*"),(24.08,"*THE CAKE?*"),(25.14,"IT *ATE IT.*"),(26.26,"*THE MOON?*"),(27.38,"IT WORE IT"),(28.0,"*AS A HAT.*"),(29.41,"AND NOW IT WANTED"),(30.2,"*THE WHOLE TOWN!*"),
(31.87,"NELL *HELD UP*"),(32.55,"HER *PHOTO.*"),(33.71,"AND THE OCTOPUS"),(34.6,"*JUMPED RIGHT IN!*"),(36.18,"BUT *INSIDE* THAT PHOTO"),(37.4,"WAS *ANOTHER PHOTO.*"),(38.94,"AND *ANOTHER.*"),(40.04,"AND *ANOTHER.*"),(41.24,"AND *ANOTHER!*"),(42.52,"IT'S *STILL CLIMBING* TODAY!"),(44.33,"*NELL WON!*"),(45.84,"BUT DO YOU KNOW"),(46.45,"WHO'S HOLDING *THIS PHOTO?*"),(48.18,"WHICH PHOTO"),(48.8,"WOULD *YOU CLIMB INTO?*")]}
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
        p=x.split('*'); w=FN.getlength(''.join(p)); fs=122; fs=int(min(122,122*930/max(1,w*122/104))); x=''.join((r'{\c&H3FD2FF&}'+q+r'{\c&HFFFFFF&}') if k%2 else q for k,q in enumerate(p))
        o+=f"Dialogue: 5,{f(a)},{f(e-.01)},C,{{{TP if s in(14,15) else ""}\\fs{fs}\\fscx82\\fscy82\\t(0,90,\\fscx100\\fscy100)}}{x}\n"
    open(l+'.ass','w').write(o)
