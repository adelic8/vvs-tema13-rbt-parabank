# VVS 2026/27 – Tema 13: Risk-Based Test Plan (ISO/IEC/IEEE 29119) i RTM

Sistem pod testom: [ParaBank](https://parabank.parasoft.com/parabank/index.htm)

## Struktura

| Folder / fajl | Sadrzaj |
| --- | --- |
| `data/zahtjevi.csv` | 13 zahtjeva sa procjenom vjerovatnoce i uticaja |
| `data/test-slucajevi.csv` | 22 test slucaja i zahtjevi koje pokrivaju |
| `data/rezultati.csv` | Rezultati izvrsenja (Pass / Fail / Blocked) i ID-evi defekata |
| `data/rtm.csv`, `data/rtm-povratna.csv` | RTM koju generise skripta (ne mijenjati rucno) |
| `scripts/rtm_coverage.py` | Generise RTM i obara build ako zahtjev nije pokriven |
| `ai/` | Prompt, AI Test Plan i uporedna analiza |
| `docs/` | Test Plan i Test Summary Report (izvoz iz izvjestaja) |
| `evidence/` | Screenshotovi, PDF izvjestaj test ciklusa iz Qase |
| `.github/` | CI provjera RTM i sabloni za zahtjeve i defekte |

## Pokretanje

```bash
python scripts/rtm_coverage.py
```

## Tim

| Clan | Uloga |
| --- | --- |
| Ahmed Delić (19945) | Test menadžer |
| Adnan Tutić (19317) | AI analitičar |
| Amila Šahinović (19737) | Test dizajner |
| Amina Rustemović (19601) | Test izvršilac / DevOps |
