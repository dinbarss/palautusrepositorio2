from kivi_paperi_sakset import KiviPaperiSakset


class KPSTekoaly(KiviPaperiSakset):
    def __init__(self, tekoaly):
        super().__init__()
        self._tekoaly = tekoaly

    def _toisen_siirto(
        self, ensimmaisen_siirto: str, tokan_siirto: str | None = None
    ) -> str:
        tokan_siirto = self._tekoaly.anna_siirto()
        self._tekoaly.aseta_siirto(ensimmaisen_siirto)

        return tokan_siirto

    def _tulosta_toisen_siirto(self, tokan_siirto: str) -> None:
        print(f"Tietokone valitsi: {tokan_siirto}")
