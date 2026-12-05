# Testausraportti

## 1. Testauksen tavoitteet

Testauksen tarkoituksena on varmistaa, että Pathfinding Lab toimii oikein ja että molemmat toteutetut reitinhakualgoritmit löytävät reittejä odotetulla tavalla. Testasin erityisesti ruudukon toimintaa, A\*- ja Fringe Search -algoritmeja sekä ohjelman käyttöliittymän eri toimintoja.

## 2. Testausympäristö

Testaus toteutettiin seuraavassa ympäristössä:

- Ohjelmointikieli: Python 3.11
- Riippuvuuksien hallinta: Poetry
- Käyttöliittymä: Pygame
- Testauskirjasto: unittest
- Testikattavuus: coverage.py

## 3. Yksikkötestaus

Kirjoitin ohjelmalle yksikkötestejä Pythonin unittest-kirjastolla. Testit on jaettu kolmeen tiedostoon, jotta eri osien testaaminen pysyy selkeänä.

- `test_grid.py` testaa ruudukon toimintaa, esteitä ja naapuriruutujen hakemista.
- `test_astar.py` testaa A\*-algoritmin toimintaa ja reitin löytämistä.
- `test_fringe_search.py` testaa Fringe Search -algoritmin toimintaa ja reitin löytämistä.

Testeissä käydään läpi esimerkiksi tilanteita, joissa reitti löytyy normaalisti tai esteiden kiertämisen kautta. Testeissä tarkistetaan myös tilanne, jossa reittiä ei ole mahdollista löytää. Lisäksi testasin esimerkiksi sitä, mitä tapahtuu, kun lähtö- ja maalipiste ovat samassa ruudussa tai niiden kohdalla on este.

Testit suoritettiin seuraavalla komennolla:

`poetry run python -m unittest discover -s tests -v`

Kaikki 29 testiä menivät läpi, eikä testien suorittamisessa tullut virheitä.

## 4. Testikattavuus

Testikattavuutta mittasin coverage.py-työkalulla. Käytin seuraavia komentoja:

`poetry run coverage run -m unittest discover -s tests`

`poetry run coverage report -m`

Testikattavuuden tulokset olivat seuraavat:

| Tiedosto                | Kattavuus |
| ----------------------- | --------: |
| `__init__.py`           |     100 % |
| `astar.py`              |      98 % |
| `fringe_search.py`      |      92 % |
| `grid.py`               |     100 % |
| `test_astar.py`         |      98 % |
| `test_fringe_search.py` |      98 % |
| `test_grid.py`          |      98 % |
| **Yhteensä**            |  **97 %** |

Kattavuus oli mielestäni hyvä. Kaikkia koodin rivejä ei kuitenkaan saatu testien kautta suoritettua. On myös hyvä huomioida, että käyttöliittymän `visualizer.py`-tiedostoa ei ole mukana tässä kattavuustuloksessa, vaan testasin sen toimintaa erikseen käyttämällä ohjelmaa.

## 5. Käyttöliittymän manuaalinen testaus

Käyttöliittymää testasin käynnistämällä ohjelman ja kokeilemalla sen eri toimintoja. Tarkistin, että ruudukko näkyy oikein ja että sitä pystyy muokkaamaan hiirellä.

Testasin seuraavia toimintoja:

- Eri kokoisten karttojen avaaminen.
- Lähtö- ja maalipisteen asettaminen.
- Esteiden lisääminen ja poistaminen.
- A\*- ja Fringe Search -algoritmien valitseminen.
- Reitinhaun suorittaminen.
- Tutkittujen ruutujen ja löydetyn reitin näyttäminen.
- Molempien algoritmien vertailun käynnistäminen.
- Vertailutulosten näyttäminen sivupaneelissa.
- Ruudukon tyhjentäminen ja ohjelman sulkeminen.

Kaikki kokeilemani käyttöliittymän toiminnot toimivat odotetusti.

## 6. Täydentävä testaus

Yksikkötestien lisäksi testasin ohjelman toimintaa manuaalisesti erilaisilla ruudukoilla. Tarkoituksena oli varmistaa, että ohjelman eri osat toimivat yhdessä eikä testaus rajoitu pelkästään yksittäisiin metodeihin.

Erityisesti testasin algoritmien vertailutoimintoa tilanteessa, jossa reittiä ei ole mahdollista löytää. Molemmat algoritmit suorittivat haun ja ilmoittivat, ettei reittiä löytynyt.

Lisäksi testasin käyttöliittymän toimintaa eri kokoisilla ruudukoilla sekä ruudukon muokkaamista ja algoritmien käynnistämistä. Näissä testeissä ei havaittu ongelmia.

## 7. Algoritmien suorituskykyvertailu

Vertailin A\*- ja Fringe Search -algoritmien suorituskykyä erillisellä Python-ohjelmalla (tests/benchmark_algorithms.py). Tarkoituksena oli selvittää, miten ruudukon koko ja esteiden määrä vaikuttavat algoritmien suoritusaikoihin.

Testasin kolmea ruudukkokokoa (30 × 20, 50 × 50 ja 100 × 100) sekä neljää estetiheyttä (25 %, 50 %, 75 % ja 90 %). Jokaisella yhdistelmällä käytettiin viittä eri satunnaissiemenellä luotua karttaa. Kummallakin algoritmilla tehtiin 30 mittausta jokaista karttaa kohden.

Tulosten perusteella Fringe Search oli nopeampi erityisesti suurilla ruudukoilla ja pienemmällä estetiheydellä. Suuremmilla estetiheyksillä A\* oli puolestaan usein hieman nopeampi. Erot olivat kuitenkin monessa tapauksessa melko pieniä.

Molemmat algoritmit löysivät kaikista kartoista yhtä pitkän reitin ja tutkivat saman määrän ruutuja.

Testauksen rajoitukset

Testikarttoihin jätettiin aina vapaa reitti lähtöpisteestä maaliin. Reitti kulki ensin oikealle ja sitten alaspäin, joten kartat eivät edusta kaikkia mahdollisia sokkelorakenteita. Myös käytetty tietokone ja suoritusympäristö voivat vaikuttaa mittaustuloksiin.

Testauksen perusteella sain kuitenkin hyvän käsityksen siitä, miten algoritmit suoriutuvat erikokoisilla ruudukoilla ja erilaisilla estetiheyksillä.

## 8. Yhteenveto

Testauksen perusteella ohjelman tärkeimmät toiminnot toimivat suunnitellusti. Kaikki 29 yksikkötestiä menivät läpi ja testikattavuudeksi saatiin 97 %. Ruudukon ja reitinhakualgoritmien toimintaa testattiin useilla erilaisilla tilanteilla.

Käyttöliittymän toiminta ja algoritmien vertailu tarkistettiin lisäksi manuaalisesti. Suorituskykyvertailussa molemmat algoritmit löysivät kaikista testatuista kartoista reitin, ja niiden suoritusajoissa havaittiin eroja ruudukon koon ja estetiheyden mukaan. Testauksen aikana löytyneet ongelmat on korjattu.
