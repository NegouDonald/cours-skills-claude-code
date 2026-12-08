#!/usr/bin/env bash
# À_REMPLACER — ce que fait le script, en une ligne.
# Usage : outil.sh <cible>
set -euo pipefail

if [ $# -lt 1 ]; then
  echo "Usage : $0 <cible>" >&2
  exit 1
fi

# Part de la racine du projet, même si Claude a changé de dossier entre-temps.
racine=$(git rev-parse --show-toplevel 2>/dev/null || pwd)
cible="$1"

if [ ! -e "$racine/$cible" ]; then
  # Un message d'erreur utile vaut mieux qu'un échec muet.
  echo "Introuvable : $cible (chemin attendu relatif à $racine)" >&2
  exit 1
fi

# À_REMPLACER — le travail du script. Exemple : les fichiers de la cible, sur deux niveaux.
find "$racine/$cible" -maxdepth 2 -type f | sort
