class _Komento:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote
        self._edellinen_arvo = sovelluslogiikka.arvo()

    def _tallenna_edellinen_arvo(self):
        self._edellinen_arvo = self._sovelluslogiikka.arvo()

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._edellinen_arvo)

    def _lue_operandi(self):
        try:
            return int(self._lue_syote())
        except Exception:
            return 0


class Summa(_Komento):
    def suorita(self):
        self._tallenna_edellinen_arvo()
        self._sovelluslogiikka.plus(self._lue_operandi())


class Erotus(_Komento):
    def suorita(self):
        self._tallenna_edellinen_arvo()
        self._sovelluslogiikka.miinus(self._lue_operandi())


class Nollaus(_Komento):
    def suorita(self):
        self._tallenna_edellinen_arvo()
        self._sovelluslogiikka.nollaa()
