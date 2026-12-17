
"""A* ja Fringe Search -algoritmien testaus MovingAI-kartalla."""

from pathlib import Path

from pathfinding_lab.astar import AStar
from pathfinding_lab.fringe_search import FringeSearch
from pathfinding_lab.grid import Ruudukko


JUURI = Path(__file__).resolve().parents[1]
KARTTATIEDOSTO = JUURI / "benchmark_data" / "movingai" / "maze512-1-0.map"
SKENAARIOTIEDOSTO = JUURI / "benchmark_data" / "movingai" / "maze512-1-0.map.scen"

# Testauksessa käytetään kymmentä pisintä skenaariota.
# Jokaisesta skenaariosta tehdään kymmenen mittausta algoritmia kohden.

SKENAARIOIDEN_MAARA = 10
TOISTOT = 10


def lataa_kartta(tiedosto):
    """Lukee MovingAI-kartan ja muodostaa siitä Ruudukko-olion."""
    rivit = tiedosto.read_text(encoding="ascii").splitlines()

    korkeus = int(rivit[1].split()[1])
    leveys = int(rivit[2].split()[1])

    kartan_alku = rivit.index("map") + 1
    karttarivit = rivit[kartan_alku:kartan_alku + korkeus]

    if len(karttarivit) != korkeus:
        raise ValueError("Karttatiedoston rivimäärä ei vastaa ilmoitettua korkeutta.")

    ruudukko = Ruudukko(leveys, korkeus)

    for y, rivi in enumerate(karttarivit):
        if len(rivi) != leveys:
            raise ValueError(f"Kartan rivillä {y} on virheellinen pituus.")

        for x, merkki in enumerate(rivi):
            if merkki == "@":
                ruudukko.lisaa_este(x, y)
            elif merkki != ".":
                raise ValueError(f"Tuntematon karttamerkki: {merkki}")

    return ruudukko


def lataa_skenaariot(tiedosto):
    """Lukee skenaariot ja järjestää ne Manhattan-etäisyyden mukaan."""
    skenaariot = []

    for rivi in tiedosto.read_text(encoding="ascii").splitlines()[1:]:
        kentat = rivi.split()

        lahto = (int(kentat[4]), int(kentat[5]))
        maali = (int(kentat[6]), int(kentat[7]))

        etaisyys = (
            abs(maali[0] - lahto[0])
            + abs(maali[1] - lahto[1])
        )

        skenaariot.append({
            "lahto": lahto,
            "maali": maali,
            "etaisyys": etaisyys,
        })

    return sorted(
        skenaariot,
        key=lambda skenaario: skenaario["etaisyys"],
        reverse=True,
    )

def tarkista_reitti(ruudukko, reitti, lahto, maali):
    """Tarkistaa, että löydetty reitti on kelvollinen."""
    if not reitti:
        raise AssertionError("Reitti on tyhjä.")

    if reitti[0] != lahto:
        raise AssertionError("Reitti ei ala oikeasta lähtöpisteestä.")

    if reitti[-1] != maali:
        raise AssertionError("Reitti ei pääty oikeaan maalipisteeseen.")

    for x, y in reitti:
        if not (0 <= x < ruudukko.leveys and 0 <= y < ruudukko.korkeus):
            raise AssertionError(f"Reitti sisältää ruudukon ulkopuolisen ruudun: {(x, y)}")

        if (x, y) in ruudukko.esteet:
            raise AssertionError(f"Reitti kulkee esteen läpi kohdassa {(x, y)}")

    for nykyinen, seuraava in zip(reitti, reitti[1:]):
        etaisyys = (
            abs(seuraava[0] - nykyinen[0])
            + abs(seuraava[1] - nykyinen[1])
        )

        if etaisyys != 1:
            raise AssertionError(
                f"Reitissä on virheellinen siirtymä: {nykyinen} -> {seuraava}"
            )
def vertaile_algoritmien_tuloksia(tulokset, numero):
    """Varmistaa, että algoritmit löytävät yhtä pitkät reitit."""
    reittien_pituudet = {}

    for nimi, mittaukset in tulokset.items():
        pituudet = {
            tulos["reitin_pituus"]
            for tulos in mittaukset
        }

        if len(pituudet) != 1:
            raise AssertionError(
                f"{nimi}: reittien pituudet vaihtelevat skenaariossa {numero}."
            )

        reittien_pituudet[nimi] = pituudet.pop()

    if reittien_pituudet["A*"] != reittien_pituudet["Fringe Search"]:
        raise AssertionError(
            f"Algoritmien reittien pituudet eroavat skenaariossa {numero}: "
            f"{reittien_pituudet}"
        )

    print(
        "Reittien vertailu onnistui: "
        f"molemmat löysivät {reittien_pituudet['A*']} askeleen reitin."
    )

