"""Lee la colección sin modificarla y arma el resumen que usa Liubliu."""
import html
import json
import re
import time
from datetime import datetime, timedelta

CIR = re.compile(r"[а-яёА-ЯЁ]")
FRASE = re.compile(r"^(.*?[а-яёА-ЯЁ].*?)\s*\(([^()]*[a-záéíóúñü¿¡][^()]*)\)", re.S)


def limpio(t):
    t = re.sub(r"\[sound:[^\]]*\]", " ", t or "")
    t = re.sub(r"<(style|script)\b.*?</\1>", " ", t, flags=re.S | re.I)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"\s+", " ", t.replace("\u0301", "")).strip()


def tarjeta(campos):
    """(ruso, español, frase, traducción), o None si la nota no es de ruso."""
    c = [limpio(x) for x in campos.split("\x1f")]
    ru = next((i for i, x in enumerate(c[:2]) if CIR.search(x)), None)
    if ru is None or len(c[ru]) > 60:
        return None
    es = next((x for i, x in enumerate(c) if i != ru and x and not CIR.search(x) and not x.isdigit()), "")
    if not es:
        return None
    frase = trad = ""
    for i, x in enumerate(c):
        m = FRASE.match(x) if i != ru else None
        if m:
            frase, trad = m.group(1).strip(), m.group(2).strip()
            break
    return c[ru], es[:120], frase[:200], trad[:200]


def resumen(db, corte=4, mazo=""):
    """db: col.db de Anki (all). corte: hora en que Anki cambia de día."""
    palabras, ids, mazos = {}, set(), {}
    for cid, did, odid, ivl, lapsos, campos in db.all(
        "select c.id, c.did, c.odid, c.ivl, c.lapses, n.flds from cards c join notes n on n.id = c.nid where c.reps > 0"
    ):
        t = tarjeta(campos)
        if not t:
            continue
        ids.add(cid)
        d = odid or did
        mazos[d] = mazos.get(d, 0) + 1
        estado = 2 if ivl >= 21 else 1
        k = t[0].lower()
        v = palabras.get(k)
        if v:  # varias tarjetas de la misma palabra: cuenta la más floja
            v[4], v[5] = min(v[4], estado), max(v[5], lapsos)
        else:
            palabras[k] = [*t, estado, lapsos]
    dias = {}
    for rid, cid, ms in db.all("select id, cid, time from revlog where type in (0, 1, 2, 3)"):
        if cid in ids:
            d = (datetime.fromtimestamp(rid / 1000) - timedelta(hours=corte)).date().isoformat()
            x = dias.setdefault(d, [d, 0, 0.0])
            x[1] += 1
            x[2] += ms / 60000
    return {
        "tipo": "liubliu-anki",
        "t": int(time.time() * 1000),
        "mazo": max(mazos, key=mazos.get) if mazos else 0,
        "palabras": list(palabras.values()),
        "dias": [[d, n, round(m, 1)] for d, n, m in sorted(dias.values(), reverse=True)[:60]],
    }


def huella(r):
    return json.dumps([r["mazo"], r["palabras"], r["dias"]], ensure_ascii=False, sort_keys=True)
