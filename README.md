# Liubliu · люблю

*Liubliu (люблю) significa "amo" en ruso. Nació para aprender ruso; ahora sirve para aprender lo que ames.*

Un programa pequeño que corre en tu computadora para organizar lo que estés aprendiendo: un idioma, una materia de la universidad o lo que quieras. Junta en un solo lugar tu tiempo de Anki, los videos de YouTube que ves, cronómetros de estudio y un curso con ejercicios que se corrigen solos.

La carpeta `ejemplo-ruso/` tiene el curso de ruso original completo, como muestra.

## Empezar en 3 pasos

1. **Descarga** este repositorio (botón verde "Code" → "Download ZIP") y descomprímelo.
2. **Inicia el programa**:
   - Windows: doble clic en `Iniciar Liubliu.bat`.
   - Mac o Linux: abre una terminal en la carpeta y ejecuta `sh iniciar.sh`.

   La primera vez revisa qué te falta y lo instala solo: Python si no lo tienes, yt-dlp para los videos de YouTube y, si quieres, Anki (te pregunta antes). Después, yt-dlp se actualiza solo una vez por semana. Liubliu se abre en el navegador en http://127.0.0.1:8765; deja la ventana de la terminal abierta mientras lo usas.
3. **Arma tu plan con tu IA**: en la pantalla de bienvenida toca **Copiar prompt**, pégalo en tu IA (ChatGPT, Claude, Gemini...) y responde sus preguntas: qué quieres aprender, tu meta, tu tiempo. Te explica cómo usar Anki y te da `plan.json`, los ejercicios y la teoría para guardar en la carpeta. Recarga la página y listo.

   Si más adelante quieres cambiar el plan, el mismo botón está en **Ajustes → Tu IA** y le pasa a tu IA tu plan actual. El texto completo también está en `PROMPT_INICIAL.md`.

¿Quieres verlo funcionando antes? Copia el contenido de `ejemplo-ruso/` a la carpeta principal y recarga la página.

## Qué archivos tocar

| Archivo | Qué es |
|---|---|
| `plan.json` | Tu plan: materia, módulos, lecciones, metas diarias, fecha de examen |
| `ejercicios/<id>.json` | Los ejercicios de cada lección |
| `materiales/` | La teoría en PDF o HTML (puedes usar subcarpetas) |
| `app.py` | El programa. No hace falta tocarlo |

Los formatos están explicados en `PROMPT_INICIAL.md`. Al cambiar algo, recarga la página.

## Actualizaciones

Liubliu revisa cada pocas horas si hay una versión nueva en este repositorio. Si la hay, muestra un aviso con un botón **Actualizar**: descarga la versión nueva y reemplaza solo los archivos del programa. Tu `plan.json`, tus ejercicios, tus materiales, tu configuración y tu historial no se tocan, y antes de cambiar nada guarda una copia de los archivos viejos en `respaldos/programa_<fecha>/`.

Si clonaste el repositorio con git, actualiza con `git pull`.

### Publicar una versión nueva (para quien mantiene el repo)

Sube tus cambios y, cuando quieras que les llegue a todos, cambia `version.json`:

```json
{
  "version": "2026.12.20",
  "notas": "Qué hay de nuevo, en una frase."
}
```

El aviso aparece solo cuando `version` es mayor que la que cada persona tiene instalada, así que puedes subir cambios sin avisar hasta que estén listos.

## Privacidad

Todo queda en tu computadora. Tus datos se guardan en `tracker.db`, con una copia diaria en `respaldos/` (se guardan las últimas 30). Esos archivos, tu `config.json` y tu propio plan están en `.gitignore`, así que no se suben si haces un fork.

## Requisitos

Todo lo instala el iniciador si falta:

- Python 3.9 o más nuevo. En Windows usa `winget` o, si no está, el instalador oficial de python.org. En Mac usa Homebrew o las herramientas de Apple; en Linux, el gestor de paquetes de tu distribución.
- `yt-dlp`, para leer la duración de los videos de YouTube.
- [Anki](https://apps.ankiweb.net) de escritorio, opcional, para que cuente tus repasos. Si dices que no, no te lo vuelve a preguntar (borra `.sin_anki` si cambias de idea).

Si algo no se puede instalar solo, el iniciador te abre la página de descarga.
