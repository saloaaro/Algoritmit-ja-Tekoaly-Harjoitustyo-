# Käyttöohje

## 1. Ohjelman käynnistäminen

Ohjelman suorittamiseen tarvitaan Python ja Poetry. Kloonaa ensin repositorio ja siirry projektihakemistoon.

Asenna riippuvuudet komennolla:

```bash
poetry install
```

Käynnistä ohjelma komennolla:

```bash
poetry run python -m pathfinding_lab.visualizer
```

Ohjelma käynnistää graafisen käyttöliittymän, jossa voidaan kokeilla reitinhakua ja vertailla sitä ruudukolla.

## 2. Ruudukon muokkaaminen

Ruudukossa voidaan määrittää lähtöpiste, maalipiste ja esteitä. Käyttäjä voi muokata ruudukkoa seuraavilla komennoilla:

| Näppäin tai toiminto | Toiminto                                   |
| -------------------- | ------------------------------------------ |
| S                    | Lähtöpisteen asettaminen                   |
| G                    | Maalipisteen asettaminen                   |
| E                    | Esteiden lisääminen                        |
| Hiiren vasen painike | Valitun toiminnon suorittaminen ruudukossa |
| Hiiren oikea painike | Esteen poistaminen ruudukolta              |

Lähtöpiste ja maalipiste asetetaan valitsemalla ensin haluttu toiminto näppäimistöltä ja napsauttamalla sen jälkeen haluttua ruutua hiiren vasemmalla painikkeella.

Esteitä lisätään valitsemalla E ja napsauttamalla ruutuja. Esteitä voi lisätä myös maalaamalla: pidä hiiren vasenta painiketta pohjassa ja liikuta hiirtä ruudukon päällä. Kaikki hiiren ohittamat ruudut muuttuvat esteiksi. Esteitä voidaan poistaa hiiren oikealla painikkeella.

## 3. Reitinhakualgoritmin valitseminen ja suorittaminen

Ohjelmassa voidaan käyttää kahta reitinhakualgoritmia:

- A\*-algoritmi
- Fringe Search -algoritmi

Algoritmi valitaan seuraavilla näppäimillä:

| Näppäin | Toiminto                               |
| ------- | -------------------------------------- |
| 1       | A\*-algoritmin valitseminen            |
| 2       | Fringe Search -algoritmin valitseminen |
| R       | Valitun algoritmin suorittaminen       |
| V       | Molempien algoritmien vertailu         |

Kun algoritmi suoritetaan, ohjelma visualisoi haun etenemistä ruudukolla. Tutkitut ruudut ja löydetty reitti esitetään käyttöliittymässä eri väreillä.

## 4. Algoritmien vertailu

Molempien algoritmien suorituskykyä voidaan vertailla painamalla V-näppäintä.

Vertailussa kumpikin algoritmi suoritetaan useita kertoja samalla ruudukolla. Ohjelma näyttää vertailutuloksissa muun muassa:

- Keskimääräisen suoritusajan
- Lyhimmän suoritusajan
- Pisimmän suoritusajan
- Tutkittujen ruutujen määrän
- Löydetyn reitin pituuden

Vertailu auttaa tarkastelemaan algoritmien suorituskykyä erilaisissa ruudukoissa ja tilanteissa.

Jos reittiä ei löydy, ohjelma ilmoittaa siitä eikä näytä löydettyä reittiä.

## 5. Ruudukon koon muuttaminen

Ruudukon kokoa voidaan vaihtaa seuraavilla näppäimillä:

| Näppäin | Ruudukon koko |
| ------- | ------------- |
| F1      | 30 × 20       |
| F2      | 50 × 50       |
| F3      | 100 × 100     |

Erikokoisilla ruudukoilla voidaan tarkastella, miten ruudukon koko vaikuttaa algoritmien toimintaan ja suorituskykyyn.

## 6. Ruudukon tyhjentäminen ja ohjelman sulkeminen

| Näppäin | Toiminto                                        |
| ------- | ----------------------------------------------- |
| C       | Esteiden ja aiempien hakutulosten tyhjentäminen |
| ESC     | Ohjelman sulkeminen                             |

Ruudukon tyhjentämisen jälkeen voidaan aloittaa uusi reitinhaku uusilla asetuksilla.
