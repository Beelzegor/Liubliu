"""Arma la versión web en la carpeta sitio/. GitHub la ejecuta sola con cada cambio."""
import hashlib
import json
import os
import shutil
import sys
import zipfile

import taller

BASE = taller.BASE
SITIO = os.path.join(BASE, "sitio")


def escribir(rel, obj):
    ruta = os.path.join(SITIO, rel)
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(obj if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False, separators=(",", ":")))


def main():
    shutil.rmtree(SITIO, ignore_errors=True)
    os.makedirs(taller.AUDIO, exist_ok=True)
    shutil.copytree(os.path.join(BASE, "web"), SITIO)
    shutil.copytree(taller.CONTENIDO, os.path.join(SITIO, "contenido"))
    shutil.copytree(os.path.join(BASE, "pdf"), os.path.join(SITIO, "pdf"))
    # complemento de Anki: un zip con los archivos en la raíz
    os.makedirs(os.path.join(SITIO, "anki"))
    with zipfile.ZipFile(os.path.join(SITIO, "anki", "liubliu.ankiaddon"), "w", zipfile.ZIP_DEFLATED) as z:
        for f in ("__init__.py", "datos.py", "config.json", "manifest.json"):
            z.writestr(zipfile.ZipInfo(f), open(os.path.join(BASE, "anki", "liubliu", f), encoding="utf-8").read())
    if "--sin-red" not in sys.argv:
        taller.preparar_audios()
        taller.actualizar_videos()
    escribir("contenido/videos.json", taller.videos())

    audios, faltan = {}, 0
    os.makedirs(os.path.join(SITIO, "audio"))
    for t, v in taller.frases_del_curso():
        ruta = taller.ruta_audio(t, v)
        if os.path.exists(ruta):
            shutil.copy2(ruta, os.path.join(SITIO, "audio"))
            audios[("m" if v == "m" else "f") + "|" + taller.limpio(t)] = os.path.basename(ruta)
        else:
            faltan += 1
    escribir("audios.json", audios)

    with open(os.path.join(SITIO, "index.html"), encoding="utf-8") as f:
        h = f.read()
    h = h.replace('"/web/', '"./').replace("width=device-width, initial-scale=1", "width=device-width, initial-scale=1, viewport-fit=cover")
    h = h.replace('<script src="./app.js">', '<script src="./local.js"></script>\n<script src="./app.js">')
    h = h.replace(
        "</title>",
        '</title>\n<link rel="manifest" href="./manifest.webmanifest">\n<link rel="apple-touch-icon" href="./icono-180.png">\n'
        '<meta name="theme-color" content="#2f6f6e">\n<meta name="robots" content="noindex">',
    )
    escribir("index.html", h)
    escribir(
        "manifest.webmanifest",
        {
            "name": "Liubliu",
            "short_name": "Liubliu",
            "lang": "es",
            "start_url": "./",
            "scope": "./",
            "display": "standalone",
            "background_color": "#182a40",
            "theme_color": "#2f6f6e",
            "icons": [
                {"src": "icono-192.png", "sizes": "192x192", "type": "image/png"},
                {"src": "icono-512.png", "sizes": "512x512", "type": "image/png"},
                {"src": "icono-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
            ],
        },
    )
    escribir(".nojekyll", "")
    rutas = sorted(
        os.path.relpath(os.path.join(d, f), SITIO).replace(os.sep, "/") for d, _, fs in os.walk(SITIO) for f in fs
    )
    fijo = [r for r in rutas if r.endswith((".mp3", ".woff2", ".png"))]
    # lo esencial se baja al instalar; el resto de audios, la primera vez que suenan
    base = set()
    for t, v in taller.frases_del_curso(("unidades.json", "historias.json", "tarjetas.json", "dialogos.json")):
        base.add("audio/" + os.path.basename(taller.ruta_audio(t, v)))
    previo = [r for r in fijo if not r.endswith(".mp3") or r in base]
    app = [r for r in rutas if r not in fijo and not r.endswith((".pdf", ".ankiaddon")) and r not in (".nojekyll", "sw.js", "archivos.json", "version.json")]
    huella = hashlib.sha256()
    for r in rutas:
        if r in ("contenido/videos.json", "audios.json") or r.endswith(".mp3"):
            continue  # los videos y audios que se van sumando no cuentan como versión nueva
        with open(os.path.join(SITIO, r), "rb") as f:
            huella.update(r.encode() + f.read())
    v = huella.hexdigest()[:12]
    escribir("version.json", {"v": v})
    escribir("archivos.json", {"app": ["./"] + ["./" + r for r in app] + ["./version.json"], "fijo": ["./" + r for r in previo]})
    with open(os.path.join(SITIO, "sw.js"), "a", encoding="utf-8") as f:
        f.write("// " + v + "\n")
    print("Versión %s: %d audios, faltan %d." % (v, len(audios), faltan))
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write("faltan=%d\n" % faltan)


main()
