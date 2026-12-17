# Toteutusraportti

## Ohjelman rakenne

Työn tavoitteena on toteuttaa sovellus, jolla voidaan vertailla kahta reitinhakualgoritmia, A\*:aa ja Fringe Searchia. Sovelluksessa käyttäjä voi luoda ruudukon, lisätä siihen esteitä sekä määrittää lähtö- ja maalipisteen. Tämän jälkeen algoritmi etsii reitin pisteiden välille ja näyttää löydetyn reitin graafisesti.

Ohjelma on toteutettu Pythonilla ja käyttöliittymässä käytetään Pygame-kirjastoa. Koodi on jaettu eri tiedostoihin toimintojen mukaan. Ruudukon käsittelyyn liittyvät toiminnot sijaitsevat `grid.py`-tiedostossa. A\*-algoritmi on toteutettu `astar.py`-tiedostossa ja Fringe Search omassa `fringe_search.py`-tiedostossaan. Käyttöliittymästä ja algoritmien visualisoinnista vastaa `visualizer.py`.

Ruudukko koostuu kaksiulotteisista koordinaateista, ja esteiden sijainnit tallennetaan set-tietorakenteeseen. Molemmat algoritmit käyttävät sanakirjoja reitin kustannusten ja edeltävien ruutujen tallentamiseen. A\* käyttää lisäksi `heapq`-kirjaston tarjoamaa kekorakennetta seuraavan tutkittavan ruudun valintaan. Fringe Search puolestaan käsittelee ruutuja listoissa kustannusrajan perusteella.

## Algoritmien aikavaativuudet ja suorituskyky

A*-algoritmin suorituskykyyn vaikuttavat erityisesti tutkittavien ruutujen määrä ja niiden käsittely. Algoritmi käyttää `heapq`-kirjaston kekorakennetta, jonka avulla seuraava tutkittava ruutu valitaan tehokkaasti. Alkion lisääminen ja poistaminen keosta vie O(log V) aikaa, missä V tarkoittaa ruutujen määrää. Koska jokaisella ruudulla on enintään neljä naapuria, A*-algoritmin aikavaativuus on tässä ruudukossa O(V log V), kun kukin ruutu käsitellään enintään kerran.

Fringe Search käyttää kekorakenteen sijaan listoja, joissa ruutuja käsitellään kustannusrajan perusteella. Listaan lisääminen on nopeaa, mutta alkion poistaminen listan alusta (`pop(0)`) on hitaampaa, koska muut alkiot siirtyvät sen jälkeen yhden paikan vasemmalle. Myös listan sisältämien duplikaattien poistaminen vaatii listan läpikäyntiä. Näillä asioilla on vaikutusta algoritmin suoritusaikaan etenkin silloin, kun listoissa on paljon alkioita.

Molempien algoritmien suorituskyky riippuu ruudukon koosta ja esteiden sijoittelusta. Myös löydettävän reitin pituus ja algoritmin tutkimien ruutujen määrä vaikuttavat siihen, kuinka kauan haku kestää.

## Käytettävyys ja visualisointi

Sovelluksessa on graafinen käyttöliittymä, jonka avulla käyttäjä voi muokata ruudukkoa hiirellä ja käynnistää algoritmit näppäimistön avulla. Eri ruututyypit, kuten esteet, lähtöpiste, maalipiste ja löydetty reitti, esitetään eri väreillä. Näin algoritmien toimintaa on helpompi seurata.

Käyttöliittymässä voidaan myös vertailla molempia algoritmeja samalla ruudukolla. Vertailussa näytetään suoritusaikojen keskiarvo, pienin ja suurin suoritusaika sekä löydetyn reitin pituus ja tutkittujen ruutujen määrä.

## Puutteet ja jatkokehitys

Jatkokehityksenä sovellukseen voisi lisätä esimerkiksi diagonaalisen liikkumisen, mahdollisuuden vertailla algoritmeja useammilla erilaisilla kartoilla sekä kuvaajia, joiden avulla suorituskykyeroja olisi helpompi havainnollistaa. Myös käyttöliittymää ja ohjelman rakennetta voisi kehittää edelleen esimerkiksi jakamalla käyttöliittymäluokan vastuita pienempiin kokonaisuuksiin sekä tehdä käyttöliittymästä käyttäjäystävällisemmän.
