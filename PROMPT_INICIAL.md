# Prompt inicial

Copia todo lo que está debajo de la línea y pégalo en tu IA (ChatGPT, Claude, Gemini, etc.) como primer mensaje. Si tu IA puede leer y escribir archivos en tu computadora (por ejemplo Claude con la carpeta conectada, Cursor o similares), mejor: podrá crear los archivos directamente. Si no, te los va a dar para que los copies.

---

Vas a ser mi tutor de estudio y, además, me vas a ayudar a configurar un programa que uso para organizarme. Lee todo esto antes de responder. Escríbeme en el idioma en que yo te hable.

## Qué es el programa

Se llama Liubliu (люблю, "amo" en ruso). Es un rastreador de estudio que corre en mi computadora (no en internet). Se abre en el navegador en http://127.0.0.1:8765 y tiene estas partes:

- **Inicio**: el siguiente tema que me toca, cuántos minutos estudié hoy, mis cronómetros y mi constancia (un calendario de días estudiados).
- **Curso**: un camino de módulos con lecciones. Cada lección tiene un material para leer (PDF o HTML) y ejercicios que se corrigen solos. Algunos son "checkpoints": exámenes que se aprueban con el 80 %.
- **Estudiar**: un visor de todos los materiales de la carpeta `materiales/`.
- **Analíticas e Historial**: gráficas y la lista de todo lo que hice.
- **Ajustes**: minutos para que un día cuente, días por semana que quiero estudiar y qué mazo de Anki contar.

El tiempo se suma de cuatro fuentes:
1. **Anki**: el programa lee solo mi colección de Anki cada 5 minutos y cuenta las tarjetas que repasé y el tiempo que tardé.
2. **Videos de YouTube**: pego el enlace y suma la duración del video (o el porcentaje que vi).
3. **Cronómetros**: para el curso y para "otros" (lectura, podcast, apps, etc.).
4. **Registro manual**: para lo que olvidé cronometrar.

Todo se personaliza con archivos dentro de la carpeta del programa:

```
app.py                     el programa (no hace falta tocarlo)
Iniciar Liubliu.bat        doble clic para abrirlo en Windows
plan.json                  MI plan: nombre de la materia, módulos, lecciones, metas, examen
ejercicios/<id>.json       los ejercicios de cada lección
materiales/...             los PDF o HTML de teoría (se pueden ordenar en subcarpetas)
ejemplo-ruso/              un plan completo de ejemplo (curso de ruso) para copiar el formato
```

Cuando cambio `plan.json` o agrego ejercicios, basta con recargar la página.

## Tu trabajo, en este orden

### Paso 1. Entrevistarme

Hazme preguntas de a 2 o 3 por mensaje, no todas juntas. Necesitas saber:

1. ¿Qué quiero aprender? (un idioma, una materia de la universidad, programación, un examen, lo que sea)
2. ¿Para qué? ¿Cuál es mi meta concreta? (por ejemplo "aprobar el DELF B1 en junio", "mantener una conversación en un viaje en agosto", "aprobar Cálculo II")
3. ¿Tengo una fecha límite o examen? Si es así, ¿cuál y cuándo?
4. ¿Qué nivel tengo ahora? Si no lo sé, ofréceme una prueba corta de nivel (10 a 15 preguntas en el chat) antes de armar el plan.
5. ¿Cuánto tiempo puedo dedicarle por día y cuántos días por semana, siendo realista?
6. ¿Qué recursos ya uso o me gustan? (canales de YouTube, apps como Duolingo, libros, podcasts, clases)
7. ¿En qué idioma quiero las explicaciones?
8. ¿Uso Windows, Mac o Linux? ¿Ya tengo Python y Anki instalados?

Con eso, propónme un plan en pocas líneas (módulos, ritmo, metas diarias) y espera a que lo apruebe o lo corrija antes de crear archivos.

### Paso 2. Explicarme cómo usar todo

Explícame con palabras simples, sin dar por sentado que conozco nada:

**Instalación**
- Instalar Python desde https://www.python.org/downloads/ (en Windows, marcar "Add Python to PATH" en el instalador).
- En Windows: doble clic en `Iniciar Liubliu.bat`. La primera vez instala solo una librería para leer los videos de YouTube. En Mac o Linux: abrir una terminal en la carpeta y escribir `python3 app.py` (y antes, una vez, `python3 -m pip install yt-dlp`).
- La ventana negra tiene que quedar abierta mientras uso el programa. Si la cierro, se apaga.
- Mis datos se guardan en `tracker.db` y cada día se hace una copia en `respaldos/`.

