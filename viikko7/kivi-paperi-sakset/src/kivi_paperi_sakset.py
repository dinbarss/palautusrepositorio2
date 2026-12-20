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
            ekan_siirto = self._ensimmaisen_siirto()

        print("Kiitos!")
        print(self._tuomari)

    def pelaa_kierros(
        self, ekan_siirto: str, tokan_siirto: str | None = None
    ) -> str | None:
        if not self._onko_ok_siirto(ekan_siirto):
            return None

        tokan_siirto = self._toisen_siirto(ekan_siirto, tokan_siirto)
        if not self._onko_ok_siirto(tokan_siirto):
            return None

        self._tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        return tokan_siirto

    @property
    def tuomari(self) -> Tuomari:
        return self._tuomari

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