# Instruktioner för agenter

Läs detta innan du ändrar något. Riktiga barn spelar spelet, och **allt som pushas till `main` går ut till dem direkt**.

## Regler

1. **Förstör aldrig sparade djur.** De finns bara i `localStorage` på barnens iPad. Behåll nycklar, id:n och fältnamn, eller konvertera gammal data. Ta inte bort en del ur `D` och byt inte dess nyckel, eftersom sparade djur pekar på den.
2. **Inga personuppgifter i förrådet.** Det är publikt. Barnens namn får inte finnas i kod, tester, commits eller dokumentation.
3. **All text i spelet är på svenska**, kort och enkel. En 6-åring ska klara sig på bilder och symboler.
4. **Snällt innehåll:** ingen död, inget blod, ingen reklam, inga köp, ingen kontakt med andra på nätet. Stora djur knuffas bara.
5. **Evolutionen ska stämma i stora drag.** Kontrollera fakta och årtal innan du ändrar eller lägger till stadier.
6. **Egna figurer.** Kopiera inte figurer, namn eller grafik från andra spel.
7. Peka fungerar på iPad: knappar minst 44 px, inget som kräver tangentbord eller hovring. Nypzoom är avstängd med flit.
8. Kör testerna före push. Ändra `index.html` direkt, utan byggsteg eller minifiering.

## Koden i `index.html`

Skriptet ligger i ett block `{ ... }` sist i filen. Avsnitten har rubrikkommentarer (`// Delar`, `// Sparat`, `// Rita djur`, `// Bygge`, `// Världar`, `// Boet`, `// Ursörjan`, `// Styrning`, `// Spelare`).

Lägen (`mode`, byts med `go()`): `cell` (alla evolutionsstadier), `build`, `play`, `bo`. `loop()` anropar rätt steg- och ritfunktion.

| Vad | Var |
|---|---|
| Djurdelar | `D`: `n` namn, `k` flik (`o` ögon, `m` mun, `b` ben och armar, `v` vingar, `e` huvud, `r` rygg och svans), `s` egenskaper, `d` ritfunktion, eller `leg`/`w`/`f` för ben. Flaggor: `lock` (kräver ägg), `pw` superkraft, `fly`, `light`, `dig`, `out` (pekar utåt), `far` (kopia bakom kroppen), `back`, `front` |
| Kroppar, färger, mönster | `BODY` (alltid fem noder), `COL`, `PAT` (mönstren ritas i `drawC`) |
| Egenskaper | `SX` (namn, färg, symbol) och `stats()` (0–10) |
| Superkrafter | `PW` och `power()` |
| Världar | `WS`, äggens krav i `need`, ledtrådar i `HINT`, villkor i `can()`/`okPart()`, miljö i `deco()` |
| Evolutionsstadier | Ordning `SQ` = 0 cell, .25 cellflock, .5 manet, .75 urmask, 1 fisk, 1.5 grundvik, 2 groddjur. Texter `INF`, mat per steg `NEZ`, val `UP`/`colonyParts`/`UM`/`UB`/`UF`/`shoalParts`/`UA`, effekter `EF` och `ef()`, ritning `DR` |
| Livets träd | `PATH` (vägarna `fisk`, `black`, `led`), `ALL` (alla `st`), `fork()` (valet efter urmasken), `sideOpt`, `sideBody()` (färdigt djur), `sideLine()` (karta). Sidostadier: 10 Skalhavet, 11 Bläckfiskrevet, 20 Trilobitbottnen, 21 Mosslandet. `SQ` är bara fiskvägen och styr också quizets ämnen, så lägg inte in sidostadier där |
| Fynd | `trails`, `placeFind`, `findStep`, `drawFind` och `mates` |
| Unikt per stadium | `UNI` (egenskaper som bara verkar i sitt stadium, logik i `cellStep`, utseende i `marks`), `facts` (ett faktum per steg), `evoParts` (delen för tre fynd). Celldelning styrs av `soup.cells` och `ce.ready`, pulssimning av `ce.wait` och `ce.pulse` |
| Djurets historia | `saga()`: valen sparas i djurets `saga` |
| Från sump till land | `land()` översätter valen till riktiga delar |
| Årstider | Bara Ängen (`wi===0`). `AR` (färger och texter), `season()`, `seasonStep()`, `vinWin()`. Tre sätt i `VIN`: `pals` (Värme 3), `flytt` (Flyga 3), `ide` (sex frukter på hösten). `season()` ändrar färgerna i `WS[0]` |
| Släktträd | `tree()` |
| Arv | `child()`, `grow()` (unge och vuxen) |
| Startskärm och meny | `pShow()` väljer spelare, `oppna()` laddar och visar `hem()`, `resa()` fortsätter, `nytt()` frågar innan `S.soup` ersätts. `S.soup` kan alltså finnas även i läge `build` och `play`. Ersätt den aldrig utan att gå via `nytt()`. Öppna val (`#pick`, `#dBr`) hör till resan: `hem()` stänger dem och `resa()` öppnar dem igen |
| Spelare | `playAs()`, `pShow()`, `restartProfile()` |

