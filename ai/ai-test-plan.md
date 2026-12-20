# AI Test Plan 

- Alat: ChatGPT
- Model: GPT-6.2 Sol
- Datum generisanja: 20. 12. 2026.
- Vrijeme generisanja: nije mjereno.

---

# **TEST PLAN – ParaBank**

**Standard:** ISO/IEC/IEEE 29119-3 – Software Testing: Test Documentation\
**Metodologija:** Risk-Based Testing (RBT)\
**Identifikator dokumenta:** TP-PB-001\
**Verzija:** 1.0\
**Datum izrade:** 20.12.2026.\
**Period testiranja:** 21.12.2026. – 09.01.2027.\
**Status dokumenta:** Predložen za odobrenje

## **1. Uvod i svrha testiranja**

Svrha ovog test plana je definisanje strategije, obima, resursa, odgovornosti, kriterija i aktivnosti testiranja web aplikacije ParaBank.

Testiranje se zasniva na principima međunarodnog standarda ISO/IEC/IEEE 29119-3, uz primjenu pristupa Risk-Based Testing, prema kojem se prioritet testiranja određuje na osnovu vjerovatnoće pojave greške i njenog potencijalnog uticaja na poslovanje sistema.

Poseban fokus stavlja se na finansijske transakcije, tačnost podataka, sigurnost korisničkih računa i kontrolu pristupa.

## **2. Sistem pod testom (SUT)**

ParaBank je javno dostupna demonstracijska web aplikacija za elektronsko bankarstvo koju je razvila kompanija Parasoft.

