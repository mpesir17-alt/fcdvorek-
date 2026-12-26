from timing import *
C={'cs':[(.2,"V TOMHLE *MĚSTĚ*"),(.9,"SE *KAŽDÁ STUDIE,*"),(1.9,"KTEROU SI NĚKDO"),(2.5,"*VYMYSLÍ,*"),(3.4,"*OKAMŽITĚ*"),(3.9,"STANE *PRAVDOU*"),
(5.3,"TONDA SI VYMYSLEL,"),(6.6,"ŽE KDO CHODÍ *POZDĚ,*"),(7.8,"TEN *ROSTE*"),(9.2,"DNESKA PŘIŠEL"),(9.8,"O *HODINU* POZDĚJI"),
(11.2,"BÁRA SI VYMYSLELA,"),(12.5,"ŽE KDO *HODNĚ MLUVÍ,*"),(13.8,"JE *LEHČÍ*"),(14.2,"NEŽ *VZDUCH*"),(15.3,"UŽ JI SKORO *NEVIDÍME*"),(17.0,"ALE POŘÁD"),(17.5,"JI *SLYŠÍME*"),
(19.1,"PAN UČITEL"),(19.6,"SI VYMYSLEL,"),(20.6,"ŽE Z *DOMÁCÍCH ÚKOLŮ*"),(21.7,"*ROSTE HLAVA*"),(22.9,"TEĎ SE TŘÍDA"),(23.4,"*NEVEJDE DO DVEŘÍ*"),
(24.5,"A PAK SI EMA"),(25.1,"VYMYSLELA,"),(25.9,"ŽE *NEJCHYTŘEJŠÍ*"),(26.6,"NA SVĚTĚ JSOU *PSI*"),(28.2,"OD TÉ DOBY"),(28.7,"VŠECHNY STUDIE"),(29.4,"PÍŠE JEJÍ *PES*"),(30.7,"PRÝ MÁME"),(31.1,"HÁZET *MÍČEK*"),(32.1,"*CELÝ DEN*"),
(33.0,"JAKOU *STUDII*"),(33.6,"SI VYMYSLÍŠ *TY?*")],
'en':[(.1,"IN THIS *TOWN,*"),(1.2,"*EVERY STUDY*"),(2.1,"SOMEBODY JUST"),(2.7,"*MAKES UP*"),(3.3,"*INSTANTLY*"),(4.0,"COMES *TRUE*"),
(5.4,"TOM MADE UP"),(6.1,"THAT PEOPLE WHO"),(7.0,"ARE *ALWAYS LATE*"),(8.2,"*GROW TALLER*"),(9.6,"TODAY, HE WAS"),(10.7,"AN *HOUR LATE*"),
(12.3,"BELLA MADE UP"),(13.1,"THAT PEOPLE WHO"),(13.9,"*TALK A LOT*"),(14.9,"ARE *LIGHTER*"),(15.6,"THAN *AIR*"),(16.9,"WE CAN BARELY"),(17.7,"*SEE HER* NOW"),(19.2,"BUT WE CAN"),(19.8,"STILL *HEAR HER*"),
(21.4,"THE TEACHER"),(22.2,"MADE UP THAT"),(22.9,"*HOMEWORK*"),(23.4,"MAKES YOUR"),(24.0,"*HEAD GROW*"),(25.4,"NOW HIS CLASS"),(26.3,"*CAN’T FIT*"),(26.9,"THROUGH THE *DOOR*"),
(28.3,"THEN EMMA MADE UP"),(29.5,"THAT THE *SMARTEST*"),(30.4,"PEOPLE IN THE WORLD"),(31.5,"ARE *DOGS*"),(32.8,"NOW HER *DOG*"),(33.8,"WRITES ALL"),(34.5,"THE *STUDIES*"),(35.8,"*APPARENTLY,*"),(36.7,"WE SHOULD"),(37.1,"*THROW THE BALL*"),(38.6,"*ALL DAY*"),
(39.9,"WHAT *STUDY*"),(40.6,"WOULD YOU *MAKE UP?*")]}
# study cards: scene, two headline lines, end offset; stamp offset
K={'cs':(["podle studie, kterou jsem si","právě vymyslel"],"PRAVDA!",[(1,"LIDÉ, KTEŘÍ CHODÍ POZDĚ,","ROSTOU"),(2,"LIDÉ, KTEŘÍ HODNĚ MLUVÍ,","JSOU LEHČÍ NEŽ VZDUCH"),(3,"LIDEM, KTEŘÍ PÍŠOU ÚKOLY,","ROSTE HLAVA"),(4,"NEJCHYTŘEJŠÍ LIDÉ NA SVĚTĚ","JSOU PSI")]),
'en':(["according to a study","I just made up"],"TRUE!",[(1,"PEOPLE WHO ARE ALWAYS LATE","GROW TALLER"),(2,"PEOPLE WHO TALK A LOT","ARE LIGHTER THAN AIR"),(3,"PEOPLE WHO DO HOMEWORK","GROW BIGGER HEADS"),(4,"THE SMARTEST PEOPLE ON EARTH","ARE DOGS")])}
HIT={1:2.3,2:2.45,3:1.75,4:2.55}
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
    sub,tr,cards=K[l]
    for n,(s,h1,h2) in enumerate(cards):
        fem=l=='cs' and s in(2,4); sb=[sub[0],sub[1]+('a' if fem else '')]
        a,h,e=ST[s]+.15,ST[s]+HIT[s],ST[s]+HIT[s]+.85
        if s==1:e=ST[s]+3.2
        mv=lambda x,y:f"\\move({x},{y-420},{x},{y},0,220)\\fad(0,120)"
        R="m 30 0 l 870 0 b 890 0 900 10 900 30 l 900 252 b 900 272 890 282 870 282 l 30 282 b 10 282 0 272 0 252 l 0 30 b 0 10 10 0 30 0"
        o+=f"Dialogue: 1,{f(a)},{f(e)},X,{{{mv(98,268)}\\c&H00000000&\\alpha&HA0&\\p1}}{R}\n"
        o+=f"Dialogue: 2,{f(a)},{f(e)},X,{{{mv(90,256)}\\p1}}{R}\n"
        o+=f"Dialogue: 3,{f(a)},{f(e)},K,{{{mv(540,308)}}}{h1}\n"
        o+=f"Dialogue: 3,{f(a)},{f(e)},K,{{{mv(540,386)}\\fs116\\c&H3C3CE6&}}{h2}\n"
        o+=f"Dialogue: 3,{f(a)},{f(e)},K,{{{mv(540,456)}\\fs58\\b0\\c&H70605A&}}{sb[0]}\n"
        o+=f"Dialogue: 3,{f(a)},{f(e)},K,{{{mv(540,502)}\\fs58\\b0\\c&H70605A&}}{sb[1]}\n"
        o+=f"Dialogue: 4,{f(h)},{f(e)},K,{{\\pos(850,556)\\frz9\\fs96\\c&HFFFFFF&\\3c&H4AA317&\\bord16\\fscx260\\fscy260\\t(0,110,\\fscx100\\fscy100)\\fad(0,120)}}{tr}\n"
    open(l+'.ass','w').write(o)
