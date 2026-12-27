# KnasDjuren – åtgärdsplan

Utgångspunkt är granskningen av [13b76ea](https://github.com/JimmyKar/KnasDjuren/commit/13b76ea). Målet är att barn ska kunna behålla sina djur, förstå varför arter förändras och ha nya saker att upptäcka vid nästa spelomgång.

Bocka av en rad först när kontrollen på samma rad är genomförd. Ta en etapp i taget. Bevara gamla sparningar, frivilliga quiz, full belöning efter ledtrådar och möjligheten att spela utan tidspress.

## 1. Skydda barnens framsteg

Första leveransen omfattar 1A–1E. De fem punkterna har kontrollerats med [sparskyddstestet](tests/sparskydd.py) och [spelartestet](tests/spelare.py) i Chromium. Vid provuppgradering från 13b76ea behöll testprofilen sina djur, fynd, quizresultat och sin manuella säkerhetskopia. Fysisk iPad, Safari och hemskärmsläge återstår.

Nästa steg är 1F. Det nya lässkyddet lämnar en skadad sparning orörd. För att återställa den utan att förlora originalet behövs en separat kopia och möjlighet att exportera filen.

- [x] **1A. Skydda sparningar.** Skilj en ny profil från en oläsbar sparning. Prova trasig JSON och ofullständiga djur. Originalet ska ligga kvar oförändrat och spelaren ska få ett begripligt meddelande.
- [x] **1B. Visa lagringsfel.** Simulera fullt lagringsutrymme. Visa en varning och låt spelaren försöka spara igen utan att ladda om.
- [x] **1C. Avveckla namnberoende nollställning.** Behåll befintliga säkerhetskopior. Kontrollera att start och spelarbyte aldrig raderar djur och att frivillig omstart och återställning fungerar.
- [x] **1D. Reparera Boet.** Kontrollera båda föräldraplatserna. Ett ensamt djur ska aldrig kunna lägga ett ägg. Två olika djur ska fortsatt få en unge.
- [x] **1E. Spara tillväxt per djur.** Mata en unge, byt djur och profil, ladda om och låt ungen växa färdigt. Vuxenstorlek får bara tillämpas en gång.
- [ ] **1F. Utöka återställning.** Separera automatisk reservkopia från manuell omstart. Prova export och import i en tom profil och avvisa trasiga filer. Visa vad som återställs före bekräftelse.
- [ ] **1G. Gränsfall.** Testa fullt stall med 30 djur, 40 delar per djur och arv mellan profiler. Ingen tyst radering. Besluta hur låsta delar och unga föräldrar ska hanteras innan spelreglerna ändras.
- [ ] **1H. Återuppta quiz.** Ge frågorna stabila id:n som kan läsa dagens sparade index. Stäng efter fråga två, flytta en fråga i testbanken och fortsätt utan att få dubbla DNA-poäng. Kontrollera även alla tryckytor mot 44 × 44 px.

## 2. Gör evolution begriplig i spelet

- [ ] **2A. Rätta berättelsen.** Granska övergångarna mellan maneter, maskar, fiskar och fyrfotadjur. Märk grenbyten på kartan. Skilj på tillväxt, metamorfos och förändring över generationer. Kontrollera årtal och formuleringar mot biologiska källor.
- [ ] **2B. Prova naturligt urval i liten skala.** Bygg Fjärilsängen med ärftliga färgskillnader, ändrad bakgrund och flera generationer. Låt barnet gissa först. Visa antal före och efter. Kontrollera att individer behåller färgen och att utfallet kan variera.
- [ ] **2C. Testa förståelse.** Låt barn med en vuxen förklara varför en färg blev vanligare. Om svaret är att fjärilarna valde färg, justera simuleringen och pröva igen. Samla inga personuppgifter.

## 3. Variera resan och belöningarna

- [ ] **3A. Prototypa två skilda aktiviteter.** Prova celldelning och samarbete i Cellflocken samt pulssimning i Manethavet. Mät hur ofta ett barn behöver hjälp. Utöka sedan till grävning, stim, fenstöd och fukt i övriga miljöer.
- [ ] **3B. Ge egenskaper avvägningar.** Testa exempelvis pansar mot fart och päls mot värme. Kontrollera att flera byggen kan nå målen utan att spelaren fastnar.
- [ ] **3C. Förbättra quiz.** Börja med bildfrågor och gå vidare till förutsägelser. Ersätt uppenbart orimliga felsvar i svårare frågor. Testa frivillig repetition och svensk uppläsning.
- [ ] **3D. Balansera slutet.** Alla nuvarande köp kostar 145 av 210 DNA. Prova nya mål vid 40, 60, 80 och 105 klarade frågor. Behåll redan intjänade belöningar och undvik krav på perfekta svar.

## 4. Bygg vidare på utvärderade idéer

- [ ] **4A. Livets träd.** Bygg först två spelbara sidogrenar, exempelvis blötdjur och leddjur. Kontrollera att barnet kan återvända till en gren och att äldre sparningar hamnar rätt.
- [ ] **4B. Ekosystem.** Prova en årstidsväxling innan fler miljöer byggs. Knyt den till egenskaper, föda och ett enkelt släktträd. Följ upp vilka val barnen faktiskt gör.

## Kontroll före varje spelsläpp

1. Kör [testerna](AGENTS.md#tester) med tillfälliga profiler. Jämför även med en sparning från föregående version.
2. Kontrollera berörda vyer i mobil- och surfplattestorlek. Redovisa separat vad som har testats på fysisk iPad, i Safari och från hemskärmen.
3. Uppdatera README och denna plan. Håll planerade funktioner åtskilda från publicerade.
4. Kontrollera att GitHub Pages levererar den testade filen. Vid regression, återställ koden i en ny commit och bevara spelarnas lokala data.
