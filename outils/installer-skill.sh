#!/usr/bin/env bash
# Copie un ou plusieurs skills de ce dépôt dans un projet, ou dans tes skills personnels.
#
# Usage :
#   outils/installer-skill.sh <skill> [<skill>…] [dossier-du-projet]
#       → <projet>/.claude/skills/<nom>/   (par défaut, le projet est le dossier courant)
#   outils/installer-skill.sh <skill> [<skill>…] --perso
#       → ~/.claude/skills/<nom>/          (disponible dans tous tes projets)
#
# Options :
#   --perso    installe dans ~/.claude/skills/
#   --forcer   remplace un skill existant du même nom
#              (l'ancien est sauvegardé dans .claude/skills-sauvegardes/)
#
# Exemples :
#   outils/installer-skill.sh exemples/analyse-bug ~/projets/mon-app
#   outils/installer-skill.sh exemples/* ~/projets/mon-app
#   outils/installer-skill.sh exemples/creer-skill --perso
set -euo pipefail

perso=false
forcer=false
projet=""
skills=()

afficher_aide() {
  # Affiche le bloc de commentaires en tête de ce fichier.
  awk 'NR > 1 && /^#/ { sub(/^# ?/, ""); print; next } NR > 1 { exit }' "$0"
}

for arg in "$@"; do
  case "$arg" in
    --perso) perso=true ;;
    --forcer) forcer=true ;;
    -h|--help) afficher_aide; exit 0 ;;
    -*) echo "Option inconnue : $arg" >&2; exit 1 ;;
    *)
      if [ -f "$arg/SKILL.md" ]; then
        skills+=("${arg%/}")
      elif [ -d "$arg" ]; then
        if [ -n "$projet" ]; then
          echo "Erreur : deux dossiers sans SKILL.md ($projet et $arg). Un seul dossier de projet est accepté." >&2
          exit 1
        fi
        projet="${arg%/}"
      elif [ -e "$arg" ]; then
        echo "Ignoré (ce n'est pas un dossier de skill) : $arg"
      else
        echo "Erreur : introuvable : $arg" >&2
        exit 1
      fi
      ;;
  esac
done

if [ ${#skills[@]} -eq 0 ]; then
  echo "Erreur : aucun skill à installer (un skill est un dossier qui contient SKILL.md)." >&2
  echo >&2
  afficher_aide >&2
  exit 1
fi

if $perso; then
  if [ -n "$projet" ]; then
    echo "Erreur : --perso et un dossier de projet ne peuvent pas être utilisés ensemble." >&2
    exit 1
  fi
  destination="$HOME/.claude/skills"
else
  projet="${projet:-$(pwd)}"
  if [ ! -d "$projet/.git" ]; then
    echo "Attention : $projet ne semble pas être la racine d'un dépôt Git."
  fi
  destination="$projet/.claude/skills"
fi

mkdir -p "$destination"
installes=()

for source in "${skills[@]}"; do
  nom=$(basename "$source")
  cible="$destination/$nom"

  if [ -e "$cible" ]; then
    if ! $forcer; then
      echo "Déjà présent, non remplacé : $cible (ajoute --forcer pour le remplacer)"
      continue
    fi
    # Sauvegarde HORS du dossier skills : sinon Claude Code la chargerait comme un skill de plus.
    dossier_sauvegardes="$(dirname "$destination")/skills-sauvegardes"
    mkdir -p "$dossier_sauvegardes"
    sauvegarde="$dossier_sauvegardes/$nom-$(date +%Y%m%d-%H%M%S)"
    mv "$cible" "$sauvegarde"
    echo "Ancienne version sauvegardée : $sauvegarde"
  fi

  cp -r "$source" "$cible"
  if [ -d "$cible/scripts" ]; then
    find "$cible/scripts" -type f \( -name '*.sh' -o -name '*.py' \) -exec chmod +x {} +
  fi
  installes+=("$nom")
  echo "Installé : $nom → $cible"
done

if [ ${#installes[@]} -eq 0 ]; then
  exit 0
fi

echo
dossier_outils=$(cd "$(dirname "$0")" && pwd)
if command -v python3 >/dev/null 2>&1 && [ -f "$dossier_outils/verifier-skill.py" ]; then
  chemins=()
  for nom in "${installes[@]}"; do
    chemins+=("$destination/$nom")
  done
  echo "Vérification des skills installés :"
  python3 "$dossier_outils/verifier-skill.py" "${chemins[@]}" || true
fi

cat <<FIN

Étapes suivantes :
  1. Dans Claude Code, tape /skills : les skills installés doivent apparaître
     (sinon : /reload-skills).
  2. Lis chaque SKILL.md et adapte-le à ton projet si besoin.
  3. Vérifie que le CLAUDE.md du projet contient bien les commandes de build et de test.
FIN
if ! $perso; then
  echo "  4. Committe .claude/skills/ pour partager ces skills avec le projet."
fi
