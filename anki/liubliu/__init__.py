"""Liubliu: lleva tus repasos de ruso a la app. Solo lee; no cambia tarjetas, mazos ni horarios.

Envía, únicamente a un gist secreto de tu cuenta de GitHub: las palabras que ya empezaste,
su frase de ejemplo, si están asentadas, y cuántos repasos hiciste cada día.
"""
import hashlib
import json

from aqt import gui_hooks, mw
from aqt.qt import QAction, QInputDialog, QLineEdit, QMenu
from aqt.utils import showWarning, tooltip

from . import datos

PROGRESO, ARCHIVO = "liubliu-progreso.json", "liubliu-anki.json"
API = "https://api.github.com"


class Aviso(Exception):
    pass


def conf():
    return mw.addonManager.getConfig(__name__) or {}


def guarda(**k):
    c = conf()
    c.update(k)
    mw.addonManager.writeConfig(__name__, c)


def leer():
    r = datos.resumen(mw.col.db, mw.col.get_config("rollover", 4))
    r["mazo"] = mw.col.decks.name(r["mazo"]) if r["mazo"] else ""
    return r


def pide(metodo, ruta, clave, cuerpo=None):
    import requests

    r = requests.request(
        metodo, API + ruta, json=cuerpo, timeout=30,
        headers={"Authorization": "Bearer " + clave, "Accept": "application/vnd.github+json"},
    )
    if r.status_code == 401:
        raise Aviso("GitHub no reconoce la clave. Crea otra y vuelve a conectar.")
    if r.status_code in (403, 404):
        raise Aviso("La clave no tiene permiso para gists.")
    if not r.ok:
        raise Aviso("GitHub no respondió. Se intentará en la próxima sincronización.")
    return r.json()


def busca(clave):
    otro = None
    for p in range(1, 6):
        l = pide("GET", "/gists?per_page=100&page=%d" % p, clave)
        for g in l:
            if PROGRESO in g["files"]:
                return g["id"]
            if ARCHIVO in g["files"]:
                otro = otro or g["id"]
        if len(l) < 100:
            break
    return otro


def envia(clave, r):
    cuerpo = {"files": {ARCHIVO: {"content": json.dumps(r, ensure_ascii=False)}}}
    gist = busca(clave)
    if gist:
        pide("PATCH", "/gists/" + gist, clave, cuerpo)
    else:
        pide("POST", "/gists", clave, {"description": "Progreso de Liubliu", "public": False, **cuerpo})


def actualiza(visible=False):
    """Envía los repasos si hay algo nuevo. Sin avisos cuando corre solo."""
    clave = conf().get("clave", "")
    if not clave or not mw.col:
        return
    try:
        r = leer()
    except Exception as e:
        if visible:
            showWarning("Liubliu no pudo leer la colección: %s" % e)
        return
    h = hashlib.sha256((clave + datos.huella(r)).encode()).hexdigest()
    if not visible and h == conf().get("ultimo"):
        return

    def fin(f):
        try:
            f.result()
        except Aviso as e:
            return showWarning(str(e)) if visible else None
        except Exception:
            return showWarning("No hay conexión con GitHub.") if visible else None
        guarda(ultimo=h)
        if visible:
            tooltip("Liubliu: %d palabras enviadas." % len(r["palabras"]))

    mw.taskman.run_in_background(lambda: envia(clave, r), fin)


def conectar():
    t, ok = QInputDialog.getText(
        mw, "Conectar con Liubliu",
        "Pega tu clave de GitHub (solo necesita el permiso «gist»).\nSe guarda en esta PC, en la configuración del complemento.",
        QLineEdit.EchoMode.Password,
    )
    if ok and t.strip():
        guarda(clave=t.strip(), ultimo="")
        actualiza(True)


def enviar():
    if conf().get("clave"):
        actualiza(True)
    else:
        conectar()


def copiar():
    r = leer()
    mw.app.clipboard().setText(json.dumps(r, ensure_ascii=False))
    tooltip("Copiado: %d palabras. Pégalo en Liubliu, en Mi ruso > Tu Anki." % len(r["palabras"]))


def desconectar():
    guarda(clave="", ultimo="")
    tooltip("Liubliu desconectado.")


menu = QMenu("Liubliu", mw)
for texto, f in (("Conectar", conectar), ("Enviar ahora", enviar), ("Copiar repasos", copiar), ("Desconectar", desconectar)):
    a = QAction(texto, menu)
    a.triggered.connect(lambda _=False, f=f: f())
    menu.addAction(a)
mw.form.menuTools.addMenu(menu)

gui_hooks.sync_did_finish.append(lambda: actualiza())
gui_hooks.reviewer_will_end.append(lambda: actualiza())