### Lägga till en del

Lägg en rad i `D` med `s`, `n`, `k` och `d`. Den dyker upp i rätt flik, i slumpade djur och i arvet av sig själv. Justera ikonstorleken i `IS` om den blir för stor. Obs: vännerna i världarna slumpas fram med fast frö ur olåsta delar, så nya olåsta delar kan ändra hur de ser ut.
Antalet låsta delar ska vara lika med antalet ägg (nu 15).

### Lägga till en värld

Lägg till i `WS` och rita miljön i `deco()`. Uppdatera summorna `/15` i `hud()` och antalet låsta delar.

### Lägga till en egenskap i ett stadium

Varje stadium ska kännas eget. Lägg till i rätt valtabell och ge gärna en ny effekt i `UNI` i stället för att döpa om en befintlig. `choose()` visar alltid minst en unik. Skriv ett test i `tests/egenskaper.py`. Kom ihåg att `S.soup` är `null` medan rutan "Upp på land" visas.

## Sparad data

- `knasdjur-sp`: spelarna, `[{id, name, ok, r1}]`
- `knasdjur` (spelare med id `1`) och `knasdjur-<id>`: `{list, cur, un, eggs, pals, snd, soup, quiz, read, evo, grenar, vin}`. `evo` är nycklar ur `evoParts`, `grenar` är vilka grenar som provats, `vin` är vintersätt som klarats
- `knasdjur-bak-<id>`: säkerhetskopia från "Börja om från början"
- `knasdjur-auto-<id>` innehåller en tidigare fungerande sparning från `snapshot`. Spara huvudfilen först. Manuell omstart använder fortfarande sin egen nyckel.
- `knasdjur-original-<id>` bevarar en oläsbar originalfil vid återställning. Den får inte ersättas av en annan skadad fil.
- Filformatet är JSON med `format` KnasDjuren, `version` 1, `date` i millisekunder och `game` för en profil. Håll `validTransfer`, `unpackGame` och `decodeGame` i synk. Importera bara efter validering och förhandsvisning.
- Ett djur: `{id, name, a, b, pat, sp: fem noder {x,y,r}, ps: delar {t,i,dx,dy,s,a,c}, fam, ung, growth, saga, gren}`
- `soup`: pågående evolution, `{st, lv, n, pk, ts, up, finds, cells, fork}`. `fork` betyder att grenvalet väntar. Saknat `finds` betyder noll fynd i aktuellt steg.

`growth` lagras på djuret från 0 till 1. Saknat värde ger 0. Gamla `r1` kan finnas kvar men används inte för att nollställa någon profil.

`readP` ger `null` om nyckeln saknas, `undefined` vid läsfel och annars speldata. Håll isär dessa fall. Vid ändringar av djur eller sparformat, uppdatera `validAnimal` och `decodeGame` och prova äldre sparningar. `pending` håller ändringar i minnet tills `flush` lyckas. Endast frivillig omstart via `restartProfile` får starta om ett befintligt spel.

## Knaskampen

