# Liubliu · люблю

*Liubliu (люблю) significa "amo" en ruso. Nació para aprender ruso; ahora sirve para aprender lo que ames.*

Un programa pequeño que corre en tu computadora para organizar lo que estés aprendiendo: un idioma, una materia de la universidad o lo que quieras. Junta en un solo lugar tu tiempo de Anki, los videos de YouTube que ves, cronómetros de estudio y un curso con ejercicios que se corrigen solos.

La carpeta `ejemplo-ruso/` tiene ese curso completo como muestra.

## Empezar en 3 pasos

1. **Descarga** este repositorio (botón verde "Code" → "Download ZIP") y descomprímelo.
2. **Abre `PROMPT_INICIAL.md`**, copia lo que está debajo de la línea y pégalo en tu IA (ChatGPT, Claude, Gemini...). Te va a preguntar qué quieres aprender, tu meta y tu tiempo disponible, te va a explicar cómo usar Anki y te va a armar `plan.json`, los ejercicios y la teoría.
3. **Inicia el programa**:
   - Windows: instala [Python](https://www.python.org/downloads/) (marca "Add Python to PATH") y haz doble clic en `Iniciar Liubliu.bat`.
   - Mac o Linux: abre una terminal en la carpeta y ejecuta `sh iniciar.sh`.

   Liubliu se abre solo en el navegador en http://127.0.0.1:8765. Deja la ventana de la terminal abierta mientras lo usas.

¿Quieres verlo funcionando antes? Copia el contenido de `ejemplo-ruso/` a la carpeta principal y recarga la página.

## Qué archivos tocar

| Archivo | Qué es |
|---|---|
| `plan.json` | Tu plan: materia, módulos, lecciones, metas diarias, fecha de examen |
| `ejercicios/<id>.json` | Los ejercicios de cada lección |
| `materiales/` | La teoría en PDF o HTML (puedes usar subcarpetas) |
| `app.py` | El programa. No hace falta tocarlo |

Los formatos están explicados en `PROMPT_INICIAL.md`. Al cambiar algo, recarga la página.

## Privacidad

Todo queda en tu computadora. Tus datos se guardan en `tracker.db`, con una copia diaria en `respaldos/` (se guardan las últimas 30). Esos archivos, tu `config.json` y tu propio plan están en `.gitignore`, así que no se suben si haces un fork.

## Requisitos

- Python 3.9 o más nuevo.
- [Anki](https://apps.ankiweb.net) de escritorio, si quieres que cuente tus repasos (opcional).
- `yt-dlp` para leer la duración de los videos de YouTube (el iniciador lo instala solo).
