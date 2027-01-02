from PIL import ImageFont
FN=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',104)
from timing import *
C={'cs':[(.13,"V TOMHLE *MĚSTĚ*"),(.7,"MUSÍŠ *SKOČIT*"),(1.3,"PŘESNĚ *DO RYTMU.*"),(2.5,"JINAK JE Z TEBE"),(3.2,"*SLEPICE!*"),(4.08,"*STAROSTA?*"),(5.03,"*TREFIL.*"),(7.26,"*HONZA?*"),(8.0,"*SLEPICE!*"),(9.0,"A *BĚTKA?*"),(10.03,"TA SE *NETREFILA*"),(10.7,"*JEŠTĚ NIKDY.*"),
(11.55,"*ZKUS TO TAKY!*"),(12.84,"*ŤUKNI,*"),(13.44,"AŽ KOSTKA"),(14.1,"DOJEDE DO *KRUHU.*"),((6,0),"*TEĎ!*"),((6,1),"*TEĎ!*"),((6,2),"*TEĎ!*"),(16.36,"JENŽE PAK PŘIŠEL"),(17.1,"*OBŘÍ HROCH.*"),(17.97,"A BUBNOVAL"),(18.5,"*DESETKRÁT* RYCHLEJI!"),
(19.85,"*STAROSTA?*"),(20.89,"*SLEPICE.*"),(21.86,"*TETA?*"),(22.55,"*SLEPICE.*"),(23.43,"*CELÉ MĚSTO?*"),(24.44,"SAMÉ *SLEPICE!*"),(25.6,"JENOM *BĚTKA*"),(26.1,"ZŮSTALA *V KLIDU.*"),(27.05,"TA UŽ *SLEPICÍ*"),(27.7,"*BÝT UMÍ.*"),
(28.5,"SNESLA *VEJCE.*"),(29.47,"HROCH NA NĚM"),(29.9,"*UKLOUZL.*"),(30.73,"A *NETREFIL SE.*"),(31.9,"A VÍŠ,"),(32.48,"*CO SE STANE,*"),(33.19,"KDYŽ SE *NETREFÍŠ?*"),((16,.34),None),(34.42,"MĚSTO *SE VRÁTILO.*"),(35.66,"A *HROCH?*"),(36.68,"TEN *TAKY*"),(37.05,"SNESL *VEJCE.*"),(37.86,"*NA RADNICI!*"),
(38.7,"A CO *TY?*"),(39.38,"TREFIL SES *TŘIKRÁT,*"),(40.5,"NEBO JSI *SLEPICE?*")],
'en':[(.05,"IN THIS *TOWN,*"),(.9,"YOU HAVE TO *JUMP*"),(1.8,"EXACTLY *ON THE BEAT.*"),(3.7,"*MISS IT,*"),(4.48,"AND YOU'RE"),(5.0,"A *CHICKEN!*"),(6.18,"THE *MAYOR?*"),(7.25,"*NAILED IT.*"),(10.58,"*JACK?*"),(11.47,"*CHICKEN!*"),(12.57,"AND *BETTY?*"),(13.58,"SHE HAS *NEVER*"),(14.4,"*HIT IT.*"),(15.14,"*NOT ONCE.*"),
(16.48,"*YOU TRY!*"),(17.81,"*TAP*"),(18.2,"WHEN THE BLOCK"),(18.9,"HITS *THE CIRCLE.*"),((6,0),"*NOW!*"),((6,1),"*NOW!*"),((6,2),"*NOW!*"),(24.05,"BUT THEN"),(24.45,"A *GIANT HIPPO*"),(25.4,"SHOWED UP."),(26.24,"AND HE DRUMMED"),(27.0,"*TEN TIMES* FASTER!"),
(28.95,"THE *MAYOR?*"),(30.0,"*CHICKEN.*"),(31.05,"*AUNTIE?*"),(32.02,"*CHICKEN.*"),(33.12,"THE *WHOLE TOWN?*"),(34.52,"ALL *CHICKENS!*"),(36.04,"ONLY *BETTY*"),(36.9,"*STAYED CALM.*"),(38.23,"SHE'S *GREAT*"),(39.0,"AT BEING *A CHICKEN.*"),
(40.46,"SHE LAID *AN EGG.*"),(42.06,"THE HIPPO"),(42.6,"*SLIPPED* ON IT."),(43.96,"AND HE *MISSED*"),(44.8,"*THE BEAT.*"),(45.89,"AND YOU KNOW"),(46.5,"*WHAT HAPPENS*"),(47.1,"WHEN YOU *MISS.*"),((16,.34),None),(48.43,"THE TOWN WAS"),(49.2,"*BACK TO NORMAL.*"),(50.48,"AND THE *HIPPO?*"),(51.76,"HE LAID"),(52.1,"*AN EGG, TOO.*"),(53.51,"ON THE *TOWN HALL!*"),
(55.25,"SO, DID YOU HIT"),(56.3,"*ALL THREE?*"),(57.63,"OR ARE YOU"),(58.05,"*A CHICKEN?*")]}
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
    T=[(ST[t[0]]+(HIT[t[1]]-.06 if t[0]==6 else t[1]),t[0]) if isinstance(t,tuple) else at(l,t) for t,_ in cs]
    for i,(t,x) in enumerate(cs):
        a,s=T[i]; e=T[i+1][0] if i+1<len(cs) else ST[-1]
        if i+1<len(cs) and T[i+1][1]!=s: e=min(e,ST[s+1])
        if x is None: continue
        p=x.split('*'); w=FN.getlength(''.join(p)); fs=int(min(146,104*1.45*860/w)); x=''.join((r'{\c&H3FD2FF&}'+q+r'{\c&HFFFFFF&}') if k%2 else q for k,q in enumerate(p))
        o+=f"Dialogue: 5,{f(a)},{f(e-.01)},C,{{{""}\\fs{fs}\\fscx82\\fscy82\\t(0,90,\\fscx100\\fscy100)}}{x}\n"
    open(l+'.ass','w').write(o)
