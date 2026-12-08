#!/usr/bin/env bash
# Liste les fichiers d'un dossier du projet avec leur nombre de lignes.
# Dans un dépôt Git, seuls les fichiers suivis sont listés (pas node_modules, build…).
# Usage : lister-fichiers.sh <chemin>
set -euo pipefail

MAX_FICHIERS=200   # au-delà, la liste devient trop longue pour être utile à Claude

if [ $# -lt 1 ]; then
  echo "Usage : $0 <chemin>" >&2
  exit 1
fi

racine=$(git rev-parse --show-toplevel 2>/dev/null || pwd)
cible="$1"

# Accepte un chemin relatif au dossier courant ou à la racine du projet.
if [ ! -e "$cible" ] && [ -e "$racine/$cible" ]; then
  cible="$racine/$cible"
fi
if [ ! -e "$cible" ]; then
  echo "Chemin introuvable : $1" >&2
  echo "Dossiers de premier niveau du projet :" >&2
  ls -d "$racine"/*/ 2>/dev/null | sed "s#$racine/##" >&2 || true
  exit 1
fi

if git -C "$racine" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  relatif=$(realpath --relative-to="$racine" "$cible")
  mapfile -t fichiers < <(git -C "$racine" ls-files -- "$relatif")
  base="$racine"
else
  mapfile -t fichiers < <(find "$cible" -type f | sort)
  base=""
fi

total=${#fichiers[@]}
if [ "$total" -eq 0 ]; then
  echo "Aucun fichier suivi par Git dans : $1"
  exit 0
fi

for f in "${fichiers[@]:0:$MAX_FICHIERS}"; do
  chemin="${base:+$base/}$f"
  printf '%6s  %s\n' "$(wc -l < "$chemin")" "$f"
done

if [ "$total" -gt "$MAX_FICHIERS" ]; then
  echo "… et $((total - MAX_FICHIERS)) autres fichiers non affichés (total : $total)."
fi
