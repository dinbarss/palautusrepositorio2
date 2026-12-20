from kivi_paperi_sakset import KiviPaperiSakset


class KPSPelaajaVsPelaaja(KiviPaperiSakset):
    def _toisen_siirto(
        self, ensimmaisen_siirto: str, tokan_siirto: str | None = None
    ) -> str:
        if tokan_siirto is not None:
            return tokan_siirto

        return input("Toisen pelaajan siirto: ")
