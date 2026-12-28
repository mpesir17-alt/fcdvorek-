# Denní trend reels (huuss571)
Každý den má složku `trend/RRRR-MM-DD/`. `trend/log.json` = co už bylo (neopakovat námět). Vzorem je `2026-12-26`.

## Výroba
1. Zkopíruj zdrojové soubory posledního dne (bez mp4) do nového pracovního adresáře mimo repozitář a spusť `npm i`.
2. `index.html`: three.js scéna 1080x1920. Stavebnice: `B` kvádr, `G` skupina, `person`, `clock`, `bubble`, `dog`, město, brána, sníh. Scény řídí pole `DUR` a funkce `window.draw(T)`. Napiš nové scény, postavy a rekvizity pro nový námět.
3. Hlas: Speko audio_synthesize, celý scénář jedním voláním, odstavec = scéna. CZ: cartesia, hlas `82db1f84-5b96-4364-b04a-4c7ff80e2f8a` (cs). EN: soniox, hlas `Adrian` (en). Ulož jako `cs.wav` a `en.wav`. Časy slov: audio_transcribe s word_timestamps.
4. `audio.py`: nastav `D` (délky scén), `SEG` (řezy hlasu, EN zrychleno 1.12x) a zvuky. Vznikne `mix_cs.wav`, `mix_en.wav`.
5. `caps.py`: titulky podle časů slov. Vznikne `cs.ass`, `en.ass`.
6. Zkušební snímky: `node r.mjs s 0.3,2,5,...` -> s00.jpg... PROHLÉDNI je a oprav chyby.
7. Render obrazu jen jednou pro oba jazyky, ve dvou půlkách naráz: `node r.mjs v 0 415 a.mp4`, `node r.mjs v 415 KONEC b.mp4`; spojit ffmpeg concat -c copy do base.mp4.
8. Pro každý jazyk: `ffmpeg -i base.mp4 -i mix_cs.wav -vf ass=cs.ass -c:v libx264 -crf 19 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart cz.mp4`
9. Prohlédni snímky z hotových videí (titulky, ořezy).

## Co chce uživatel od 28. 12. 2026 (má přednost před starším popisem)
- Vzorem je `2026-12-28-vojaci`: příběh s hrdinou, kterému fandíš, souboj a pointa, ne jen výčet vtipů. Délka 35–45 s, střih zhruba každé 2 s.
- Osvědčená osnova: pravidlo světa -> silné schopnosti ostatních -> hrdina dostane „trapnou“ -> nepřítel, na kterého nic nefunguje -> trapná schopnost zachrání všechny -> háček na další díl -> otázka.
- `index.html` obsahuje základnu, vojáky (`sol`), obřího robota (`robot`), rozpad na kostky (`blocks`), oheň (`jet`, `flame`), blesky (`bolt`), denní/bojovou/noční oblohu (`mood`).
- Karta nahoře zabírá y 200–450 px: hlavy postav drž pod ní.
- Render jde rozdělit na dvě půlky podle počtu snímků (délka × 30).
