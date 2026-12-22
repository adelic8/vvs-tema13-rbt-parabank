# Test plan PB-TP-001 — ParaBank

**Tema 13 · Verzija 1.0 · Sistemsko testiranje · Ažurirani raspored za decembar 2026.**

## Cilj i obim

Cilj jednog ciklusa je procijeniti spremnost aplikacije [ParaBank](https://parabank.parasoft.com/parabank/index.htm) za produkciju. Plan je strukturiran prema [ISO/IEC/IEEE 29119-3](https://www.iso.org/standard/79429.html). U obimu je 13 zahtjeva za web interfejs anonimnog posjetioca i registrovanog klijenta, uključujući tačnost salda, kontrolu pristupa, vrijeme odziva i kompatibilnost preglednika.

Izvan obima su direktni API testovi i mobilni preglednici jer je fokus na desktop web interfejsu. Administratorske izmjene, masovno opterećenje i dubinsko penetracijsko testiranje isključeni su zbog ograničene kontrole nad javnom instancom.

## Procjena rizika i strategija

Vjerovatnoća greške (V) i poslovni uticaj (U) ocjenjuju se od 1 do 5. Rizik R = V × U određuje prioritet i dubinu testiranja. Broj testova uključuje sekundarne veze.

| ID | Zahtjev | Tip | V | U | R | Nivo | Prioritet | Testovi | Razlog |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| REQ-05 | Transfer sredstava između računa klijenta | F | 4 | 5 | 20 | Kritičan | P1 | 5 | Direktna promjena salda; više validacija iznosa (negativan, nula, veći od salda); greška znači gubitak novca |
| REQ-06 | Plaćanje računa (Bill Pay) | F | 4 | 4 | 16 | Kritičan | P1 | 3 | 11 obaveznih polja i provjera podudarnosti broja računa; novac odlazi trećoj strani |
| REQ-02 | Prijava i odjava klijenta | F | 3 | 5 | 15 | Kritičan | P1 | 4 | Ulazna tačka za sve usluge; neuspjeh blokira sve klijente |
| REQ-11 | Kontrola pristupa i zaštita sesije | NF – sigurnost | 3 | 5 | 15 | Kritičan | P1 | 3 | Pristup tuđem računu (IDOR) ili stranici bez prijave je regulatorni incident |
| REQ-03 | Pregled računa i tačnost salda | F | 3 | 4 | 12 | Visok | P2 | 4 | Saldo mora odražavati sve transakcije; zavisi od REQ-04, 05, 06 |
| REQ-04 | Otvaranje novog računa (Checking / Savings) | F | 3 | 4 | 12 | Visok | P2 | 2 | Prenos početnog depozita sa postojećeg računa; minimalni iznos |
| REQ-08 | Zahtjev za kredit (odobrenje / odbijanje) | F | 3 | 4 | 12 | Visok | P2 | 2 | Poslovno pravilo odobrenja zavisi od učešća i salda |
| REQ-01 | Registracija novog klijenta | F | 3 | 3 | 9 | Srednji | P3 | 1 | Mnogo polja, ali bez finansijske posljedice |
| REQ-07 | Pretraga transakcija | F | 3 | 3 | 9 | Srednji | P3 | 1 | 4 načina pretrage; pogrešan rezultat zbunjuje, ali ne mijenja podatke |
| REQ-10 | Povrat podataka za prijavu | F | 2 | 4 | 8 | Srednji | P3 | 1 | Rizik otkrivanja kredencijala na osnovu ličnih podataka |
| REQ-09 | Ažuriranje kontakt podataka | F | 2 | 3 | 6 | Srednji | P3 | 1 | Jednostavna forma |
| REQ-12 | Vrijeme odziva ključnih stranica ≤ 3 s | NF – performanse | 2 | 3 | 6 | Srednji | P3 | 1 | Demo server; mjeri se samo jednim korisnikom |
| REQ-13 | Kompatibilnost sa Chrome i Firefox | NF – kompatibilnost | 2 | 2 | 4 | Nizak | P4 | 1 | Server-side renderovane stranice, malo JavaScripta |

| Nivo rizika | Raspon R | Prioritet | Dubina testiranja | Min. broj TC | Redoslijed izvršenja |
| --- | --- | --- | --- | --- | --- |
| Kritičan | 15–25 | P1 | EP + BVA + negativni testovi + istraživačka sesija 30 min | 3 | Prvi dan ciklusa |
| Visok | 10–14 | P2 | EP + BVA + osnovni negativni testovi | 2 | Prvi dan ciklusa |
| Srednji | 5–9 | P3 | Pozitivan tok + jedan negativan test | 1 | Drugi dan ciklusa |
| Nizak | 1–4 | P4 | Smoke provjera | 1 | Ako ostane vremena |

Planirani redoslijed je P1, P2, P3, P4. EP označava particioniranje ekvivalencije, a BVA analizu graničnih vrijednosti. Za kredit se koristi tabela odlučivanja. Planirana istraživačka sesija nije dokaz izvršenja.

[Zahtjevi](../data/zahtjevi.csv) · [Testni slučajevi](../data/test-slucajevi.csv) · [Qase izvoz](../data/qase-export.csv)

## Ulazni kriteriji

Sljedeće stavke definišu uslove za početak ciklusa. Ovaj popis ne potvrđuje da je svaka provjera dokumentovana.

- Test Plan v1.0 odobren (recenzija u Pull Requestu)
- Sva 22 testna slučaja unesena su u Qase i recenzirana
- RTM pokrivenost zahtjeva 100% (GitHub Actions provjera zelena)
- Aplikacija dostupna i smoke test (prijava + pregled računa) prolazi
- Svaki tester ima vlastiti nalog sa najmanje 2 računa

## Izlazni kriteriji

Za odluku GO potrebno je ispuniti sve kriterije.

| Kriterij | Mjerljiv prag |
| --- | --- |
| Izvršenost P1 i P2 testova | 100% |
| Izvršenost svih testova | ≥ 90% |
| Prolaznost P1 testova | 100% |
| Prolaznost svih izvršenih testova | ≥ 85% |
| Otvoreni kritični (Critical) i visoki (High) defekti | 0 |
| Otvoreni srednji (Medium) defekti | ≤ 2, sa dokumentovanim zaobilaznim rješenjem |
| Pokrivenost zahtjeva u RTM | 100% zahtjeva sa barem jednim izvršenim testom |

Testiranje se prekida ako aplikacija nije dostupna duže od dva sata ili ako osnovna provjera prijave i pregleda računa ne uspije. Nastavlja se nakon uspješne provjere. Nakon ispravke treba ponoviti pogođene testove i provesti regresiju P1 testova povezanih zahtjeva.

## Okruženje i podaci

| Komponenta | Specifikacija |
| --- | --- |
| Aplikacija | https://parabank.parasoft.com/parabank (rezervno okruženje: lokalni Docker, slika parasoft/parabank). Testovi TC-11 i TC-12 izvršeni su u lokalnom Docker okruženju. |
| Preglednici | Google Chrome i Mozilla Firefox, posljednje stabilne verzije |
| Operativni sistem | Windows 11 / Ubuntu 24.04 (prema računaru testera) |
| Mjerenje vremena odziva | Chrome DevTools → Network, kolona Time i vrijednost Load |
| Test podaci | Nalog po testeru; početni saldo i računi koje kreira sama aplikacija pri registraciji |
| Alati | Qase Free, GitHub Issues / Projects / Actions, Python 3 |

Preduslovi zavise od konkretnog testa. Za TC-08 i TC-09 početno stanje je odjavljen korisnik. Opći preduslov prijavljene sesije u izvornom Qase izvozu nije primjenjiv na ova dva testa. Za TC-01 prijavljeni korisnik treba imati dva računa.

## Projektni rizici

| Projektni rizik | V | U | Mjera ublažavanja |
| --- | --- | --- | --- |
| Javna demo instanca je nedostupna ili se baza resetuje tokom ciklusa | 3 | 4 | Izvršenje u dva kraća bloka; test podaci se kreiraju na početku svakog bloka; lokalna Docker instanca ParaBanka kao rezerva |
| Drugi korisnici demo sistema mijenjaju podatke | 3 | 2 | Svaki tester koristi vlastiti nalog sa jedinstvenim korisničkim imenom (vvs13_<inicijali>_<datum>) |
| Ograničen pristup historiji izvršenja | 5 | 3 | Izvoz PDF/CSV rezultata i screenshotova u evidence/ isti dan |
| Praznici smanjuju raspoloživost tima | 4 | 3 | Pripremiti dokaze i provjeriti rezultate prije prezentacije |

## Uloge i odgovornosti

| Uloga | Osoba | Odgovornosti |
| --- | --- | --- |
| Test menadžer | Ahmed Delić | Plan, rizici, praćenje izlaznih kriterija, Go / No-Go prijedlog |
| Test analitičar (AI) | Adnan Tutić | AI plan, uporedna analiza, recenzija plana |
| Test dizajner | Amila Šahinović | Test slučajevi, RTM, recenzija defekata |
| Test izvršilac | Amina Rustemović | Izvršenje, defekti, dokazi, CI provjera |

## Raspored i evidencija rada

Datumi prate lokalno vrijeme u Sarajevu. Git bilježi kada je rad evidentiran. Ciklus je pokrenula Amila Šahinović, a testove je izvršila Amina Rustemović. Datum prezentacije je planirani termin izlaganja. Prvobitni rok u [AI promptu](../ai/prompt.md) naknadno je promijenjen.

| Datum | Aktivnost | Odgovornost | Evidencija ili plan |
| --- | --- | --- | --- |
| 17. 12. 2026. | Početna struktura, zahtjevi i procjena rizika | Ahmed Delić | 1c2bd03, #1–#13 |
| 20. 12. 2026. | Izvoz testnih slučajeva iz Qasea | Amila Šahinović | 1880b79, PR #14 |
| 20. 12. 2026. | AI test plan i kritičko poređenje | Adnan Tutić | 50e0903, PR #15 |
| 20. 12. 2026. | CI provjera pokrivenosti zahtjeva | Amina Rustemović | 9fdb03f |
| 20–21. 12. 2026. | Pokretanje i izvršenje ciklusa | Amila Šahinović i Amina Rustemović | PB Ciklus 1 |
| 20–21. 12. 2026. | Prijave defekata i snimci ekrana | Amina Rustemović | #16–#26, evidence/ |
| 22. 12. 2026. | Rezultati, obje RTM matrice i preporuka NO-GO | Amina Rustemović | 58497bc, PR #27 |
| 22. 12. 2026. | Spajanje rezultata u glavnu granu | Ahmed Delić | f29d59d |
| 22. 12. 2026. | Usklađivanje zajedničkog izvještaja | Amina Rustemović | Izvještaj tima |
| 27. 12. 2026. | Planirana prezentacija projekta | Svi članovi | Usmeno izlaganje |

## Sljedivost i izvještavanje

[Python skripta](../scripts/rtm_coverage.py) iz ulaznih CSV datoteka za zahtjeve, testove i rezultate generiše [RTM](../data/rtm.csv) i [povratnu RTM](../data/rtm-povratna.csv). [GitHub Actions](../.github/workflows/rtm.yml) provjerava pokrivenost. Defekti se evidentiraju putem GitHub Issues uz oznake TC i REQ. Ishod i odluka dokumentovani su u [završnom izvještaju](test-summary-report.md).