def mittaa_algoritmi(algoritmi, ruudukko, lahto, maali):
    """Suorittaa yhden reitinhaun ja tarkistaa löydetyn reitin."""
    reitti = algoritmi.hae_reitti(lahto, maali)

    if reitti is not None:
        tarkista_reitti(ruudukko, reitti, lahto, maali)

    return {
        "aika_ms": algoritmi.suoritusaika * 1000,
        "reitin_pituus": len(reitti) - 1 if reitti else None,
        "tutkitut_ruudut": len(algoritmi.tutkitut_ruudut),
        "yksilolliset_ruudut": len(set(algoritmi.tutkitut_ruudut)),
        "loytyi": reitti is not None,
    }


def main():
    """Suorittaa MovingAI-kartan suorituskykytestauksen."""
    print("MovingAI-kartan suorituskykytestaus")
    print("Kartta: maze512-1-0.map (512 x 512)")
    print(f"Mittauksia algoritmia kohden: {TOISTOT}")
    print()

    ruudukko = lataa_kartta(KARTTATIEDOSTO)
    skenaariot = lataa_skenaariot(SKENAARIOTIEDOSTO)

    valitut = skenaariot[:SKENAARIOIDEN_MAARA]

    for numero, skenaario in enumerate(valitut, start=1):
        lahto = skenaario["lahto"]
        maali = skenaario["maali"]

        print(f"Skenaario {numero}")
        print(f"  Lähtö: {lahto}")
        print(f"  Maali: {maali}")
        print(f"  Manhattan-etäisyys: {skenaario['etaisyys']}")

        tulokset = {
            "A*": [],
            "Fringe Search": [],
        }

        # Lämmittelyajot, joita ei oteta mukaan mittaustuloksiin.
        AStar(ruudukko).hae_reitti(lahto, maali)
        FringeSearch(ruudukko).hae_reitti(lahto, maali)

        for toisto in range(TOISTOT):
            # Vaihdellaan suoritusjärjestystä mittausten välillä.
            if toisto % 2 == 0:
                jarjestys = [
                    ("A*", AStar),
                    ("Fringe Search", FringeSearch),
                ]
            else:
                jarjestys = [
                    ("Fringe Search", FringeSearch),
                    ("A*", AStar),
                ]

            for nimi, algoritmi_luokka in jarjestys:
                algoritmi = algoritmi_luokka(ruudukko)
                tulos = mittaa_algoritmi(algoritmi,ruudukko, lahto, maali)
                if not tulos["loytyi"]:
                    raise AssertionError(
                    f"{nimi} ei löytänyt reittiä skenaariossa {numero}."
                    )
                tulokset[nimi].append(tulos)

                print(
                    f"  {nimi}: "
                    f"{tulos['aika_ms']:.3f} ms, "
                    f"reitin pituus: {tulos['reitin_pituus']}, "
                    f"tutkitut ruudut: {tulos['tutkitut_ruudut']}"
                )

        vertaile_algoritmien_tuloksia(tulokset, numero)

        print()

        for nimi, mittaukset in tulokset.items():
            onnistuneet = [tulos for tulos in mittaukset if tulos["loytyi"]]

            if not onnistuneet:
                print(f"{nimi}: reittiä ei löytynyt.")
                continue

            ajat = [tulos["aika_ms"] for tulos in onnistuneet]
            keskiarvo = sum(ajat) / len(ajat)

            print(f"{nimi}:")
            print(f"  Ajan keskiarvo: {keskiarvo:.3f} ms")
            print(f"  Pienin aika: {min(ajat):.3f} ms")
            print(f"  Suurin aika: {max(ajat):.3f} ms")
            print(
                "  Reitin pituus: "
                f"{onnistuneet[0]['reitin_pituus']} askelta"
            )
            print(
                "  Yksilöllisiä tutkittuja ruutuja: "
                f"{onnistuneet[0]['yksilolliset_ruudut']}"
            )

        print("-" * 50)


if __name__ == "__main__":
    main()
