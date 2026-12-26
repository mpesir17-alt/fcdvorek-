import numpy as np
D=[4.4,4.9,4.5,5.7,5.3,2.9]; ST=np.cumsum([0]+D)
# (scene, original start s, text) ; * = highlight
C={'cs':(1,[0,4.22,8.62,12.88,17.55,22.42],[24]+[], [
(0,.1,"V TOMHLE *MĚSTĚ*"),(0,.7,"ZA TEBOU"),(0,1.2,"DO *NOVÉHO ROKU*"),(0,1.8,"JDE *VŠECHNO,*"),(0,2.7,"CO JSI *NENECHAL*"),(0,3.3,"V TOM STARÉM"),
(1,4.3,"MAREK SI NECHAL"),(1,5.0,"SVOJE"),(1,5.55,"*„JEŠTĚ PĚT MINUT“*"),(1,6.8,"TEĎ ZA NÍM SKÁČE"),(1,7.5,"*DVANÁCT BUDÍKŮ*"),
(2,8.7,"KLÁRA SI NECHALA"),(2,9.4,"*HÁDKY Z INTERNETU*"),(2,11.0,"TA POSLEDNÍ"),(2,11.5,"JE *VĚTŠÍ*"),(2,11.9,"NEŽ JEJÍ *DŮM*"),
(3,13.0,"PAN NOVÁK SI NECHAL"),(3,13.9,"KRABICI"),(3,14.65,"*„TO SE JEŠTĚ BUDE HODIT“*"),(3,16.1,"TEĎ JICH JE"),(3,16.5,"*STO ČTYŘICET*"),
(4,17.6,"JENOM *EMA*"),(4,18.1,"PROŠLA BRÁNOU"),(4,18.7,"*NALEHKO*"),(4,19.6,"ŠEL ZA NÍ"),(4,20.1,"JEN JEJÍ *PES*"),(4,21.1,"TOHO SI NECHALA"),(4,21.7,"*SCHVÁLNĚ*"),
(5,22.5,"CO NECHÁŠ"),(5,22.95,"VE *STARÉM ROCE* TY?")]),
'en':(1.12,[0,4.9,10.6,15.4,21.95,28.1],[],[
(0,.1,"IN THIS *TOWN,*"),(0,1.1,"EVERYTHING"),(0,1.65,"YOU *DON’T LEAVE*"),(0,2.3,"*BEHIND*"),(0,3.05,"FOLLOWS YOU"),(0,3.6,"INTO THE *NEW YEAR*"),
(1,5.1,"MARK KEPT HIS"),(1,6.1,"*“FIVE MORE MINUTES”*"),(1,7.9,"NOW *TWELVE*"),(1,8.6,"*ALARM CLOCKS*"),(1,9.4,"HOP AFTER HIM"),
(2,10.8,"CLAIRE KEPT HER"),(2,11.6,"*INTERNET ARGUMENTS*"),(2,13.0,"THE LATEST ONE"),(2,13.7,"IS *BIGGER*"),(2,14.2,"THAN HER *HOUSE*"),
(3,15.6,"MISTER NOVAK"),(3,16.5,"KEPT A BOX HE"),(3,17.65,"*“MIGHT NEED SOMEDAY”*"),(3,19.5,"NOW THERE ARE"),(3,20.2,"*A HUNDRED AND FORTY*"),
(4,22.2,"ONLY *EMMA*"),(4,22.9,"WALKED THROUGH"),(4,23.45,"THE GATE"),(4,23.8,"WITH *NOTHING*"),(4,25.0,"JUST HER *DOG*"),(4,26.4,"SHE KEPT HIM"),(4,26.95,"*ON PURPOSE*"),
(5,28.3,"WHAT ARE YOU *LEAVING*"),(5,29.1,"IN THE *OLD YEAR?*")])}
f=lambda t:f"0:00:{t:05.2f}"
for l,(sp,a,_,cs) in C.items():
    o="[Script Info]\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: C,Poppins,88,&H00FFFFFF,&H00201418,&H80000000,-1,1,9,3,2,120,120,470\n\n[Events]\nFormat: Layer,Start,End,Style,Text\n"
    T=[ST[s]+.1+(t-a[s])/sp for s,t,_ in cs]
    for i,(s,t,x) in enumerate(cs):
        e=T[i+1] if i+1<len(cs) else ST[-1]
        if i+1<len(cs) and cs[i+1][0]!=s: e=min(e,ST[s+1])
        p=x.split('*'); x=''.join((r'{\c&H3FD2FF&}'+q+r'{\c&HFFFFFF&}') if k%2 else q for k,q in enumerate(p))
        o+=f"Dialogue: 0,{f(T[i])},{f(e-.01)},C,{{\\fscx82\\fscy82\\t(0,90,\\fscx100\\fscy100)}}{x}\n"
    open(l+'.ass','w').write(o)
