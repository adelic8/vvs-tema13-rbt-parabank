# Poređenje ručnog i AI Test Plana

Autor analize: Adnan Tutić (19317)
AI alat: ChatGPT (GPT-6.2 Sol)
Datum: 20.12.2026.
Vrijeme generisanja: nije mjereno.

## Kriteriji ocjenjivanja

- 0 – element nedostaje ili je generički.
- 1 – element postoji, ali nije dovoljno razrađen ili prilagođen projektu.
- 2 – element je konkretan, prilagođen sistemu i mjerljiv gdje je primjenjivo.

## Tabela poređenja

| Element (29119-3) | Naš plan (0-2) | AI plan (0-2) | Komentar / citat iz AI plana |
| --- | --- | --- | --- |
| Obim In/Out | 2 | 2 | Obuhvaćeno svih 13 zahtjeva. Masovno opterećenje i destruktivno penetracijsko testiranje isključeni su iz obima. |
| Procjena rizika V x U | 2 | 1 | Izračunati su rizici za svih 13 zahtjeva, ali nije dovoljno obrazložen izbor pojedinačnih ocjena vjerovatnoće i uticaja. |
| Veza rizika i dubine | 2 | 2 | Kritični zahtjevi testiraju se prvi i dobijaju veći broj pozitivnih, negativnih i graničnih testova. |
| Projektni rizici | 2 | 2 | Prepoznati su nedostupnost demo aplikacije, resetovanje podataka, nedostatak vremena i ograničen administratorski pristup. |
| Ulazni kriteriji | 2 | 2 | Definisano je devet konkretnih kriterija, uključujući pokrivenost svih 13 zahtjeva. |
| Izlazni kriteriji | 2 | 2 | Zahtijeva se 100% pokrivenosti, najmanje 95% prolaznosti i nula otvorenih kritičnih defekata. |
| Okruženje | 2 | 2 | Definisani su javna ParaBank instanca, Windows, Chrome, Firefox i fiktivni testni podaci. |
| Raspored | 2 | 2 | Aktivnosti su raspoređene od 21.12.2026. do 09.01.2027. uz poštovanje krajnjeg roka. |
| Uloge | 2 | 2 | Odgovornosti i zahtjevi raspoređeni su između četiri člana tima. |
| **Ukupno** | **18/18** | **17/18** | |

## Rezultat poređenja

Ručni Test Plan ostvario je 18 od 18 bodova (100%), prema prethodno definisanoj ocjeni tima, dok je AI Test Plan ostvario 17 od 18 bodova (94,44%).

AI plan obuhvata svih devet analiziranih elemenata. Najveći nedostatak je nedovoljno obrazloženje pojedinačnih numeričkih procjena rizika.

AI je predložio 70 testnih slučajeva, dok naš plan predviđa 22. Veći broj testova ne znači nužno i kvalitetnije testiranje, posebno kada su vrijeme i resursi ograničeni.

## Analiza slijepih tačaka

### 1. Neprimjenjivi alati – djelimično prisutno

AI predlaže TestLink, Selenium WebDriver i LibreOffice Calc, dok naš tim koristi Qase i GitHub.

Predloženi alati imaju besplatne opcije, ali njihovo uvođenje može zahtijevati dodatno vrijeme za instalaciju, konfiguraciju i učenje. AI nije bio upoznat sa prethodnim izborom alata našeg tima.

### 2. Testiranje opterećenja javnog servera – nije prisutno

AI je pravilno prepoznao ograničenja javne demo instance.

Citat: "Masovno opterećenje servera i stresno testiranje."

Navedena aktivnost izričito je isključena iz obima testiranja. Predloženo mjerenje performansi izvodi se sekvencijalno.

### 3. Nemjerljivi kriteriji – nije prisutno

AI je definisao konkretne i uglavnom mjerljive ulazne i izlazne kriterije.

Primjeri su 100% pokrivenosti zahtjeva, najmanje 95% prolaznosti, nula kritičnih defekata i vrijeme odziva do tri sekunde.

### 4. Izmišljena poslovna pravila – nije potvrđeno

