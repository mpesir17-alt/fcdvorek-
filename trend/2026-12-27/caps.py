from timing import *
C={'cs':[(.2,"V TOMHLE *MĚSTĚ*"),(1.0,"MUSÍŠ BÝT *CELÝ DEN*"),(2.1,"*PŘESNĚ TAK,*"),(3.1,"JAK RÁNO *DOPADNE*"),(3.9,"*PLYŠOVÁ OPICE*"),
(5.35,"V PONDĚLÍ DOPADLA"),(6.2,"*NA HLAVU*"),(7.2,"DO ŠKOLY SE ŠLO"),(7.9,"*PO RUKOU*"),
(8.88,"V ÚTERÝ UDĚLALA"),(9.7,"*ROZŠTĚP*"),(10.7,"DO AUTOBUSU"),(11.2,"SE VEŠEL"),(11.7,"*JEDEN ČLOVĚK*"),
(12.88,"VE STŘEDU ZŮSTALA"),(13.7,"VISET *NA LAMPĚ*"),(14.82,"A LAMPY"),(15.2,"NAJEDNOU *DOŠLY*"),
(16.1,"A VE ČTVRTEK"),(17.1,"JI *EMA* HODILA"),(17.6,"ROVNOU *DO POSTELE*"),(18.75,"*NEJLEPŠÍ DEN*"),(19.4,"V HISTORII *MĚSTA!*"),
(20.4,"JAKOU *PÓZU*"),(20.9,"BYS VYDRŽEL"),(21.4,"CELÝ DEN *TY?*")],
'en':[(.1,"IN THIS *TOWN,*"),(1.3,"YOU SPEND"),(1.9,"THE *WHOLE DAY*"),(2.9,"*EXACTLY* THE WAY"),(4.0,"THE *TOY MONKEY*"),(5.0,"*LANDS*"),
(6.13,"ON MONDAY,"),(7.1,"IT LANDED"),(7.8,"ON ITS *HEAD*"),(9.2,"EVERYONE WALKED"),(10.1,"TO SCHOOL"),(10.7,"ON THEIR *HANDS*"),
(12.1,"ON TUESDAY,"),(13.2,"IT DID *THE SPLITS*"),(14.8,"THE BUS COULD"),(15.4,"ONLY FIT"),(16.2,"*ONE PERSON*"),
(17.63,"ON WEDNESDAY,"),(18.9,"IT GOT *STUCK*"),(19.8,"ON A *STREET LAMP*"),(21.4,"AND THE TOWN"),(22.2,"*RAN OUT* OF LAMPS"),
(23.87,"THEN ON THURSDAY,"),(25.2,"*EMMA* THREW IT"),(26.1,"STRAIGHT *INTO BED*"),(27.8,"*BEST DAY*"),(28.9,"IN THE HISTORY"),(29.9,"OF THE *TOWN!*"),
(31.2,"WHAT *POSE*"),(31.9,"COULD YOU HOLD"),(32.8,"*ALL DAY?*")]}
# calendar cards
K={'cs':("DNEŠNÍ PÓZA",[("PONDĚLÍ","NA HLAVĚ"),("ÚTERÝ","ROZŠTĚP"),("STŘEDA","NA LAMPĚ"),("ČTVRTEK","V POSTELI")]),
'en':("TODAY’S POSE",[("MONDAY","HEADSTAND"),("TUESDAY","THE SPLITS"),("WEDNESDAY","LAMP HANG"),("THURSDAY","IN BED")])}
HIT={1:1.1,2:1.1,3:1.2,4:2.15}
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
    lab,goals=K[l]
    def rr(w,h,r=30): return f"m {r} 0 l {w-r} 0 b {w} 0 {w} 0 {w} {r} l {w} {h-r} b {w} {h} {w} {h} {w-r} {h} l {r} {h} b 0 {h} 0 {h} 0 {h-r} l 0 {r} b 0 0 0 0 {r} 0"
    for n,(d,g) in enumerate(goals):
        s=n+1;a,h,e=ST[s]+.05,ST[s]+HIT[s],ST[s+1]-.05
        mv=lambda x,y:f"\\move({x},{y-460},{x},{y},0,200)"
        o+=f"Dialogue: 1,{f(a)},{f(e)},X,{{{mv(208,208)}\\c&H000000&\\alpha&HA8&\\p1}}{rr(680,250)}\n"
        o+=f"Dialogue: 2,{f(a)},{f(e)},X,{{{mv(200,196)}\\c&H4040E6&\\p1}}{rr(680,250)}\n"
        o+=f"Dialogue: 3,{f(a)},{f(e)},X,{{{mv(200,300)}\\p1}}{rr(680,146)}\n"
        o+=f"Dialogue: 4,{f(a)},{f(e)},K,{{{mv(540,252)}\\fs84\\c&HFFFFFF&}}{d}\n"
        o+=f"Dialogue: 4,{f(a)},{f(h)},K,{{{mv(540,374)}\\fs76\\c&HB09A90&}}{lab}: ?\n"
        o+=f"Dialogue: 5,{f(h)},{f(e)},K,{{\\pos(540,374)\\fs112\\c&H2C2022&\\fscx190\\fscy190\\t(0,130,\\fscx100\\fscy100)}}{g}\n"
    open(l+'.ass','w').write(o)
