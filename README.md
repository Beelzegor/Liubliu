# Liubliu

*Люблю significa «amo».* Un curso de ruso para hispanohablantes, de A1 hacia B1, para teléfono y PC.

**Abrir la app: https://beelzegor.github.io/Liubliu/**

Se aprende con historias, audio, conversaciones y videos. Sin rachas, sin puntos y sin avisos que te persigan.

Por ahora cubre de A1 hasta el comienzo de B1: ocho unidades con una historia de misterio, 407 palabras con repaso espaciado, pronunciación, casi 400 ejercicios sueltos, llamadas por voz con IA (con tu propia clave gratuita de Gemini), videos cortos y largos, y un simulacro A2. Las unidades 9 a 12, camino a B1, están pendientes. Si usas Anki, un complemento opcional (`anki/`) le dice a la app qué palabras ya llevas.

## Instalarla

- **Android (Chrome):** abre el enlace, menú ⋮, «Agregar a pantalla principal».
- **iPhone (Safari):** abre el enlace, Compartir, «Agregar a inicio».
- **PC (Chrome o Edge):** abre el enlace y pulsa el ícono de instalar en la barra de direcciones.

## Archivos

- `fuente/`: donde se escribe el contenido; `python fuente/generar.py` crea los `.json`
- `contenido/`: unidades, historias, palabras, ejercicios, glosario y videos
- `web/`: la app
- `anki/`: complemento para Anki; solo lee el mazo
- `audio/`: audios generados automáticamente
- `construir.py`: genera los audios que falten y arma el sitio

Cada cambio en `main` se publica solo. Tu progreso no está aquí: vive en tu dispositivo y, si lo conectas, en un gist secreto de tu cuenta.