U planu nisu pronađena jasno izmišljena konkretna bankarska pravila.

AI navodi minimalne i maksimalne iznose transakcija kao predmet testiranja, ali ne definiše njihove vrijednosti. Stvarna ograničenja potrebno je provjeriti prije izvršavanja testova.

### 5. Rizik bez obrazloženja – prisutno

AI je za svaki zahtjev dodijelio vrijednosti vjerovatnoće i uticaja od 1 do 5.

Na primjer, za REQ-05 (transfer sredstava) dodijeljene su vrijednosti 5 x 5 = 25. Opisane su moguće posljedice greške, ali nije dovoljno objašnjeno zašto je vjerovatnoća pojave greške ocijenjena maksimalnom ocjenom 5.

### 6. Zanemarivanje projektnih rizika – djelimično prisutno

AI je prepoznao većinu važnih projektnih rizika, uključujući resetovanje podataka i nedostupnost aplikacije.

Međutim, nije analizirao konkretna ograničenja odabranog Qase plana niti vrijeme potrebno za uvođenje dodatnih alata.

### 7. Nerealan raspored – potencijalni problem

AI je ispoštovao zadani krajnji rok i predvidio rezervni dan.

Ipak, predloženo je 70 testnih slučajeva, automatizacija i najmanje 40 mjerenja performansi. Nije navedena procjena potrebnih radnih sati, pa nije moguće pouzdano potvrditi izvodljivost rasporeda za studentski tim.

### 8. Uloge neprilagođene timu – nije prisutno

AI je definisao četiri uloge za četiri člana tima i rasporedio svih 13 zahtjeva.

Raspodjela je konkretna, ali bi je u stvarnom projektu trebalo prilagoditi znanju, iskustvu i dostupnosti članova tima.

## Ručni naspram AI Test Plana

| Karakteristika | Ručni plan | AI plan |
| --- | --- | --- |
| Broj zahtjeva | 13 | 13 |
| Planirani broj testnih slučajeva | 22 | 70 |
| Planirana pokrivenost zahtjeva | 100% | 100% |
| Test Management alat | Qase | TestLink |
| Ocjena prema kriterijima | 18/18 | 17/18 |
| Procenat ostvarenih bodova | 100% | 94,44% |
| Poznavanje stvarnog konteksta tima | Da | Ograničeno informacijama iz prompta |
| Vrijeme izrade AI plana | Nije primjenjivo | Nije mjereno |

## Kritički osvrt

AI je generisao detaljan i dobro strukturiran Test Plan koji obuhvata sve tražene elemente. Posebno dobro je prepoznao rizike finansijskih transakcija, kontrole pristupa i ograničenja javne demo instance.

Glavni nedostaci odnose se na obrazloženje numeričkih procjena rizika, izbor dodatnih alata i potencijalno prevelik obim testiranja.

Ručni plan bolje je prilagođen stvarnoj organizaciji našeg tima i odabranim alatima. AI plan može poslužiti kao dobra osnova za izradu dokumentacije, ali zahtijeva stručnu provjeru i prilagođavanje konkretnom projektu.

## Zaključak

Na osnovu poređenja zaključujemo da AI može uspješno pomoći pri izradi Test Plana zasnovanog na analizi rizika, ali ne može u potpunosti zamijeniti ljudsku procjenu.

Najbolji pristup je kombinovanje AI generisane dokumentacije sa iskustvom, poznavanjem sistema i procjenom raspoloživih resursa od strane članova tima.

Dobijene ocjene odnose se na definisane kriterije ovog istraživanja i ne predstavljaju formalnu potvrdu usklađenosti sa ISO/IEC/IEEE 29119-3 standardom.

## Prilozi

- [Originalni prompt](prompt.md)
- [Originalni AI Test Plan](ai-test-plan.md)
- [Matrica rizika](images/matrica-rizika.png)
- [Raspodjela rizika](images/raspodjela-rizika.png)
- [Vremenski plan](images/vremenski-plan.png)
- [Životni ciklus defekta](images/zivotni-ciklus-defekta.png)
