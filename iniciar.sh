#!/bin/sh
# Liubliu para Mac y Linux. Uso: sh iniciar.sh
cd "$(dirname "$0")" || exit 1

tiene_python() {
  command -v python3 >/dev/null 2>&1 && python3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)" 2>/dev/null
}

if ! tiene_python; then
  echo "No encontré Python 3.9 o más nuevo. Intento instalarlo..."
  case "$(uname)" in
    Darwin)
      if command -v brew >/dev/null 2>&1; then brew install python
      else
        echo "Se abrirá el instalador de herramientas de Apple (incluye Python). Acéptalo y vuelve a ejecutar este archivo."
        xcode-select --install 2>/dev/null
        exit 1
      fi ;;
    *)
      if command -v apt-get >/dev/null 2>&1; then sudo apt-get update && sudo apt-get install -y python3 python3-pip
      elif command -v dnf >/dev/null 2>&1; then sudo dnf install -y python3 python3-pip
      elif command -v pacman >/dev/null 2>&1; then sudo pacman -S --noconfirm python python-pip
      elif command -v zypper >/dev/null 2>&1; then sudo zypper install -y python3 python3-pip
      fi ;;
  esac
fi

if ! tiene_python; then
  echo "No pude instalar Python. Descárgalo de https://www.python.org/downloads/ y vuelve a intentarlo."
  exit 1
fi

if [ ! -f .sin_anki ] && [ ! -d "$HOME/Library/Application Support/Anki2" ] && [ ! -d "$HOME/.local/share/Anki2" ] && [ ! -d /Applications/Anki.app ]; then
  echo
  echo "No encontré Anki. Es opcional: sirve para repasar con tarjetas y Liubliu cuenta tus repasos."
  printf "¿Quieres instalarlo ahora? [s/N] "
  read -r resp
  case "$resp" in
    s|S|si|SI|sí|Sí)
      if [ "$(uname)" = "Darwin" ] && command -v brew >/dev/null 2>&1; then brew install --cask anki
      else
        echo "Descárgalo desde https://apps.ankiweb.net"
        (command -v open >/dev/null 2>&1 && open https://apps.ankiweb.net) || (command -v xdg-open >/dev/null 2>&1 && xdg-open https://apps.ankiweb.net) >/dev/null 2>&1
      fi ;;
    *) echo "No" > .sin_anki; echo "Ok, no te lo vuelvo a preguntar. Si cambias de idea, borra el archivo .sin_anki" ;;
  esac
fi

echo
echo "Iniciando Liubliu. Deja esta terminal abierta; ciérrala o presiona Ctrl+C para detenerlo."
exec python3 app.py
