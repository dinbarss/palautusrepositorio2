from abc import ABC, abstractmethod

from tuomari import Tuomari


class KiviPaperiSakset(ABC):
    def __init__(self):
        self._tuomari = Tuomari()

    def pelaa(self):
        self._tuomari = Tuomari()
        ekan_siirto = self._ensimmaisen_siirto()

        while self._onko_ok_siirto(ekan_siirto):
            tokan_siirto = self.pelaa_kierros(ekan_siirto)
            if tokan_siirto is None:
                break
            self._tulosta_toisen_siirto(tokan_siirto)
            print(self._tuomari)
            if self.peli_paattynyt:
                break
            ekan_siirto = self._ensimmaisen_siirto()

        if self.voittaja is not None:
            print(f"{self.voittaja} voitti pelin!")
        print("Kiitos!")
        print(self._tuomari)

    def pelaa_kierros(
        self, ekan_siirto: str, tokan_siirto: str | None = None
    ) -> str | None:
        if self.peli_paattynyt or not self._onko_ok_siirto(ekan_siirto):
            return None

        tokan_siirto = self._toisen_siirto(ekan_siirto, tokan_siirto)
        if not self._onko_ok_siirto(tokan_siirto):
            return None

        self._tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        return tokan_siirto

    @property
    def tuomari(self) -> Tuomari:
        return self._tuomari

    @property
    def peli_paattynyt(self) -> bool:
        return self.voittaja is not None

    @property
    def voittaja(self) -> str | None:
        if (
            self._tuomari.ekan_pisteet >= 3
            and self._tuomari.ekan_pisteet - self._tuomari.tokan_pisteet >= 2
        ):
            return "Pelaaja 1"
        if (
            self._tuomari.tokan_pisteet >= 3
            and self._tuomari.tokan_pisteet - self._tuomari.ekan_pisteet >= 2
        ):
            return "Pelaaja 2"
        return None

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    def _tulosta_toisen_siirto(self, tokan_siirto: str) -> None:
        pass

    # toteutus vaihtelee eri pelityypeissä
    @abstractmethod
    def _toisen_siirto(
        self, ensimmaisen_siirto: str, tokan_siirto: str | None = None
    ) -> str:
        pass

    def _onko_ok_siirto(self, siirto: str) -> bool:
        return siirto in ("k", "p", "s")