**URL aplikacije:** [https://parabank.parasoft.com/parabank/index.htm](https://parabank.parasoft.com/parabank/index.htm?utm_source=chatgpt.com)

Aplikacija simulira osnovne funkcionalnosti elektronskog bankarstva, uključujući upravljanje računima, finansijske transakcije, plaćanje računa i podnošenje zahtjeva za kredit.

| Korisnička uloga     | Odgovornosti i mogućnosti                                                                      |
| -------------------- | ---------------------------------------------------------------------------------------------- |
| Anonimni posjetilac  | Registracija, prijava i povrat podataka za prijavu                                             |
| Registrovani klijent | Upravljanje računima, transferi, plaćanja, krediti i ažuriranje podataka                       |
| Administrator        | Administrativne funkcionalnosti i konfiguracija sistema, u granicama dostupnosti demo instance |

## **3. Ciljevi testiranja**

- Provjeriti ispravnost svih 13 definisanih zahtjeva.
- Identifikovati funkcionalne i nefunkcionalne nedostatke.
- Provjeriti tačnost finansijskih transakcija i stanja računa.
- Provjeriti kontrolu pristupa i upravljanje korisničkim sesijama.
- Provjeriti performanse ključnih stranica.
- Osigurati kompatibilnost sa preglednicima Chrome i Firefox.
- Uspostaviti dvosmjernu sljedivost između zahtjeva, testnih slučajeva i prijavljenih defekata.

## **4. Obim testiranja**

### **4.1. In-scope – funkcionalnosti uključene u testiranje**

| ID     | Funkcionalnost                      |
| ------ | ----------------------------------- |
| REQ-01 | Registracija novog klijenta         |
| REQ-02 | Prijava i odjava klijenta           |
| REQ-03 | Pregled računa i tačnost salda      |
| REQ-04 | Otvaranje Checking i Savings računa |
| REQ-05 | Transfer sredstava između računa    |
| REQ-06 | Plaćanje računa – Bill Pay          |
| REQ-07 | Pretraga transakcija                |
| REQ-08 | Zahtjev za kredit                   |
| REQ-09 | Ažuriranje kontakt podataka         |
| REQ-10 | Povrat podataka za prijavu          |
| REQ-11 | Kontrola pristupa i zaštita sesije  |
| REQ-12 | Vrijeme odziva ključnih stranica    |
| REQ-13 | Kompatibilnost sa Chrome i Firefox  |

### **4.2. Out-of-scope – funkcionalnosti izvan obima**

- Testiranje izvornog koda i interne arhitekture aplikacije.
- Direktno testiranje baze podataka.
- Testiranje stvarnih bankarskih transakcija.
- Integracija sa eksternim bankarskim sistemima.
- Testiranje mobilnih aplikacija.
- Masovno opterećenje servera i stresno testiranje.
- Destruktivno penetracijsko testiranje.
- Administrativne operacije koje mijenjaju globalno stanje javne demo instance.
- Provjera usklađenosti sa stvarnim bankarskim regulatornim zahtjevima.

## **5. Strategija testiranja zasnovana na riziku**

Risk-Based Testing predstavlja pristup u kojem se testni resursi prvenstveno usmjeravaju na funkcionalnosti čiji bi neispravan rad izazvao najveće negativne posljedice.

Nivo rizika izračunava se prema formuli:

\\[ R=P\times I \\]

Gdje je:

- **P (Probability)** – vjerovatnoća pojave greške.
- **I (Impact)** – uticaj greške na sistem i korisnika.
- **R (Risk Score)** – ukupna vrijednost rizika.

### **5.1. Skala procjene rizika**

| Ocjena | Vjerovatnoća | Uticaj    |
| ------ | ------------ | --------- |
| 1      | Veoma mala   | Zanemariv |
| 2      | Mala         | Manji     |
| 3      | Srednja      | Umjeren   |
| 4      | Visoka       | Ozbiljan  |
| 5      | Veoma visoka | Kritičan  |

### **5.2. Klasifikacija rizika**

1–5: Nizak

6–11: Srednji

12–19: Visok

20–25: Kritičan

### **5.3. Matrica procjene rizika**

| ID     | Funkcionalnost             | P | I | R  | Nivo rizika |
| ------ | -------------------------- | - | - | -- | ----------- |
| REQ-01 | Registracija               | 3 | 4 | 12 | Visok       |
| REQ-02 | Prijava i odjava           | 4 | 5 | 20 | Kritičan    |
| REQ-03 | Tačnost salda              | 4 | 5 | 20 | Kritičan    |
| REQ-04 | Otvaranje računa           | 3 | 4 | 12 | Visok       |
| REQ-05 | Transfer sredstava         | 5 | 5 | 25 | Kritičan    |
| REQ-06 | Plaćanje računa            | 4 | 5 | 20 | Kritičan    |
| REQ-07 | Pretraga transakcija       | 3 | 3 | 9  | Srednji     |
| REQ-08 | Zahtjev za kredit          | 4 | 5 | 20 | Kritičan    |
| REQ-09 | Kontakt podaci             | 2 | 3 | 6  | Srednji     |
| REQ-10 | Povrat podataka za prijavu | 3 | 5 | 15 | Visok       |
| REQ-11 | Kontrola pristupa i sesije | 5 | 5 | 25 | Kritičan    |
| REQ-12 | Vrijeme odziva             | 3 | 4 | 12 | Visok       |
| REQ-13 | Kompatibilnost             | 2 | 3 | 6  | Srednji     |

### **5.4. Obrazloženje procjene rizika**

| Zahtjev | Potencijalni rizik                                      |
| ------- | ------------------------------------------------------- |
| REQ-01  | Kreiranje neispravnih ili dupliranih korisničkih računa |
| REQ-02  | Nemogućnost prijave ili neovlašten pristup              |
| REQ-03  | Prikaz netačnog finansijskog stanja                     |
| REQ-04  | Pogrešan tip računa ili početni depozit                 |
| REQ-05  | Gubitak, dupliranje ili pogrešan transfer sredstava     |
| REQ-06  | Pogrešan iznos ili primalac uplate                      |
| REQ-07  | Nepotpuni ili netačni rezultati pretrage                |
| REQ-08  | Neispravno odobravanje ili odbijanje kredita            |
| REQ-09  | Neispravno čuvanje kontakt podataka                     |
| REQ-10  | Otkrivanje povjerljivih podataka                        |
| REQ-11  | Pristup tuđim računima ili neispravna sesija            |
| REQ-12  | Sporo izvršavanje ključnih operacija                    |
| REQ-13  | Neispravan rad u različitim preglednicima               |

### **5.5. Raspodjela rizika**

Kritičan

**6**

46,2%

Visok

**4**

30,8%

Srednji

**3**

23,1%

Nizak

**0**

0%

Kritični zahtjevi testiraju se prvi i dobijaju najveći broj pozitivnih, negativnih i graničnih testnih slučajeva. Zahtjevi visokog rizika testiraju se nakon kritičnih, dok se zahtjevi srednjeg rizika testiraju u preostalom planiranom vremenu.

## **6. Pristup i vrste testiranja**

Primjenjuje se kombinacija manuelnog i automatizovanog testiranja, pri čemu se aplikacija prvenstveno posmatra kao Black Box sistem.

| Vrsta testiranja       | Opis                                                     |
| ---------------------- | -------------------------------------------------------- |
| Functional Testing     | Provjera funkcionalnih zahtjeva                          |
| Smoke Testing          | Provjera osnovne dostupnosti i stabilnosti aplikacije    |
| Positive Testing       | Testiranje validnih korisničkih unosa                    |
| Negative Testing       | Testiranje nevalidnih unosa i nedozvoljenih operacija    |
| Boundary Value Testing | Provjera graničnih vrijednosti                           |
| Security Testing       | Osnovna provjera autentifikacije, autorizacije i sesija  |
| Performance Testing    | Mjerenje vremena odziva ključnih stranica                |
| Compatibility Testing  | Provjera rada u Chrome i Firefox preglednicima           |
| Regression Testing     | Ponovna provjera prethodno testiranih funkcionalnosti    |
| Exploratory Testing    | Istraživačko testiranje radi otkrivanja dodatnih grešaka |

### **6.1. Tehnike dizajniranja testnih slučajeva**

| Tehnika                  | Primjena                                            |
| ------------------------ | --------------------------------------------------- |
| Equivalence Partitioning | Validni i nevalidni podaci prilikom registracije    |
| Boundary Value Analysis  | Minimalni i maksimalni iznosi transakcija           |
| Decision Table Testing   | Odobravanje i odbijanje kredita                     |
| State Transition Testing | Prijava, aktivna sesija i odjava                    |
| Use Case Testing         | Kompletni poslovni procesi klijenta                 |
| Error Guessing           | Prazna polja, neispravni iznosi i neočekivani unosi |

### **6.2. Planirani broj testnih slučajeva**

| Zahtjev    | Broj testova |
| ---------- | ------------ |
| REQ-01     | 5            |
| REQ-02     | 7            |
| REQ-03     | 6            |
| REQ-04     | 5            |
| REQ-05     | 8            |
| REQ-06     | 6            |
| REQ-07     | 3            |
| REQ-08     | 7            |
| REQ-09     | 3            |
| REQ-10     | 5            |
| REQ-11     | 8            |
| REQ-12     | 4            |
| REQ-13     | 3            |
| **Ukupno** | **70**       |

Planirani broj testnih slučajeva može se povećati ukoliko se tokom testiranja identifikuju dodatni rizici.

## **7. Testno okruženje**

| Komponenta         | Specifikacija                            |
| ------------------ | ---------------------------------------- |
| Operativni sistem  | Windows 10/11                            |
| Web preglednik 1   | Google Chrome                            |
| Web preglednik 2   | Mozilla Firefox                          |
| Testni server      | Javna ParaBank demo instanca             |
| Tip okruženja      | Web-based demo environment               |
| Internet konekcija | Stabilna širokopojasna konekcija         |
| Testni podaci      | Fiktivni korisnički i finansijski podaci |
| Rezolucija ekrana  | 1920 × 1080                              |
| Verzija aplikacije | Dostupna verzija javne demo instance     |

Tačne verzije preglednika i datum izvršavanja testova evidentiraju se prilikom početka testiranja.

### **7.1. Alati za testiranje**

| Alat                    | Namjena                                        |
| ----------------------- | ---------------------------------------------- |
| TestLink                | Upravljanje testnim slučajevima i rezultatima  |
| GitHub                  | Verz ionisanje dokumentacije i testnih skripti |
| GitHub Issues           | Evidentiranje defekata                         |
| Selenium WebDriver      | Automatizovano funkcionalno testiranje         |
| Chrome DevTools         | Analiza vremena odziva i mrežnih zahtjeva      |
| Firefox Developer Tools | Analiza performansi i kompatibilnosti          |
| LibreOffice Calc        | Izrada RTM matrice i analiza metrika           |

Svi odabrani alati imaju besplatne opcije korištenja.

### **7.2. Upravljanje testnim podacima**

Svaki član tima koristi zasebne testne korisničke račune. Koriste se isključivo izmišljena imena, adrese, kontakt podaci i finansijski podaci.

Prije izvršavanja finansijskih testova potrebno je evidentirati početno stanje računa, a nakon izvršavanja uporediti očekivano i stvarno stanje.

Zbog korištenja javne demo instance postoji mogućnost resetovanja ili promjene testnih podataka od strane drugih korisnika.

## **8. Ulazni kriteriji (Entry Criteria)**

Testiranje može formalno započeti kada su ispunjeni sljedeći kriteriji:

| ID    | Kriterij                      | Mjerljiva vrijednost                 |
| ----- | ----------------------------- | ------------------------------------ |
| EC-01 | Definisani zahtjevi           | 13/13 zahtjeva                       |
| EC-02 | Izvršena analiza rizika       | 100% zahtjeva                        |
| EC-03 | Odobren test plan             | 1 odobren dokument                   |
| EC-04 | Pripremljeno testno okruženje | 2 funkcionalna preglednika           |
| EC-05 | Kreirani testni računi        | Najmanje 4 korisnika                 |
| EC-06 | Pripremljeni testni slučajevi | Najmanje 70                          |
| EC-07 | Smoke testiranje              | 100% osnovnih smoke testova uspješno |
| EC-08 | Definisane odgovornosti       | 4/4 člana tima                       |
| EC-09 | Pripremljena RTM matrica      | 100% zahtjeva povezano sa testovima  |

## **9. Izlazni kriteriji (Exit Criteria)**

Testiranje se smatra uspješno završenim kada su ispunjeni sljedeći kriteriji:

| ID    | Kriterij                            | Ciljana vrijednost                 |
| ----- | ----------------------------------- | ---------------------------------- |
| EX-01 | Pokrivenost zahtjeva                | 100%                               |
| EX-02 | Izvršeni planirani testovi          | 100%                               |
| EX-03 | Ukupna prolaznost testova           | Najmanje 95%                       |
| EX-04 | Prolaznost testova kritičnog rizika | 100%                               |
| EX-05 | Otvoreni kritični defekti           | 0                                  |
| EX-06 | Otvoreni defekti visokog uticaja    | 0                                  |
| EX-07 | Kompatibilnost                      | Uspješna provjera oba preglednika  |
| EX-08 | Vrijeme odziva                      | Sve validne planirane mjere do 3 s |
| EX-09 | Kompletirana RTM matrica            | 100%                               |
| EX-10 | Završni izvještaj                   | Izrađen i odobren                  |
| EX-11 | Rok završetka                       | Najkasnije 09.01.2027.             |

Ukoliko određeni kriteriji nisu ispunjeni do krajnjeg roka, testiranje se administrativno zaključuje uz dokumentovanje preostalih defekata, neizvršenih testova i rezidualnih rizika. Takav završetak ne smatra se uspješnim ispunjavanjem izlaznih kriterija.

## **10. Kriteriji obustave i nastavka testiranja**

### **10.1. Kriteriji obustave**

Testiranje se privremeno obustavlja ukoliko:

- Aplikacija nije dostupna duže od 30 minuta.
- Više od 30% testnih slučajeva ima status Blocked zbog zajedničkog problema.
- Kritični defekt onemogućava izvršavanje povezanih testova.
- Dođe do resetovanja testnih podataka.
- Postoji rizik narušavanja rada javne demo instance.

### **10.2. Kriteriji nastavka**

Testiranje se nastavlja nakon ponovne dostupnosti aplikacije, obnove testnih podataka i uspješnog izvršavanja osnovnih smoke testova.

## **11. Organizacija tima i odgovornosti**

Tim se sastoji od četiri člana, pri čemu svaki član ima primarnu odgovornost.

| Član   | Uloga                                    | Odgovornosti                                                        |
| ------ | ---------------------------------------- | ------------------------------------------------------------------- |
| Član 1 | Test Manager                             | Izrada test plana, analiza rizika, koordinacija i završni izvještaj |
| Član 2 | Functional Tester                        | Dizajniranje i izvršavanje funkcionalnih testova                    |
| Član 3 | Security & Automation Tester             | Testiranje sigurnosti, sesija i automatizacija testova              |
| Član 4 | Performance & Test Management Specialist | Performanse, kompatibilnost, RTM i evidencija rezultata             |

### **11.1. Raspodjela zahtjeva**

| Član   | Primarni zahtjevi                              |
| ------ | ---------------------------------------------- |
| Član 1 | REQ-03, REQ-08                                 |
| Član 2 | REQ-01, REQ-04, REQ-05, REQ-06, REQ-07, REQ-09 |
| Član 3 | REQ-02, REQ-10, REQ-11                         |
| Član 4 | REQ-12, REQ-13                                 |

Svi članovi učestvuju u međusobnoj reviziji testnih slučajeva, regresijskom testiranju i dokumentovanju rezultata.

## **12. Raspored aktivnosti**

### **Vremenski plan projekta**

21.12.2026. – 09.01.2027.

| Period            | Aktivnost                     | Rezultat                 |
| ----------------- | ----------------------------- | ------------------------ |
| 21–23.12.2026.    | Planiranje testiranja         | Test plan                |
| 22–24.12.2026.    | Analiza rizika                | Risk Matrix              |
| 23–26.12.2026.    | Dizajniranje testova          | Test Case Specification  |
| 24–26.12.2026.    | Priprema okruženja            | Spremno okruženje        |
| 27.12.2026.       | Rezervni dan i revizija       | Odobreni testovi         |
| 28–30.12.2026.    | Testiranje kritičnih zahtjeva | Rezultati testova        |
| 31.12–03.01.2027. | Testiranje ostalih zahtjeva   | Rezultati testova        |
| 04–05.01.2027.    | Performanse i kompatibilnost  | Nefunkcionalni rezultati |
| 06–07.01.2027.    | Regresijsko testiranje i RTM  | Konačni rezultati        |
| 08–09.01.2027.    | Završni izvještaj             | Finalna dokumentacija    |

## **13. Upravljanje defektima**

Svi identifikovani defekti evidentiraju se u GitHub Issues alatu.

Svaki izvještaj o defektu mora sadržavati identifikator, povezani zahtjev, povezani testni slučaj, opis problema, korake reprodukcije, očekivani rezultat, stvarni rezultat, ozbiljnost, prioritet, testno okruženje i dokaz u obliku screenshota ili loga.

### **13.1. Klasifikacija ozbiljnosti defekata**

| Severity      | Opis                                                                    |
| ------------- | ----------------------------------------------------------------------- |
| S1 – Critical | Gubitak sredstava, ozbiljan sigurnosni propust ili potpuna nedostupnost |
| S2 – High     | Neispravan rad ključne poslovne funkcionalnosti                         |
| S3 – Medium   | Djelimično neispravna funkcionalnost                                    |
| S4 – Low      | Vizuelni ili manji nedostatak                                           |

### **13.2. Životni ciklus defekta**

Budući da tim nema pristup izvornom kodu javne demo aplikacije, potvrđeni defekti mogu ostati otvoreni. Tim nije odgovoran za njihovo popravljanje, nego za identifikaciju, reprodukciju, klasifikaciju i dokumentovanje.

## **14. Requirements Traceability Matrix (RTM)**

RTM matrica omogućava dvosmjernu sljedivost između zahtjeva, testnih slučajeva, rezultata i defekata.

| Zahtjev | Testni slučajevi | Rizik | Status  | Defekt |
| ------- | ---------------- | ----- | ------- | ------ |
| REQ-01  | TC-001 – TC-005  | 12    | Not Run | —      |
| REQ-02  | TC-006 – TC-012  | 20    | Not Run | —      |
| REQ-03  | TC-013 – TC-018  | 20    | Not Run | —      |
| REQ-04  | TC-019 – TC-023  | 12    | Not Run | —      |
| REQ-05  | TC-024 – TC-031  | 25    | Not Run | —      |
| REQ-06  | TC-032 – TC-037  | 20    | Not Run | —      |
| REQ-07  | TC-038 – TC-040  | 9     | Not Run | —      |
| REQ-08  | TC-041 – TC-047  | 20    | Not Run | —      |
| REQ-09  | TC-048 – TC-050  | 6     | Not Run | —      |
| REQ-10  | TC-051 – TC-055  | 15    | Not Run | —      |
| REQ-11  | TC-056 – TC-063  | 25    | Not Run | —      |
| REQ-12  | TC-064 – TC-067  | 12    | Not Run | —      |
| REQ-13  | TC-068 – TC-070  | 6     | Not Run | —      |

Navedeni identifikatori predstavljaju planirane testne slučajeve. U konačnoj RTM matrici svaki testni slučaj evidentira se pojedinačno sa stvarnim rezultatom izvršavanja i identifikatorom eventualnog defekta.

## **15. Metrike testiranja**

Za praćenje napretka i kvaliteta testiranja koriste se sljedeće metrike.

**Pokrivenost zahtjeva:**

\\[ RC=\frac{\text{Broj zahtjeva pokrivenih testovima}}{\text{Ukupan broj zahtjeva}}\times100 \\]

**Procenat izvršenih testova:**

\\[ TER=\frac{\text{Broj izvršenih testova}}{\text{Ukupan broj planiranih testova}}\times100 \\]

**Prolaznost testova:**

\\[ TPR=\frac{\text{Broj uspješnih testova}}{\text{Broj uspješnih i neuspješnih testova}}\times100 \\]

Blokirani i neizvršeni testovi evidentiraju se zasebno i ne smatraju se uspješnim testovima.

### **Kalkulator metrika testiranja**

Pokriveni zahtjevi (od 13)

Uspješni testovi

Neuspješni testovi

Blokirani testovi

Pokrivenost

# **0.0%**

Izvršenost

# **0.0%**

Prolaznost

# **—**

Uspješni: 0 · Neuspješni: 0 · Blokirani: 0 · Not Run: 70

## **16. Plan testiranja performansi**

Za provjeru zahtjeva REQ-12 testiraju se četiri ključne stranice odnosno operacije.

| Testni slučaj | Stranica ili operacija | Maksimalno vrijeme |
| ------------- | ---------------------- | ------------------ |
| TC-064        | Login                  | 3 s                |
| TC-065        | Accounts Overview      | 3 s                |
| TC-066        | Transfer Funds         | 3 s                |
| TC-067        | Bill Pay               | 3 s                |

Za svaku operaciju izvršava se najmanje pet mjerenja u oba preglednika, što predstavlja ukupno najmanje 40 mjerenja.

Evidentiraju se pojedinačna, prosječna, minimalna i maksimalna vremena odziva. Mjeri se vrijeme od pokretanja korisničke akcije do prikaza upotrebljivog rezultata na stranici.

Testiranje se izvodi sekvencijalno, bez generisanja velikog broja paralelnih zahtjeva prema javnom serveru.

## **17. Projektni rizici i mjere ublažavanja**

| Projektni rizik                    | P | I | R  | Mjera ublažavanja                                  |
| ---------------------------------- | - | - | -- | -------------------------------------------------- |
| Nedostupnost demo aplikacije       | 3 | 5 | 15 | Rezervni termini testiranja                        |
| Resetovanje testnih podataka       | 4 | 4 | 16 | Zasebni računi i evidencija početnih stanja        |
| Kašnjenje članova tima             | 3 | 4 | 12 | Redovno praćenje napretka                          |
| Nedostatak vremena                 | 3 | 5 | 15 | Prioritetno testiranje kritičnih zahtjeva          |
| Problemi sa alatima                | 2 | 3 | 6  | Alternativni besplatni alati                       |
| Ograničen administratorski pristup | 4 | 3 | 12 | Evidentiranje ograničenja i blokiranih testova     |
| Nedokumentovana poslovna pravila   | 4 | 4 | 16 | Dokumentovanje pretpostavki i očekivanih rezultata |

## **18. Testni artefakti (Test Deliverables)**

| Artefakt                | Opis                                          |
| ----------------------- | --------------------------------------------- |
| Test Plan               | Dokument strategije i organizacije testiranja |
| Risk Assessment Matrix  | Matrica procjene rizika                       |
| Test Case Specification | Specifikacija testnih slučajeva               |
| Test Data Specification | Specifikacija testnih podataka                |
| Test Execution Log      | Evidencija izvršavanja testova                |
| Defect Reports          | Izvještaji o identifikovanim defektima        |
| RTM Matrix              | Matrica sljedivosti zahtjeva                  |
| Automation Scripts      | Automatizovane testne skripte                 |
| Test Status Reports     | Periodični izvještaji o napretku              |
| Test Completion Report  | Završni izvještaj o testiranju                |
| Test Evidence           | Screenshotovi, logovi i ostali dokazi         |

## **19. Komunikacija i izvještavanje**

Članovi tima evidentiraju rezultate testiranja nakon svakog izvršenog testnog slučaja. Kritični defekti prijavljuju se test menadžeru odmah nakon identifikacije.

Najmanje dva puta sedmično vrši se pregled napretka projekta, broja izvršenih testova, otvorenih defekata i potencijalnih problema.

Sva dokumentacija, testne skripte i dokazi o izvršavanju čuvaju se u zajedničkom GitHub repozitoriju.

## **20. Odobrenje test plana**

| Uloga                                    | Ime i prezime        | Status odobrenja |
| ---------------------------------------- | -------------------- | ---------------- |
| Test Manager                             | \_\_\_\_\_\_\_\_\_\_ | Na čekanju       |
| Functional Tester                        | \_\_\_\_\_\_\_\_\_\_ | Na čekanju       |
| Security & Automation Tester             | \_\_\_\_\_\_\_\_\_\_ | Na čekanju       |
| Performance & Test Management Specialist | \_\_\_\_\_\_\_\_\_\_ | Na čekanju       |

## **21. Referentna dokumentacija**

- ISO/IEC/IEEE 29119-1:2022 – General concepts.
- ISO/IEC/IEEE 29119-2:2021 – Test processes.
- ISO/IEC/IEEE 29119-3:2021 – Test documentation.
- ISO/IEC/IEEE 29119-4:2021 – Test techniques.
- ParaBank – Parasoft demonstracijska aplikacija.
- Specifikacija zahtjeva REQ-01 – REQ-13.

## **22. Zaključak**

Primjenom Risk-Based Testing metodologije omogućava se efikasno korištenje raspoloživih resursa i usmjeravanje testiranja na najkritičnije funkcionalnosti ParaBank sistema.

Poseban prioritet dodijeljen je finansijskim transakcijama, tačnosti salda, autentifikaciji i kontroli pristupa. Uspostavljanjem RTM matrice osigurava se sljedivost između zahtjeva, testnih slučajeva i identifikovanih defekata.

Plan omogućava sistematično, mjerljivo i dokumentovano testiranje unutar definisanog vremenskog perioda, uz korištenje besplatnih alata.

**Napomene o izradi plana:** Procjene rizika, broj od 70 testnih slučajeva, prag prolaznosti od 95%, izbor alata i raspodjela odgovornosti predstavljaju predložene odluke test menadžera. Plan je strukturiran prema principima ISO/IEC/IEEE 29119-3, ali njegova formalna usklađenost nije nezavisno provjerena prema punom tekstu standarda. Dostupnost administratorskih funkcija i konkretna poslovna pravila demo instance potrebno je provjeriti prije izvršavanja testova. Nijedan rezultat testiranja nije izmišljen niti predstavljen kao stvarno izvršen.

---

## Prilog – originalni vizuelni prikazi

*Screenshotovi vizuelnih prikaza iz AI odgovora, dodani radi dokumentovanja. Tekst odgovora iznad nije mijenjan.*

![Matrica rizika](images/matrica_rizika.png)

![Raspodjela rizika](images/raspodjela_rizika.png)

![Vremenski plan](images/vremenski_plan.png)

![Životni ciklus defekta](images/zivotni_ciklus_defekta.png)

