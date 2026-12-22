# Završni izvještaj o testiranju — PB Ciklus 1

**ParaBank · Tema 13 · Odluka NO-GO**

Prema [test planu PB-TP-001](test-plan.md) provedeno je sistemsko testiranje javne demo aplikacije. TC-11 (Pass) i TC-12 (Fail, DEF-11) izvršeni su u lokalnom Docker okruženju. Amila Šahinović pokrenula je ciklus, a Amina Rustemović izvršila je testove. Qase potvrđuje izvršenje 20. i 21. decembra 2026. Rezultati su 22. decembra po sarajevskom vremenu spojeni u glavnu granu kroz [PR #27](https://github.com/adelic8/vvs-tema13-rbt-parabank/pull/27).

## Rezultati

| Metrika | Vrijednost |
| --- | --- |
| Period izvršenja | 20–21. 12. 2026. |
| Planirano / izvršeno testova | 22 / 22 |
| Pass / Fail / Blocked / Skipped | 11 / 11 / 0 / 0 |
| Prijavljeni defekti po ozbiljnosti | Critical 7, High 3, Medium 1, Low 0 |
| Otvoreni defekti na kraju ciklusa | 11 |
| Utrošeno vrijeme izvršenja | 3 h 46 min 56 s |

| Prioritet | Izvršeno | Prošlo | Palo | Prolaznost |
| --- | ---: | ---: | ---: | ---: |
| P1 | 12 | 5 | 7 | 41,67% |
| P2 | 4 | 2 | 2 | 50% |
| P3 | 5 | 3 | 2 | 60% |
| P4 | 1 | 1 | 0 | 100% |
| Ukupno | 22 | 11 | 11 | 50% |

## Pokrivenost i defekti

Svih 13 zahtjeva ima barem jedan izvršeni test. Sva 22 testa povezana su sa zahtjevima. Jedan test može pokrivati više zahtjeva, pa broj veza nije jednak broju testova.

| Zahtjev | Nivo rizika | Test slučajevi | Br. TC | Pokriven | Status izvršenja | Defekti |
| --- | --- | --- | --- | --- | --- | --- |
| REQ-01 | Srednji | TC-17 | 1 | Da | 1 Fail | DEF-09 |
| REQ-02 | Kritičan | TC-08, TC-09, TC-10, TC-11 | 4 | Da | 2 Pass, 2 Fail | DEF-05, DEF-06 |
| REQ-03 | Visok | TC-01, TC-05, TC-12, TC-13 | 4 | Da | 2 Pass, 2 Fail | DEF-04, DEF-11 |
| REQ-04 | Visok | TC-13, TC-14 | 2 | Da | 1 Pass, 1 Fail | DEF-07 |
| REQ-05 | Kritičan | TC-01, TC-02, TC-03, TC-04, TC-18 | 5 | Da | 2 Pass, 3 Fail | DEF-01, DEF-02, DEF-03 |
| REQ-06 | Kritičan | TC-05, TC-06, TC-07 | 3 | Da | 2 Pass, 1 Fail | DEF-04 |
| REQ-07 | Srednji | TC-18 | 1 | Da | 1 Pass | — |
| REQ-08 | Visok | TC-15, TC-16 | 2 | Da | 1 Pass, 1 Fail | DEF-08 |
| REQ-09 | Srednji | TC-19 | 1 | Da | 1 Pass | — |
| REQ-10 | Srednji | TC-20 | 1 | Da | 1 Fail | DEF-10 |
| REQ-11 | Kritičan | TC-10, TC-11, TC-12 | 3 | Da | 1 Pass, 2 Fail | DEF-06, DEF-11 |
| REQ-12 | Srednji | TC-21 | 1 | Da | 1 Pass | — |
| REQ-13 | Nizak | TC-22 | 1 | Da | 1 Pass | — |

| Defekt i prijava | Test | Ozbiljnost i prioritet |
| --- | --- | --- |
| [DEF-01 (#16) – Transfer veći od salda ostavlja negativan saldo](https://github.com/adelic8/vvs-tema13-rbt-parabank/issues/16) | TC-02 | Critical / P1 |
| [DEF-02 (#17) – Aplikacija prihvata nulti i negativni transfer](https://github.com/adelic8/vvs-tema13-rbt-parabank/issues/17) | TC-03 | Critical / P1 |
| [DEF-03 (#18) – Prazan ili nenumerički iznos izaziva grešku bez jasne poruke o unosu](https://github.com/adelic8/vvs-tema13-rbt-parabank/issues/18) | TC-04 | Medium / P1 |
| [DEF-04 (#19) – Plaćanje je potvrđeno bez umanjenja salda](https://github.com/adelic8/vvs-tema13-rbt-parabank/issues/19) | TC-05 | Critical / P1 |
| [DEF-05 (#20) – Nakon prijave pogrešnom lozinkom prikazani su podaci drugog naloga](https://github.com/adelic8/vvs-tema13-rbt-parabank/issues/20) | TC-09 | Critical / P1 |
| [DEF-06 (#21) – Povratak nakon odjave prikazuje ranije učitane podatke do osvježavanja stranice](https://github.com/adelic8/vvs-tema13-rbt-parabank/issues/21) | TC-10 | High / P1 |
| [DEF-07 (#22) – Račun je otvoren bez dovoljno sredstava za depozit](https://github.com/adelic8/vvs-tema13-rbt-parabank/issues/22) | TC-14 | Critical / P2 |
| [DEF-08 (#23) – Kredit je odobren bez dovoljno sredstava za učešće](https://github.com/adelic8/vvs-tema13-rbt-parabank/issues/23) | TC-16 | Critical / P2 |
| [DEF-09 (#24) – Registracija odbija nova korisnička imena kao zauzeta](https://github.com/adelic8/vvs-tema13-rbt-parabank/issues/24) | TC-17 | High / P3 |
| [DEF-10 (#25) – Povrat podataka za prijavu uspio je uz pogrešan poštanski broj](https://github.com/adelic8/vvs-tema13-rbt-parabank/issues/25) | TC-20 | High / P3 |
| [DEF-11 (#26) – Prikazani su podaci računa drugog korisnika u lokalnom Docker okruženju](https://github.com/adelic8/vvs-tema13-rbt-parabank/issues/26) | TC-12 | Critical / P1 |

## Izlazni kriteriji

| Kriterij | Prag | Ostvareno | Ispunjen |
| --- | --- | --- | --- |
| Izvršenost P1 i P2 testova | 100% | 100% | Da |
| Izvršenost svih testova | ≥ 90% | 100% | Da |
| Prolaznost P1 testova | 100% | 41,67% | Ne |
| Prolaznost svih izvršenih testova | ≥ 85% | 50% | Ne |
| Otvoreni Critical i High defekti | 0 | 10 | Ne |
| Otvoreni Medium defekti | ≤ 2 uz dokumentovano zaobilazno rješenje | 1 | Nepotvrđeno |
| Pokrivenost zahtjeva u RTM | 100% | 100% | Da |

Tri kriterija su ispunjena, tri nisu ispunjena, a jedan je nepotvrđen. Za DEF-03 nije potvrđeno dokumentovano zaobilazno rješenje.

## Ograničenja i odluka

U TC-20 korišten je pogrešan poštanski broj. U TC-21 svih 15 mjerenja učitavanja bilo je ispod 3 s za jednog korisnika. Opterećenje većeg broja korisnika nije ispitano. Izvorna mjerenja prikazana su u [tabeli TC-21](../evidence/TC-21-mjerenja.pdf) na osnovu zabilježenih vrijednosti, bez izvornog snimka.

**NO-GO.** Prošlo je 5 od 12 testova P1 umjesto svih 12 i 11 od 22 testa ukupno umjesto najmanje 85%. Sedam kritičnih i tri defekta visoke ozbiljnosti ostala su otvorena. Rezultati ukazuju na rizike za saldo i povjerljivost podataka. Dostupni dokazi ne potvrđuju ponovno testiranje ili regresiju. Prije nove odluke potrebno je otkloniti kritične i visoke defekte, ponoviti pogođene testove, provesti regresiju i ponovo provjeriti sve kriterije.

## Dokazi

[Qase PDF](../evidence/qase-test-run.pdf) · [Rezultati](../data/rezultati.csv) · [RTM](../data/rtm.csv) · [Povratna RTM](../data/rtm-povratna.csv) · [Snimci ekrana](../evidence/) · [CI provjera](https://github.com/adelic8/vvs-tema13-rbt-parabank/actions/runs/50925028780)
