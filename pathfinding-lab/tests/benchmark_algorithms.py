
"""A*- ja Fringe Search -algoritmien suorituskyvyn vertailu."""

import random
from statistics import mean, median
from time import perf_counter

from pathfinding_lab.astar import AStar
from pathfinding_lab.fringe_search import FringeSearch
from pathfinding_lab.grid import Ruudukko


TOISTOT = 30
ESTETIHEYDET = (0.25, 0.50, 0.75, 0.90)
RUUDUKKOKOOT = ((30, 20), (50, 50), (100, 100))
SIEMENET = (10, 20, 30, 40, 50)


def luo_ruudukko(leveys, korkeus, estetiheys, siemen):
    """Luo toistettavan ruudukon, jossa on tunnettu vapaa reitti."""
    ruudukko = Ruudukko(leveys, korkeus)

    lahto = (1, 1)
    maali = (leveys - 2, korkeus - 2)

    # Varataan reitti, joka kulkee ensin oikealle ja sitten alas.
    vapaa_reitti = {
        (x, 1) for x in range(1, leveys - 1)
    } | {
        (leveys - 2, y) for y in range(1, korkeus - 1)
    }

    mahdolliset_esteet = [
        (x, y)
        for x in range(leveys)
        for y in range(korkeus)
        if (x, y) not in vapaa_reitti
    ]

    satunnaislukija = random.Random(siemen)
    satunnaislukija.shuffle(mahdolliset_esteet)

    tavoite = round(leveys * korkeus * estetiheys)

    for x, y in mahdolliset_esteet[:tavoite]:
        ruudukko.lisaa_este(x, y)

    return ruudukko, lahto, maali



def mittaa_algoritmi(algoritmiluokka, ruudukko, lahto, maali):
    """Mittaa algoritmin suoritusajan ja kerää tulokset."""
    algoritmi = algoritmiluokka(ruudukko)

    reitti = algoritmi.hae_reitti(lahto, maali)

    tutkitut = algoritmi.tutkitut_ruudut

    return {
        "aika": algoritmi.suoritusaika * 1000,
        "reitin_pituus": len(reitti) - 1 if reitti else None,
        "tutkitut": len(set(tutkitut)),
        "kasittelyt": len(tutkitut),
    }



def suorita_vertailu(ruudukko, lahto, maali):
    """Suorittaa algoritmien vertailun usealla toistolla."""
    algoritmit = {
        "A*": AStar,
        "Fringe Search": FringeSearch,
    }

    tulokset = {
        nimi: [] for nimi in algoritmit
    }

    # Lämmittelyajot, joita ei oteta mukaan tuloksiin.
    for algoritmiluokka in algoritmit.values():
        mittaa_algoritmi(algoritmiluokka, ruudukko, lahto, maali)

    algoritmilista = list(algoritmit.items())

    for kierros in range(TOISTOT):
        jarjestys = (
            algoritmilista
            if kierros % 2 == 0
            else list(reversed(algoritmilista))
        )

        for nimi, algoritmiluokka in jarjestys:
            tulos = mittaa_algoritmi(
                algoritmiluokka, ruudukko, lahto, maali
            )
            tulokset[nimi].append(tulos)

    return tulokset


def tulosta_tulokset(tulokset, leveys, korkeus, estetiheys):
    """Tulostaa vertailun yhteenvetotulokset."""
    print(f"\nRuudukko: {leveys} x {korkeus}")
    print(f"Tavoiteltu estetiheys: {estetiheys * 100:.0f} %")

    for nimi, mittaukset in tulokset.items():
        ajat = [tulos["aika"] for tulos in mittaukset]
        reitin_pituudet = [
            tulos["reitin_pituus"]
            for tulos in mittaukset
            if tulos["reitin_pituus"] is not None
        ]
        tutkitut = [tulos["tutkitut"] for tulos in mittaukset]
        kasittelyt = [tulos["kasittelyt"] for tulos in mittaukset]

        print(f"\n{nimi}")
        print(f"  Keskimääräinen suoritusaika: {mean(ajat):.4f} ms")
        print(f"  Suoritusajan mediaani: {median(ajat):.4f} ms")
        print(f"  Lyhin suoritusaika: {min(ajat):.4f} ms")
        print(f"  Pisin suoritusaika: {max(ajat):.4f} ms")

        if reitin_pituudet:
            print(
                "  Reitin pituus: "
                f"{mean(reitin_pituudet):.1f} askelta"
            )
        else:
            print("  Reittiä ei löytynyt.")

        print(f"  Keskimäärin tutkittuja ruutuja: {mean(tutkitut):.1f}")
        print(f"  Keskimäärin käsittelykertoja: {mean(kasittelyt):.1f}")


def main():
    """Suorittaa kaikki suorituskykytestit usealla satunnaissiemenellä."""
    print("A* ja Fringe Search -algoritmien suorituskykyvertailu")
    print(f"Testattavia karttoja: {len(SIEMENET)}")
    print(
        "Mittauksia algoritmia kohden: "
        f"{TOISTOT * len(SIEMENET)}"
    )

    for leveys, korkeus in RUUDUKKOKOOT:
        for estetiheys in ESTETIHEYDET:
            yhdistetyt_tulokset = {
                "A*": [],
                "Fringe Search": [],
            }

            for siemen in SIEMENET:
                ruudukko, lahto, maali = luo_ruudukko(
                    leveys,
                    korkeus,
                    estetiheys,
                    siemen,
                )

                tulokset = suorita_vertailu(
                    ruudukko,
                    lahto,
                    maali,
                )

                for nimi, mittaukset in tulokset.items():
                    yhdistetyt_tulokset[nimi].extend(mittaukset)

            tulosta_tulokset(
                yhdistetyt_tulokset,
                leveys,
                korkeus,
                estetiheys,
            )


if __name__ == "__main__":
    main()
