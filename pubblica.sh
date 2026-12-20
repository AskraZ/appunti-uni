#!/bin/zsh
# Rigenera il sito Quartz dagli appunti di Zettlr.
#   ./pubblica.sh          -> copia gli appunti e compila il sito in public/
#   ./pubblica.sh serve    -> copia, compila e apre un'anteprima su http://localhost:8080
set -e
cd "$(dirname "$0")"
export PATH="$HOME/.local/node/bin:$PATH"
python3 -I sync_appunti.py "$HOME/Documents/uni"
if [[ "$1" == "serve" ]]; then
  npx quartz build --serve
else
  npx quartz build
fi
