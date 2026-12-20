from dataclasses import dataclass
import secrets

from flask import (
    Flask,
    abort,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from kivi_paperi_sakset import KiviPaperiSakset
from kps_tehdas import luo_peli


@dataclass
class AktiivinenPeli:
    peli: KiviPaperiSakset
    pelimuoto: str
    ekan_siirto: str | None = None
    tokan_siirto: str | None = None
    kierroksen_tulos: str | None = None


app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

PELIMUODOT = {
    "a": "Pelaaja vastaan pelaaja",
    "b": "Pelaaja vastaan tietokone",
    "c": "Pelaaja vastaan parannettu tietokone",
}
SIIRROT = {
    "k": "Kivi",
    "p": "Paperi",
    "s": "Sakset",
}
PELIT: dict[str, AktiivinenPeli] = {}


def _aktiivinen_peli() -> AktiivinenPeli | None:
    peli_id = session.get("peli_id")
    peli = PELIT.get(peli_id)
    if peli_id is not None and peli is None:
        session.pop("peli_id", None)
    return peli


@app.get("/")
def etusivu():
    peli = _aktiivinen_peli()
    return render_template(
        "index.html",
        peli=peli,
        pelimuodot=PELIMUODOT,
        siirrot=SIIRROT,
    )


@app.post("/uusi-peli")
def uusi_peli():
    pelimuoto = request.form.get("pelimuoto")
    if pelimuoto not in PELIMUODOT:
        abort(400)

    vanha_peli_id = session.get("peli_id")
    if vanha_peli_id is not None:
        PELIT.pop(vanha_peli_id, None)

    peli = luo_peli(pelimuoto)
    if peli is None:
        abort(400)

    peli_id = secrets.token_urlsafe(16)
    PELIT[peli_id] = AktiivinenPeli(peli, pelimuoto)
    session["peli_id"] = peli_id
    return redirect(url_for("etusivu"))


@app.post("/siirto")
def pelaa_kierros():
    aktiivinen = _aktiivinen_peli()
    if aktiivinen is None:
        flash("Aloita ensin uusi peli.")
        return redirect(url_for("etusivu"))
    if aktiivinen.peli.peli_paattynyt:
        return redirect(url_for("etusivu"))

    ekan_siirto = request.form.get("ekan_siirto")
    tokan_siirto = request.form.get("tokan_siirto")
    if ekan_siirto not in SIIRROT:
        flash("Valitse ensimmäisen pelaajan siirto.")
        return redirect(url_for("etusivu"))
    if aktiivinen.pelimuoto == "a" and tokan_siirto not in SIIRROT:
        flash("Valitse toisen pelaajan siirto.")
        return redirect(url_for("etusivu"))

    tuomari = aktiivinen.peli.tuomari
    pisteet_ennen = (
        tuomari.ekan_pisteet,
        tuomari.tokan_pisteet,
        tuomari.tasapelit,
    )
    vastustajan_siirto = aktiivinen.peli.pelaa_kierros(
        ekan_siirto,
        tokan_siirto if aktiivinen.pelimuoto == "a" else None,
    )
    if vastustajan_siirto is None:
        abort(500)

    pisteet_jalkeen = (
        tuomari.ekan_pisteet,
        tuomari.tokan_pisteet,
        tuomari.tasapelit,
    )
    if aktiivinen.peli.peli_paattynyt:
        voittaja = aktiivinen.peli.voittaja
        if voittaja == "Pelaaja 2" and aktiivinen.pelimuoto != "a":
            voittaja = "Tietokone"
        aktiivinen.kierroksen_tulos = f"{voittaja} voitti pelin viidellä voitolla!"
    elif pisteet_jalkeen[2] > pisteet_ennen[2]:
        aktiivinen.kierroksen_tulos = "Tasapeli"
    elif pisteet_jalkeen[0] > pisteet_ennen[0]:
        aktiivinen.kierroksen_tulos = "Pelaaja 1 voitti kierroksen"
    else:
        voittaja = "Pelaaja 2" if aktiivinen.pelimuoto == "a" else "Tietokone"
        aktiivinen.kierroksen_tulos = f"{voittaja} voitti kierroksen"

    aktiivinen.ekan_siirto = ekan_siirto
    aktiivinen.tokan_siirto = vastustajan_siirto
    return redirect(url_for("etusivu"))


@app.post("/lopeta")
def lopeta_peli():
    peli_id = session.pop("peli_id", None)
    if peli_id is not None:
        PELIT.pop(peli_id, None)
    return redirect(url_for("etusivu"))
