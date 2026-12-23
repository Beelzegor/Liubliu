"""Voz y videos: lo comparten la app de la PC y la versión web."""
import asyncio
import hashlib
import json
import os
import re
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = os.path.dirname(os.path.abspath(__file__))
CONTENIDO = os.path.join(BASE, "contenido")
AUDIO = os.path.join(BASE, "audio")
VIDEOS_CACHE = os.path.join(AUDIO, "videos_canales.json")
LOCK = threading.RLock()
ARCHIVOS = ("unidades.json", "historias.json", "tarjetas.json", "dialogos.json", "gramatica.json", "pronunciacion.json", "banco.json", "palabras.json", "juegos.json", "numeros.json", "entrevista.json", "guiones.json")
VOCES = {"f": "ru-RU-SvetlanaNeural", "n": "ru-RU-SvetlanaNeural", "m": "ru-RU-DmitryNeural", "e": "es-MX-JorgeNeural"}


# ---------- voz ----------
EDGE = {"ok": None}
CANDADOS = {}
TURNO = threading.Semaphore(3)


def hay_edge():
    if EDGE["ok"] is None:
        try:
            import edge_tts  # noqa: F401

            EDGE["ok"] = True
        except ImportError:
            EDGE["ok"] = False
    return EDGE["ok"]


def limpio(t):
    return re.sub(r"\s+", " ", t.replace("\u0301", "")).strip()


def ruta_audio(t, voz):
    return os.path.join(AUDIO, hashlib.sha1((VOCES[voz] + "|" + limpio(t)).encode("utf-8")).hexdigest()[:20] + ".mp3")


def crear_audio(t, voz):
    """Devuelve la ruta del mp3; lo genera una sola vez y queda guardado en la carpeta audio."""
    ruta = ruta_audio(t, voz)
    if os.path.exists(ruta):
        return ruta
    if not hay_edge():
        return None
    import edge_tts

    with LOCK:
        candado = CANDADOS.setdefault(ruta, threading.Lock())
    with candado, TURNO:
        if os.path.exists(ruta):
            return ruta
        tmp = ruta + ".parte"
        try:

            async def generar():
                await asyncio.wait_for(edge_tts.Communicate(limpio(t), VOCES[voz], rate="+0%" if voz == "e" else "-8%").save(tmp), 12)

            asyncio.run(generar())
            if os.path.getsize(tmp) < 500:
                raise OSError("audio vacío")
            os.replace(tmp, ruta)
            return ruta
        except Exception as exc:
            if os.path.exists(tmp):
                os.remove(tmp)
            EDGE["error"] = str(exc)[:200]
            return None


def frases_del_curso(archivos=ARCHIVOS):
    vistas = set()

    def andar(o):
        if isinstance(o, list):
            for x in o:
                yield from andar(x)
        elif isinstance(o, dict):
            v = o.get("v") if o.get("v") in VOCES else "f"
            for k in ("ru", "frase", "modelo"):
                if isinstance(o.get(k), str) and re.search("[а-яё]", o[k].lower()):
                    yield o[k], ("m" if k == "modelo" else v)
            if isinstance(o.get("dice"), str):  # guiones de los cortos, en español o en ruso
                yield o["dice"], v
            for x in o.values():
                if isinstance(x, (list, dict)):
                    yield from andar(x)

    for nombre in archivos:
        with open(os.path.join(CONTENIDO, nombre), encoding="utf-8") as f:
            for par in andar(json.load(f)):
                if par not in vistas:
                    vistas.add(par)
                    yield par


def preparar_audios(limite=240):
    if not hay_edge():
        print("Voz: usaré la del navegador (falta edge-tts).")
        return
    faltan = [(t, v) for t, v in frases_del_curso() if not os.path.exists(ruta_audio(t, v))]
    if not faltan:
        return
    print("Preparando %d audios en segundo plano. Solo pasa una vez." % len(faltan))
    fin = time.time() + limite
    racha = [0]

    def uno(p):
        if time.time() > fin or racha[0] >= 12:
            return
        if crear_audio(*p):
            racha[0] = 0
        else:
            racha[0] += 1
            time.sleep(2)

    with ThreadPoolExecutor(3) as ex:
        list(ex.map(uno, faltan))
    quedan = [(t, v) for t, v in faltan if not os.path.exists(ruta_audio(t, v))]
    if quedan:
        print("Creados %d audios; quedan %d para la próxima tanda. %s" % (len(faltan) - len(quedan), len(quedan), EDGE.get("error", "")))
        return
    print("Audios listos.")