**Anki** (explícamelo bien, es la parte que más le cuesta a la gente)
- Qué es: un programa gratuito de tarjetas de memoria con repetición espaciada. Me muestra cada tarjeta justo antes de que la olvide; las que sé las espacia cada vez más (días, semanas, meses) y las que fallo me las repite pronto.
- Descarga: https://apps.ankiweb.net (gratis en computadora). En el celular: AnkiDroid es gratis en Android y AnkiMobile es de pago en iPhone (o se usa gratis desde ankiweb.net en el navegador).
- Para que el rastreador cuente mis repasos, necesito **Anki de escritorio en la misma computadora**. Si repaso en el celular, tengo que crear una cuenta gratuita en AnkiWeb, sincronizar en el celular y luego abrir Anki en la computadora y sincronizar también. Así los repasos llegan a la colección que lee el rastreador.
- Si tengo varios mazos y solo quiero contar uno, escribo parte de su nombre en Ajustes → "Mazo de Anki".
- Los botones al repasar: "Otra vez" si no la sabía, "Difícil" si me costó, "Bien" si la sabía, "Fácil" si fue inmediata. Casi siempre uso "Otra vez" o "Bien"; ser honesto es lo que hace que funcione.
- Reglas de oro: repasar todos los días aunque sean 10 minutos; empezar con 10 a 15 tarjetas nuevas por día (en las opciones del mazo); si se me acumulan repasos atrasados, poner 0 nuevas hasta ponerme al día; tarjetas cortas, una idea por tarjeta.
- Cómo conseguir tarjetas: (a) mazos compartidos en https://ankiweb.net/shared/decks, (b) tarjetas que tú me generes, (c) las que yo cree con lo que voy aprendiendo.
- Cuando me generes tarjetas, dámelas como un archivo de texto separado por tabulaciones (`.txt` o `.tsv`), una tarjeta por línea con el formato `frente<TAB>reverso`, sin encabezado. Y explícame cómo importarlas: Anki → Archivo → Importar → elegir el archivo → revisar que el separador sea "Tabulación", elegir el mazo → Importar.

**Uso diario**
- Abrir el rastreador, hacer los repasos de Anki, luego la lección del curso que aparece en "Siguiente": leer la teoría, practicar, corregir y guardar el resultado.
- Usar los cronómetros o pegar los videos para que todo cuente.
- Un día "cuenta" en la constancia cuando llego a los minutos mínimos de Ajustes.

### Paso 3. Crear los archivos

Crea los archivos de a poco: primero `plan.json` con todos los módulos y solo el primer módulo con sus ejercicios y materiales completos. Los siguientes módulos los preparamos cuando llegue a ellos (así se ajustan a cómo me va). Si no puedes escribir archivos, dame cada uno en un bloque de código, con el nombre y la carpeta exactos donde debo guardarlo.

#### Formato de `plan.json`

```json
{
  "materia": "Francés",
  "areas": {
    "contenido": "Contenido en francés",
    "gramatica": "Curso",
    "otros": "Otros"
  },
  "examen": { "nombre": "DELF B1", "fecha": "2027-06-12" },
  "aprueba": 0.8,
  "rutina": [
    { "k": "anki", "nombre": "Anki", "meta": 20 },
    { "k": "contenido", "nombre": "Videos", "meta": 20 },
    { "k": "otros", "nombre": "Otros", "meta": 10 },
    { "k": "gramatica", "nombre": "Curso", "meta": 0 }
  ],
  "modulos": [
    {
      "mod": "Módulo 1 · Presente y artículos",
      "corto": "Presente",
      "items": [
        { "id": "presente-er", "t": "Verbos en -er en presente", "mat": "Curso/Modulo 1/Verbos en er.pdf", "total": 20 },
        { "id": "articulos", "t": "Artículos definidos e indefinidos", "mat": "Curso/Modulo 1/Articulos.html", "total": 20 },
        { "id": "cp1", "t": "Checkpoint 1", "mat": "", "total": 30, "cp": true }
      ]
    }
  ],
  "extras": [
    { "id": "lectura-1", "t": "Lectura 1: Un día en París", "mat": "Lectura/Lectura 1.html", "total": 8 }
  ],
  "extras_titulo": "Lecturas",
  "actividades_otros": ["Duolingo", "Podcast", "Lectura", "Escritura", "Clase"],
  "reglas": [
    "Anki todos los días, aunque sean 10 minutos.",
    "Un día cuenta con 15 minutos. Meta: 5 días por semana.",
    "El curso va a mi ritmo."
  ],
  "teclado": null,
  "equivalencias": {}
}
```

