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

## 7. Algoritmien suorituskyvyn vertailu

Algoritmien suorituskykyä testattiin kahdella eri tavalla. Ensin käytettiin itse luotuja satunnaisia ruudukoita. Tämän lisäksi testattiin algoritmeja suurella MovingAI-tietokannan kartalla, jotta saatiin mukaan myös pidempiä ja haastavampia reitinhakutilanteita.

### 7.1 Satunnaiset ruudukot

Ensimmäisissä suorituskykytesteissä käytettiin kolmea erikokoista ruudukkoa:

- 30 × 20
- 50 × 50
- 100 × 100

Ruudukoissa kokeiltiin neljää eri estetiheyttä: 25 %, 50 %, 75 % ja 90 %. Jokaisesta koko- ja estetiheyden yhdistelmästä luotiin viisi erilaista ruudukkoa. Molemmilla algoritmeilla tehtiin 30 mittausta jokaisella ruudukolla.

Tuloksista huomattiin, että Fringe Search oli usein nopeampi erityisesti suuremmissa ruudukoissa, joissa esteitä oli vähemmän. A\* oli puolestaan joissakin tapauksissa nopeampi, kun esteitä oli paljon. Molemmat algoritmit löysivät samoissa testitilanteissa yhtä pitkät reitit.

Testauksessa oli kuitenkin yksi rajoitus. Ruudukoihin luotiin tarkoituksella esteetön reitti lähtöpisteestä maaliin. Tämän vuoksi osa reiteistä saattoi olla melko helppoja, eivätkä ne välttämättä vastanneet monimutkaisempia reitinhakutilanteita.

### 7.2 MovingAI-kartalla suoritettu testaus

Palautteen perusteella tein lisäksi suorituskykytestejä MovingAI-tietokannan `maze512-1-0.map`-kartalla. Kartan koko on 512 × 512 ruutua. Testaukseen valittiin kartan skenaariotiedostosta kymmenen lähtö- ja maalipisteparia, joiden välinen etäisyys oli suuri.

Jokaisessa skenaariossa molemmille algoritmeille tehtiin ensin yksi lämmittelyajo ja sen jälkeen kymmenen varsinaista mittausta. Algoritmien suoritusjärjestystä vaihdeltiin mittausten aikana, jotta suoritusjärjestys ei vaikuttaisi tuloksiin liikaa. Suoritusajat mitattiin millisekunteina.

Alla olevassa taulukossa näkyvät kunkin skenaarion keskimääräiset suoritusajat sekä algoritmien löytämien reittien pituudet.

|     Skenaario | Reitin pituus (ruutua) |    A\* (ms) | Fringe Search (ms) |
| ------------: | ---------------------: | ----------: | -----------------: |
|             1 |                   4642 |     389,321 |            375,510 |
|             2 |                   4631 |     405,752 |            398,052 |
|             3 |                   4725 |     596,635 |            565,032 |
|             4 |                   4824 |     789,444 |            795,200 |
|             5 |                   4829 |     533,997 |            511,236 |
|             6 |                   4502 |     743,817 |            745,913 |
|             7 |                   4812 |     547,833 |            522,910 |
|             8 |                   4791 |     857,180 |            785,861 |
|             9 |                   4385 |     786,996 |            739,205 |
|            10 |                   4632 |     604,744 |            582,225 |
| **Keskiarvo** |                      – | **625,572** |        **602,114** |

Kun kymmenen skenaarion keskimääräisiä suoritusaikoja verrattiin, Fringe Search oli noin 3,75 % nopeampi kuin A*. Fringe Search oli nopeampi kahdeksassa skenaariossa kymmenestä. A* oli hieman nopeampi kahdessa skenaariossa.

Molemmat algoritmit löysivät kaikissa skenaarioissa yhtä pitkän reitin. Myös tutkittujen ruutujen määrät olivat hyvin lähellä toisiaan. A\* tutki keskimäärin noin 102 984 yksilöllistä ruutua ja Fringe Search noin 102 963 ruutua.

Tulosten perusteella algoritmien suorituskyvyssä ei ollut suurta eroa. Fringe Search oli kokonaisuutena hieman nopeampi, mutta tulos vaihteli skenaarioiden välillä. Myös mittausympäristö voi vaikuttaa suoritusaikoihin, joten tuloksista ei voi päätellä, että Fringe Search olisi aina A\*:ta nopeampi.

MovingAI-kartan alkuperäiset skenaariot on tehty kahdeksansuuntaista liikkumista varten. Tässä projektissa algoritmit liikkuvat kuitenkin vain neljään suuntaan. Tämän vuoksi vertailin ainoastaan omien algoritmieni tuloksia samoilla kartoilla ja lähtö- sekä maalipisteillä. Reittien pituuksia ei siis verrattu suoraan MovingAI-aineiston ilmoittamiin optimaalisiin reittipituuksiin.

### 7.3 Suorituskykytestauksen yhteenveto

Testien perusteella molemmat algoritmit löysivät samoissa testitilanteissa yhtä pitkät reitit. Suoritusaikojen erot olivat melko pieniä, eikä kumpikaan algoritmi ollut kaikissa tilanteissa nopeampi.

MovingAI-kartalla tehty testaus täydensi aiempia satunnaisilla ruudukoilla tehtyjä testejä. Sen avulla algoritmeja päästiin testaamaan myös suuremmalla kartalla ja pidemmillä reiteillä. Jatkokehityksessä testituloksia voisi havainnollistaa kuvaajilla, joista näkisi helpommin algoritmien suoritusajat ja tutkittujen ruutujen määrät eri testitilanteissa.

## 8. Yhteenveto

Testauksen perusteella ohjelman tärkeimmät toiminnot toimivat suunnitellusti. Kaikki 29 yksikkötestiä menivät läpi ja testikattavuudeksi saatiin 97 %. Ruudukon ja reitinhakualgoritmien toimintaa testattiin useilla erilaisilla tilanteilla.

Käyttöliittymän toiminta ja algoritmien vertailu tarkistettiin lisäksi manuaalisesti. Suorituskykyvertailussa molemmat algoritmit löysivät kaikista testatuista kartoista reitin ja niiden suoritusajoissa havaittiin eroja ruudukon koon ja estetiheyden mukaan. Testauksen aikana löytyneet ongelmat on korjattu.
