---
agent: agent
description: Katselmoi koko kivi-paperi-sakset-projekti ja raportoi perustellut löydökset muuttamatta tiedostoja.
---

# Koko projektin koodikatselmointi

Katselmoi nykyisen workspacen juurena oleva `kivi-paperi-sakset`-projekti ja
raportoi löydökset. Tämä on vain katselmointi: älä muokkaa, luo tai poista
projektin tiedostoja.

## Työskentelytapa

1. Käytä workspacen juurta tämän projektin juurena. Älä laajenna katselmointia
   repositorion muihin viikkoprojekteihin.
2. Muodosta ensin täydellinen ja todettu luettelo projektin lähdekoodi- ja
   testitiedostoista. Sisällytä kaikki sovelluskoodi, testit, templatet ja
   käyttöliittymän resurssit (esimerkiksi Python-, Robot Framework-, HTML-,
   CSS- ja JavaScript-tiedostot). Tarkista luettelo myös luotettavan tiedosto-
   haun ja versionhallinnan untracked-tiedostojen perusteella. Jätä
   virtuaaliympäristöt, välimuistit, generoitu `.coverage` ja testiraportit pois.
3. Käy **jokainen luetteloon merkitty tiedosto kokonaan läpi**. Älä valitse
   tarkasteltavaksi vain osaa tiedostoista, äläkä lopeta katselmointia
   ensimmäisten löydösten jälkeen. Lue myös ymmärtämisen kannalta olennaiset
   projektin riippuvuus-, ajo- ja konfiguraatiotiedostot kokonaan, ellei ne
   ole selvästi epärelevantteja lukemattomia metatietoja.
4. Katselmoi koko projektin nykyinen tila. Älä rajaa työtä `git diff`iin tai
   viimeisimpiin muutoksiin. Diffiä voi käyttää lisäkontekstina, mutta se ei
   korvaa koko projektin lukemista.
5. Tee katselmointi itse. Älä delegoi sitä aliagentille tai toiselle
   katselmoijalle.
6. Älä muuta, luo tai poista projektin tiedostoja tai hakemistoja. Älä aja
   testejä, rakennuksia, formatointia tai muita komentoja, jotka voivat kirjoittaa
   lähde-, testi- tai raporttitiedostoja. Pelkät read-only-komennot ovat sallittuja.
   Raportoi korjausehdotukset tekstinä.
7. Perusta jokainen löydös luettuun koodiin. Varmista sijainti ja tarkka
   rivinumero tiedostosta; älä arvaa niitä tai esitä spekulaatiota löydöksenä.
8. Ennen raportin toimittamista tarkista, että jokainen `Läpikäydyt tiedostot`
   -luettelon tiedosto on todella luettu eikä luettelo sisällä tiedostoja, joita
   ei luettu. Tarkista myös, että pyydetyt raporttiosiot ovat kaikki mukana.

## Tarkasteltavat näkökulmat

### Osa 4: suunnitteluperiaatteet

Arvioi [Osa 4:n suunnitteluperiaatteita](https://studies.cs.helsinki.fi/ohtu/osa4/),
erityisesti:

- toisteinen koodi ja saman säännön tai toiminnan useat toteutukset
- turhat tai liian vahvat riippuvuudet sekä vastuiden sijoittuminen
- luokkien ja moduulien vastuiden selkeys, kytkentä ja muutosten vaikutusalue
- abstraktioiden ja rajapintojen tarpeellisuus ja johdonmukaisuus.

Älä ehdota abstraktiota tai uudelleenjärjestelyä vain tyylisyistä; perustele,
mikä konkreettinen ongelma nykyisessä rakenteessa syntyy.

### Testien kattavuus ja laatu

Arvioi, testaavatko testit projektin olennaiset käyttötapaukset, liiketoiminta-
ja pelisäännöt, rajatapaukset sekä virhetilanteet. Tarkastele myös testien
assertioiden osuvuutta, eristystä, toistettavuutta ja riippuvuutta ulkoisesta
tilasta. Tunnista olennaiset testaamattomat riskit, mutta älä suosittele
coverage-prosenttia ilman projektissa määriteltyä vaatimusta. Älä muuta tai
lisää testejä.

### Tietoturva

Tarkista vähintään:

- käynnistetäänkö sovellus `debug=True`-asetuksella tai onko debug-palvelin
  käytössä tavalla, joka voi paljastaa tietoja
- onko lähdekoodissa tai konfiguraatiossa kovakoodattuja salasanoja,
  salaisuuksia, avaimia tai muita tunnisteita
- validoidaanko käyttäjän ja muiden epäluotettavien lähteiden syötteet
  palvelinpuolella ennen niiden käyttöä
- käsitelläänkö HTML-templatet, istunnot, virheet ja riippuvuudet turvallisesti.

Perustele, jos jokin kohta ei sovellu projektin toteutustapaan; älä lisää
huomautuksia pelkän tarkistuslistan perusteella.

## Raportin muoto

Kirjoita raportti suomeksi ja käytä seuraavia omia osioita:

1. **Yhteenveto** — yleisarvio ja tärkeimpien riskien lyhyt kooste.
2. **Osa 4: suunnitteluperiaatteet**
3. **Testien kattavuus ja laatu**
4. **Tietoturva**
5. **Läpikäydyt tiedostot** — täsmälleen todella luettujen tiedostojen luettelo.

Käsittele jokainen näkökulma omassa osiossaan. Jos osiosta ei löydy
huomautettavaa, sano se suoraan ja perustele lyhyesti, mitä tarkastelit.

Esitä jokainen löydös näin:

- **Vakavuus ja otsikko**
- **Sijainti:** projektin suhteellinen tiedostopolku ja tarkat rivinumerot
- **Havainto ja vaikutus:** mikä koodissa on ongelmallista ja miksi sillä on
  merkitystä
- **Korjausehdotus:** konkreettinen, rajattu tapa korjata ongelma.

Järjestä löydökset vakavuuden mukaan. Älä raportoi samaa ongelmaa useassa
osiossa; viittaa tarvittaessa toiseen osioon.

Päätä raportti aina osioon **Läpikäydyt tiedostot** ja luettele siinä jokainen
vaiheessa 2 inventoitu lähdekoodi- ja testitiedosto sekä kaikki katselmoinnin
aikana lisäksi luetut konfiguraatio- ja riippuvuustiedostot. Luettelon tulee
vastata täsmälleen todella luettuja tiedostoja.
