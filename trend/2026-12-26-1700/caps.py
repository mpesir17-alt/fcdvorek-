from timing import *
C={'cs':[(.15,"V TOMHLE *MĚSTĚ*"),(.8,"SE TI SPLNÍ *VŠECHNO,*"),(1.97,"CO SI *PŘIPNEŠ*"),(2.6,"NA *NÁSTĚNKU*"),(3.6,"JENŽE *DOSLOVA!*"),
(5.1,"TONDA SI PŘIPNUL"),(5.9,"*VĚTŠÍ DŮM*"),(6.7,"A *MÁ HO!*"),(7.9,"JENOM UŽ"),(8.2,"NEDOSÁHNE NA *KLIKU*"),
(9.45,"BÁRA CHTĚLA"),(10.0,"*VÍC CESTOVAT*"),(11.17,"TEĎ JÍ KAŽDÉ RÁNO"),(12.1,"*ODJEDE DŮM*"),(12.98,"NAŠTĚSTÍ"),(13.6,"*I S NÍ*"),
(14.6,"KUBA CHTĚL BÝT"),(15.2,"KONEČNĚ *VE FORMĚ*"),(16.68,"A TAKY ŽE *JE*"),(17.95,"VE FORMĚ"),(18.4,"*NA CUKROVÍ!*"),
(19.55,"A *EMA?*"),(20.62,"TA SI PŘIPNULA JENOM"),(21.4,"*FOTKU S KAMARÁDY*"),(22.6,"ZA MINUTU BYLI"),(23.2,"*VŠICHNI U NÍ*"),(24.15,"I S *DOMEM!*"),
(25.2,"CO SI NA NÁSTĚNKU"),(26.0,"PŘIPNEŠ *TY?*")],
'en':[(.1,"IN THIS *TOWN,*"),(.9,"*EVERYTHING* YOU PIN"),(2.0,"ON YOUR *VISION BOARD*"),(2.9,"COMES *TRUE*"),(4.15,"BUT *LITERALLY!*"),
(5.7,"TOM PINNED"),(6.3,"A *BIGGER HOUSE*"),(7.65,"AND HE *GOT IT!*"),(8.97,"HE JUST CAN’T REACH"),(9.9,"THE *DOORKNOB*"),(10.5,"ANYMORE"),
(11.6,"BELLA WANTED"),(12.2,"TO *TRAVEL MORE*"),(13.75,"NOW HER *HOUSE*"),(14.7,"*DRIVES OFF*"),(15.3,"EVERY MORNING"),(16.48,"LUCKILY,"),(17.1,"WITH *HER ON IT*"),
(18.48,"JAKE WANTED"),(19.1,"TO FINALLY GET"),(20.0,"*IN SHAPE*"),(21.13,"AND NOW *HE IS*"),(22.96,"IN A *STAR SHAPE!*"),
(24.78,"AND *EMMA?*"),(25.9,"SHE ONLY PINNED"),(26.7,"A *PHOTO*"),(27.2,"OF HER *FRIENDS*"),(28.57,"ONE MINUTE LATER,"),(29.6,"THEY WERE *ALL*"),(30.4,"AT *HER PLACE*"),(31.88,"*HOUSE INCLUDED!*"),
(33.55,"WHAT WOULD YOU"),(34.0,"PIN ON *YOURS?*")]}
# vision board vs reality tags
K={'cs':("NA NÁSTĚNCE","REALITA",["VĚTŠÍ DŮM","VÍC CESTOVAT","BÝT VE FORMĚ","KAMARÁDI"]),
'en':("VISION BOARD","REALITY",["BIGGER HOUSE","TRAVEL MORE","GET IN SHAPE","FRIENDS"])}
HIT={1:1.75,2:1.8,3:4.0,4:2.98}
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
    vb,re_,goals=K[l]
    def rr(w,h,r=30): return f"m {r} 0 l {w-r} 0 b {w} 0 {w} 0 {w} {r} l {w} {h-r} b {w} {h} {w} {h} {w-r} {h} l {r} {h} b 0 {h} 0 {h} 0 {h-r} l 0 {r} b 0 0 0 0 {r} 0"
    for n,g in enumerate(goals):
        s=n+1;a,h,e=ST[s]+.12,ST[s]+HIT[s],ST[s+1]-.05
        mv=lambda x,y:f"\\move({x},{y-420},{x},{y},0,220)"
        o+=f"Dialogue: 1,{f(a)},{f(h)},X,{{{mv(168,268)}\\c&H000000&\\alpha&HA0&\\p1}}{rr(760,236)}\n"
        o+=f"Dialogue: 2,{f(a)},{f(h)},X,{{{mv(160,256)}\\p1}}{rr(760,236)}\n"
        o+=f"Dialogue: 3,{f(a)},{f(h)},K,{{{mv(540,308)}\\fs62\\c&H8A6A78&}}{vb}\n"
        o+=f"Dialogue: 3,{f(a)},{f(h)},K,{{{mv(540,408)}\\fs122\\c&H3C3CE6&}}{g}\n"
        o+=f"Dialogue: 4,{f(h)},{f(e)},K,{{\\pos(540,320)\\frz4\\fs150\\c&HFFFFFF&\\3c&H3C3CE6&\\bord24\\fscx240\\fscy240\\t(0,120,\\fscx100\\fscy100)}}{re_}\n"
    open(l+'.ass','w').write(o)
