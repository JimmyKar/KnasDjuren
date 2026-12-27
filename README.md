# Knasdjuren

Ett svenskt varelsespel för barn (cirka 6–9 år), gjort för iPad. Man börjar som en cell, utvecklas genom evolutionens stadier och bygger sedan ett eget djur.

**Spela:** https://jimmykar.github.io/KnasDjuren/

På iPad: öppna länken i Safari, Dela → Lägg till på hemskärmen, och starta från ikonen.

## Innehåll

- **Evolutionen:** Ursörjan → Manethavet → Havsbottnen → Urhavet → Sumpen → land
- **Bygge:** 74 delar som ger egenskaper (fart, hopp, simma, flyga, styrka, syn, charm, värme, aptit), plus kroppar, färger och mönster
- **Fem världar:** Ängen, Havet, Månen, Djungeln, Isen, med 15 ägg som ger nya delar
- **Superkrafter:** eld, trumpet, blixt, bubbla, prutt
- **Boet:** två djur får en unge som ärver från båda
- **Flera spelare**, var och en med egna djur

## Teknik

Allt ligger i `index.html`: HTML, CSS och JavaScript med canvas, utan ramverk och utan byggsteg. GitHub Pages publicerar `main` automatiskt, oftast inom en minut. Webbläsaren kan visa en gammal version i upp till cirka tio minuter.

Kör lokalt: `python3 -m http.server` och öppna `http://localhost:8000`.

Tester: se `AGENTS.md`, som också beskriver hur koden är upplagd för den som ska bygga vidare, människa eller AI-agent.
