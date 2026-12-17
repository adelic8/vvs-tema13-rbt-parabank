"""Generise dvosmjernu RTM matricu i provjerava pokrivenost zahtjeva.

Ulaz:  data/zahtjevi.csv, data/test-slucajevi.csv, data/rezultati.csv
Izlaz: data/rtm.csv (zahtjev -> testovi) i data/rtm-povratna.csv (test -> zahtjevi)
Izlazni kod 1 ako neki zahtjev nema test ili test pokazuje na nepostojeci zahtjev.

Pokretanje:  python scripts/rtm_coverage.py
"""
import csv
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def nivo(r):
    if r >= 15:
        return "Kritican"
    if r >= 10:
        return "Visok"
    if r >= 5:
        return "Srednji"
    return "Nizak"


def ucitaj(ime):
    with open(DATA / ime, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    zahtjevi = ucitaj("zahtjevi.csv")
    testovi = ucitaj("test-slucajevi.csv")
    rezultati = {r["tc"]: r for r in ucitaj("rezultati.csv")}

    ids = {z["id"] for z in zahtjevi}
    greske = []
    pokrice = {z["id"]: [] for z in zahtjevi}

    for t in testovi:
        for req in filter(None, (x.strip() for x in t["zahtjevi"].split(";"))):
            if req not in ids:
                greske.append(f"{t['tc']} pokazuje na nepostojeci zahtjev {req}")
            else:
                pokrice[req].append(t["tc"])
        if not t["zahtjevi"].strip():
            greske.append(f"{t['tc']} nema nijedan zahtjev (test 'siroce')")

    # Unaprijedni smjer: zahtjev -> testovi
    with open(DATA / "rtm.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["zahtjev", "naziv", "rizik_R", "nivo", "testovi", "br_tc",
                    "pass", "fail", "blocked", "neizvrseno", "defekti"])
        for z in sorted(zahtjevi, key=lambda z: -int(z["vjerovatnoca"]) * int(z["uticaj"])):
            r = int(z["vjerovatnoca"]) * int(z["uticaj"])
            tcs = pokrice[z["id"]]
            st = [rezultati.get(tc, {}).get("status", "").strip().lower() for tc in tcs]
            defekti = sorted({d for tc in tcs
                              for d in rezultati.get(tc, {}).get("defekti", "").split(";") if d.strip()})
            w.writerow([z["id"], z["naziv"], r, nivo(r), ";".join(tcs), len(tcs),
                        st.count("pass"), st.count("fail"), st.count("blocked"),
                        sum(1 for s in st if s not in ("pass", "fail", "blocked")),
                        ";".join(defekti)])
            if not tcs:
                greske.append(f"{z['id']} nije pokriven nijednim testom")

    # Povratni smjer: test -> zahtjevi
    with open(DATA / "rtm-povratna.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["tc", "naziv", "zahtjevi", "prioritet", "status", "defekti"])
        for t in testovi:
            rez = rezultati.get(t["tc"], {})
            w.writerow([t["tc"], t["naziv"], t["zahtjevi"], t["prioritet"],
                        rez.get("status", ""), rez.get("defekti", "")])

    pokriveno = sum(1 for v in pokrice.values() if v)
    print(f"Pokrivenost zahtjeva: {pokriveno}/{len(zahtjevi)} = {100 * pokriveno / len(zahtjevi):.0f}%")
    izvrseno = sum(1 for t in testovi
                   if rezultati.get(t["tc"], {}).get("status", "").strip().lower() in ("pass", "fail", "blocked"))
    print(f"Izvrseno testova: {izvrseno}/{len(testovi)}")
    for g in greske:
        print("GRESKA:", g)
    return 1 if greske else 0


if __name__ == "__main__":
    sys.exit(main())