- `S.quiz` skapas vid behov för varje spelare. `known` innehåller frågornas id:n. Det första fältet på varje rad i `bank` är ett permanent numeriskt id, identiskt med indexet i tidigare versioner. Flytta hela rader med id och återanvänd aldrig ett id. Varje ämne har 15 id:n i följd, i ordningen `TOP`. Ämne `MIX` (9) är övning på `S.quiz.miss`, frågor som inte klarats på första försöket. `questions` slår upp frågan via id. `S.quiz.round` sparar ämne, tre id:n, nästa fråga, DNA i rundan och belöningsmeddelanden. När `turn` är 3 återstår resultatet. Första alternativet i koden är rätt. `roundQ` blandar alternativen före visning.
- `dna` är kvarvarande poäng, `prizes` innehåller upplåsta delar, färger och mönster. `pet` är index i `exhibits` eller −1. `mutation` är valfritt index i `mutations`. Medaljer, antal fossil och återstående mysterieägg beräknas från svar och priser.
- `miles` är mål vid 40, 60, 80, 105 och 135 rätt. De räknas fram ur `known` och sparas inte. `owned(t)` avgör om en quiz- eller fynddel får användas.
- Felsvar ska vara rimliga men säkert fel. Undvik svar som röjer sig på längden.
- Behåll nycklarna i `labParts` och ordningen i `exhibits` och `mutations`. Quizdelar har flaggan `quiz` och ingår inte i världarnas `LOCK`. De får inte slumpas fram av `rnd` eller som överraskning i `child`.
- Prova högtalaren på en enhet med svensk röst vid ändringar av uppläsning.

## Uppläsning

En del spelare kan inte läsa än. Knappen `#talk` läser `whatNow()`. När `S.read` är på läses även `say()`, nya `.dlg`-rutor och quizet av sig självt. Ny text som barnet behöver ska därför gå via `say()`, ligga i en `.dlg` eller läggas till i `whatNow()`. Skriv texter som låter bra högt.

## Hemskärmsappen på iPad

Safari och hemskärmsappen sparar var för sig. `appGuide()` lägger alla spelare i adressens `#flytt=`-del och i urklipp. `autoMove()` tar emot dem första gången appen öppnas tom, och `fetchPage()` är reservvägen. `addAll()` skriver aldrig över en spelare. Lägg inte tillbaka `start_url` i `manifest.json`, då öppnas ikonen utan djuren. Lägg aldrig speldata före `#`, eftersom det skickas till servern. Helskärms-API:t används inte på iPad: det avbryts när man drar nedåt.

## Tester

```
pip install playwright && playwright install chromium
cd tests
python3 stadier.py   # övergångarna mellan evolutionsstadierna
python3 kopior.py    # export, import, återställning, återupptaget quiz, fullt stall och arv
python3 fjarilar.py  # reskarta, arv, miljöbyte och variation med fast slumpfrö
python3 quiz.py      # 135 frågor, ledtrådar, omspel, DNA, museum, profiler och verkstad
python3 egenskaper.py # unika egenskaper, celldelning, pulssimning, fynddelar och historia
python3 grenar.py    # förgreningen, bläckfiskar och leddjur
python3 arstider.py  # årstider, tre vintersätt, övning och släktträd
python3 fynd.py      # uppdrag, hjälpare, val och sparade fynd
python3 varldar.py   # alla ägg går att få med rätt del, och bara då; superkrafter
python3 boet.py      # ägg, arv, uppväxt
python3 sparskydd.py # trasiga sparningar, skrivfel, Boet och tillväxt per djur
python3 flytt.py     # från Safari till hemskärmsappen med alla spelare
python3 lasning.py   # uppläsning med låtsasröst
python3 meny.py      # startskärm, fortsätt, nytt djur och resa som ligger kvar
python3 spelare.py   # flera spelare, börja om, hämta tillbaka
python3 speltid.py   # hur lång tid stadierna tar (snabb spelare och barn)
```

`bygg.py` gör en testkopia där spelets variabler nås från `page.evaluate`. Skärmbilder hamnar i `/tmp`. Titta på dem efter ändringar i grafiken, i både iPad- och mobilstorlek.

Inte testat automatiskt: riktig iPad, Safari och hemskärmsläget.