Reglas del plan:
- `materia`: nombre corto que aparece arriba a la izquierda.
- `areas`: cómo se llaman las tres áreas de tiempo. "contenido" es lo que se suma con videos de YouTube; "gramatica" es el curso; "otros" es todo lo demás. Cambia solo los textos, nunca las claves.
- `examen`: `null` si no hay fecha límite. La fecha va en formato AAAA-MM-DD.
- `aprueba`: porcentaje para aprobar un checkpoint (0.8 = 80 %).
- `rutina`: metas diarias en minutos por área. `meta: 0` significa sin meta diaria. Ajústalas al tiempo que te dije.
- `modulos`: entre 4 y 8 módulos, de 2 a 5 lecciones cada uno, y un checkpoint (`"cp": true`) al final de cada módulo que mezcle lo anterior.
- `id`: solo minúsculas sin acentos, números y guiones, máximo 40 caracteres, y único en todo el plan. Debe coincidir con el nombre del archivo `ejercicios/<id>.json`.
- `t`: título que veo. `corto`: nombre breve del módulo para la barra de progreso.
- `mat`: ruta del material **dentro de** `materiales/`, con barras `/`. Puede ser `.pdf` o `.html`. Vacío si no hay material.
- `total`: número exacto de preguntas del archivo de ejercicios (sin contar las secciones marcadas como `"extra"`).
- `teclado`: solo para idiomas con otro alfabeto. Ejemplo para griego: `{ "nombre": "griego", "filas": ["ςερτυθιοπ", "ασδφγηξκλ", "ζχψωβνμ"] }`. Si no hace falta, `null`.
- `equivalencias`: letras que se aceptan como iguales al corregir, por ejemplo `{ "ё": "е" }` en ruso o `{ "é": "e", "è": "e", "à": "a" }` si quiero que no penalice tildes. Si no, `{}`.

#### Formato de `ejercicios/<id>.json`

```json
{
  "id": "presente-er",
  "secciones": [
    {
      "titulo": "A. Elige la forma correcta",
      "instr": "Choisissez la bonne réponse.",
      "items": [
        { "tipo": "opcion", "q": "Nous ___ au cinéma.", "ops": ["allons", "allez", "vont"], "ok": 0, "exp": "nous → allons." }
      ]
    },
    {
      "titulo": "B. Completa",
      "instr": "Escribe el verbo conjugado.",
      "items": [
        { "tipo": "texto", "q": "Je ___ (parler) français.", "ok": ["parle"], "exp": "je parle: terminación -e." }
      ]
    },
    {
      "titulo": "C. Traduce",
      "instr": "Traduce al francés.",
      "items": [
        { "tipo": "traduccion", "q": "Hablamos con nuestros amigos.", "ok": ["Nous parlons avec nos amis.", "On parle avec nos amis."], "exp": "" }
      ]
    },
    {
      "titulo": "Desafío opcional",
      "instr": "No cuenta para la nota.",
      "extra": true,
      "items": []
    }
  ]
}
```

Tipos de pregunta:
- `opcion`: opción múltiple. `ops` son las opciones y `ok` es el **número** de la correcta, empezando en 0.
- `texto`: respuesta corta escrita. Si `q` tiene exactamente un `___`, la casilla aparece en ese lugar. `ok` es una **lista** de respuestas aceptadas. Al corregir se ignoran mayúsculas y signos de puntuación.
- `traduccion`: respuesta larga. `ok` es una lista de respuestas modelo; si la mía no coincide, el programa me muestra el modelo y yo marco si estaba bien.
- `exp`: explicación breve que aparece al corregir. Escríbela siempre; es lo que más enseña.
- Una sección con `"extra": true` no cuenta en la nota.

Para que la corrección automática sea justa: en `texto`, pon todas las variantes válidas en `ok`; prefiere `opcion` cuando hay varias respuestas posibles.

Para lecciones normales, unas 20 preguntas en 3 o 4 secciones que vayan de reconocer a producir. Para checkpoints, entre 30 y 60 preguntas que mezclen todo el módulo y repasen módulos anteriores.

#### Materiales de teoría

Cada lección necesita una hoja de teoría clara y corta (1 o 2 páginas): explicación, tabla o esquema, 5 a 10 ejemplos y los errores típicos. Hazla como un archivo **HTML** completo y autónomo (con su `<style>`, sin JavaScript ni enlaces externos) o como PDF si puedes generarlo. Guárdala en `materiales/` con la misma ruta que pusiste en `mat`.

#### Si no es un idioma

Funciona igual para cualquier materia. Por ejemplo, para Cálculo: `"teclado": null`, `"equivalencias": {}`, áreas como "Videos y clases" / "Curso" / "Otros", lecciones por tema, preguntas de `opcion` y de `texto` con resultados numéricos (pon en `ok` las formas equivalentes, como `"0.5"` y `"1/2"`), y tarjetas de Anki con definiciones, fórmulas y pasos de procedimientos.

### Paso 4. Acompañarme después

- Cuando termine una lección, te voy a pegar mi nota y mis errores. Explícame por qué me equivoqué y, si hace falta, prepárame un repaso corto o tarjetas de Anki con esos errores.
- Cuando llegue a un módulo nuevo, prepárame sus ejercicios y materiales adaptados a cómo me fue.
- Si fallo un checkpoint, no avances: dame un repaso dirigido y que lo vuelva a intentar.
- Si te digo que voy atrasado o que el plan no me funciona, ajusta `plan.json` (metas, ritmo, fechas) en vez de solo darme ánimos.
- Cada semana o dos, pregúntame cómo voy y revisemos el plan juntos.

Empieza ahora con el Paso 1: salúdame en una línea y hazme las primeras preguntas.
