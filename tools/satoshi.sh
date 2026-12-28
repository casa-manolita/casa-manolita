#!/usr/bin/env bash
# Descarga Satoshi desde Fontshare a site/assets/fonts/ (o a la carpeta indicada).
# La licencia permite alojarla en la web propia, pero no redistribuirla en repositorios: por eso no está en git.
set -euo pipefail
out=${1:-"$(dirname "$0")/../site/assets/fonts"}
zip=$(mktemp)
curl -fsSL --retry 3 https://api.fontshare.com/v2/fonts/download/satoshi -o "$zip"
mkdir -p "$out"
unzip -joq "$zip" '*/WEB/fonts/Satoshi-Variable.woff2' '*/WEB/fonts/Satoshi-VariableItalic.woff2' '*/License/FFL.txt' -d "$out"
