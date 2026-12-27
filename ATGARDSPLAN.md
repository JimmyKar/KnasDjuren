# KnasDjuren – åtgärdsplan

Utgångspunkt är granskningen av [13b76ea](https://github.com/JimmyKar/KnasDjuren/commit/13b76ea). Målet är att barn ska kunna behålla sina djur, förstå varför arter förändras och ha nya saker att upptäcka vid nästa spelomgång.

Bocka av en rad först när kontrollen på samma rad är genomförd. Ta en etapp i taget. Bevara gamla sparningar, frivilliga quiz, full belöning efter ledtrådar och möjligheten att spela utan tidspress.

## 1. Skydda barnens framsteg

Första leveransen omfattar 1A–1E. De fem punkterna har kontrollerats med [sparskyddstestet](tests/sparskydd.py) och [spelartestet](tests/spelare.py) i Chromium. Vid provuppgradering från 13b76ea behöll testprofilen sina djur, fynd, quizresultat och sin manuella säkerhetskopia. Fysisk iPad, Safari och hemskärmsläge återstår.

Andra leveransen omfattar 1F–1H och 2A–2B. [Kopieringstestet](tests/kopior.py) öppnar en exporterad fil i en tom spelarlista, flyttar quizfrågorna och kontrollerar skadade filer. En uppgradering från 789f7ac har även provats med spelets vanliga HTML-fil. Inga för små knappar hittades vid kontroll av spelarval, quiz, bygge, Boet och världar i 390 × 844 och 1024 × 768.

Beslut för 1G är att behålla reglerna för unga föräldrar och arv från andra profiler. En ärvd specialdel låser inte upp delen i byggmenyn. Högst 40 delar ryms på ungen. Om ett äldre spel redan har 30 djur och en pågående resa behålls även det nya djuret. Inga fler resor eller ägg kan påbörjas förrän det finns plats.

- [x] **1A. Skydda sparningar.** Skilj en ny profil från en oläsbar sparning. Prova trasig JSON och ofullständiga djur. Originalet ska ligga kvar oförändrat och spelaren ska få ett begripligt meddelande.
- [x] **1B. Visa lagringsfel.** Simulera fullt lagringsutrymme. Visa en varning och låt spelaren försöka spara igen utan att ladda om.
- [x] **1C. Avveckla namnberoende nollställning.** Behåll befintliga säkerhetskopior. Kontrollera att start och spelarbyte aldrig raderar djur och att frivillig omstart och återställning fungerar.
- [x] **1D. Reparera Boet.** Kontrollera båda föräldraplatserna. Ett ensamt djur ska aldrig kunna lägga ett ägg. Två olika djur ska fortsatt få en unge.
- [x] **1E. Spara tillväxt per djur.** Mata en unge, byt djur och profil, ladda om och låt ungen växa färdigt. Vuxenstorlek får bara tillämpas en gång.
- [x] **1F. Utöka återställning.** Separera automatisk reservkopia från manuell omstart. Prova export och import i en tom profil och avvisa trasiga filer. Visa vad som återställs före bekräftelse.
- [x] **1G. Gränsfall.** Testa fullt stall med 30 djur, 40 delar per djur och arv mellan profiler. Ingen tyst radering. Besluta hur låsta delar och unga föräldrar ska hanteras innan spelreglerna ändras.
- [x] **1H. Återuppta quiz.** Ge frågorna stabila id:n som kan läsa dagens sparade index. Stäng efter fråga två, flytta en fråga i testbanken och fortsätt utan att få dubbla DNA-poäng. Kontrollera även alla tryckytor mot 44 × 44 px.

## 2. Gör evolution begriplig i spelet

- [x] **2A. Rätta berättelsen.** Granska övergångarna mellan maneter, maskar, fiskar och fyrfotadjur. Märk grenbyten på kartan. Skilj på tillväxt, metamorfos och förändring över generationer. Kontrollera årtal och formuleringar mot biologiska källor.
- [x] **2B. Prova naturligt urval i liten skala.** Bygg Fjärilsängen med ärftliga färgskillnader, ändrad bakgrund och flera generationer. Låt barnet gissa först. Visa antal före och efter. Kontrollera att individer behåller färgen och att utfallet kan variera.
- [ ] **2C. Testa förståelse.** Låt barn med en vuxen förklara varför en färg blev vanligare. Om svaret är att fjärilarna valde färg, justera simuleringen och pröva igen. Samla inga personuppgifter.

### Så kan en vuxen prova 2C

Låt barnet själv välja årstid och gissa vad som händer. Kör tre generationer. Byt årstid och stanna upp innan nästa gissning.

1. Vilka fjärilar är svårast att hitta nu?
2. När ni bytte årstid, vad hände med fjärilarna som redan fanns där?
3. Varför tror du att det blev fler eller färre av en färg bland ungarna?
4. Kommer det alltid att gå likadant om ni börjar om?

Lyssna efter barnets egen förklaring. Ett barn som skiljer på en fjärils färg och antalet fjärilar i nästa generation har fångat en viktig poäng. [Simuleringstestet](tests/fjarilar.py) kontrollerar modellens beteende. Barnets förståelse behöver fortfarande prövas.

## 3. Variera resan och belöningarna

Klart i kod och automatiska tester ([egenskaper](tests/egenskaper.py), [quiz](tests/quiz.py)): celldelning, pulssimning, två unika egenskaper, en unik del och egna fakta per stadium, djurets historia, för- och nackdelar, rimliga felsvar i alla 105 frågor och mål vid 40, 60, 80 och 105. Resans längd och att stadierna delvis liknar varandra är godkänt av spelets ägare. Svensk uppläsning finns i hela spelet och ersätter behovet av bildfrågor tills vidare. Frivillig repetition och två nya ämnen med 30 frågor finns ([årstider](tests/arstider.py), [quiz](tests/quiz.py)). Hur ofta barn behöver hjälp med de nya aktiviteterna är inte observerat.

- [x] **3A. Prototypa två skilda aktiviteter.** Prova celldelning och samarbete i Cellflocken samt pulssimning i Manethavet. Mät hur ofta ett barn behöver hjälp. Utöka sedan till grävning, stim, fenstöd och fukt i övriga miljöer.
- [x] **3B. Ge egenskaper avvägningar.** Testa exempelvis pansar mot fart och päls mot värme. Kontrollera att flera byggen kan nå målen utan att spelaren fastnar.
- [x] **3C. Förbättra quiz.** Börja med bildfrågor och gå vidare till förutsägelser. Ersätt uppenbart orimliga felsvar i svårare frågor. Testa frivillig repetition och svensk uppläsning.
- [x] **3D. Balansera slutet.** Alla nuvarande köp kostar 145 av 210 DNA. Prova nya mål vid 40, 60, 80 och 105 klarade frågor. Behåll redan intjänade belöningar och undvik krav på perfekta svar.

## 4. Bygg vidare på utvärderade idéer

4A är klar i kod och tester ([grenar](tests/grenar.py)): bläckfiskar och leddjur, två stadier var, med egna egenskaper, fakta, fynd och färdiga djur. Barnet kan börja direkt vid förgreningen. Äldre pågående resor fortsätter på fiskarnas gren, och en resa på Havsbottnen kommer till valet. 4B är klar för Ängen ([årstider](tests/arstider.py)): fyra årstider, tre sätt att klara vintern och ett släktträd. Vilka val barnen gör samlas inte in. En vuxen kan se provade grenar, vintersätt och djurens historia i spelet. Kvar är att se hur barnen förstår och använder det, och att prova på en riktig iPad.

- [x] **4A. Livets träd.** Bygg först två spelbara sidogrenar, exempelvis blötdjur och leddjur. Kontrollera att barnet kan återvända till en gren och att äldre sparningar hamnar rätt.
- [x] **4B. Ekosystem.** Prova en årstidsväxling innan fler miljöer byggs. Knyt den till egenskaper, föda och ett enkelt släktträd. Följ upp vilka val barnen faktiskt gör.

## Kontroll före varje spelsläpp

1. Kör [testerna](AGENTS.md#tester) med tillfälliga profiler. Jämför även med en sparning från föregående version.
2. Kontrollera berörda vyer i mobil- och surfplattestorlek. Redovisa separat vad som har testats på fysisk iPad, i Safari och från hemskärmen.
3. Uppdatera README och denna plan. Håll planerade funktioner åtskilda från publicerade.
4. Kontrollera att GitHub Pages levererar den testade filen. Vid regression, återställ koden i en ny commit och bevara spelarnas lokala data.
