# Knasdjuren

Ett svenskt varelsespel för barn (cirka 6–9 år), gjort för iPad. Man börjar som en cell, utforskar olika grenar av livets träd och bygger sedan ett eget djur.

**Spela:** https://jimmykar.github.io/KnasDjuren/

På iPad: öppna länken i Safari, Dela → Lägg till på hemskärmen, och starta från ikonen.

## Från cell till land

Håll fingret där du vill simma. Ät färgade prickar och små byten för att växa. Maten sätter färg på djuret. När du växer får du välja en av tre egenskaper. Vill du svänga snabbare, få bättre skydd eller ta hjälp av en vän?

Leta efter **guldringar** redan i första steget. Tryck på den gula knappen högst upp för att pausa, få en ledtråd och läsa en kort faktatext om livet i havet. Tre fynd ger en extra vän som samlar mat åt dig resten av steget. Uppdragen är frivilliga.

| Steg | Uppdrag |
| --- | --- |
| Ursörjan | Släpp fingret i solljuset tills ringen fylls. |
| Cellflocken | Samla tre celler som driver omkring. |
| Manethavet | Simma genom strömringarna. |
| Havsbottnen | Stanna över spåren och gräv i sanden. |
| Urhavet | Simma ikapp fiskarna i guldringarna. |
| Grundviken | Vila på dina starka fenor i ringarna. |
| Sumpen | Leta upp tre blad. |

**Nytt i Cellflocken och Grundviken** är tolv egenskaper. I varje nytt steg gör du fyra val. Vissa val syns även när du kommer upp på land. Solfläckar kan ge ett stjärnmönster och benplåtar kan ge ett pansar.

### För nyfikna barn och vuxna

Tänk på evolutionen som ett träd med många grenar. Spelet låter dig besöka flera av dem. Maneter och fiskar har till exempel gemensamma förfäder långt tillbaka i tiden. Fiskar utvecklades alltså inte från dagens maneter. I spelet gör du egna val på några minuter. I naturen förändras grupper av levande varelser under många generationer.

Läs mer om [flercelligt liv](https://en.wikipedia.org/wiki/Multicellular_organism) och [Tiktaalik](https://en.wikipedia.org/wiki/Tiktaalik), en fisk som levde för ungefär 375 miljoner år sedan.

## Efter evolutionen

- **Bygge:** 74 delar som ger egenskaper (fart, hopp, simma, flyga, styrka, syn, charm, värme, aptit), plus kroppar, färger och mönster
- **Fem världar:** Ängen, Havet, Månen, Djungeln, Isen, med 15 ägg som ger nya delar
- **Superkrafter:** eld, trumpet, blixt, bubbla, prutt
- **Boet:** två djur får en unge som ärver från båda
- **Flera spelare**, var och en med egna djur

## Sparade spel

Varje spelares djur, val och fynd sparas lokalt i webbläsaren på enheten. Behåll webbplatsens data för att behålla djuren. En påbörjad resa fortsätter i samma steg efter uppdateringen. Starta ett nytt djur om du vill prova ett nytt steg som ligger tidigare i resan.

## Teknik

Allt ligger i `index.html`: HTML, CSS och JavaScript med canvas, utan ramverk och utan byggsteg. GitHub Pages publicerar `main` automatiskt, oftast inom en minut. Webbläsaren kan visa en gammal version i upp till cirka tio minuter.

Kör lokalt: `python3 -m http.server` och öppna `http://localhost:8000`.

Tester: se `AGENTS.md`, som också beskriver hur koden är upplagd för den som ska bygga vidare, människa eller AI-agent.
