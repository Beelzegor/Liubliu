import csv
import io
import py_compile
import subprocess
import sys
import json
import os
import re
import shutil
import sqlite3
import tempfile
import threading
import time
import urllib.request
import webbrowser
from datetime import date, datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlparse

BASE = os.path.dirname(os.path.abspath(__file__))
LEGACY_DB = os.path.join(BASE, "ruso_tracker.db")
DB_PATH = LEGACY_DB if os.path.exists(LEGACY_DB) else os.path.join(BASE, "tracker.db")
PLAN_PATH = os.path.join(BASE, "plan.json")
CONFIG_PATH = os.path.join(BASE, "config.json")
MATERIALS_DIR = os.path.join(BASE, "materiales")
EXER_DIR = os.path.join(BASE, "ejercicios")
PORT = 8765
AREAS = {"contenido": "Contenido", "gramatica": "Curso", "otros": "Otros"}
DEFAULT_CONFIG = {
    "meta_diaria_min": 60,
    "minimo_dia_min": 15,
    "dias_semana_meta": 4,
    "anki_deck_filtro": "",
    "anki_collection": "",
    "ultimo_sync": "",
    "anki_filtro_aplicado": None,
    "fecha_inicio": "",
}
DEFAULT_PLAN = {
    "materia": "Mi materia",
    "areas": {"contenido": "Contenido", "gramatica": "Curso", "otros": "Otros"},
    "examen": None,
    "aprueba": 0.8,
    "rutina": [
        {"k": "anki", "nombre": "Anki", "meta": 20},
        {"k": "contenido", "nombre": "Contenido", "meta": 20},
        {"k": "otros", "nombre": "Otros", "meta": 10},
        {"k": "gramatica", "nombre": "Curso", "meta": 0},
    ],
    "modulos": [],
    "extras": [],
    "extras_titulo": "Extras",
    "actividades_otros": ["Lectura", "Escritura", "Podcast"],
    "reglas": [
        "Todavía no tienes plan. Abre PROMPT_INICIAL.md, pégalo en tu IA y sigue la entrevista.",
    ],
    "teclado": None,
    "equivalencias": {},
}
LOCK = threading.Lock()
APP_FILE = os.path.abspath(__file__)
VERSION = str(os.path.getmtime(APP_FILE))
RESTART_CODE = 3
ANKI_STATE = {"error": "", "last": 0.0, "sig": None}
SYNC_EVERY_SECONDS = 300


DAY_START_HOUR = 4


def study_day(ts):
    return (datetime.fromtimestamp(ts) - timedelta(hours=DAY_START_HOUR)).date()


def study_today():
    return study_day(time.time())


def load_config():
    cfg = dict(DEFAULT_CONFIG)
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, encoding="utf-8") as f:
                cfg.update(json.load(f))
        except (OSError, ValueError):
            pass
    return cfg


def load_plan():
    plan = json.loads(json.dumps(DEFAULT_PLAN))
    if os.path.exists(PLAN_PATH):
        try:
            with open(PLAN_PATH, encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict):
                plan.update(data)
                plan["_ok"] = True
        except (OSError, ValueError) as exc:
            plan["_error"] = "plan.json tiene un error y no se pudo leer: " + str(exc)
    areas = dict(DEFAULT_PLAN["areas"])
    areas.update(plan.get("areas") or {})
    plan["areas"] = areas
    return plan


PROMPT_PATH = os.path.join(BASE, "PROMPT_INICIAL.md")
REPO = "Beelzegor/Liubliu"
REMOTE_VERSION_URL = "https://raw.githubusercontent.com/" + REPO + "/main/version.json"
REMOTE_ZIP_URL = "https://github.com/" + REPO + "/archive/refs/heads/main.zip"
LOCAL_VERSION_PATH = os.path.join(BASE, "version.json")
UPDATE_CHECK_SECONDS = 6 * 3600
UPDATE_STATE = {"disponible": False, "version": "", "notas": "", "actual": "", "error": "", "last": 0.0, "git": False}
USER_PATHS = ("plan.json", "config.json", "ejercicios/", "materiales/", "respaldos/", ".sin_anki", ".deps_actualizadas", ".git/")


def version_tuple(v):
    out = []
    for part in str(v or "").split("."):
        try:
            out.append(int(part))
        except ValueError:
            out.append(0)
    return tuple(out)


def local_version():
    try:
        with open(LOCAL_VERSION_PATH, encoding="utf-8") as f:
            return str(json.load(f).get("version") or "")
    except (OSError, ValueError, AttributeError):
        return ""


def check_update(force=False):
    if not force and time.time() - UPDATE_STATE["last"] < UPDATE_CHECK_SECONDS:
        return
    UPDATE_STATE["last"] = time.time()
    UPDATE_STATE["actual"] = local_version()
    UPDATE_STATE["git"] = os.path.isdir(os.path.join(BASE, ".git"))
    try:
        req = urllib.request.Request(REMOTE_VERSION_URL + "?t=%d" % int(time.time()), headers={"User-Agent": "Liubliu"})
        with urllib.request.urlopen(req, timeout=10) as r:
            remote = json.loads(r.read().decode("utf-8"))
    except Exception:
        return
    nueva = str(remote.get("version") or "")
    UPDATE_STATE["version"] = nueva
    UPDATE_STATE["notas"] = str(remote.get("notas") or "")
    UPDATE_STATE["disponible"] = version_tuple(nueva) > version_tuple(UPDATE_STATE["actual"])


def update_loop():
    while True:
        try:
            check_update()
        except Exception:
            pass
        time.sleep(600)


def is_user_path(rel):
    rel = rel.replace("\\", "/")
    if rel.lower().endswith((".db", ".db-wal", ".db-shm")):
        return True
    return any(rel == p or (p.endswith("/") and rel.startswith(p)) for p in USER_PATHS)


def apply_update():
    if os.path.isdir(os.path.join(BASE, ".git")):
        raise ValueError("Esta carpeta es un repositorio de git: actualiza con git pull.")
    tmp = tempfile.mkdtemp(prefix="liubliu_")
    try:
        zpath = os.path.join(tmp, "liubliu.zip")
        req = urllib.request.Request(REMOTE_ZIP_URL, headers={"User-Agent": "Liubliu"})
        with urllib.request.urlopen(req, timeout=60) as r, open(zpath, "wb") as f:
            shutil.copyfileobj(r, f)
        import zipfile
        with zipfile.ZipFile(zpath) as z:
            names = [n for n in z.namelist() if not n.endswith("/")]
            if not names:
                raise ValueError("La descarga llegó vacía")
            root = names[0].split("/")[0] + "/"
            files = {}
            for n in names:
                if not n.startswith(root):
                    continue
                rel = n[len(root):]
                parts = rel.split("/")
                if not rel or any(p in ("", ".", "..") for p in parts) or ":" in rel:
                    continue
                if is_user_path(rel):
                    continue
                files[rel] = z.read(n)
        if "app.py" not in files:
            raise ValueError("La descarga no trae app.py")
        compile(files["app.py"], "app.py", "exec")
        stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
        backup = os.path.join(BASE, "respaldos", "programa_" + stamp)
        changed = 0
        ordered = sorted(files, key=lambda r: r == "app.py")
        for rel in ordered:
            data = files[rel]
            dest = os.path.join(BASE, *rel.split("/"))
            if os.path.isfile(dest):
                with open(dest, "rb") as f:
                    if f.read() == data:
                        continue
                bdest = os.path.join(backup, *rel.split("/"))
                os.makedirs(os.path.dirname(bdest), exist_ok=True)
                shutil.copy2(dest, bdest)
            os.makedirs(os.path.dirname(dest) or BASE, exist_ok=True)
            part = dest + ".nuevo"
            with open(part, "wb") as f:
                f.write(data)
            os.replace(part, dest)
            changed += 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    UPDATE_STATE["disponible"] = False
    UPDATE_STATE["actual"] = local_version()
    return {"archivos": changed, "version": UPDATE_STATE["actual"]}


def build_prompt():
    try:
        with open(PROMPT_PATH, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        raise FileNotFoundError("No encontré PROMPT_INICIAL.md en la carpeta de Liubliu")
    parts = re.split(r"^---[ \t]*$", text, maxsplit=1, flags=re.M)
    body = parts[1].strip() if len(parts) == 2 else text.strip()
    body += "\n\n## Dónde está mi carpeta\n\nLiubliu está instalado en: `" + BASE + "`"
    if os.path.exists(PLAN_PATH):
        try:
            with open(PLAN_PATH, encoding="utf-8") as f:
                current = f.read().strip()
        except OSError:
            current = ""
        if current:
            body += (
                "\n\n## Ya tengo un plan\n\nEste es mi `plan.json` actual. No empieces de cero: "
                "pregúntame qué quiero cambiar y ayúdame a ajustarlo.\n\n```json\n" + current + "\n```"
            )
    return body


def save_config(cfg):
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)


def db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con


