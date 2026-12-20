---
name: ui-testaus
description: 'Testaa kivi-paperi-sakset-sovelluksen web-käyttöliittymä selaimella Playwright MCP:n avulla. Käytä tätä skillia, kun käyttöliittymää on muutettu tai käyttäjä pyytää testaamaan käyttöliittymää.'
---

# Web-käyttöliittymän selaintestaus

Testaa sovelluksen toiminta oikeassa selaimessa Playwright MCP:n avulla. Älä
tyydy tarkistamaan käyttöliittymää HTTP-pyynnöillä, Robot Frameworkillä tai
pelkällä testiclientillä: testaa käyttäjän näkyvät sivut, kontrollit,
pelikierrokset ja tulokset selaimessa.

## Käynnistys ja selaimen valmistelu

1. Avaa komentorivi projektin juuressa `viikko7/kivi-paperi-sakset/`.
2. Jos riippuvuuksia ei ole synkronoitu, suorita `uv sync`.
3. Tarkista selaimella Playwright MCP:n avulla ensin osoite
   `http://127.0.0.1:5001/`. Käyttäjä on voinut jo käynnistää palvelimen.
4. Jos osoitteessa ei ole tämän projektin sovellusta, käynnistä se komennolla
   `uv run python src/web_index.py`. Sovellus käyttää porttia 5001.
5. Jos portti 5001 on varattu toiselle sovellukselle, älä pysäytä tuntematonta
   prosessia. Käynnistä projekti vaihtoehtoisesti porttiin 5003 komennolla
   `uv run flask --app web_app run --no-reload --port 5003` työhakemistosta
   `viikko7/kivi-paperi-sakset/src/` ja testaa osoitetta
   `http://127.0.0.1:5003/`. Älä käytä porttia 5000.
6. Varmista, että Playwright MCP:n selaintyökalut ovat käytettävissä. Käytä
   selaimen navigointia, saavutettavuuspuunäkymää, klikkauksia ja tarvittaessa
   kuvakaappauksia. Jos MCP-selain tai selainbinääri puuttuu, älä väitä
   selainkokeilua tehdyksi; kerro mikä valmistelu puuttuu.
7. Testaa sovellusta samassa palvelinprosessissa. Pelitila ja tekoälyn muisti
   ovat prosessin muistissa. Eristä itsenäiset ottelut eri selainkonteksteihin
   tai aloita uusi peli käyttöliittymästä.

## Testattavat tilanteet

Käy läpi kaikki seuraavat tilanteet. Pelaa vuorot käyttöliittymän kontrolleilla
ja varmista näkyvä pistetilanne sekä kierroksen tai ottelun tulos.

1. **Aloitussivu:** kaikki kolme pelimuotoa näkyvät selkeästi ja jokaisesta
   pääsee aloittamaan uuden pelin.
2. **Pelaaja vastaan pelaaja:** molemmille pelaajille näkyvät omat siirrot.
   Pelaa ainakin yksi kierros, tarkista tulos ja pisteiden päivittyminen sekä
   kokeile tasapeliä.
3. **Perustekoäly:** aloita peli, valitse siirto ja varmista, että tekoälyn
   siirto, kierroksen tulos ja pistetilanne näkyvät.
4. **Parannettu tekoäly:** tee vastaavat tarkistukset ja pelaa useampi kierros,
   jotta ottelun ja tekoälyn muistin tila säilyy pyyntöjen välillä.
5. **Ottelun päättyminen:** varmista, ettei ottelu pääty ennen kuin pelaajalla
   on vähintään kolme voittoa ja kahden voiton johto. Tarkista, että 3–2 ei
   päätä ottelua, mutta 3–1 päättää sen. Varmista myös, että kumpi tahansa
   pelaaja voi voittaa tällä ehdolla ja että tasapelit eivät kasvata
   voittoeroa.
6. **AI-ottelun lopputulos:** testaa AI:ta vastaan sekä voittoon että tappioon
   päättyvä ottelu, jos siirtojen kulku sallii sen. Varmista loppuviestin,
   voittajan ja vastaavan hymiön näkyminen; pelaaja vastaan pelaaja -tilassa
   AI:n hymiötä ei tule näyttää.
7. **Virheellinen tai puuttuva syöte:** yritä lähettää kierros valitsematta
   siirtoa. Varmista, että selain estää virheellisen lomakkeen lähetyksen eikä
   pistetilanne muutu. Jos mahdollista, kokeile Playwright MCP:n kautta myös
   palvelinpuolen virheellistä siirtoa tai pelimuotoa ja varmista, että
   sovellus hylkää sen eikä peli- tai pistetila muutu.
8. **Responsiivisuus ja selainvirheet:** tarkista vähintään tavallinen ja
   kapea selainleveys. Varmista, että kaikki valinnat ja pisteet ovat
   käytettävissä. Tarkista selainkonsolin virheet ja verkon epäonnistumiset;
   erottele peliin vaikuttavat virheet harmittomista, kuten puuttuvasta
   faviconista.

Älä oleta tekoälyn valintoja ennalta, jos sen käyttäytyminen riippuu aiempien
kierrosten muistista. Tarkista jokaisen siirron jälkeen näkyvä tulos ja valitse
seuraava siirto sen perusteella. Älä muuta projektin tiedostoja
selaintestauksen yhteydessä.

## Tulosten raportointi

Raportoi suomeksi lyhyesti:

- käytetty sovelluksen osoite ja varmistus siitä, avautuiko se Playwright-
  selaimessa
- taulukko, jossa on jokainen testattu pelimuoto tai tilanne, tehdyt
  olennaiset tarkistukset ja tulos (`OK`, `EPÄONNISTUI` tai `ESTYI`)
- toteutunut ottelun lopputulos ja pistetilanne kussakin pelimuodossa
- virheellisen syötteen, pelin päättymisehdon, responsiivisuuden sekä
  selainkonsolin ja verkkopyyntöjen tulokset
- virheet ja poikkeamat tarkkoine havaintoineen; älä merkitse testaamatonta
  tilannetta onnistuneeksi
- mahdolliset valmistelun esteet, kuten puuttuva Playwright MCP tai selain.

Jos löydät käyttöliittymästä virheen, kuvaa toistovaiheet ja vaikutus. Älä
korjaa tiedostoja tämän skillin suorittamisen aikana, ellei käyttäjä erikseen
pyydä korjaamaan löydöksiä.