# ---------- videos ----------
PROMO = re.compile(
    r"\bAI\b|camp\b|(our|new|mini|russian) course|courses?/|курс|clubeasy|easyrussian\.|webinar|discount|register|dev blog|premium|patreon|\[mem\]|реклама|politic"
    r"|befluent|my job|youtube video|advice|no more just|full episode|выпуск|тизер|one-on-one|meet me|came to meet|talk to me|challenge here|with us!|урок(ах|и|ов)\b|обучаю|ученикам"
    r"|подписан|persian|german|new language|through content|^\w+ \d{1,2}, \d{4}$",
    re.I,
)


def titulo_limpio(t):
    t = re.sub(r"(\s*#[\w-]+)+\s*$", "", t).strip()
    t = re.sub(r"\s*\|\s*Easy Russian.*$", "", t)
    return re.sub(r"\s*#\w+", "", t).strip()[:160]


def leer_canal(yt, pestana):
    pet = urllib.request.Request(
        "https://www.youtube.com/channel/%s/%s" % (yt, pestana),
        headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131 Safari/537.36", "Accept-Language": "en"},
    )
    with urllib.request.urlopen(pet, timeout=15) as r:
        html = r.read().decode("utf-8", "replace")
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html, re.S)
    return extraer_videos(json.loads(m.group(1))) if m else []


def segundos(t):
    n = 0
    for p in (t or "0").split(":"):
        n = n * 60 + int(p)
    return n


def extraer_videos(data):
    out = []

    def titulo(x):
        return (x or {}).get("content") or ""

    def andar(o):
        if isinstance(o, list):
            for x in o:
                andar(x)
        elif isinstance(o, dict):
            if "videoRenderer" in o:
                v = o["videoRenderer"]
                t = "".join(r.get("text", "") for r in v.get("title", {}).get("runs", []))
                out.append((v.get("videoId"), t, segundos(v.get("lengthText", {}).get("simpleText")), False))
            elif "lockupViewModel" in o:
                v = o["lockupViewModel"]
                d = re.search(r'"text": "(\d+(?::\d\d)+)"', json.dumps(v.get("contentImage", {})))
                t = titulo(v.get("metadata", {}).get("lockupMetadataViewModel", {}).get("title"))
                out.append((v.get("contentId"), t, segundos(d.group(1)) if d else 0, False))
            elif "shortsLockupViewModel" in o:
                v = o["shortsLockupViewModel"]
                i = v.get("onTap", {}).get("innertubeCommand", {}).get("reelWatchEndpoint", {}).get("videoId")
                out.append((i, titulo(v.get("overlayMetadata", {}).get("primaryText")), 0, True))
            else:
                for x in o.values():
                    andar(x)

    andar(data)
    return [x for x in out if re.fullmatch(r"[\w-]{11}", x[0] or "") and x[1]]


def actualizar_videos():
    """Una vez al día busca lo nuevo de los canales. Si no hay internet, queda la lista incluida."""
    try:
        if time.time() - os.path.getmtime(VIDEOS_CACHE) < 86400:
            return
    except OSError:
        pass
    with open(os.path.join(CONTENIDO, "videos.json"), encoding="utf-8") as f:
        canales = [c for c in json.load(f)["canales"] if c["actualizar"]]
    nuevos = []
    for c in canales:
        for pestana in ("shorts",):
            try:
                for i, t, s, corto in leer_canal(c["yt"], pestana):
                    if PROMO.search(t) or (not corto and not 60 <= s <= 3600):
                        continue
                    t = titulo_limpio(t)
                    if not t:
                        continue
                    nuevos.append({"id": i, "t": t, "s": s, "c": c["k"], "nivel": "" if corto else c["nivel"], "corto": corto})
            except Exception:
                continue
    if nuevos:
        tmp = VIDEOS_CACHE + ".parte"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(nuevos, f, ensure_ascii=False)
        os.replace(tmp, VIDEOS_CACHE)
        print("Videos: %d disponibles de tus canales." % len(nuevos))


def videos():
    with open(os.path.join(CONTENIDO, "videos.json"), encoding="utf-8") as f:
        base = json.load(f)
    ids = {v["id"] for v in base["videos"]} | set(base.pop("fuera", []))
    try:
        with open(VIDEOS_CACHE, encoding="utf-8") as f:
            base["videos"] += [v for v in json.load(f) if v["id"] not in ids]
    except (OSError, ValueError):
        pass
    base["videos"] = [v for v in base["videos"] if v["corto"]]  # la app solo usa cortos
    return base