def init_db():
    con = db()
    con.executescript(
        """
        CREATE TABLE IF NOT EXISTS entries(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            day TEXT NOT NULL,
            area TEXT NOT NULL,
            minutes REAL NOT NULL,
            source TEXT NOT NULL,
            ref TEXT,
            note TEXT,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS anki_days(
            day TEXT PRIMARY KEY,
            reviewed INTEGER NOT NULL,
            new_cards INTEGER NOT NULL,
            minutes REAL NOT NULL
        );
        CREATE TABLE IF NOT EXISTS timers(
            area TEXT PRIMARY KEY,
            started_at REAL NOT NULL
        );
        """
    )
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS curso(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item TEXT NOT NULL,
            day TEXT NOT NULL,
            score INTEGER,
            total INTEGER,
            created_at TEXT NOT NULL
        )
        """
    )
    ccols = [r[1] for r in con.execute("PRAGMA table_info(curso)")]
    if "respuestas" not in ccols:
        con.execute("ALTER TABLE curso ADD COLUMN respuestas TEXT")
    cols = [r[1] for r in con.execute("PRAGMA table_info(timers)")]
    if "note" not in cols:
        con.execute("ALTER TABLE timers ADD COLUMN note TEXT")
    if "ref" not in cols:
        con.execute("ALTER TABLE timers ADD COLUMN ref TEXT")
    con.commit()
    con.close()


def clean_item(item):
    item = str(item or "").strip()
    if not re.fullmatch(r"[a-z0-9-]{1,40}", item):
        raise ValueError("Lección no válida")
    return item


def curso_marcar(item, score, total, respuestas=None):
    item = clean_item(item)
    resp = None
    if respuestas is not None:
        resp = json.dumps(respuestas, ensure_ascii=False)
        if len(resp) > 200000:
            raise ValueError("Respuestas demasiado largas")
    if score in (None, "") and total in (None, ""):
        score = total = None
    else:
        score = int(score)
        total = int(total)
        if not 1 <= total <= 500 or not 0 <= score <= total:
            raise ValueError("Los aciertos deben estar entre 0 y el total")
    con = db()
    con.execute(
        "INSERT INTO curso(item, day, score, total, created_at, respuestas) VALUES (?, ?, ?, ?, ?, ?)",
        (item, study_today().isoformat(), score, total, datetime.now().isoformat(timespec="seconds"), resp),
    )
    con.commit()
    con.close()


def curso_borrar(item):
    item = clean_item(item)
    con = db()
    con.execute("DELETE FROM curso WHERE item = ?", (item,))
    con.commit()
    con.close()


def curso_intentos(item):
    item = clean_item(item)
    con = db()
    rows = con.execute(
        "SELECT id, day, score, total, created_at, respuestas FROM curso WHERE item = ? ORDER BY id DESC", (item,)
    ).fetchall()
    con.close()
    out = []
    for r in rows:
        try:
            resp = json.loads(r["respuestas"]) if r["respuestas"] else None
        except ValueError:
            resp = None
        out.append({"id": r["id"], "day": r["day"], "score": r["score"], "total": r["total"], "hora": r["created_at"], "respuestas": resp})
    return out


def curso_recientes():
    con = db()
    rows = con.execute(
        "SELECT item, day, score, total, respuestas IS NOT NULL AS web FROM curso WHERE total IS NOT NULL ORDER BY id DESC LIMIT 8"
    ).fetchall()
    con.close()
    return [{"item": r["item"], "day": r["day"], "score": r["score"], "total": r["total"], "web": bool(r["web"])} for r in rows]


def read_ejercicio(item):
    item = clean_item(item)
    path = os.path.join(EXER_DIR, item + ".json")
    if not os.path.isfile(path):
        raise FileNotFoundError(item)
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def list_ejercicios():
    if not os.path.isdir(EXER_DIR):
        return []
    return sorted(n[:-5] for n in os.listdir(EXER_DIR) if n.endswith(".json") and re.fullmatch(r"[a-z0-9-]{1,40}\.json", n))


def curso_estado():
    con = db()
    rows = con.execute("SELECT item, day, score, total, respuestas IS NOT NULL AS web FROM curso ORDER BY id").fetchall()
    con.close()
    out = {}
    for r in rows:
        e = out.setdefault(r["item"], {"intentos": 0, "best": None, "last": None, "day": r["day"], "web": 0})
        e["intentos"] += 1
        e["web"] += 1 if r["web"] else 0
        e["day"] = r["day"]
        if r["total"]:
            nota = [r["score"], r["total"]]
            e["last"] = nota
            if e["best"] is None or r["score"] / r["total"] > e["best"][0] / e["best"][1]:
                e["best"] = nota
    return out


def video_id(url):
    m = re.search(r"(?:v=|youtu\.be/|shorts/|embed/|live/)([A-Za-z0-9_-]{11})", url)
    return m.group(1) if m else None


def parse_page(html):
    length = re.search(r'"lengthSeconds":"(\d+)"', html)
    if not length:
        raise ValueError("No pude leer la duración de ese video")
    title = re.search(r"<title>(.*?)</title>", html, re.S)
    name = title.group(1).replace(" - YouTube", "").strip() if title else "Video"
    return name, float(length.group(1))


def fetch_video(url, vid):
    try:
        from yt_dlp import YoutubeDL
    except ImportError:
        YoutubeDL = None
    if YoutubeDL is not None:
        opts = {"quiet": True, "no_warnings": True, "skip_download": True, "noplaylist": True}
        with YoutubeDL(opts) as y:
            info = y.extract_info("https://www.youtube.com/watch?v=" + vid, download=False)
        if not info.get("duration"):
            raise ValueError("Ese video no tiene una duración fija (¿es una transmisión en vivo?)")
        return info.get("title") or vid, float(info["duration"])
    req = urllib.request.Request(
        "https://www.youtube.com/watch?v=" + vid,
        headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "es"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        html = resp.read().decode("utf-8", "replace")
    return parse_page(html)


def add_video(url, pct):
    vid = video_id(url or "")
    if not vid:
        raise ValueError("Eso no parece un enlace de YouTube válido")
    pct = float(pct)
    if not 0 < pct <= 100:
        raise ValueError("El porcentaje visto debe estar entre 1 y 100")
    today = study_today().isoformat()
    con = db()
    try:
        dup = con.execute(
            "SELECT COUNT(*) FROM entries WHERE day=? AND source='youtube' AND ref=?",
            (today, vid),
        ).fetchone()[0]
        if dup:
            raise ValueError("Ese video ya está registrado hoy. Bórralo de la lista si quieres registrarlo de nuevo")
        title, seconds = fetch_video(url, vid)
        minutes = seconds / 60 * pct / 100
        note = "%s (%d%% visto)" % (title, round(pct))
        con.execute(
            "INSERT INTO entries(day, area, minutes, source, ref, note, created_at) VALUES(?,?,?,?,?,?,?)",
            (today, "contenido", minutes, "youtube", vid, note, datetime.now().isoformat(timespec="seconds")),
        )
        con.commit()
        return {"titulo": title, "minutos": round(minutes, 1)}
    finally:
        con.close()


def clean_note(note):
    note = (note or "").strip()
    return note[:200] or None


def clean_material_ref(area, ref):
    ref = (ref or "").strip()
    if not ref or area != "gramatica":
        return None
    safe_material_path(ref)
    return ref


MATERIAL_EXT = (".pdf", ".html", ".htm")


def safe_material_path(rel):
    if not rel or not rel.lower().endswith(MATERIAL_EXT) or "\\" in rel or rel.startswith("/") or ":" in rel:
        raise ValueError("Material no válido")
    parts = rel.split("/")
    if any(p in ("", ".", "..") for p in parts):
        raise ValueError("Material no válido")
    root = os.path.realpath(MATERIALS_DIR)
    full = os.path.realpath(os.path.join(root, *parts))
    if os.path.commonpath([root, full]) != root:
        raise ValueError("Material no válido")
    return full


def material_title(ref):
    return os.path.splitext(os.path.basename(ref))[0].replace("_", " ")


def detail_for(area, note, ref):
    ref = clean_material_ref(area, ref)
    note = clean_note(note)
    if ref and not note:
        note = material_title(ref)
    return note, ref


def timer_start(area, note=None, ref=None):
    if area not in AREAS:
        raise ValueError("Área desconocida")
    note, ref = detail_for(area, note, ref)
    con = db()
    try:
        row = con.execute("SELECT 1 FROM timers WHERE area=?", (area,)).fetchone()
        if row:
            raise ValueError("Ese cronómetro ya está corriendo")
        con.execute(
            "INSERT INTO timers(area, started_at, note, ref) VALUES(?,?,?,?)",
            (area, time.time(), note, ref),
        )
        con.commit()
    finally:
        con.close()


def timer_stop(area, minutes_override):
    con = db()
    try:
        row = con.execute("SELECT started_at, note, ref FROM timers WHERE area=?", (area,)).fetchone()
        if not row:
            raise ValueError("Ese cronómetro no está corriendo")
        started = row["started_at"]
        elapsed = (time.time() - started) / 60
        minutes = elapsed
        if minutes_override is not None:
            minutes = max(0.0, min(float(minutes_override), elapsed))
        day = study_day(started).isoformat()
        con.execute("DELETE FROM timers WHERE area=?", (area,))
        if minutes >= 0.1:
            con.execute(
                "INSERT INTO entries(day, area, minutes, source, ref, note, created_at) VALUES(?,?,?,?,?,?,?)",
                (day, area, minutes, "cronometro", row["ref"], row["note"], datetime.now().isoformat(timespec="seconds")),
            )
        con.commit()
        return {"minutos": round(minutes, 1)}
    finally:
        con.close()


def timer_cancel(area):
    con = db()
    try:
        con.execute("DELETE FROM timers WHERE area=?", (area,))
        con.commit()
    finally:
        con.close()


def add_manual(area, minutes, note, ref=None):
    if area not in AREAS:
        raise ValueError("Área desconocida")
    minutes = float(minutes)
    if not 0 < minutes <= 600:
        raise ValueError("Los minutos deben estar entre 1 y 600")
    note, ref = detail_for(area, note, ref)
    con = db()
    try:
        con.execute(
            "INSERT INTO entries(day, area, minutes, source, ref, note, created_at) VALUES(?,?,?,?,?,?,?)",
            (
                study_today().isoformat(),
                area,
                minutes,
                "manual",
                ref,
                note,
                datetime.now().isoformat(timespec="seconds"),
            ),
        )
        con.commit()
    finally:
        con.close()


def delete_entry(entry_id):
    con = db()
    try:
        con.execute("DELETE FROM entries WHERE id=?", (int(entry_id),))
        con.commit()
    finally:
        con.close()


def find_collection(cfg):
    configured = cfg.get("anki_collection") or ""
    if configured:
        if os.path.isfile(configured):
            return configured
        raise ValueError("La ruta anki_collection de config.json no existe: " + configured)
    home = os.path.expanduser("~")
    roots = []
    appdata = os.environ.get("APPDATA")
    if appdata:
        roots.append(os.path.join(appdata, "Anki2"))
    roots.append(os.path.join(home, "AppData", "Roaming", "Anki2"))
    roots.append(os.path.join(home, "Library", "Application Support", "Anki2"))
    roots.append(os.path.join(home, ".local", "share", "Anki2"))
    found = []
    for root in roots:
        if os.path.isdir(root):
            for name in os.listdir(root):
                path = os.path.join(root, name, "collection.anki2")
                if os.path.isfile(path):
                    found.append(path)
    if not found:
        raise ValueError(
            "No encontré tu colección de Anki. Escribe la ruta de collection.anki2 en config.json (clave anki_collection)"
        )
    found.sort(key=os.path.getmtime, reverse=True)
    return found[0]


def matching_deck_ids(con, text):
    if not text:
        return None
    needle = text.lower()
    ids = set()
    try:
        for row in con.execute("SELECT id, name FROM decks").fetchall():
            if needle in str(row[1]).replace("\x1f", "::").lower():
                ids.add(row[0])
    except sqlite3.OperationalError:
        raw = con.execute("SELECT decks FROM col").fetchone()[0]
        for key, value in json.loads(raw).items():
            if needle in value["name"].lower():
                ids.add(int(key))
    if not ids:
        raise ValueError("No encontré ningún mazo de Anki que contenga: " + text)
    return ids


def read_anki(path, deck_filter):
    tmp = tempfile.mkdtemp()
    con = None
    try:
        dst = os.path.join(tmp, "collection.anki2")
        shutil.copy2(path, dst)
        for ext in ("-wal", "-shm"):
            if os.path.exists(path + ext):
                shutil.copy2(path + ext, dst + ext)
        con = sqlite3.connect(dst)
        deck_ids = matching_deck_ids(con, deck_filter)
        if deck_ids is None:
            allowed = None
        else:
            marks = ",".join("?" for _ in deck_ids)
            params = list(deck_ids) + list(deck_ids)
            rows = con.execute(
                "SELECT id FROM cards WHERE did IN (%s) OR odid IN (%s)" % (marks, marks), params
            ).fetchall()
            allowed = {r[0] for r in rows}
        revlog = con.execute("SELECT id, cid, time, type FROM revlog WHERE type IN (0,1,2,3) ORDER BY id").fetchall()
    finally:
        if con is not None:
            con.close()
        shutil.rmtree(tmp, ignore_errors=True)
    first = {}
    for rid, cid, _, _ in revlog:
        if cid not in first:
            first[cid] = rid
    days = {}
    for rid, cid, ms, kind in revlog:
        if allowed is not None and cid not in allowed:
            continue
        day = study_day(rid / 1000).isoformat()
        slot = days.setdefault(day, {"reviewed": 0, "new": 0, "minutes": 0.0})
        slot["reviewed"] += 1
        slot["minutes"] += ms / 60000
        if first.get(cid) == rid:
            slot["new"] += 1
    return days


def collection_signature(path):
    sig = []
    for ext in ("", "-wal"):
        try:
            st = os.stat(path + ext)
            sig.append((st.st_size, st.st_mtime_ns))
        except OSError:
            sig.append(None)
    return (path, cfg_filter_key(), tuple(sig))


def cfg_filter_key():
    return load_config().get("anki_deck_filtro", "")


def anki_sync(force=False):
    cfg = load_config()
    path = find_collection(cfg)
    sig = collection_signature(path)
    if not force and sig == ANKI_STATE["sig"]:
        ANKI_STATE["last"] = time.time()
        ANKI_STATE["error"] = ""
        return {"dias": 0, "coleccion": path}
    filtro = cfg.get("anki_deck_filtro", "")
    days = read_anki(path, filtro)
    inicio = cfg.get("fecha_inicio") or ""
    if inicio:
        days = {d: v for d, v in days.items() if d >= inicio}
    ANKI_STATE["sig"] = sig
    con = db()
    try:
        aplicado = cfg.get("anki_filtro_aplicado")
        if aplicado is not None and aplicado != filtro:
            con.execute("DELETE FROM anki_days")
        if inicio:
            con.execute("DELETE FROM anki_days WHERE day < ?", (inicio,))
        for day, v in days.items():
            con.execute(
                "INSERT OR REPLACE INTO anki_days(day, reviewed, new_cards, minutes) VALUES(?,?,?,?)",
                (day, v["reviewed"], v["new"], v["minutes"]),
            )
        con.commit()
    finally:
        con.close()
    cfg["anki_filtro_aplicado"] = filtro
    cfg["ultimo_sync"] = datetime.now().isoformat(timespec="seconds")
    save_config(cfg)
    ANKI_STATE["last"] = time.time()
    ANKI_STATE["error"] = ""
    return {"dias": len(days), "coleccion": path}


def safe_sync():
    try:
        anki_sync()
    except Exception as exc:
        ANKI_STATE["error"] = str(exc)
        ANKI_STATE["last"] = time.time()


def blank_day(iso):
    return {
        "day": iso,
        "anki": 0.0,
        "contenido": 0.0,
        "gramatica": 0.0,
        "otros": 0.0,
        "reviewed": 0,
        "new": 0,
        "total": 0.0,
    }


def all_day_data():
    data = {}
    con = db()
    try:
        for r in con.execute("SELECT day, area, SUM(minutes) AS m FROM entries GROUP BY day, area"):
            slot = data.setdefault(r["day"], blank_day(r["day"]))
            slot[r["area"]] += r["m"]
        inicio = load_config().get("fecha_inicio") or ""
        for r in con.execute("SELECT day, reviewed, new_cards, minutes FROM anki_days WHERE day >= ?", (inicio,)):
            slot = data.setdefault(r["day"], blank_day(r["day"]))
            slot["anki"] = r["minutes"]
            slot["reviewed"] = r["reviewed"]
            slot["new"] = r["new_cards"]
    finally:
        con.close()
    for slot in data.values():
        slot["total"] = slot["anki"] + slot["contenido"] + slot["gramatica"] + slot["otros"]
    return data


def compute_streak(data, minimo):
    d = study_today()
    if data.get(d.isoformat(), {}).get("total", 0) < minimo:
        d -= timedelta(days=1)
    count = 0
    while data.get(d.isoformat(), {}).get("total", 0) >= minimo:
        count += 1
        d -= timedelta(days=1)
    return count


def rounded(slot):
    out = dict(slot)
    for key in ("anki", "contenido", "gramatica", "otros", "total"):
        out[key] = round(out[key], 1)
    return out


def build_summary():
    if time.time() - ANKI_STATE["last"] > SYNC_EVERY_SECONDS:
        safe_sync()
    cfg = load_config()
    data = all_day_data()
    today = study_today()
    days = []
    for i in range(13, -1, -1):
        iso = (today - timedelta(days=i)).isoformat()
        days.append(rounded(data.get(iso, blank_day(iso))))
    last7 = days[-7:]
    serie = []
    for i in range(90, -1, -1):
        iso = (today - timedelta(days=i)).isoformat()
        serie.append(rounded(data.get(iso, blank_day(iso))))
    con = db()
    try:
        entries = [
            dict(r)
            for r in con.execute("SELECT id, day, area, minutes, source, ref, note FROM entries ORDER BY id DESC")
        ]
        timers = {
            r["area"]: {"started": r["started_at"], "note": r["note"], "ref": r["ref"]}
            for r in con.execute("SELECT area, started_at, note, ref FROM timers")
        }
        sugerencias = [
            r[0]
            for r in con.execute(
                "SELECT note FROM entries WHERE area='otros' AND note IS NOT NULL AND note<>'' "
                "GROUP BY note ORDER BY COUNT(*) DESC, MAX(id) DESC LIMIT 8"
            )
        ]
    finally:
        con.close()
    por_dia = {}
    for e in entries:
        e["minutes"] = round(e["minutes"], 1)
        por_dia.setdefault(e["day"], []).append(e)
    historial = []
    for day in sorted(data, reverse=True):
        slot = data[day]
        if slot["total"] <= 0 and slot["reviewed"] == 0 and day not in por_dia:
            continue
        historial.append(
            {
                "day": day,
                "total": round(slot["total"], 1),
                "anki_min": round(slot["anki"], 1),
                "reviewed": slot["reviewed"],
                "new": slot["new"],
                "entradas": por_dia.get(day, []),
            }
        )
    return {
        "hoy": today.isoformat(),
        "meta": cfg["meta_diaria_min"],
        "minimo": cfg["minimo_dia_min"],
        "filtro": cfg["anki_deck_filtro"],
        "ultimo_sync": cfg["ultimo_sync"],
        "anki_error": ANKI_STATE["error"],
        "dias": days,
        "serie": serie,
        "inicio": cfg.get("fecha_inicio") or "",
        "semana_minutos": round(sum(d["total"] for d in last7), 1),
        "semana_dias": sum(1 for d in last7 if d["total"] > 0),
        "racha": compute_streak(data, cfg["minimo_dia_min"]),
        "cronometros": timers,
        "sugerencias_otros": sugerencias,
        "historial": historial,
        "curso": curso_estado(),
        "curso_recientes": curso_recientes(),
        "ejercicios": list_ejercicios(),
        "dias_semana_meta": int(cfg.get("dias_semana_meta") or 4),
        "actualizacion": {k: UPDATE_STATE[k] for k in ("disponible", "version", "notas", "actual", "git")},
    }


def PLAN_AREAS():
    return load_plan()["areas"]


def export_csv():
    data = all_day_data()
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow(
        [
            "Fecha",
            "Anki: tarjetas repasadas",
            "Anki: tarjetas nuevas",
            "Minutos Anki",
            "Minutos " + PLAN_AREAS()["contenido"].lower(),
            "Minutos " + PLAN_AREAS()["gramatica"].lower(),
            "Minutos " + PLAN_AREAS()["otros"].lower(),
        ]
    )
    for day in sorted(data):
        s = data[day]
        writer.writerow(
            [
                day,
                s["reviewed"],
                s["new"],
                round(s["anki"], 1),
                round(s["contenido"], 1),
                round(s["gramatica"], 1),
                round(s["otros"], 1),
            ]
        )
    return out.getvalue().encode("utf-8-sig")


def update_config(body):
    cfg = load_config()
    if "meta_diaria_min" in body:
        meta = float(body["meta_diaria_min"])
        if not 10 <= meta <= 1000:
            raise ValueError("La meta debe estar entre 10 y 1000 minutos")
        cfg["meta_diaria_min"] = meta
    if "minimo_dia_min" in body:
        minimo = int(body["minimo_dia_min"])
        if not 5 <= minimo <= 300:
            raise ValueError("El mínimo debe estar entre 5 y 300 minutos")
        cfg["minimo_dia_min"] = minimo
    if "dias_semana_meta" in body:
        dias = int(body["dias_semana_meta"])
        if not 1 <= dias <= 7:
            raise ValueError("Los días por semana deben estar entre 1 y 7")
        cfg["dias_semana_meta"] = dias
    if "anki_deck_filtro" in body:
        cfg["anki_deck_filtro"] = str(body["anki_deck_filtro"]).strip()
    save_config(cfg)


def migrate_config():
    cfg = load_config()
    if not cfg.get("fecha_inicio"):
        cfg["fecha_inicio"] = study_today().isoformat()
        save_config(cfg)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send_bytes(self, payload, ctype, code=200, extra=None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(payload)))
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(payload)

    def send_json(self, obj, code=200):
        self.send_bytes(json.dumps(obj, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8", code)

    def read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        if not length:
            return {}
        return json.loads(self.rfile.read(length).decode("utf-8"))

    def do_GET(self):
        path = urlparse(self.path).path
        try:
            if path == "/":
                plan_js = json.dumps(load_plan(), ensure_ascii=False).replace("</", "<\\/")
                self.send_bytes(PAGE.replace("/*__PLAN__*/null", plan_js).encode("utf-8"), "text/html; charset=utf-8")
            elif path == "/api/prompt":
                try:
                    self.send_json({"texto": build_prompt()})
                except FileNotFoundError as exc:
                    self.send_json({"error": str(exc)}, 404)
            elif path == "/api/version":
                self.send_json({"v": VERSION})
            elif path == "/api/summary":
                with LOCK:
                    self.send_json(build_summary())
            elif path == "/api/materiales":
                self.send_json(list_materials())
            elif path.startswith("/materiales/"):
                try:
                    payload = read_material(unquote(path[len("/materiales/"):]))
                except FileNotFoundError:
                    self.send_json({"error": "No existe"}, 404)
                    return
                except ValueError as exc:
                    self.send_json({"error": str(exc)}, 400)
                    return
                if path.lower().endswith(".pdf"):
                    self.send_bytes(payload, "application/pdf", extra={"Content-Disposition": "inline"})
                else:
                    self.send_bytes(payload, "text/html; charset=utf-8", extra={"Content-Security-Policy": "sandbox"})
            elif path.startswith("/api/ejercicios/"):
                try:
                    self.send_json(read_ejercicio(path[len("/api/ejercicios/"):]))
                except FileNotFoundError:
                    self.send_json({"error": "No existe"}, 404)
                except ValueError as exc:
                    self.send_json({"error": str(exc)}, 400)
            elif path.startswith("/api/curso/intentos/"):
                with LOCK:
                    self.send_json(curso_intentos(path[len("/api/curso/intentos/"):]))
            elif path == "/api/export.csv":
                with LOCK:
                    payload = export_csv()
                self.send_bytes(
                    payload,
                    "text/csv; charset=utf-8",
                    extra={"Content-Disposition": 'attachment; filename="registro_estudio.csv"'},
                )
            else:
                self.send_json({"error": "No existe"}, 404)
        except Exception as exc:
            self.send_json({"error": str(exc)}, 500)

    def do_POST(self):
        origin = self.headers.get("Origin")
        allowed = ("http://127.0.0.1:%d" % PORT, "http://localhost:%d" % PORT)
        if origin and origin not in allowed:
            self.send_json({"error": "Origen no permitido"}, 403)
            return
        path = urlparse(self.path).path
        try:
            body = self.read_json()
            with LOCK:
                if path == "/api/video":
                    result = add_video(body.get("url"), body.get("pct", 100))
                elif path == "/api/timer/start":
                    timer_start(body.get("area"), body.get("note"), body.get("ref"))
                    result = {}
                elif path == "/api/timer/stop":
                    result = timer_stop(body.get("area"), body.get("minutes"))
                elif path == "/api/timer/cancel":
                    timer_cancel(body.get("area"))
                    result = {}
                elif path == "/api/manual":
                    add_manual(body.get("area"), body.get("minutes"), body.get("note"), body.get("ref"))
                    result = {}
                elif path == "/api/delete":
                    delete_entry(body.get("id"))
                    result = {}
                elif path == "/api/anki/sync":
                    result = anki_sync(force=True)
                elif path == "/api/config":
                    update_config(body)
                    result = {}
                elif path == "/api/actualizar":
                    result = apply_update()
                elif path == "/api/curso/marcar":
                    curso_marcar(body.get("item"), body.get("score"), body.get("total"), body.get("respuestas"))
                    result = {}
                elif path == "/api/curso/borrar":
                    curso_borrar(body.get("item"))
                    result = {}
                else:
                    self.send_json({"error": "No existe"}, 404)
                    return
            self.send_json(result)
        except (ValueError, OSError, sqlite3.Error) as exc:
            self.send_json({"error": str(exc)}, 400)
        except Exception as exc:
            self.send_json({"error": "Error inesperado: " + str(exc)}, 500)


PAGE = r'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Liubliu</title>
<style>
:root { --bg:#f4f5f7; --card:#ffffff; --card2:#f9fafb; --text:#1b1d21; --muted:#6b7079; --line:#e4e6ea; --accent:#3b6fe0; --accent-soft:rgba(59,111,224,.10); --ok:#2e9d5b; --warn:#d9822b; --shadow:0 1px 2px rgba(16,24,40,.05), 0 1px 3px rgba(16,24,40,.06); }
@media (prefers-color-scheme: dark) {
  :root { --bg:#111214; --card:#1a1c1f; --card2:#202226; --text:#ececea; --muted:#959aa3; --line:#2c2f34; --accent:#6aa3ff; --accent-soft:rgba(106,163,255,.12); --ok:#4cc17f; --warn:#f0a050; --shadow:none; }
}
* { box-sizing:border-box; }
html, body { height:100%; }
body { margin:0; background:var(--bg); color:var(--text); font:15px/1.45 system-ui, "Segoe UI", sans-serif; }
.app { display:grid; grid-template-columns:220px 1fr; min-height:100vh; background:linear-gradient(to right, var(--card) 220px, var(--bg) 220px); }
.side { position:sticky; top:0; height:100vh; padding:22px 14px; border-right:1px solid var(--line); background:var(--card); display:flex; flex-direction:column; gap:4px; }
.brand { padding:2px 12px 16px; font-size:16px; }
.brand .logo { width:34px; height:34px; border-radius:9px; background:var(--accent); color:#fff; display:grid; place-items:center; font-weight:700; font-size:17px; }
.brand b { display:block; font-size:15px; }
.brand span { font-size:12px; color:var(--muted); }
.nav { display:flex; align-items:center; gap:10px; width:100%; padding:9px 12px; border-radius:9px; background:transparent; border:none; color:var(--muted); text-align:left; font-size:14px; cursor:pointer; }
.nav:hover { background:var(--card2); color:var(--text); }
.nav.on { background:var(--accent-soft); color:var(--accent); font-weight:600; }
.nav svg { width:18px; height:18px; flex:none; }
.side .foot { padding:8px 12px; font-size:12px; color:var(--muted); }
.side .foot b { display:block; font-size:22px; color:var(--text); }
main { padding:24px 28px 60px; max-width:1240px; width:100%; }
.top { display:flex; align-items:flex-end; justify-content:space-between; gap:16px; margin-bottom:20px; flex-wrap:wrap; }
h1 { font-size:24px; margin:0; letter-spacing:-.3px; }
h2 { font-size:15px; margin:0 0 12px; }
.sub { color:var(--muted); margin-top:2px; }
.tab { display:none; }
.tab.on { display:block; animation:fade .18s ease; }
@keyframes fade { from { opacity:0; transform:translateY(4px); } to { opacity:1; transform:none; } }
.grid { display:grid; gap:16px; grid-template-columns:repeat(auto-fit, minmax(280px, 1fr)); }
.g2 { display:grid; gap:16px; grid-template-columns:1.25fr 1fr; }
.g2 > *, .g-mat > *, .stack > * { min-width:0; }
.g-mat { display:grid; gap:16px; grid-template-columns:340px 1fr; align-items:start; }
.stack { display:flex; flex-direction:column; gap:16px; }
.card { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:16px 18px; }
.card h2 { display:flex; align-items:center; justify-content:space-between; gap:8px; }
.card h2 .pill { font-weight:400; }
.kpis { display:grid; gap:16px; grid-template-columns:repeat(auto-fit, minmax(170px, 1fr)); margin-bottom:16px; }
.kpi { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:12px 14px; }
.kpi .k { font-size:13px; color:var(--muted); }
.kpi .v { font-size:26px; font-weight:650; letter-spacing:-.5px; margin-top:4px; }
.kpi .d { font-size:12px; color:var(--muted); }
.hero { display:flex; gap:22px; align-items:center; }
.ring { position:relative; width:132px; height:132px; flex:none; }
.ring svg { transform:rotate(-90deg); }
.ring .c { position:absolute; inset:0; display:grid; place-items:center; text-align:center; }
.ring .c b { font-size:19px; display:block; letter-spacing:-.5px; }
.ring .c span { font-size:12px; color:var(--muted); }
.hero .stats { display:grid; grid-template-columns:1fr 1fr; gap:10px 22px; flex:1; }
.hero .stats div { font-size:12px; color:var(--muted); }
.hero .stats b { display:block; font-size:18px; color:var(--text); }
.areas { display:grid; gap:12px; grid-template-columns:repeat(2, 1fr); }
.area { padding:12px 14px; border-radius:11px; background:var(--card2); border:1px solid var(--line); }
.area .t { display:flex; justify-content:space-between; align-items:center; font-size:14px; }
.area .t .pill { font-variant-numeric:tabular-nums; }
.area .dotc { display:inline-block; width:8px; height:8px; border-radius:50%; margin-right:7px; }
.bar { height:8px; border-radius:6px; background:var(--line); overflow:hidden; margin:8px 0 0; }
.bar > div { height:100%; background:var(--accent); border-radius:6px; transition:width .3s; }
.bar > div.done { background:var(--ok); }
.check { color:var(--ok); font-weight:700; margin-left:4px; }
.tema .semana { display:grid; grid-template-columns:repeat(7, 1fr); gap:6px; margin-bottom:16px; }
.tema .dia { padding:7px 0; border-radius:8px; border:1px solid var(--line); background:transparent; color:var(--muted); font-size:12px; text-align:center; cursor:pointer; }
.tema .dia.hoy { border-color:var(--accent); color:var(--accent); font-weight:600; }
.tema .dia.sel { background:var(--accent); border-color:var(--accent); color:#fff; }
.tema .eyebrow { font-size:12px; color:var(--muted); }
.tema .titulo { font-size:19px; font-weight:600; line-height:1.3; margin:0 0 4px; }
.tema .doc > div:last-child { min-width:0; }
.tema .doc .nm, .tema .doc .ds { white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.tema .prog { min-height:1.5em; }
.tema .doc { display:flex; align-items:center; gap:12px; padding:12px; height:72px; border:1px solid var(--line); border-radius:11px; background:var(--card2); }
.tema .doc .ic { width:38px; height:46px; border-radius:6px; background:var(--accent-soft); color:var(--accent); display:grid; place-items:center; font-size:11px; font-weight:700; flex:none; }
.tema .doc .nm { font-weight:600; font-size:14px; }
.tema .doc .ds { font-size:12px; color:var(--muted); }
.tema .acciones { display:flex; gap:8px; margin-top:14px; flex-wrap:wrap; }
.tema .prog { margin-top:14px; font-size:12px; color:var(--muted); }
.row { display:flex; gap:8px; align-items:center; flex-wrap:wrap; }
.row + .row { margin-top:8px; }
input, select, button { font:inherit; color:inherit; background:var(--card2); border:1px solid var(--line); border-radius:9px; padding:8px 11px; }
input:focus, select:focus { outline:2px solid var(--accent-soft); border-color:var(--accent); }
input[type=text], input[type=url] { flex:1; min-width:160px; }
input[type=number] { width:90px; }
button { cursor:pointer; background:var(--accent); color:#fff; border-color:var(--accent); font-weight:500; }
button:hover { filter:brightness(1.07); }
button.ghost { background:transparent; color:var(--text); border-color:var(--line); }
button.small { padding:4px 10px; font-size:13px; }
button:disabled { opacity:0.5; cursor:default; }
.pill { font-size:12px; color:var(--muted); }
table { width:100%; border-collapse:collapse; font-size:14px; }
th, td { padding:8px 8px; text-align:right; border-bottom:1px solid var(--line); white-space:nowrap; }
th:first-child, td:first-child { text-align:left; }
th { color:var(--muted); font-weight:500; font-size:12px; text-transform:uppercase; letter-spacing:.04em; }
tr.today td { font-weight:600; }
.timer { display:flex; justify-content:space-between; align-items:center; gap:10px; padding:10px 0; border-bottom:1px solid var(--line); flex-wrap:wrap; }
.timer > div { min-width:70px; }
.timer .ctl { display:flex; align-items:center; gap:8px; flex:1 1 240px; justify-content:flex-end; min-width:0; }
.timer .ctl select, .timer .ctl input[type=text] { flex:1 1 0; min-width:0; width:100%; text-overflow:ellipsis; }
.timer .ctl button { flex:none; }
.timer:last-child { border-bottom:none; }
table.left th, table.left td { text-align:left; }
table.left td.act, table.left th.act { text-align:right; }
.clock { font-variant-numeric:tabular-nums; font-size:18px; margin-right:10px; }
.msg { margin-top:8px; font-size:13px; min-height:18px; }
.msg.err { color:#d14b4b; }
.msg.ok { color:var(--ok); }
.chart { display:flex; align-items:flex-end; gap:4px; height:200px; margin-top:8px; position:relative; }
.col { flex:1; display:flex; flex-direction:column; justify-content:flex-end; align-items:center; height:100%; position:relative; min-width:0; }
.col .stk { width:100%; max-width:34px; display:flex; flex-direction:column-reverse; border-radius:5px 5px 0 0; overflow:hidden; }
.col .lbl { font-size:10px; color:var(--muted); margin-top:4px; height:14px; white-space:nowrap; }
.col:hover .stk { filter:brightness(1.12); }
.metaline { position:absolute; left:0; right:0; border-top:1px dashed var(--warn); pointer-events:none; }
.legend { display:flex; gap:14px; font-size:12px; color:var(--muted); margin-top:10px; flex-wrap:wrap; }
.dot { display:inline-block; width:9px; height:9px; border-radius:2px; margin-right:5px; }
.scroll { overflow-x:auto; }
a { color:var(--accent); }
.chip { padding:5px 13px; border-radius:999px; font-size:13px; background:transparent; color:var(--text); border:1px solid var(--line); font-weight:400; }
.chip.on { background:var(--accent); color:#fff; border-color:var(--accent); }
.seg { display:inline-flex; border:1px solid var(--line); border-radius:9px; overflow:hidden; }
.seg button { border:none; border-radius:0; background:transparent; color:var(--muted); padding:5px 12px; font-size:13px; font-weight:400; }
.seg button.on { background:var(--accent); color:#fff; }
.hfiltros { display:flex; flex-direction:column; gap:8px; margin-bottom:12px; }
table.hist td { white-space:normal; vertical-align:top; }
table.hist td.act, table.hist th.act { white-space:nowrap; }
table.hist tr.dayrow td { background:var(--card2); font-weight:600; padding-top:12px; }
.dist .it { margin-bottom:12px; }
.dist .it .t { display:flex; justify-content:space-between; font-size:13px; }
.heat { display:grid; grid-auto-flow:column; grid-template-rows:repeat(7, 14px); gap:4px; }
.heat div { width:14px; height:14px; border-radius:3px; background:var(--line); }
.heatwrap { display:flex; gap:8px; }
.heatwrap .dl { display:grid; grid-template-rows:repeat(7, 14px); gap:4px; font-size:10px; color:var(--muted); }
.matlist { margin-top:10px; max-height:calc(100vh - 290px); min-height:200px; overflow:auto; border:1px solid var(--line); border-radius:10px; }
.matlist [data-mat]:hover { background:var(--card2); }
.vacio { display:grid; place-items:center; min-height:420px; color:var(--muted); font-size:14px; }
.reglas li { margin-bottom:6px; }
.cmod h2 { margin-bottom:6px; }
.citem { display:flex; align-items:flex-start; gap:12px; padding:11px 10px; border-top:1px solid var(--line); border-radius:8px; }
.citem:first-of-type { border-top:none; }
.citem.sig { box-shadow:inset 3px 0 0 var(--accent); }
.citem.cp .ct { font-weight:650; }
.citem .cic { width:22px; text-align:center; font-size:17px; font-weight:700; line-height:1.3; flex:none; }
.citem .ctx { flex:1; min-width:0; }
.citem .ct { font-size:14px; }
.citem .cact { display:flex; gap:6px; flex-wrap:wrap; justify-content:flex-end; flex:none; max-width:46%; }
.camino { margin-bottom:16px; }
.camtit { font-size:22px; font-weight:650; letter-spacing:-.3px; }
.ruta { display:grid; grid-template-columns:repeat(7, 1fr); gap:6px; margin:14px 0 10px; }
.nodo { padding:8px 10px; border-left:3px solid var(--line); background:var(--card2); border-radius:4px; min-width:0; }
.nodo .nt { font-size:13px; font-weight:600; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; color:var(--muted); }
.nodo.hecho { border-left-color:var(--ok); }
.nodo.hecho .nt, .nodo.actual .nt { color:var(--text); }
.nodo.actual { border-left-color:var(--accent); }
.stats { display:grid; grid-template-columns:repeat(4, 1fr); gap:10px; margin-top:14px; }
.stats div { display:flex; flex-direction:column; font-size:12px; color:var(--muted); }
.stats b { font-size:17px; color:var(--text); font-weight:600; }
.hoytot { font-size:26px; font-weight:600; margin:-2px 0 8px; }
.arow { display:grid; grid-template-columns:12px 70px 1fr 90px; align-items:center; gap:8px; padding:5px 0; font-size:14px; }
.arow .dotc { width:8px; height:8px; border-radius:50%; }
.arow .ab { height:4px; background:var(--line); border-radius:3px; overflow:hidden; }
.arow .ab span { display:block; height:100%; }
.arow .av { text-align:right; color:var(--muted); font-size:13px; font-variant-numeric:tabular-nums; }
.arow .av.ok { color:var(--ok); }
.prt { flex:1; line-height:2.1; }
.prt .prin { margin:0 4px; width:150px; height:30px; padding:2px 8px; font-size:15px; display:inline-block; vertical-align:middle; border-radius:6px; }
.prin.block { margin-left:32px; }
.rec { padding:8px 0; border-bottom:1px solid var(--line); }
.rec:last-child { border-bottom:none; }
.rec .rt { display:flex; justify-content:space-between; gap:10px; font-size:14px; }
.prhead { margin-top:-10px; }
.prres .eyebrow { font-size:12px; color:var(--muted); }
.prsec h2 { margin-bottom:10px; }
.pritem { padding:12px 0; border-top:1px solid var(--line); }
.pritem:first-of-type { border-top:none; }
.prq { font-size:15px; margin-bottom:8px; display:flex; gap:6px; align-items:baseline; }
.prn { color:var(--muted); min-width:26px; }
.prv { margin-left:auto; font-weight:700; font-size:17px; }
.pritem.bien .prv { color:var(--ok); }
.pritem.mal .prv { color:#d14b4b; }
.pritem.pend .prv { color:var(--warn); }
.props { display:flex; gap:8px; flex-wrap:wrap; padding-left:32px; }
.prop { background:var(--card2); color:var(--text); border:1px solid var(--line); font-weight:400; }
.prop.sel { border-color:var(--accent); background:var(--accent-soft); color:var(--accent); font-weight:600; }
.prop.ok { border-color:var(--ok); color:var(--ok); }
.prop.no { border-color:#d14b4b; color:#d14b4b; text-decoration:line-through; }
.prop:disabled { opacity:1; cursor:default; }
.prin { margin-left:32px; width:calc(100% - 32px); max-width:520px; font-size:15px; }
textarea.prin { font:inherit; font-size:16px; color:inherit; background:var(--card2); border:1px solid var(--line); border-radius:9px; padding:8px 11px; resize:vertical; }
.prfb { margin:10px 0 0 32px; padding:10px 12px; border-radius:9px; background:var(--card2); font-size:14px; display:flex; flex-direction:column; gap:4px; }
.pritem.mal .prfb { border-left:3px solid #d14b4b; }
.pritem.bien .prfb { border-left:3px solid var(--ok); }
.pritem.pend .prfb { border-left:3px solid var(--warn); }
.prbig { font-size:34px; font-weight:700; letter-spacing:-.5px; }
.prbig span { font-size:18px; opacity:.8; }
.prsecs { display:flex; flex-direction:column; gap:4px; min-width:240px; }
.prsecs div { display:flex; justify-content:space-between; gap:12px; font-size:13px; color:var(--muted); }
.prsecs b { color:var(--text); }
.teclado { position:fixed; left:0; right:0; bottom:0; z-index:20; background:var(--card); border-top:1px solid var(--line); padding:8px 10px 12px; box-shadow:0 -6px 20px rgba(0,0,0,.25); }
.kbbar { display:flex; justify-content:space-between; align-items:center; max-width:760px; margin:0 auto 6px; }
.kbrow { display:flex; justify-content:center; gap:5px; margin-top:5px; }
.kbk { min-width:40px; padding:9px 0; background:var(--card2); color:var(--text); border:1px solid var(--line); font-size:16px; font-weight:500; }
.kbk.wide { min-width:72px; font-size:13px; }
.kbk.space { min-width:260px; font-size:13px; color:var(--muted); }
body.kbon main { padding-bottom:260px; }
.intlist:empty { display:none; }
.aviso { position:fixed; right:20px; bottom:20px; z-index:30; background:var(--card); border:1px solid var(--accent); border-radius:12px; padding:12px 14px; box-shadow:0 6px 24px rgba(0,0,0,.3); font-size:14px; }
.tag { display:inline-block; font-size:11px; padding:1px 7px; border-radius:999px; background:var(--accent); color:#fff; margin-left:6px; vertical-align:1px; }
@media (max-width: 980px) {
  .g2, .g-mat { grid-template-columns:1fr; }
}
@media (max-width: 1100px) {
  .ruta { grid-template-columns:repeat(4, 1fr); }
  .stats { grid-template-columns:repeat(2, 1fr); }
}
@media (max-width: 820px) {
  .app { grid-template-columns:1fr; background:var(--bg); }
  .side { position:sticky; top:0; z-index:5; height:auto; flex-direction:row; padding:8px; overflow-x:auto; border-right:none; border-bottom:1px solid var(--line); }
  .brand, .side .foot { display:none; }
  .nav { width:auto; white-space:nowrap; }
  main { padding:18px 14px 50px; }
  .areas { grid-template-columns:1fr; }
  .hero { flex-direction:column; align-items:flex-start; }
}
</style>
</head>
<body>
<div class="app">
<aside class="side">
  <div class="brand"><b>Люблю</b><span id="brandNombre"></span></div>
  <button class="nav on" data-tab="hoy"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg>Inicio</button>
  <button class="nav" data-tab="curso"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 8l10-5 10 5-10 5z"/><path d="M6 10v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5"/></svg>Curso</button>
  <button class="nav" data-tab="estudiar"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/></svg>Estudiar</button>
  <button class="nav" data-tab="analiticas"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>Analíticas</button>
  <button class="nav" data-tab="historial"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>Historial</button>
  <button class="nav" data-tab="ajustes"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg>Ajustes</button>
  <div class="foot" id="examenInfo" style="margin-top:auto"></div>
  <span id="racha" hidden></span><span id="rachaSem" hidden></span>
</aside>
<main>
<div class="top">
  <div><h1 id="tabTitulo">Hoy</h1><div class="sub" id="sub"></div></div>
</div>

<section class="tab on" id="tab-hoy">
  <div class="card">
    <div class="row" style="justify-content:space-between">
      <h2 style="margin:0">Curso</h2>
      <span class="pill" id="cursoProg"></span>
    </div>
    <div class="ruta" id="ruta"></div>
    <div class="bar" style="height:4px; margin:0"><div id="cursoBar" class="done" style="width:0%"></div></div>
    <div class="stats" id="kpisInicio"></div>
  </div>
  <div class="g2" style="margin-top:16px">
    <div class="stack">
      <div class="card tema" id="temaHoy">
        <h2>Siguiente</h2>
        <div class="titulo" id="rutinaTema"></div>
        <div class="eyebrow" id="temaDia"></div>
        <div id="temaDoc" hidden></div>
        <div class="acciones">
          <button id="temaPracticar">Practicar</button>
          <button class="ghost" id="rutinaAbrir">Teoría</button>
          <button class="ghost" id="temaCrono">Cronómetro</button>
        </div>
        <div class="prog" id="rutinaMat"></div>
      </div>
      <div class="card">
        <h2>Últimos resultados</h2>
        <div id="recientes"></div>
      </div>
      <div class="card">
        <h2>Constancia <span class="pill" id="constInfo"></span></h2>
        <div class="heatwrap"><div class="dl"><span>L</span><span></span><span>X</span><span></span><span>V</span><span></span><span>D</span></div><div class="heat" id="heatIni"></div></div>
      </div>
    </div>
    <div class="stack">
      <div class="card">
        <h2>Hoy <span class="pill" id="hoyPct"></span></h2>
        <div id="hoyTotal" class="hoytot">0 min</div>
        <div id="rutina"></div>
        <span id="hoyMeta" hidden></span>
      </div>
      <div class="card">
        <h2>Cronómetros</h2>
        <div id="timers"></div>
        <div class="msg" id="timerMsg"></div>
      </div>
      <div class="card">
        <h2>Video de YouTube</h2>
        <div class="row">
          <input type="url" id="ytUrl" placeholder="Enlace del video">
          <select id="ytPct">
            <option value="100">100%</option>
            <option value="90">90%</option>
            <option value="75">75%</option>
            <option value="50">50%</option>
            <option value="25">25%</option>
          </select>
          <button id="ytBtn">Sumar</button>
        </div>
        <div class="msg" id="ytMsg"></div>
      </div>
      <div class="card">
        <h2>Anki <button id="ankiBtn" class="ghost small">Sincronizar</button></h2>
        <div class="pill" id="ankiInfo"></div>
        <div class="msg" id="ankiMsg"></div>
      </div>
    </div>
  </div>
</section>

<section class="tab" id="tab-practica">
  <div class="stack" id="practicaBox"></div>
</section>

<section class="tab" id="tab-curso">
  <div class="pill" id="cursoResumen" style="margin:-8px 0 14px"></div>
  <div class="msg" id="cursoMsg" style="margin:-8px 0 8px"></div>
  <div class="stack" id="cursoLista"></div>
</section>

<section class="tab" id="tab-estudiar">
  <div class="g-mat">
    <div class="card">
      <h2>Materiales</h2>
      <input type="text" id="matBuscar" placeholder="Buscar material" style="width:100%">
      <div class="row" style="margin-top:8px">
        <select id="matCat" style="flex:1; min-width:0"></select>
        <select id="matOrden"><option value="nuevo">Recientes</option><option value="az">A a Z</option></select>
      </div>
      <div id="matList" class="matlist"></div>
      <div class="pill" id="matInfo" style="margin-top:8px"></div>
    </div>
    <div class="card">
      <div id="matVacio" class="vacio">Ningún material abierto</div>
      <div id="matVisor" style="display:none">
        <div class="row" style="justify-content:space-between">
          <b id="matTitulo"></b>
          <span class="row">
            <a id="matAbrir" target="_blank" rel="noopener">Abrir en pestaña nueva</a>
            <button class="ghost small" id="matCerrar">Cerrar</button>
          </span>
        </div>
        <iframe id="matFrame" style="width:100%; height:calc(100vh - 210px); min-height:480px; border:1px solid var(--line); border-radius:10px; margin-top:10px; background:#fff"></iframe>
      </div>
    </div>
  </div>
</section>

<section class="tab" id="tab-analiticas">
  <div class="row" style="justify-content:space-between; margin-bottom:16px">
    <div class="seg" id="rango">
      <button data-r="7">7 días</button>
      <button data-r="14" class="on">14 días</button>
      <button data-r="30">30 días</button>
      <button data-r="90">90 días</button>
    </div>
    <a href="/api/export.csv" class="pill">Descargar CSV</a>
  </div>
  <div class="kpis" id="kpis"></div>
  <div class="g2" style="align-items:start">
    <div class="card">
      <h2>Minutos por día <span class="pill" id="chartInfo"></span></h2>
      <div class="chart" id="chart"></div>
      <div class="legend">
        <span><span class="dot" style="background:#6aa3ff"></span>Anki</span>
        <span><span class="dot" style="background:#4cc17f"></span>Contenido</span>
        <span><span class="dot" style="background:#f0a050"></span>Gramática</span>
        <span><span class="dot" style="background:#b58be8"></span>Otros</span>
        <span><span class="dot" style="border-top:2px dashed #f0a050;height:0;width:12px;border-radius:0"></span>Meta</span>
      </div>
    </div>
    <div class="stack">
      <div class="card">
        <h2>Reparto por área</h2>
        <div class="dist" id="dist"></div>
      </div>
      <div class="card">
        <h2>Constancia <span class="pill">últimas 13 semanas</span></h2>
        <div class="heatwrap"><div class="dl"><span>L</span><span></span><span>X</span><span></span><span>V</span><span></span><span>D</span></div><div class="heat" id="heat"></div></div>
        <div class="legend"><span><span class="dot" style="background:var(--line)"></span>Nada</span><span><span class="dot" style="background:#4cc17f99"></span>Día activo</span><span><span class="dot" style="background:#4cc17f"></span>Día completo</span></div>
      </div>
    </div>
  </div>
  <div class="card" style="margin-top:16px">
    <h2>Detalle por día</h2>
    <div class="scroll"><table id="tabla"></table></div>
  </div>
</section>

<section class="tab" id="tab-historial">
  <div class="card">
    <div class="hfiltros">
      <div class="row" id="fAreas">
        <button class="chip on" data-farea="todo">Todo</button>
        <button class="chip" data-farea="anki">Anki</button>
        <button class="chip" data-farea="contenido">Contenido</button>
        <button class="chip" data-farea="gramatica">Gramática</button>
        <button class="chip" data-farea="otros">Otros</button>
      </div>
      <div class="row">
        <select id="fOrigen">
          <option value="todos">Todos los orígenes</option>
          <option value="youtube">YouTube</option>
          <option value="cronometro">Cronómetro</option>
          <option value="manual">Manual</option>
          <option value="anki">Anki</option>
        </select>
        <select id="fPeriodo">
          <option value="todo">Todo el tiempo</option>
          <option value="7">Últimos 7 días</option>
          <option value="30">Últimos 30 días</option>
        </select>
        <input type="text" id="fBuscar" placeholder="Buscar por título o nota">
        <button class="ghost small" id="fLimpiar">Limpiar filtros</button>
      </div>
    </div>
    <div class="row" id="hResumen" style="margin-bottom:8px"></div>
    <div class="scroll"><table id="entradas" class="left hist"></table></div>
    <div class="row" style="margin-top:10px">
      <button class="ghost small" id="histMas">Mostrar más días</button>
      <span class="pill" id="histInfo"></span>
    </div>
  </div>
</section>

<section class="tab" id="tab-ajustes">
  <div class="grid">
    <div class="card">
      <h2>Tu IA</h2>
      <div class="pill" style="line-height:1.55">Copia el prompt y pégalo en tu IA para crear tu plan o ajustarlo. Si ya tienes un plan, se incluye para que tu IA lo modifique en vez de empezar de cero.</div>
      <div class="row" style="margin-top:10px"><button class="ghost small btnPrompt">Copiar prompt</button><span class="msg promptMsg"></span></div>
    </div>
    <div class="card">
      <h2>Sumar tiempo a mano</h2>
      <div class="row">
        <select id="mArea">
          <option value="gramatica">Gramática</option>
          <option value="otros">Otros</option>
          <option value="contenido" id="optContenido">Contenido</option>
        </select>
        <input type="number" id="mMin" min="1" max="600" placeholder="min">
      </div>
      <div class="row" id="mMatRow">
        <select id="mMat" style="flex:1; min-width:0"><option value="">Material (opcional)</option></select>
      </div>
      <div class="row">
        <input type="text" id="mNote" placeholder="Nota (opcional)">
        <button id="mBtn">Agregar</button>
      </div>
      <div class="msg" id="mMsg"></div>
    </div>
    <div class="card">
      <h2>Constancia</h2>
      <div class="row"><span class="pill" style="width:150px">Día activo desde</span><input type="number" id="minIn" min="5" max="300"><span class="pill">min</span></div>
      <div class="row"><span class="pill" style="width:150px">Día completo</span><input type="number" id="metaIn" min="10" max="1000"><span class="pill">min</span></div>
      <div class="row"><span class="pill" style="width:150px">Días activos por semana</span><input type="number" id="diasIn" min="1" max="7"></div>
      <div class="row"><button class="ghost small" id="metaBtn">Guardar</button></div>
      <div class="msg" id="metaMsg"></div>
      <h2 style="margin-top:18px">Mazo de Anki</h2>
      <div class="row">
        <input type="text" id="deckFiltro" placeholder="Filtrar por mazo (vacío = todos)">
        <button class="ghost small" id="deckBtn">Guardar</button>
      </div>
    </div>
    <div class="card">
      <h2>Reglas</h2>
      <ul id="reglasLista" class="pill reglas" style="margin:0 0 0 18px; padding:0; line-height:1.55">
      </ul>
    </div>
  </div>
</section>
</main>
</div>
<div id="teclado" class="teclado" style="display:none"></div>
<div id="avisoUpdate" class="card" style="display:none; position:fixed; right:18px; bottom:18px; max-width:380px; z-index:50; box-shadow:0 8px 30px rgba(0,0,0,.15)"></div>
<div id="avisoVersion" class="aviso" style="display:none">Hay una versión nueva de la página. Guarda tu resultado y luego <button class="small" id="avisoRecargar">Recargar</button></div>

<script>
const PLAN = /*__PLAN__*/null;
const AREAS = { contenido: PLAN.areas.contenido, gramatica: PLAN.areas.gramatica, otros: PLAN.areas.otros };
const COLORS = { anki: "#6aa3ff", contenido: "#4cc17f", gramatica: "#f0a050", otros: "#b58be8" };
let S = null;
const RUTINA = PLAN.rutina || [];
const CURSO = PLAN.modulos || [];
const EXTRAS = PLAN.extras || [];
const APRUEBA = Number(PLAN.aprueba) || 0.8;
const EXAMEN = (PLAN.examen && PLAN.examen.fecha) || "";
const EXAMEN_NOMBRE = (PLAN.examen && PLAN.examen.nombre) || "Examen";
document.getElementById("brandNombre").textContent = PLAN.materia || "Estudio";
document.title = "Liubliu · " + (PLAN.materia || "estudio");
document.getElementById("optContenido").textContent = AREAS.contenido;
document.getElementById("reglasLista").innerHTML = (PLAN.reglas || []).map(r => "<li>" + String(r).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]) + "</li>").join("");
if (PLAN._error || !PLAN._ok) {
  const av = document.createElement("div");
  av.className = "card";
  av.style.cssText = "margin-bottom:16px;border-color:var(--warn)";
  if (PLAN._error) av.textContent = PLAN._error;
  else av.innerHTML = '<h2 style="margin-top:0">Bienvenido a Liubliu</h2>' +
    '<div style="line-height:1.6">Todavía no tienes un plan de estudio. Tu IA te lo arma en una conversación:</div>' +
    '<ol style="margin:8px 0 12px 18px; padding:0; line-height:1.7">' +
    '<li>Toca <b>Copiar prompt</b>.</li>' +
    '<li>Abre tu IA (ChatGPT, Claude, Gemini...), pega el texto como primer mensaje y responde sus preguntas.</li>' +
    '<li>Guarda en esta carpeta los archivos que te dé y recarga esta página.</li></ol>' +
    '<div class="row"><button class="btnPrompt">Copiar prompt</button><span class="msg promptMsg"></span></div>';
  document.querySelector("main").insertBefore(av, document.querySelector("main").children[1]);
}
async function copiarPrompt(btn) {
  const msg = btn.parentElement.querySelector(".promptMsg");
  const decir = (t, k) => { if (msg) { msg.textContent = t; msg.className = "msg promptMsg " + (k || ""); } };
  let texto;
  try {
    const r = await fetch("/api/prompt");
    const j = await r.json();
    if (!r.ok) throw new Error(j.error || "Error");
    texto = j.texto;
  } catch (e) { decir(e.message, "err"); return; }
  let ok = false;
  try { await navigator.clipboard.writeText(texto); ok = true; } catch (e) {}
  if (!ok) {
    const ta = document.createElement("textarea");
    ta.value = texto; ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta); ta.select();
    try { ok = document.execCommand("copy"); } catch (e) {}
    ta.remove();
  }
  if (ok) decir("Copiado. Pégalo en tu IA como primer mensaje.", "ok");
  else decir("No pude copiarlo solo. Abre PROMPT_INICIAL.md y copia lo que está debajo de la línea.", "err");
}
document.addEventListener("click", e => { const b = e.target.closest(".btnPrompt"); if (b) copiarPrompt(b); });
function fechaCorta(iso) { return iso ? new Date(iso + "T12:00:00").toLocaleDateString("es", { day: "numeric", month: "short" }).replace(".", "") : ""; }
let CURSO_ABIERTO = "";

function cursoItems() {
  const out = [];
  CURSO.forEach((m, mi) => m.items.forEach(it => out.push(Object.assign({ mod: m.mod, mi: mi }, it))));
  return out;
}

function estadoItem(it) {
  const e = (S && S.curso && S.curso[it.id]) || null;
  if (!e) return { k: "pendiente", e: null };
  const pct = e.best ? e.best[0] / e.best[1] : null;
  if (it.cp) {
    if (pct !== null && pct >= APRUEBA) return { k: "aprobado", e: e, pct: pct };
    if (pct === null) return { k: "sinnota", e: e, pct: null };
    return { k: "repetir", e: e, pct: pct };
  }
  if (pct !== null && pct < 0.7) return { k: "repetir", e: e, pct: pct };
  return { k: "hecho", e: e, pct: pct };
}

function itemCompleto(it) {
  const k = estadoItem(it).k;
  return k === "hecho" || k === "aprobado";
}

function siguienteItem() {
  return cursoItems().find(it => !itemCompleto(it)) || null;
}

function matDe(it) {
  return MAT_LISTA.find(x => x.name === it.mat) || null;
}

function nota(e) {
  return e && e.best ? e.best[0] + " / " + e.best[1] + " (" + Math.round(e.best[0] / e.best[1] * 100) + "%)" : "";
}

function diasEntre(a, b) {
  return Math.round((new Date(b + "T12:00:00") - new Date(a + "T12:00:00")) / 86400000);
}

function lunesDe(iso) {
  const d = new Date(iso + "T12:00:00");
  d.setDate(d.getDate() - (d.getDay() + 6) % 7);
  return d.toISOString().slice(0, 10);
}

function constancia() {
  const meta = S.dias_semana_meta || 4;
  const serie = S.serie || S.dias;
  const inicio = S.inicio || serie[0].day;
  const porSemana = {};
  serie.forEach(d => {
    if (d.day < inicio) return;
    const l = lunesDe(d.day);
    const w = porSemana[l] = porSemana[l] || { activos: 0, disponibles: 0 };
    w.disponibles++;
    if (d.total >= S.minimo) w.activos++;
  });
  const actual = lunesDe(S.hoy);
  const semanaHoy = porSemana[actual] || { activos: 0, disponibles: 0 };
  const lunesInicio = lunesDe(inicio);
  let racha = 0;
  const semanas = Object.keys(porSemana).sort().reverse();
  for (const l of semanas) {
    const w = porSemana[l];
    const req = l === lunesInicio ? Math.min(meta, 7 - diasEntre(l, inicio)) : meta;
    if (l === actual) {
      if (w.activos >= req) racha++;
      continue;
    }
    if (w.activos >= req) racha++;
    else break;
  }
  return { meta: meta, activos: semanaHoy.activos, racha: racha };
}

function renderExamen() {
  const n = diasEntre(S.hoy, EXAMEN);
  const el = document.getElementById("examenInfo");
  if (!EXAMEN) { el.textContent = ""; return; }
  el.textContent = n > 0 ? EXAMEN_NOMBRE + ": " + fechaCorta(EXAMEN) + " · " + n + (n === 1 ? " día" : " días") : n === 0 ? EXAMEN_NOMBRE + ": hoy" : EXAMEN_NOMBRE + ": hecho";
}

let PR = null;

const EQUIV = PLAN.equivalencias || {};
const EQUIV_RE = Object.keys(EQUIV).length ? new RegExp("[" + Object.keys(EQUIV).join("").replace(/[\]\\^-]/g, "\\$&") + "]", "g") : /(?!)/g;
function normTxt(s) {
  return String(s || "").toLowerCase().replace(EQUIV_RE, c => EQUIV[c]).replace(/[.,!?;:()«»"'\/\u2013\u2014-]/g, " ").replace(/\s+/g, " ").trim();
}

function prKey(si, ii) { return si + "-" + ii; }

function prItems() {
  const out = [];
  PR.data.secciones.forEach((s, si) => s.items.forEach((it, ii) => out.push({ s: s, si: si, ii: ii, it: it, k: prKey(si, ii) })));
  return out;
}

function prGuardarBorrador() {
  if (!PR || PR.corregido || PR.lectura) return;
  try { localStorage.setItem("borrador:" + PR.id, JSON.stringify(PR.resp)); } catch (e) {}
}

async function abrirPractica(id, intento) {
  const it = cursoItems().concat(EXTRAS).find(x => x.id === id);
  let data;
  try { data = await api("/api/ejercicios/" + id); } catch (e) { say("cursoMsg", "No encontré los ejercicios de esta lección.", "err"); return; }
  PR = { id: id, item: it, data: data, resp: {}, marcas: {}, corregido: false, lectura: false, guardado: false };
  if (intento && intento.respuestas) {
    PR.resp = intento.respuestas.answers || {};
    PR.marcas = intento.respuestas.marcas || {};
    PR.corregido = true;
    PR.lectura = true;
    PR.fecha = intento.day;
  } else {
    try { PR.resp = JSON.parse(localStorage.getItem("borrador:" + id) || "{}") || {}; } catch (e) { PR.resp = {}; }
  }
  showTab("practica");
  renderPractica();
}

function prEvaluar(x) {
  const r = PR.resp[x.k];
  if (x.it.tipo === "opcion") return r === undefined || r === "" ? false : Number(r) === x.it.ok;
  const ok = x.it.ok.some(o => normTxt(o) === normTxt(r));
  if (x.it.tipo === "texto") return normTxt(r) === "" ? false : ok;
  if (ok) return true;
  if (PR.marcas[x.k] === "si") return true;
  if (PR.marcas[x.k] === "no") return false;
  return normTxt(r) === "" ? false : null;
}

function prNota() {
  let score = 0, total = 0, pend = 0;
  const secs = PR.data.secciones.map((s, si) => ({ titulo: s.titulo, ok: 0, n: 0, extra: !!s.extra }));
  prItems().forEach(x => {
    const v = prEvaluar(x);
    const sec = secs[x.si];
    sec.n++;
    if (v === true) sec.ok++;
    if (v === null && x.it.tipo === "traduccion") pend++;
    if (x.s.extra) return;
    total++;
    if (v === true) score++;
  });
  return { score: score, total: total, pend: pend, secs: secs };
}

function prRespondidas() {
  return prItems().filter(x => PR.resp[x.k] !== undefined && String(PR.resp[x.k]).trim() !== "").length;
}

function renderPractica() {
  const it = PR.item || { t: PR.id, mod: "" };
  document.getElementById("tabTitulo").textContent = it.t;
  const m = it.mat ? MAT_LISTA.find(x => x.name === it.mat) : null;
  const n = prItems().length;
  let html = '<div class="prhead"><div class="row" style="justify-content:space-between">' +
    '<div class="pill">' + esc(it.mod || "") + (PR.lectura ? " · intento del " + esc(fullDay(PR.fecha)) : "") + ' · <span id="prCuenta">' + (PR.corregido ? "" : prRespondidas() + " de " + n) + "</span></div>" +
    '<div class="row">' + (m ? '<button class="ghost small" id="prTeoria">Teoría</button>' : "") +
    '<button class="ghost small" id="prVolver">Volver</button></div></div>';

  html += "</div>";
  if (PR.corregido) html += prResumenHTML();
  let num = 0;
  PR.data.secciones.forEach((s, si) => {
    html += '<div class="card prsec"><h2>' + esc(s.titulo) + '</h2><div class="pill" style="margin:-6px 0 6px">' + esc(s.instr || "") + "</div>";
    s.items.forEach((q, ii) => {
      num++;
      html += prItemHTML({ s: s, si: si, ii: ii, it: q, k: prKey(si, ii) }, num);
    });
    html += "</div>";
  });
  if (!PR.corregido) html += '<div style="text-align:center; margin:4px 0 20px"><button id="prCorregir">Corregir</button><div class="pill" style="margin-top:6px">Las preguntas en blanco cuentan como fallo.</div></div>';
  const box = document.getElementById("practicaBox");
  box.innerHTML = html;
  prEventos();
}

function prItemHTML(x, num) {
  const q = x.it;
  const r = PR.resp[x.k];
  const v = PR.corregido ? prEvaluar(x) : null;
  let cls = "pritem";
  if (PR.corregido) cls += v === true ? " bien" : v === false ? " mal" : " pend";
  const inline = q.tipo === "texto" && q.q.split("___").length === 2;
  const campo = '<input type="text" class="prin" data-in="' + x.k + '" value="' + esc(r || "") + '"' + (PR.corregido ? " disabled" : "") + ' autocomplete="off" spellcheck="false">';
  const enunciado = inline ? esc(q.q).replace("___", campo) : esc(q.q);
  let h = '<div class="' + cls + '" data-k="' + x.k + '"><div class="prq"><span class="prn">' + num + ".</span><span class=\"prt\">" + enunciado + "</span>" + (PR.corregido ? '<span class="prv">' + (v === true ? "✓" : v === false ? "✗" : "?") + "</span>" : "") + "</div>";
  if (q.tipo === "opcion") {
    h += '<div class="props">' + q.ops.map((o, i) => {
      let c = "prop";
      if (String(r) === String(i)) c += " sel";
      if (PR.corregido && i === q.ok) c += " ok";
      if (PR.corregido && String(r) === String(i) && i !== q.ok) c += " no";
      return '<button class="' + c + '" data-op="' + i + '"' + (PR.corregido ? " disabled" : "") + ">" + esc(o) + "</button>";
    }).join("") + "</div>";
  } else if (!inline) {
    const val = esc(r || "");
    h += q.tipo === "traduccion"
      ? '<textarea class="prin" rows="2" data-in="' + x.k + '"' + (PR.corregido ? " disabled" : "") + ">" + val + "</textarea>"
      : campo.replace('class="prin"', 'class="prin block"');
  }
  if (PR.corregido) {
    const correcta = q.tipo === "opcion" ? q.ops[q.ok] : q.ok[0];
    let fb = "";
    if (v !== true) fb += '<div><b>Correcta:</b> ' + esc(correcta) + (q.tipo !== "opcion" && q.ok.length > 1 ? ' <span class="pill">(también vale: ' + esc(q.ok.slice(1).join(" · ")) + ")</span>" : "") + "</div>";
    if (q.tipo === "traduccion" && v === true && normTxt(r) !== "" && !q.ok.some(o => normTxt(o) === normTxt(r))) fb += '<div><b>Modelo:</b> ' + esc(correcta) + "</div>";
    if (q.exp) fb += "<div>" + esc(q.exp) + "</div>";
    if (q.tipo === "traduccion" && !q.ok.some(o => normTxt(o) === normTxt(r)) && normTxt(r) !== "" && !PR.lectura) {
      fb += '<div class="row" style="margin-top:6px"><span class="pill">Compárala con el modelo. ¿La tuya dice lo mismo, sin errores de forma?</span>' +
        '<button class="small ' + (PR.marcas[x.k] === "si" ? "" : "ghost") + '" data-marca="si" data-k="' + x.k + '">Sí, está bien</button>' +
        '<button class="small ' + (PR.marcas[x.k] === "no" ? "" : "ghost") + '" data-marca="no" data-k="' + x.k + '">No, tenía errores</button></div>';
    }
    if (fb) h += '<div class="prfb">' + fb + "</div>";
  }
  return h + "</div>";
}

function prResumenHTML() {
  const n = prNota();
  const it = PR.item || {};
  const pct = n.total ? n.score / n.total : 0;
  let veredicto;
  if (it.cp) veredicto = pct >= APRUEBA ? "Checkpoint aprobado" : "Aún no: necesitas " + Math.ceil(n.total * APRUEBA) + " de " + n.total;
  else veredicto = pct >= 0.85 ? "Dominas el tema" : pct >= 0.7 ? "Vas bien, repasa lo que fallaste" : "Conviene repetir esta lección";
  const color = pct >= (it.cp ? APRUEBA : 0.85) ? "var(--ok)" : pct >= 0.7 ? "var(--warn)" : "#d14b4b";
  let h = '<div class="card prres"><div class="row" style="justify-content:space-between; align-items:flex-start">' +
    '<div><div class="eyebrow">Resultado</div><div class="prbig" style="color:' + color + '">' + n.score + " / " + n.total + ' <span>' + Math.round(pct * 100) + '%</span></div><div style="font-weight:600">' + esc(veredicto) + "</div></div>" +
    '<div class="prsecs">' + n.secs.map(s => '<div><span>' + esc(s.titulo) + '</span><b>' + s.ok + " / " + s.n + "</b></div>").join("") + "</div></div>";
  if (!PR.lectura) {
    if (n.pend) h += '<div class="msg err">Te faltan ' + n.pend + " traducciones por revisar: compáralas con el modelo y marca si estaban bien.</div>";
    h += '<div class="row" style="margin-top:10px">' + (PR.guardado ? '<span class="msg ok">Resultado guardado en tu curso.</span><button class="ghost small" id="prRepetir">Repetir</button>' : '<button id="prGuardar"' + (n.pend ? " disabled" : "") + ">Guardar resultado</button>") +
      '<button class="ghost small" id="prVolver2">Volver al curso</button></div>';
  }
  return h + "</div>";
}

function prEventos() {
  const box = document.getElementById("practicaBox");
  const v = document.getElementById("prVolver");
  v.onclick = () => { showTab("curso"); renderCurso(); };
  const v2 = document.getElementById("prVolver2");
  if (v2) v2.onclick = v.onclick;
  const te = document.getElementById("prTeoria");
  if (te) te.onclick = () => { const m = MAT_LISTA.find(x => x.name === PR.item.mat); window.open(matUrl(m.name), "_blank"); };
  box.querySelectorAll("[data-op]").forEach(b => b.onclick = () => {
    const k = b.closest("[data-k]").dataset.k;
    PR.resp[k] = b.dataset.op;
    b.parentElement.querySelectorAll(".prop").forEach(o => o.classList.toggle("sel", o === b));
    prGuardarBorrador();
    document.getElementById("prCuenta").textContent = prRespondidas() + " de " + prItems().length;
  });
  box.querySelectorAll("[data-in]").forEach(inp => {
    inp.oninput = () => {
      PR.resp[inp.dataset.in] = inp.value;
      prGuardarBorrador();
      document.getElementById("prCuenta").textContent = prRespondidas() + " de " + prItems().length;
    };
    inp.onfocus = () => { KB_TARGET = inp; mostrarTeclado(true); };
  });
  box.querySelectorAll("[data-marca]").forEach(b => b.onclick = () => {
    PR.marcas[b.dataset.k] = b.dataset.marca;
    const y = window.scrollY;
    renderPractica();
    window.scrollTo(0, y);
  });
  const c = document.getElementById("prCorregir");
  if (c) c.onclick = () => {
    PR.corregido = true;
    mostrarTeclado(false);
    renderPractica();
    window.scrollTo(0, 0);
  };
  const g = document.getElementById("prGuardar");
  if (g) g.onclick = async () => {
    const n = prNota();
    try {
      await api("/api/curso/marcar", { item: PR.id, score: n.score, total: n.total, respuestas: { answers: PR.resp, marcas: PR.marcas } });
      PR.guardado = true;
      try { localStorage.removeItem("borrador:" + PR.id); } catch (e) {}
      const y = window.scrollY;
      renderPractica();
      window.scrollTo(0, y);
      load();
    } catch (e) { alert(e.message); }
  };
  const r = document.getElementById("prRepetir");
  if (r) r.onclick = () => abrirPractica(PR.id);
}

let KB_TARGET = null;
let KB_MAYUS = false;
const KB_FILAS = (PLAN.teclado && PLAN.teclado.filas) || [];

function renderTeclado() {
  const k = document.getElementById("teclado");
  k.innerHTML = '<div class="kbbar"><span class="pill">Teclado ' + esc((PLAN.teclado && PLAN.teclado.nombre) || "") + ' · también puedes instalar la distribución en tu sistema (Win + Espacio para cambiar)</span><button class="ghost small" data-kb="cerrar">Ocultar</button></div>' +
    KB_FILAS.map((f, i) => '<div class="kbrow">' + (i === 2 ? '<button class="kbk wide" data-kb="mayus">' + (KB_MAYUS ? "abc" : "Mayús") + "</button>" : "") +
      f.split("").map(c => '<button class="kbk" data-c="' + c + '">' + (KB_MAYUS ? c.toUpperCase() : c) + "</button>").join("") +
      (i === 2 ? '<button class="kbk wide" data-kb="borrar">⌫</button>' : "") + "</div>").join("") +
    '<div class="kbrow"><button class="kbk" data-c="-">-</button><button class="kbk space" data-c=" ">espacio</button><button class="kbk" data-c=",">,</button><button class="kbk" data-c=".">.</button><button class="kbk" data-c="?">?</button><button class="kbk" data-c="!">!</button></div>';
  k.querySelectorAll("button").forEach(b => {
    b.onmousedown = e => e.preventDefault();
    b.onclick = () => {
      if (b.dataset.kb === "cerrar") { mostrarTeclado(false); return; }
      if (b.dataset.kb === "mayus") { KB_MAYUS = !KB_MAYUS; renderTeclado(); return; }
      if (!KB_TARGET) return;
      const el = KB_TARGET;
      const s = el.selectionStart ?? el.value.length, e2 = el.selectionEnd ?? el.value.length;
      if (b.dataset.kb === "borrar") {
        const a = s === e2 ? Math.max(0, s - 1) : s;
        el.value = el.value.slice(0, a) + el.value.slice(e2);
        el.setSelectionRange(a, a);
      } else {
        let c = b.dataset.c;
        if (KB_MAYUS) { c = c.toUpperCase(); KB_MAYUS = false; renderTeclado(); }
        el.value = el.value.slice(0, s) + c + el.value.slice(e2);
        el.setSelectionRange(s + c.length, s + c.length);
      }
      el.focus();
      el.dispatchEvent(new Event("input"));
    };
  });
}

function mostrarTeclado(on) {
  if (!KB_FILAS.length) on = false;
  const k = document.getElementById("teclado");
  if (on && !k.innerHTML) renderTeclado();
  k.style.display = on ? "" : "none";
  document.body.classList.toggle("kbon", on);
}

function tieneEj(it) {
  return S && S.ejercicios && S.ejercicios.indexOf(it.id) >= 0;
}

function renderRuta() {
  const items = cursoItems();
  const sig = siguienteItem();
  const hechos = items.filter(itemCompleto).length;
  document.getElementById("cursoProg").textContent = items.length ? hechos + " de " + items.length + " · " + Math.round(hechos / items.length * 100) + "%" : "sin lecciones todavía";
  document.getElementById("cursoBar").style.width = (items.length ? hechos / items.length * 100 : 0) + "%";
  const nodos = CURSO.map((m, mi) => {
    const its = items.filter(i => i.mi === mi);
    const h = its.filter(itemCompleto).length;
    const estado = h === its.length ? "hecho" : (sig && sig.mi === mi ? "actual" : (h > 0 ? "actual" : "pend"));
    return '<div class="nodo ' + estado + '" title="' + esc(m.mod) + '"><div class="nt">' + (mi + 1) + ". " + esc(m.corto) + '</div><div class="pill">' + h + " de " + its.length + "</div></div>";
  });
  if (EXAMEN) nodos.push('<div class="nodo meta"><div class="nt">' + esc(EXAMEN_NOMBRE) + '</div><div class="pill">' + esc(fechaCorta(EXAMEN)) + '</div></div>');
  document.getElementById("ruta").innerHTML = nodos.join("");
}

function renderInicioKpis(c, today) {
  const items = cursoItems();
  const cps = items.filter(i => i.cp);
  const cpOk = cps.filter(i => estadoItem(i).k === "aprobado").length;
  const rec = (S.curso_recientes || []).filter(r => r.total);
  const media = rec.length ? Math.round(rec.reduce((a, r) => a + r.score / r.total, 0) / rec.length * 100) : null;
  const n = diasEntre(S.hoy, EXAMEN);
  const st = (k, v) => "<div><span>" + k + "</span><b>" + v + "</b></div>";
  document.getElementById("kpisInicio").innerHTML =
    st("Checkpoints", cpOk + " de " + cps.length) +
    st("Precisión reciente", media === null ? "sin datos" : media + "%") +
    st("Días esta semana", c.activos + " de " + c.meta) +
    (EXAMEN ? st(EXAMEN_NOMBRE, n > 0 ? "en " + n + " días" : n === 0 ? "hoy" : "hecho") : st("Lecciones", cursoItems().filter(itemCompleto).length + " de " + cursoItems().length));
}

function renderRecientes() {
  const todos = cursoItems().concat(EXTRAS);
  const rec = S.curso_recientes || [];
  const box = document.getElementById("recientes");
  if (!rec.length) { box.innerHTML = '<div class="pill">Sin resultados todavía.</div>'; return; }
  box.innerHTML = rec.map(r => {
    const it = todos.find(x => x.id === r.item) || { t: r.item };
    const p = r.score / r.total;
    const col = p >= 0.8 ? "var(--ok)" : p >= 0.7 ? "var(--warn)" : "#d14b4b";
    return '<div class="rec"><div class="rt"><span>' + esc(it.t) + '</span><span class="pill">' + esc(shortDay(r.day)) + " · <b style=\"color:" + col + '">' + r.score + "/" + r.total + "</b></span></div>" +
      '<div class="bar" style="margin-top:5px; height:5px"><div style="width:' + (p * 100) + "%;background:" + col + '"></div></div></div>';
  }).join("");
}

function renderCursoHoy() {
  renderRuta();
  renderRecientes();
  const it = siguienteItem();
  const doc = document.getElementById("temaDoc");
  const btn = document.getElementById("rutinaAbrir");
  const crono = document.getElementById("temaCrono");
  const pr = document.getElementById("temaPracticar");
  if (!it) {
    const vacio = !cursoItems().length;
    document.getElementById("temaDia").textContent = vacio ? "Tu IA lo arma con PROMPT_INICIAL.md" : "Curso terminado";
    document.getElementById("rutinaTema").textContent = vacio ? "Aún no hay lecciones" : "Curso completo";
    doc.innerHTML = "";
    btn.style.visibility = crono.style.visibility = pr.style.visibility = "hidden";
    document.getElementById("rutinaMat").textContent = "";
    return;
  }
  const est = estadoItem(it);
  const m = matDe(it);
  document.getElementById("temaDia").textContent = it.mod + " · " + (it.cp ? "checkpoint de " + it.total + " preguntas" : it.total + " ejercicios");
  document.getElementById("rutinaTema").textContent = it.t;
  const detalle = it.cp ? "Examen de " + it.total + " preguntas · apruebas con " + Math.ceil(it.total * APRUEBA) : it.total + " ejercicios con corrección";
  if (m || tieneEj(it)) {
    doc.innerHTML = '<div class="doc"><div class="ic">' + (it.cp ? "EX" : "PDF") + '</div><div><div class="nm">' + esc(it.t) + '</div><div class="ds">' + esc(detalle) + "</div></div></div>";
  } else {
    doc.innerHTML = '<div class="doc"><div class="ic">PDF</div><div><div class="nm">En preparación</div><div class="ds">Pídele a tu IA que prepare esta lección (ejercicios/' + esc(it.id) + '.json y su PDF).</div></div></div>';
  }
  btn.style.visibility = m ? "" : "hidden";
  btn.onclick = () => { abrirMaterial(m); renderMateriales(MAT_LISTA); showTab("estudiar"); };
  pr.style.visibility = tieneEj(it) ? "" : "hidden";
  pr.onclick = () => abrirPractica(it.id);
  const corriendo = S.cronometros && S.cronometros.gramatica;
  crono.style.visibility = corriendo ? "hidden" : "";
  crono.onclick = async () => {
    const body = { area: "gramatica", note: it.t };
    if (m) { body.ref = m.name; body.note = m.title; }
    try { await api("/api/timer/start", body); load(); } catch (e) { say("timerMsg", e.message, "err"); }
  };
  let txt = "";
  if (est.k === "repetir") txt = "Último intento: " + nota(est.e) + ". Para avanzar necesitas " + (it.cp ? "80%." : "70%.");
  if (est.k === "sinnota") txt = "Hecho en papel, sin nota.";
  if (corriendo) txt = "Cronómetro en marcha.";
  document.getElementById("rutinaMat").textContent = txt;
}

function filaItem(it, sig) {
  const est = estadoItem(it);
  const m = matDe(it);
  const ic = { pendiente: "○", hecho: "✓", aprobado: "✓", repetir: "↻", sinnota: "•" }[est.k];
  const color = { pendiente: "var(--muted)", hecho: "var(--ok)", aprobado: "var(--ok)", repetir: "var(--warn)", sinnota: "var(--warn)" }[est.k];
  let meta = it.cp ? "checkpoint · " + it.total + " preguntas" : it.total + " ejercicios";
  if (est.e) {
    meta += " · " + (est.e.best ? "mejor " + nota(est.e) : "sin nota") + (est.e.intentos > 1 ? " · " + est.e.intentos + " intentos" : "");
  }
  const abierto = CURSO_ABIERTO === it.id;
  return '<div class="citem' + (sig ? " sig" : "") + (it.cp ? " cp" : "") + '">' +
    '<div class="cic" style="color:' + color + '">' + ic + "</div>" +
    '<div class="ctx"><div class="ct">' + esc(it.t) + '</div><div class="pill">' + esc(meta) + "</div>" +
    (abierto ? '<div class="row" style="margin-top:8px"><span class="pill">Aciertos</span><input type="number" min="0" max="' + it.total + '" data-sc="' + it.id + '" style="width:80px"><span class="pill">de</span><input type="number" min="1" max="500" value="' + it.total + '" data-tt="' + it.id + '" style="width:80px">' +
      '<button class="small" data-guardar="' + it.id + '">Guardar</button><button class="ghost small" data-sinnota="' + it.id + '">Sin nota</button><button class="ghost small" data-cerrar="1">Cancelar</button></div>' : "") +
    '<div class="intlist" id="int-' + it.id + '"></div>' +
    "</div>" +
    '<div class="cact">' +
    (tieneEj(it) ? '<button class="small' + (sig ? "" : " ghost") + '" data-practicar="' + it.id + '">' + (est.e ? "Repetir" : "Practicar") + "</button>" : "") +
    (m ? '<button class="ghost small" data-abrir="' + it.id + '">Teoría</button>' : (tieneEj(it) ? "" : '<span class="pill">pendiente</span>')) +
    (est.e && est.e.web ? '<button class="ghost small" data-intentos="' + it.id + '">Intentos</button>' : "") +
    (abierto || tieneEj(it) || (!m && !est.e) ? "" : '<button class="ghost small" data-reg="' + it.id + '">' + (est.e ? "Nuevo intento" : "Registrar") + "</button>") +
    (est.e ? '<button class="ghost small" data-borrar="' + it.id + '" title="Borrar sus notas">Borrar</button>' : "") +
    "</div></div>";
}

function renderCurso() {
  if (!S) return;
  const todos = cursoItems().concat(EXTRAS);
  const sig = siguienteItem();
  const items = cursoItems();
  const hechos = items.filter(itemCompleto).length;
  const cps = items.filter(i => i.cp);
  const cpOk = cps.filter(i => estadoItem(i).k === "aprobado").length;
  document.getElementById("cursoResumen").textContent = hechos + " de " + items.length + " hechos · " + cpOk + " de " + cps.length + " checkpoints · una lección se aprueba con 70% y un checkpoint con 80%";
  let html = "";
  CURSO.forEach(m => {
    const its = cursoItems().filter(i => i.mod === m.mod);
    const h = its.filter(itemCompleto).length;
    html += '<div class="card cmod"><h2>' + esc(m.mod) + '<span class="pill">' + h + " de " + its.length + "</span></h2>" +
      its.map(it => filaItem(it, sig && sig.id === it.id)).join("") + "</div>";
  });
  if (EXTRAS.length) html += '<div class="card cmod"><h2>' + esc(PLAN.extras_titulo || "Extras") + '<span class="pill">opcional</span></h2>' + EXTRAS.map(it => filaItem(it, false)).join("") + "</div>";
  const box = document.getElementById("cursoLista");
  box.innerHTML = html;
  box.querySelectorAll("[data-abrir]").forEach(b => b.onclick = () => {
    const it = todos.find(x => x.id === b.dataset.abrir);
    abrirMaterial(matDe(it)); renderMateriales(MAT_LISTA); showTab("estudiar");
  });
  box.querySelectorAll("[data-reg]").forEach(b => b.onclick = () => { CURSO_ABIERTO = b.dataset.reg; renderCurso(); });
  box.querySelectorAll("[data-practicar]").forEach(b => b.onclick = () => abrirPractica(b.dataset.practicar));
  box.querySelectorAll("[data-intentos]").forEach(b => b.onclick = async () => {
    const id = b.dataset.intentos;
    const cont = document.getElementById("int-" + id);
    if (cont.innerHTML) { cont.innerHTML = ""; return; }
    const lista = await api("/api/curso/intentos/" + id);
    cont.innerHTML = lista.map((x, i) => '<div class="row" style="margin-top:6px"><span class="pill">' + esc(fullDay(x.day)) + " · " + (x.total ? x.score + " / " + x.total : "sin nota") + "</span>" +
      (x.respuestas ? '<button class="ghost small" data-ver="' + i + '">Ver respuestas</button>' : '<span class="pill">(en papel)</span>') + "</div>").join("");
    cont.querySelectorAll("[data-ver]").forEach(v => v.onclick = () => abrirPractica(id, lista[Number(v.dataset.ver)]));
  });
  box.querySelectorAll("[data-cerrar]").forEach(b => b.onclick = () => { CURSO_ABIERTO = ""; renderCurso(); });
  box.querySelectorAll("[data-guardar]").forEach(b => b.onclick = async () => {
    const id = b.dataset.guardar;
    const sc = box.querySelector('[data-sc="' + id + '"]').value;
    const tt = box.querySelector('[data-tt="' + id + '"]').value;
    if (sc === "") { say("cursoMsg", "Escribe cuántos aciertos tuviste, o pulsa Sin nota.", "err"); return; }
    try { await api("/api/curso/marcar", { item: id, score: Number(sc), total: Number(tt) }); CURSO_ABIERTO = ""; say("cursoMsg", "Nota guardada.", "ok"); load(); }
    catch (e) { say("cursoMsg", e.message, "err"); }
  });
  box.querySelectorAll("[data-sinnota]").forEach(b => b.onclick = async () => {
    try { await api("/api/curso/marcar", { item: b.dataset.sinnota }); CURSO_ABIERTO = ""; load(); }
    catch (e) { say("cursoMsg", e.message, "err"); }
  });
  box.querySelectorAll("[data-borrar]").forEach(b => b.onclick = async () => {
    if (b.dataset.ok !== "1") { b.dataset.ok = "1"; b.textContent = "¿Seguro?"; return; }
    try { await api("/api/curso/borrar", { item: b.dataset.borrar }); load(); }
    catch (e) { say("cursoMsg", e.message, "err"); }
  });
  const inp = box.querySelector("[data-sc]");
  if (inp && document.activeElement.tagName !== "INPUT") inp.focus();
}

function esc(t) {
  return String(t == null ? "" : t).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}
function fmt(m) {
  const t = Math.round(m);
  const h = Math.floor(t / 60);
  const r = t % 60;
  return h > 0 ? h + " h " + r + " min" : r + " min";
}
function clock(sec) {
  sec = Math.max(0, Math.floor(sec));
  const h = Math.floor(sec / 3600);
  const m = Math.floor((sec % 3600) / 60);
  const s = sec % 60;
  const p = n => String(n).padStart(2, "0");
  return p(h) + ":" + p(m) + ":" + p(s);
}
function shortDay(iso) {
  const d = new Date(iso + "T12:00:00");
  return d.toLocaleDateString("es", { weekday: "short", day: "numeric" });
}
async function api(path, body) {
  const opt = body === undefined ? {} : { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) };
  const r = await fetch(path, opt);
  const j = await r.json();
  if (!r.ok) throw new Error(j.error || "Error");
  return j;
}
function say(id, text, kind) {
  const el = document.getElementById(id);
  el.textContent = text;
  el.className = "msg " + (kind || "");
}

function render() {
  const today = S.dias[S.dias.length - 1];
  renderUpdate();
  document.getElementById("sub").textContent = cap(new Date(S.hoy + "T12:00:00").toLocaleDateString("es", { weekday: "long", day: "numeric", month: "long" }));
  document.getElementById("hoyTotal").textContent = fmt(today.total);
  document.getElementById("hoyPct").textContent = today.total >= S.minimo ? "cuenta como día activo" : "faltan " + fmt(S.minimo - today.total) + " para que cuente";
  document.getElementById("hoyMeta").textContent = "cuenta desde " + fmt(S.minimo);
  const c = constancia();
  document.getElementById("racha").textContent = c.activos + " / " + c.meta;
  document.getElementById("rachaSem").textContent = c.racha;
  document.getElementById("constInfo").textContent = c.racha + (c.racha === 1 ? " semana cumplida" : " semanas cumplidas");
  renderInicioKpis(c, today);
  const ma = document.getElementById("minIn");
  if (document.activeElement !== ma) ma.value = S.minimo;
  const ds = document.getElementById("diasIn");
  if (document.activeElement !== ds) ds.value = S.dias_semana_meta;

  document.getElementById("ankiInfo").textContent = S.ultimo_sync
    ? "Se sincroniza solo cada 5 minutos. Última vez: " + new Date(S.ultimo_sync).toLocaleString("es")
    : "Se sincroniza solo. Aún no se ha podido leer Anki.";
  const am = document.getElementById("ankiMsg");
  if (S.anki_error) {
    say("ankiMsg", S.anki_error, "err");
  } else if (am.className.indexOf("err") !== -1) {
    say("ankiMsg", "", "");
  }
  const f = document.getElementById("deckFiltro");
  if (document.activeElement !== f) f.value = S.filtro;
  const mi = document.getElementById("metaIn");
  if (document.activeElement !== mi) mi.value = S.meta;

  renderAnaliticas();
  renderHistorial();
  renderRutina();
  renderTimers();
}

function cap(t) {
  return t.charAt(0).toUpperCase() + t.slice(1);
}

let RANGO = 14;

function serie() {
  const s = S.serie || S.dias;
  return s.slice(-RANGO);
}

function renderAnaliticas() {
  const dias = serie();
  const desde = S.inicio || "";
  const validos = dias.filter(d => d.day >= desde);
  const total = dias.reduce((a, d) => a + d.total, 0);
  const activos = dias.filter(d => d.total > 0).length;
  const cumplidos = dias.filter(d => d.total >= S.meta).length;
  const tarjetas = dias.reduce((a, d) => a + d.reviewed, 0);
  const base = Math.max(1, validos.length);
  const kpi = (k, v, d) => '<div class="kpi"><div class="k">' + k + '</div><div class="v">' + v + '</div><div class="d">' + d + "</div></div>";
  document.getElementById("kpis").innerHTML =
    kpi("Tiempo total", fmt(total), "en los últimos " + RANGO + " días") +
    kpi("Promedio diario", fmt(total / base), validos.length < dias.length ? "desde que empezaste" : "por día") +
    kpi("Meta cumplida", cumplidos + " / " + base, "días con " + fmt(S.meta) + " o más") +
    kpi("Días activos", activos + " / " + base, "con algo de estudio") +
    kpi("Tarjetas de Anki", tarjetas.toLocaleString("es"), "repasadas en el período");

  const max = Math.max(S.meta, ...dias.map(d => d.total), 1);
  const H = 170;
  const cada = dias.length > 30 ? 7 : (dias.length > 14 ? 3 : 1);
  document.getElementById("chartInfo").textContent = "máximo " + fmt(Math.max(...dias.map(d => d.total), 0));
  document.getElementById("chart").innerHTML = '<div class="metaline" style="bottom:' + (18 + S.meta / max * H) + 'px"></div>' + dias.map((d, i) => {
    const parts = ["anki", "contenido", "gramatica", "otros"].map(k =>
      '<div style="height:' + (d[k] / max * H) + 'px;background:' + COLORS[k] + '"></div>').join("");
    const lbl = (dias.length - 1 - i) % cada === 0 ? shortDay(d.day) : "";
    const tip = fullDay(d.day) + ": " + fmt(d.total) + " (Anki " + fmt(d.anki) + ", " + AREAS.contenido.toLowerCase() + " " + fmt(d.contenido) + ", " + AREAS.gramatica.toLowerCase() + " " + fmt(d.gramatica) + ", " + AREAS.otros.toLowerCase() + " " + fmt(d.otros) + ")";
    return '<div class="col" title="' + esc(tip) + '"><div class="stk">' + parts + '</div><div class="lbl">' + esc(lbl) + "</div></div>";
  }).join("");

  const areas = ["anki", "contenido", "gramatica", "otros"];
  const suma = {};
  areas.forEach(k => { suma[k] = dias.reduce((a, d) => a + d[k], 0); });
  const metas = { anki: 0, contenido: 0, gramatica: 0, otros: 0 };
  RUTINA.forEach(r => { metas[r.k] = r.meta || 0; });
  document.getElementById("dist").innerHTML = areas.map(k => {
    const p = total > 0 ? suma[k] / total * 100 : 0;
    const prom = suma[k] / base;
    return '<div class="it"><div class="t"><span><span class="dot" style="background:' + COLORS[k] + '"></span>' + AREA_NOMBRE[k] +
      '</span><span class="pill">' + fmt(suma[k]) + " · " + Math.round(p) + "% · " + fmt(prom) + " al día (meta " + metas[k] + ")</span></div>" +
      '<div class="bar"><div style="width:' + p + "%;background:" + COLORS[k] + '"></div></div></div>';
  }).join("");

  const todos = (S.serie || S.dias).slice(-91);
  const primero = new Date(todos[0].day + "T12:00:00");
  const pad = (primero.getDay() + 6) % 7;
  let cells = "";
  for (let i = 0; i < pad; i++) cells += '<div style="visibility:hidden"></div>';
  todos.forEach(d => {
    let bg = "var(--line)";
    if (d.total >= S.meta) bg = "#4cc17f";
    else if (d.total >= S.minimo) bg = "#4cc17f99";
    else if (d.total > 0) bg = "#4cc17f44";
    const borde = d.day === S.hoy ? ";outline:2px solid var(--accent);outline-offset:1px" : "";
    cells += '<div title="' + esc(fullDay(d.day) + ": " + fmt(d.total)) + '" style="background:' + bg + borde + '"></div>';
  });
  document.getElementById("heat").innerHTML = cells;
  document.getElementById("heatIni").innerHTML = cells;

  let rows = "<tr><th>Día</th><th>Anki</th><th>Tarjetas</th><th>Nuevas</th><th>Contenido</th><th>Gramática</th><th>Otros</th><th>Total</th></tr>";
  validos.slice().reverse().forEach(d => {
    rows += '<tr class="' + (d.day === S.hoy ? "today" : "") + '"><td>' + esc(shortDay(d.day)) + "</td><td>" + fmt(d.anki) + "</td><td>" + d.reviewed +
      "</td><td>" + d.new + "</td><td>" + fmt(d.contenido) + "</td><td>" + fmt(d.gramatica) + "</td><td>" + fmt(d.otros) + '</td><td><b>' + fmt(d.total) + "</b></td></tr>";
  });
  document.getElementById("tabla").innerHTML = rows;
}

document.querySelectorAll("#rango [data-r]").forEach(b => b.onclick = () => {
  RANGO = Number(b.dataset.r);
  document.querySelectorAll("#rango [data-r]").forEach(x => x.classList.toggle("on", x === b));
  if (S) renderAnaliticas();
});

const TAB_NOMBRE = { hoy: "Inicio", practica: "Práctica", curso: "Curso", estudiar: "Estudiar", analiticas: "Analíticas", historial: "Historial", ajustes: "Ajustes" };

function showTab(t) {
  if (!TAB_NOMBRE[t]) t = "hoy";
  document.querySelectorAll(".tab").forEach(s => s.classList.toggle("on", s.id === "tab-" + t));
  document.querySelectorAll(".nav").forEach(n => n.classList.toggle("on", n.dataset.tab === (t === "practica" ? "curso" : t)));
  if (t !== "practica") mostrarTeclado(false);
  document.getElementById("tabTitulo").textContent = TAB_NOMBRE[t];
  document.getElementById("sub").style.display = t === "hoy" ? "" : "none";
  if (t === "practica" && !PR) t = "curso";
  if (location.hash !== "#" + t) history.replaceState(null, "", "#" + t);
  window.scrollTo(0, 0);
}

document.querySelectorAll(".nav").forEach(n => n.onclick = () => showTab(n.dataset.tab));
showTab(location.hash.slice(1));

let MAT_ACTUAL = "";
let MAT_LISTA = [];

function matUrl(name) {
  return "/materiales/" + name.split("/").map(encodeURIComponent).join("/");
}

function matOpciones(lista) {
  const cats = {};
  lista.forEach(m => { (cats[m.cat] = cats[m.cat] || []).push(m); });
  return Object.keys(cats).sort().map(c =>
    '<optgroup label="' + esc(c) + '">' +
    cats[c].slice().sort((x, y) => x.title.localeCompare(y.title)).map(m => '<option value="' + esc(m.name) + '">' + esc(m.title) + "</option>").join("") +
    "</optgroup>").join("");
}

function renderMateriales(lista) {
  MAT_LISTA = lista;
  const selCat = document.getElementById("matCat");
  const catActual = selCat.value;
  const cats = Array.from(new Set(lista.map(m => m.cat))).sort();
  selCat.innerHTML = '<option value="">Todas las categorías (' + lista.length + ")</option>" +
    cats.map(c => '<option value="' + esc(c) + '">' + esc(c) + " (" + lista.filter(m => m.cat === c).length + ")</option>").join("");
  selCat.value = cats.indexOf(catActual) >= 0 ? catActual : "";
  const q = document.getElementById("matBuscar").value.trim().toLowerCase();
  const orden = document.getElementById("matOrden").value;
  let vis = lista.filter(m => (!selCat.value || m.cat === selCat.value) && (!q || (m.title + " " + m.cat).toLowerCase().indexOf(q) >= 0));
  vis = vis.slice().sort((x, y) => orden === "az" ? x.title.localeCompare(y.title) : y.mtime - x.mtime);
  const box = document.getElementById("matList");
  box.innerHTML = vis.length ? vis.map(m =>
    '<div data-mat="' + esc(m.name) + '" style="padding:10px 12px; cursor:pointer; border-bottom:1px solid var(--line);' +
    (m.name === MAT_ACTUAL ? " background:var(--accent-soft); box-shadow:inset 3px 0 0 var(--accent)" : "") + '"><div style="font-size:14px">' + esc(m.title) +
    '</div><div class="pill">' + esc(m.cat) + " · " + new Date(m.mtime * 1000).toLocaleDateString("es", { day: "numeric", month: "short" }) + "</div></div>").join("") :
    '<div style="padding:10px">Sin resultados.</div>';
  document.getElementById("matInfo").textContent = lista.length
    ? vis.length + " de " + lista.length
    : "No hay PDF en la carpeta materiales.";
  box.querySelectorAll("[data-mat]").forEach(b => b.onclick = () => {
    const m = lista.find(x => x.name === b.dataset.mat);
    abrirMaterial(m);
    renderMateriales(lista);
  });
}

['matBuscar', 'matCat', 'matOrden'].forEach(id => {
  const el = document.getElementById(id);
  el.oninput = el.onchange = () => renderMateriales(MAT_LISTA);
});

function abrirMaterial(m) {
  MAT_ACTUAL = m.name;
  const url = matUrl(m.name);
  document.getElementById("matFrame").src = url;
  document.getElementById("matAbrir").href = url;
  document.getElementById("matTitulo").textContent = m.title;
  document.getElementById("matVisor").style.display = "";
  document.getElementById("matVacio").style.display = "none";
}

async function loadMateriales() {
  try {
    renderMateriales(await api("/api/materiales"));
    refreshManualMat();
    if (S) renderRutina();
    if (S) renderTimers();
  } catch (e) {
    document.getElementById("matInfo").textContent = e.message;
  }
}

document.getElementById("matCerrar").onclick = () => {
  MAT_ACTUAL = "";
  document.getElementById("matFrame").src = "about:blank";
  document.getElementById("matVisor").style.display = "none";
  document.getElementById("matVacio").style.display = "";
  loadMateriales();
};

const FILTROS = { periodo: "todo", area: "todo", origen: "todos", q: "" };
const ORIGENES = { anki: "Anki", youtube: "YouTube", cronometro: "Cronómetro", manual: "Manual" };
const AREA_NOMBRE = { anki: "Anki", contenido: AREAS.contenido, gramatica: AREAS.gramatica, otros: AREAS.otros };
let HIST_SHOWN = 30;

function fullDay(iso) {
  const d = new Date(iso + "T12:00:00");
  return d.toLocaleDateString("es", { weekday: "long", day: "numeric", month: "long", year: "numeric" });
}

function fmtMin(m) {
  if (m > 0 && m < 1) return "menos de 1 min";
  return fmt(m);
}

function filasHistorial() {
  const filas = [];
  S.historial.forEach(h => {
    if (h.reviewed > 0 || h.anki_min > 0) {
      filas.push({ day: h.day, area: "anki", origen: "anki", minutos: h.anki_min, titulo: h.reviewed + " tarjetas repasadas, " + h.new + " nuevas", link: "", extra: "", id: null });
    }
    h.entradas.forEach(e => {
      let titulo = e.note || "";
      let extra = "";
      let link = "";
      if (e.source === "youtube") {
        const m = /^(.*) \((\d+)% visto\)$/.exec(titulo);
        if (m) {
          titulo = m[1];
          extra = m[2] + "% visto";
        }
        if (e.ref) link = "https://www.youtube.com/watch?v=" + encodeURIComponent(e.ref);
      } else {
        if (e.ref && /\.pdf$/i.test(e.ref)) link = matUrl(e.ref);
        if (!titulo) titulo = e.source === "cronometro" ? "Sesión con cronómetro" : "Sin nota";
      }
      filas.push({ day: h.day, area: e.area, origen: e.source, minutos: e.minutes, titulo: titulo, link: link, extra: extra, id: e.id });
    });
  });
  return filas;
}

function periodoDesde() {
  if (FILTROS.periodo === "todo") return "";
  const d = new Date(S.hoy + "T12:00:00");
  d.setDate(d.getDate() - (Number(FILTROS.periodo) - 1));
  return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
}

function renderHistorial() {
  if (!S) return;
  const desde = periodoDesde();
  const q = FILTROS.q.trim().toLowerCase();
  const filas = filasHistorial().filter(f => {
    if (FILTROS.area !== "todo" && f.area !== FILTROS.area) return false;
    if (FILTROS.origen !== "todos" && f.origen !== FILTROS.origen) return false;
    if (desde && f.day < desde) return false;
    if (q && (f.titulo + " " + AREA_NOMBRE[f.area] + " " + ORIGENES[f.origen]).toLowerCase().indexOf(q) === -1) return false;
    return true;
  });
  const grupos = [];
  const porArea = { anki: 0, contenido: 0, gramatica: 0, otros: 0 };
  let total = 0;
  filas.forEach(f => {
    let g = grupos[grupos.length - 1];
    if (!g || g.day !== f.day) {
      g = { day: f.day, filas: [], total: 0 };
      grupos.push(g);
    }
    g.filas.push(f);
    g.total += f.minutos;
    porArea[f.area] += f.minutos;
    total += f.minutos;
  });
  document.getElementById("hResumen").innerHTML =
    '<span class="pill"><b>' + filas.length + "</b> registros en <b>" + grupos.length + "</b> días, <b>" + fmt(total) + "</b> en total</span>" +
    Object.keys(porArea).filter(k => porArea[k] > 0).map(k =>
      '<span class="pill"><span class="dot" style="background:' + COLORS[k] + '"></span>' + esc(AREA_NOMBRE[k]) + " " + fmtMin(porArea[k]) + "</span>").join("");

  let h = '<colgroup><col style="width:150px"><col><col style="width:100px"><col style="width:110px"><col style="width:80px"></colgroup>' +
    '<tr><th>Área</th><th>Detalle</th><th>Origen</th><th class="act">Tiempo</th><th class="act"></th></tr>';
  if (!grupos.length) {
    h += '<tr><td colspan="5" style="padding:16px 6px">No hay registros con esos filtros.</td></tr>';
  }
  grupos.slice(0, HIST_SHOWN).forEach(g => {
    h += '<tr class="dayrow"><td colspan="3">' + esc(fullDay(g.day)) + '</td><td class="act">' + fmt(g.total) + "</td><td></td></tr>";
    g.filas.forEach(f => {
      const detalle = (f.link ? '<a href="' + esc(f.link) + '" target="_blank" rel="noopener">' + esc(f.titulo) + "</a>" : esc(f.titulo)) +
        (f.extra ? ' <span class="pill">' + esc(f.extra) + "</span>" : "");
      h += '<tr><td><span class="dot" style="background:' + COLORS[f.area] + '"></span>' + esc(AREA_NOMBRE[f.area]) + "</td><td>" + detalle +
        "</td><td>" + esc(ORIGENES[f.origen] || f.origen) + '</td><td class="act">' + fmtMin(f.minutos) + '</td><td class="act">' +
        (f.id ? '<button class="ghost small" data-del="' + f.id + '">Borrar</button>' : "") + "</td></tr>";
    });
  });
  document.getElementById("entradas").innerHTML = h;
  document.querySelectorAll("[data-del]").forEach(b => b.onclick = async () => {
    if (!confirm("¿Borrar este registro?")) return;
    await api("/api/delete", { id: Number(b.dataset.del) });
    load();
  });
  const shown = Math.min(HIST_SHOWN, grupos.length);
  document.getElementById("histInfo").textContent = "Mostrando " + shown + " de " + grupos.length + " días";
  document.getElementById("histMas").style.display = grupos.length > shown ? "" : "none";
}

function sincronizarFiltros() {
  document.querySelectorAll("[data-farea]").forEach(b => b.classList.toggle("on", b.dataset.farea === FILTROS.area));
  document.getElementById("fOrigen").value = FILTROS.origen;
  document.getElementById("fPeriodo").value = FILTROS.periodo;
  document.getElementById("fBuscar").value = FILTROS.q;
}

function cambiaFiltro() {
  HIST_SHOWN = 30;
  sincronizarFiltros();
  renderHistorial();
}

document.querySelectorAll("[data-farea]").forEach(b => b.onclick = () => {
  FILTROS.area = b.dataset.farea;
  cambiaFiltro();
});
document.getElementById("fOrigen").onchange = e => {
  FILTROS.origen = e.target.value;
  cambiaFiltro();
};
document.getElementById("fPeriodo").onchange = e => {
  FILTROS.periodo = e.target.value;
  cambiaFiltro();
};
document.getElementById("fBuscar").oninput = e => {
  FILTROS.q = e.target.value;
  HIST_SHOWN = 30;
  renderHistorial();
};
document.getElementById("fLimpiar").onclick = () => {
  FILTROS.periodo = "todo";
  FILTROS.area = "todo";
  FILTROS.origen = "todos";
  FILTROS.q = "";
  cambiaFiltro();
};

function renderRutina() {
  const today = S.dias[S.dias.length - 1];
  document.getElementById("rutina").innerHTML = RUTINA.map(r => {
    const hecho = today[r.k] || 0;
    const ok = r.meta && hecho >= r.meta;
    const pct = r.meta ? Math.min(100, hecho / r.meta * 100) : 0;
    return '<div class="arow"><span class="dotc" style="background:' + COLORS[r.k] + '"></span><span class="an">' + r.nombre + '</span>' +
      '<span class="ab">' + (r.meta ? '<span style="width:' + pct + "%;background:" + COLORS[r.k] + '"></span>' : "") + "</span>" +
      '<span class="av' + (ok ? " ok" : "") + '">' + Math.round(hecho) + (r.meta ? " / " + r.meta : "") + " min</span></div>";
  }).join("");
  renderExamen();
  renderCursoHoy();
  renderCurso();
}

let TIMERS_SIG = "";

function detalleTimer(t) {
  if (!t.note) return "";
  const txt = t.ref
    ? '<a href="' + matUrl(t.ref) + '" target="_blank" rel="noopener">' + esc(t.note) + "</a>"
    : esc(t.note);
  return '<div class="pill">' + txt + "</div>";
}

function controlesInicio(a) {
  if (a === "gramatica") {
    return '<select id="tMat"><option value="">¿Qué material?</option>' +
      matOpciones(MAT_LISTA) +
      '<option value="__otro">Otro (escribir)</option></select>' +
      '<input type="text" id="tMatOtro" placeholder="Nombre del material" style="display:none">';
  }
  if (a === "otros") {
    const base = PLAN.actividades_otros || [];
    const lista = base.concat((S.sugerencias_otros || []).filter(x => base.indexOf(x) === -1));
    return '<input type="text" id="tOtrosNota" list="tOtrosLista" placeholder="¿Qué vas a hacer?">' +
      '<datalist id="tOtrosLista">' + lista.map(x => '<option value="' + esc(x) + '"></option>').join("") + "</datalist>";
  }
  return "";
}

function renderTimers() {
  const sig = JSON.stringify([S.cronometros, MAT_LISTA.map(m => m.name), S.sugerencias_otros]);
  if (sig === TIMERS_SIG) {
    tick();
    return;
  }
  TIMERS_SIG = sig;
  const box = document.getElementById("timers");
  box.innerHTML = Object.keys(AREAS).filter(a => a !== "contenido").map(a => {
    const t = S.cronometros[a];
    if (t) {
      return '<div class="timer"><div>' + AREAS[a] + detalleTimer(t) + '</div><span class="ctl"><span class="clock" data-clock="' + t.started + '">00:00:00</span>' +
        '<button class="small" data-stop="' + a + '">Detener</button><button class="ghost small" data-cancel="' + a + '">Descartar</button></span></div>';
    }
    return '<div class="timer"><div>' + AREAS[a] + '</div><span class="ctl">' + controlesInicio(a) + '<button class="small" data-start="' + a + '">Iniciar</button></span></div>';
  }).join("");
  const selMat = document.getElementById("tMat");
  if (selMat) {
    selMat.onchange = () => {
      document.getElementById("tMatOtro").style.display = selMat.value === "__otro" ? "" : "none";
    };
  }
  box.querySelectorAll("[data-start]").forEach(b => b.onclick = async () => {
    const area = b.dataset.start;
    const body = { area: area };
    if (area === "gramatica") {
      const sel = document.getElementById("tMat").value;
      if (sel === "__otro") {
        body.note = document.getElementById("tMatOtro").value;
      } else if (sel) {
        const m = MAT_LISTA.find(x => x.name === sel);
        body.ref = sel;
        body.note = m ? m.title : "";
      }
    } else if (area === "otros") {
      body.note = document.getElementById("tOtrosNota").value;
    }
    try { await api("/api/timer/start", body); load(); } catch (e) { say("timerMsg", e.message, "err"); }
  });
  box.querySelectorAll("[data-cancel]").forEach(b => b.onclick = async () => {
    if (!confirm("¿Descartar este cronómetro sin guardar el tiempo?")) return;
    await api("/api/timer/cancel", { area: b.dataset.cancel });
    load();
  });
  box.querySelectorAll("[data-stop]").forEach(b => b.onclick = async () => {
    const area = b.dataset.stop;
    const elapsed = (Date.now() / 1000 - S.cronometros[area].started) / 60;
    const body = { area: area };
    if (elapsed > 120) {
      const v = prompt("Este cronómetro lleva " + Math.round(elapsed) + " minutos corriendo. Si lo dejaste encendido, escribe los minutos reales (máximo " + Math.round(elapsed) + ").", String(Math.round(elapsed)));
      if (v === null) return;
      const n = parseFloat(v.replace(",", "."));
      if (!(n >= 0)) return;
      body.minutes = n;
    }
    try {
      const r = await api("/api/timer/stop", body);
      say("timerMsg", "Guardados " + r.minutos + " min en " + AREAS[area], "ok");
      load();
    } catch (e) { say("timerMsg", e.message, "err"); }
  });
  tick();
}

function refreshManualMat() {
  const sel = document.getElementById("mMat");
  const actual = sel.value;
  sel.innerHTML = '<option value="">Material (opcional)</option>' +
    matOpciones(MAT_LISTA);
  sel.value = actual;
  document.getElementById("mMatRow").style.display = document.getElementById("mArea").value === "gramatica" ? "" : "none";
}

function tick() {
  document.querySelectorAll("[data-clock]").forEach(el => {
    el.textContent = clock(Date.now() / 1000 - Number(el.dataset.clock));
  });
}

async function load() {
  S = await api("/api/summary");
  render();
}

document.getElementById("histMas").onclick = () => {
  HIST_SHOWN += 30;
  renderHistorial();
};
document.getElementById("ytBtn").onclick = async () => {
  const btn = document.getElementById("ytBtn");
  const url = document.getElementById("ytUrl").value.trim();
  if (!url) return;
  btn.disabled = true;
  say("ytMsg", "Leyendo el video...", "");
  try {
    const r = await api("/api/video", { url: url, pct: Number(document.getElementById("ytPct").value) });
    say("ytMsg", "Sumados " + r.minutos + " min: " + r.titulo, "ok");
    document.getElementById("ytUrl").value = "";
    load();
  } catch (e) { say("ytMsg", e.message, "err"); }
  btn.disabled = false;
};
document.getElementById("ankiBtn").onclick = async () => {
  const btn = document.getElementById("ankiBtn");
  btn.disabled = true;
  say("ankiMsg", "Leyendo Anki...", "");
  try {
    const r = await api("/api/anki/sync", {});
    say("ankiMsg", "Listo: " + r.dias + " días leídos", "ok");
    load();
  } catch (e) { say("ankiMsg", e.message, "err"); }
  btn.disabled = false;
};
document.getElementById("deckBtn").onclick = async () => {
  try {
    await api("/api/config", { anki_deck_filtro: document.getElementById("deckFiltro").value });
    say("ankiMsg", "Filtro guardado. Sincroniza de nuevo para aplicarlo.", "ok");
  } catch (e) { say("ankiMsg", e.message, "err"); }
};
document.getElementById("mArea").onchange = refreshManualMat;
document.getElementById("mBtn").onclick = async () => {
  try {
    await api("/api/manual", {
      area: document.getElementById("mArea").value,
      minutes: Number(document.getElementById("mMin").value),
      note: document.getElementById("mNote").value,
      ref: document.getElementById("mArea").value === "gramatica" ? document.getElementById("mMat").value : ""
    });
    document.getElementById("mMat").value = "";
    document.getElementById("mMin").value = "";
    document.getElementById("mNote").value = "";
    say("mMsg", "Agregado", "ok");
    load();
  } catch (e) { say("mMsg", e.message, "err"); }
};
document.getElementById("metaBtn").onclick = async () => {
  try {
    await api("/api/config", {
      meta_diaria_min: Number(document.getElementById("metaIn").value),
      minimo_dia_min: Number(document.getElementById("minIn").value),
      dias_semana_meta: Number(document.getElementById("diasIn").value)
    });
    say("metaMsg", "Guardado.", "ok");
    load();
  } catch (e) { say("metaMsg", e.message, "err"); }
};

load();
loadMateriales();
setInterval(tick, 1000);
setInterval(load, 60000);

let APP_VERSION = null;
async function revisarVersion() {
  try {
    const r = await fetch("/api/version", { cache: "no-store" });
    const v = (await r.json()).v;
    if (APP_VERSION === null) { APP_VERSION = v; return; }
    if (v === APP_VERSION) return;
    APP_VERSION = v;
    const enPractica = document.getElementById("tab-practica").classList.contains("on") && PR && PR.corregido && !PR.guardado && !PR.lectura;
    if (enPractica) {
      const b = document.getElementById("avisoVersion");
      b.style.display = "";
      return;
    }
    location.reload();
  } catch (e) {}
}
revisarVersion();
setInterval(revisarVersion, 4000);

let UPDATE_OCULTO = "";
try { UPDATE_OCULTO = localStorage.getItem("updateOculto") || ""; } catch (e) {}
function renderUpdate() {
  const box = document.getElementById("avisoUpdate");
  const u = S && S.actualizacion;
  if (!u || !u.disponible || UPDATE_OCULTO === u.version) { if (!box.dataset.busy) box.style.display = "none"; return; }
  if (box.dataset.busy) return;
  box.style.display = "";
  box.innerHTML = '<h2 style="margin-top:0">Hay una versión nueva de Liubliu</h2>' +
    (u.notas ? '<div style="line-height:1.5; margin-bottom:8px">' + esc(u.notas) + "</div>" : "") +
    '<div class="pill" style="margin-bottom:10px">Tu plan, tus ejercicios, tus materiales y tu historial no se tocan.</div>' +
    (u.git ? '<div class="pill">Esta carpeta usa git: actualiza con <b>git pull</b>.</div>'
      : '<div class="row"><button id="updBtn">Actualizar</button><button class="ghost small" id="updLuego">Ahora no</button><span class="msg" id="updMsg"></span></div>');
  const luego = document.getElementById("updLuego");
  if (luego) luego.onclick = () => { UPDATE_OCULTO = u.version; try { localStorage.setItem("updateOculto", u.version); } catch (e) {} box.style.display = "none"; };
  const btn = document.getElementById("updBtn");
  if (btn) btn.onclick = async () => {
    box.dataset.busy = "1";
    btn.disabled = true;
    say("updMsg", "Descargando...", "");
    try {
      const r = await api("/api/actualizar", {});
      say("updMsg", "Listo (" + r.archivos + " archivos). Recargando...", "ok");
      setTimeout(() => location.reload(), 6000);
    } catch (e) { delete box.dataset.busy; btn.disabled = false; say("updMsg", e.message, "err"); }
  };
}
document.getElementById("avisoRecargar").onclick = () => location.reload();
</script>
</body>
</html>
'''


def list_materials():
    os.makedirs(MATERIALS_DIR, exist_ok=True)
    items = []
    for dirpath, dirnames, filenames in os.walk(MATERIALS_DIR):
        dirnames[:] = sorted(d for d in dirnames if not d.startswith("."))
        for fname in filenames:
            if not fname.lower().endswith(MATERIAL_EXT):
                continue
            full = os.path.join(dirpath, fname)
            rel = os.path.relpath(full, MATERIALS_DIR).replace(os.sep, "/")
            folder = os.path.dirname(rel)
            st = os.stat(full)
            items.append(
                {
                    "name": rel,
                    "title": material_title(fname),
                    "cat": folder or "General",
                    "mtime": st.st_mtime,
                    "size": st.st_size,
                }
            )
    nested = set(i["title"] for i in items if i["cat"] != "General")
    items = [i for i in items if i["cat"] != "General" or i["title"] not in nested]
    items.sort(key=lambda x: x["mtime"], reverse=True)
    return items


def read_material(name):
    full = safe_material_path(name)
    if not os.path.isfile(full):
        raise FileNotFoundError(name)
    with open(full, "rb") as f:
        return f.read()


def backup_db():
    try:
        folder = os.path.join(BASE, "respaldos")
        os.makedirs(folder, exist_ok=True)
        target = os.path.join(folder, os.path.splitext(os.path.basename(DB_PATH))[0] + "_%s.db" % study_today().isoformat())
        if os.path.exists(DB_PATH) and not os.path.exists(target):
            shutil.copy2(DB_PATH, target)
        files = sorted(f for f in os.listdir(folder) if f.startswith(os.path.splitext(os.path.basename(DB_PATH))[0] + "_") and f.endswith(".db"))
        for old in files[:-30]:
            os.remove(os.path.join(folder, old))
    except OSError:
        pass


def watch_app(server, state):
    last = os.path.getmtime(APP_FILE)
    while True:
        time.sleep(2)
        try:
            now = os.path.getmtime(APP_FILE)
        except OSError:
            continue
        if now == last:
            continue
        time.sleep(1.5)
        try:
            if os.path.getmtime(APP_FILE) != now:
                continue
            tmp = os.path.join(tempfile.gettempdir(), "tracker_check.pyc")
            py_compile.compile(APP_FILE, cfile=tmp, doraise=True)
        except (py_compile.PyCompileError, OSError) as exc:
            print("La nueva versión tiene un error, sigo con la anterior: " + str(exc))
            last = now
            continue
        print("Nueva versión detectada. Reiniciando...")
        state["restart"] = True
        server.shutdown()
        return


def main(reload=False):
    init_db()
    migrate_config()
    backup_db()
    os.makedirs(MATERIALS_DIR, exist_ok=True)
    threading.Thread(target=update_loop, daemon=True).start()
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    url = "http://127.0.0.1:%d" % PORT
    state = {"restart": False}
    threading.Thread(target=watch_app, args=(server, state), daemon=True).start()
    if reload:
        print("Rastreador actualizado y en marcha en " + url)
    else:
        print("Liubliu (люблю) en " + url)
        print("Se actualiza solo cuando hay cambios. Para cerrarlo, cierra esta ventana.")
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    if state["restart"]:
        sys.exit(RESTART_CODE)


DEPS_MARKER = os.path.join(BASE, ".deps_actualizadas")
UPDATE_EVERY_DAYS = 7


def pip_install(packages, quiet=True, wait=True):
    base = [sys.executable, "-m", "pip", "install", "--upgrade", "--disable-pip-version-check"]
    if quiet:
        base.append("-q")
    attempts = [base + packages, base + ["--user", "--break-system-packages"] + packages]
    if not wait:
        try:
            subprocess.Popen(attempts[0], cwd=BASE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except OSError:
            pass
        return True
    for cmd in attempts:
        try:
            if subprocess.call(cmd, cwd=BASE) == 0:
                return True
        except OSError:
            pass
    return False


def has_pip():
    try:
        return subprocess.call([sys.executable, "-m", "pip", "--version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) == 0
    except OSError:
        return False


def touch_marker():
    try:
        with open(DEPS_MARKER, "w", encoding="utf-8") as f:
            f.write(datetime.now().isoformat(timespec="seconds"))
    except OSError:
        pass


def ensure_dependencies():
    if sys.version_info < (3, 9):
        print("Liubliu necesita Python 3.9 o más nuevo. Tienes " + sys.version.split()[0] + ".")
    try:
        import yt_dlp  # noqa: F401
        installed = True
    except ImportError:
        installed = False
    if installed:
        try:
            age_days = (time.time() - os.path.getmtime(DEPS_MARKER)) / 86400
        except OSError:
            age_days = None
        if age_days is None or age_days >= UPDATE_EVERY_DAYS:
            pip_install(["yt-dlp"], wait=False)
            touch_marker()
        return
    print("Primera vez: instalando yt-dlp (sirve para leer los videos de YouTube)...")
    if not has_pip():
        try:
            subprocess.call([sys.executable, "-m", "ensurepip", "--upgrade"], cwd=BASE)
        except OSError:
            pass
    if pip_install(["yt-dlp"], quiet=False):
        touch_marker()
        print("Listo.")
    else:
        print("No pude instalar yt-dlp. Liubliu funciona igual, pero sin leer la duración de los videos.")
        print("Para instalarlo a mano: " + os.path.basename(sys.executable) + " -m pip install yt-dlp")


def supervise():
    try:
        ensure_dependencies()
    except Exception as exc:
        print("No pude revisar las dependencias: " + str(exc))
    first = True
    while True:
        args = [sys.executable, APP_FILE, "--worker"] + ([] if first else ["--reload"])
        proc = subprocess.Popen(args, cwd=BASE)
        try:
            code = proc.wait()
        except KeyboardInterrupt:
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
            return
        if code != RESTART_CODE:
            return
        first = False
        time.sleep(0.5)


if __name__ == "__main__":
    if "--worker" in sys.argv:
        main(reload="--reload" in sys.argv)
    else:
        supervise()
