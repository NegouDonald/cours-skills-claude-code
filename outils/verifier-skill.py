#!/usr/bin/env python3
"""Vérifie un ou plusieurs skills Claude Code selon les règles du cours.

Usage :
    python3 outils/verifier-skill.py <chemin> [<chemin> ...]

<chemin> peut être :
  - le dossier d'un skill (qui contient SKILL.md) ;
  - un fichier SKILL.md ;
  - un dossier qui contient plusieurs skills, par exemple .claude/skills ;
  - la racine d'un projet (son dossier .claude/skills est alors vérifié).

Niveaux de message :
  ✗ erreur     : le skill ne fonctionnera pas comme prévu ;
  ⚠ attention  : le skill fonctionne, mais une règle du cours n'est pas respectée ;
  ℹ info       : à savoir, sans action obligatoire.

Code de sortie : 0 s'il n'y a aucune erreur, 1 sinon.
Aucune dépendance obligatoire. Si PyYAML est installé, l'en-tête est lu avec lui.
"""

import difflib
import os
import re
import sys
from pathlib import Path

try:
    import yaml  # facultatif : lecture exacte du YAML
except ImportError:  # pragma: no cover
    yaml = None

CHAMPS_CONNUS = {
    "name", "description", "when_to_use", "argument-hint", "arguments",
    "disable-model-invocation", "user-invocable", "allowed-tools",
    "disallowed-tools", "model", "effort", "context", "agent", "background",
    "hooks", "paths", "shell",
    # Champs du format ouvert des skills, acceptés par d'autres produits.
    "license", "compatibility", "metadata",
}
SKILLS_INTEGRES = {"code-review", "debug", "verify", "run", "batch", "loop", "doctor", "claude-api"}
EFFORTS = {"low", "medium", "high", "xhigh", "max"}
NOM_VALIDE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

LIMITE_NOM = 64                      # format ouvert des skills
LIMITE_DESCRIPTION_PORTABLE = 1024   # format ouvert des skills (claude.ai, API)
LIMITE_LISTE = 1536                  # Claude Code coupe description + when_to_use au-delà
LIMITE_LIGNES_CORPS = 500            # recommandation officielle pour le corps

MARQUEUR_MODELE = "À_REMPLACER"
RE_FICHIER_SKILL = re.compile(r"\$\{CLAUDE_SKILL_DIR\}/([^\s`'\"()\[\]<>]+)")
RE_INJECTION_LIGNE = re.compile(r"!`([^`]+)`")
RE_VARIABLE = re.compile(r"\$(?!\{)([A-Za-z_][A-Za-z0-9_]*)")
RE_SECRETS = re.compile(r"(\.env\b|\bprintenv\b|(?:^|[\s;|&])env(?:\s|$)|id_rsa|\.pem\b|\.key\b)")
RE_BLOC_CODE = re.compile(r"```.*?```", re.DOTALL)
RE_CODE_EN_LIGNE = re.compile(r"`[^`\n]*`")


# ---------------------------------------------------------------------------
# Lecture de l'en-tête
# ---------------------------------------------------------------------------

def separer_en_tete(texte):
    """Retourne (en_tete_brut, corps, erreur)."""
    lignes = texte.splitlines()
    if not lignes or lignes[0].strip() != "---":
        return None, texte, "le fichier ne commence pas par une ligne « --- » : l'en-tête est absent"
    for i in range(1, len(lignes)):
        if lignes[i].strip() == "---":
            return "\n".join(lignes[1:i]), "\n".join(lignes[i + 1:]), None
    return None, texte, "l'en-tête n'est pas refermé par une ligne « --- »"


def interpreter_valeur(valeur, numero):
    """Interprète une valeur YAML simple. Retourne (valeur, erreur)."""
    if not valeur:
        return "", None
    if valeur[0] in "\"'":
        if len(valeur) >= 2 and valeur[-1] == valeur[0]:
            return valeur[1:-1], None
        return None, f"ligne {numero} : guillemet non refermé"
    if valeur.startswith("["):
        if valeur.endswith("]") and valeur.count("[") == 1:
            return [v.strip().strip("\"'") for v in valeur[1:-1].split(",") if v.strip()], None
        return None, (f"ligne {numero} : une valeur qui commence par « [ » doit être une seule liste. "
                      "Pour un texte comme « [a] [b] », mets-le entre guillemets")
    if ": " in valeur:
        return None, (f"ligne {numero} : la valeur contient « : » suivi d'un espace, ce qui casse le YAML. "
                      "Mets la valeur entre guillemets ou reformule")
    if valeur.lower() in ("true", "false"):
        return valeur.lower() == "true", None
    if " #" in valeur:
        valeur = valeur.split(" #", 1)[0].rstrip()  # « # » précédé d'un espace commence un commentaire
    return valeur, None


def lire_en_tete_simple(brut):
    """Lecteur YAML minimal, utilisé quand PyYAML n'est pas installé."""
    donnees = {}
    cle = None
    for numero, ligne in enumerate(brut.splitlines(), 2):
        if not ligne.strip() or ligne.lstrip().startswith("#"):
            continue
        correspondance = re.match(r"^([A-Za-z0-9_-]+):(.*)$", ligne)
        if correspondance and not ligne.startswith((" ", "\t")):
            cle = correspondance.group(1)
            brute = correspondance.group(2).strip()
            if brute in ("", "|", ">", "|-", ">-"):
                donnees[cle] = ""
                continue
            valeur, erreur = interpreter_valeur(brute, numero)
            if erreur:
                return None, erreur
            donnees[cle] = valeur
        elif cle is not None and ligne.startswith((" ", "\t")):
            contenu = ligne.strip()
            actuel = donnees.get(cle)
            if contenu.startswith("- "):
                liste = actuel if isinstance(actuel, list) else []
                liste.append(contenu[2:].strip().strip("\"'"))
                donnees[cle] = liste
            elif isinstance(actuel, str):
                donnees[cle] = (actuel + " " + contenu).strip()
        else:
            return None, f"ligne {numero} de l'en-tête illisible : {ligne.strip()!r}"
    return donnees, None


def lire_en_tete(brut):
    """Retourne (dict, erreur)."""
    if yaml is not None:
        try:
            donnees = yaml.safe_load(brut) if brut.strip() else {}
        except yaml.YAMLError as exc:
            # Le lecteur simple donne souvent un message plus parlant (numéro de ligne, conseil).
            _, explication = lire_en_tete_simple(brut)
            if explication:
                return None, f"en-tête YAML invalide, {explication}"
            return None, f"en-tête YAML invalide : {str(exc).splitlines()[0]}"
        if donnees is None:
            return {}, None
        if not isinstance(donnees, dict):
            return None, "l'en-tête doit être une suite de lignes « champ: valeur »"
        return donnees, None
    return lire_en_tete_simple(brut)


# ---------------------------------------------------------------------------
# Vérifications
# ---------------------------------------------------------------------------

def texte_hors_code(texte):
    """Retire les blocs de code et le code en ligne, pour ne vérifier que la prose."""
    return RE_CODE_EN_LIGNE.sub("", RE_BLOC_CODE.sub("", texte))


def en_liste(valeur):
    if valeur is None:
        return []
    if isinstance(valeur, list):
        return [str(v) for v in valeur]
    return [v for v in re.split(r"[\s,]+", str(valeur)) if v]


def verifier_skill(dossier):
    erreurs, alertes, infos = [], [], []
    fichier = dossier / "SKILL.md"

    if not fichier.is_file():
        return [f"pas de fichier SKILL.md dans {dossier}"], [], []
    try:
        texte = fichier.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return ["SKILL.md n'est pas encodé en UTF-8"], [], []

    brut, corps, erreur = separer_en_tete(texte)
    if erreur:
        return [erreur + ". Sans en-tête, Claude ne peut pas savoir quand lancer le skill."], [], []

    en_tete, erreur = lire_en_tete(brut)
    if erreur:
        return [erreur + ". Claude Code chargerait le corps sans description : "
                "le skill ne se lancerait jamais tout seul."], [], []

    # --- Champs inconnus (fautes de frappe) ---
    for champ in en_tete:
        if champ not in CHAMPS_CONNUS:
            proche = difflib.get_close_matches(champ, CHAMPS_CONNUS, n=1, cutoff=0.6)
            conseil = f" Voulais-tu dire « {proche[0]} » ?" if proche else ""
            alertes.append(f"champ inconnu « {champ} » : Claude Code l'ignore sans message.{conseil}")

    # --- Nom ---
    nom_dossier = dossier.name
    nom = en_tete.get("name")
    if nom is None:
        nom_effectif = nom_dossier
        infos.append(f"pas de champ name : le skill s'appellera /{nom_dossier} (nom du dossier)")
    else:
        nom_effectif = str(nom)
        if nom_effectif != nom_dossier:
            alertes.append(f"name « {nom_effectif} » différent du nom du dossier « {nom_dossier} » : "
                           "garde-les identiques pour t'y retrouver")
    if not NOM_VALIDE.match(nom_effectif):
        alertes.append(f"nom « {nom_effectif} » : utilise seulement des minuscules sans accents, "
                       "des chiffres et des tirets, pour rester compatible avec claude.ai et l'API")
    if len(nom_effectif) > LIMITE_NOM:
        alertes.append(f"nom de {len(nom_effectif)} caractères : {LIMITE_NOM} au plus pour rester portable")
    if "claude" in nom_effectif or "anthropic" in nom_effectif:
        alertes.append("le nom contient « claude » ou « anthropic », mots refusés hors de Claude Code")
    if nom_effectif in SKILLS_INTEGRES:
        alertes.append(f"/{nom_effectif} est aussi le nom d'un skill intégré à Claude Code : "
                       "ton skill le remplacera. Choisis un autre nom si ce n'est pas voulu")

    # --- Qui peut lancer le skill ---
    for champ in ("disable-model-invocation", "user-invocable", "background"):
        if champ in en_tete and not isinstance(en_tete[champ], bool):
            alertes.append(f"{champ} doit valoir true ou false (valeur lue : {en_tete[champ]!r})")
    manuel_seulement = en_tete.get("disable-model-invocation") is True
    if manuel_seulement and en_tete.get("user-invocable") is False:
        erreurs.append("disable-model-invocation: true et user-invocable: false : "
                       "personne ne peut lancer ce skill")

    # --- Description ---
    description = en_tete.get("description")
    quand = en_tete.get("when_to_use") or ""
    if isinstance(description, list):
        erreurs.append("la description a été lue comme une liste (elle commence par « [ ») : "
                       "mets-la entre guillemets")
        description = " ".join(map(str, description))
    description = (description or "").strip() if isinstance(description, str) else str(description or "")
    if not description:
        if manuel_seulement:
            alertes.append("pas de description : ajoute-en une pour savoir à quoi sert le skill dans /skills")
        else:
            erreurs.append("pas de description : Claude ne pourra jamais lancer ce skill tout seul")
    else:
        if len(description) > LIMITE_DESCRIPTION_PORTABLE:
            alertes.append(f"description de {len(description)} caractères : "
                           f"{LIMITE_DESCRIPTION_PORTABLE} au plus pour rester portable")
        if len(description) + len(str(quand)) > LIMITE_LISTE:
            erreurs.append(f"description + when_to_use dépassent {LIMITE_LISTE} caractères : "
                           "Claude Code coupera la fin")
        if "<" in description or ">" in description or "<" in str(quand) or ">" in str(quand):
            alertes.append("« < » ou « > » dans la description : Claude Code les affiche &lt; et &gt;. "
                           "Utilise des crochets : [branche]")
        if re.match(r"^(je|j'|tu|nous|vous)\b", description.lower()):
            alertes.append("description à la 1re ou 2e personne : écris-la à l'infinitif "
                           "ou à la 3e personne (« Diagnostique… », « Explique… »)")
        if not manuel_seulement and not re.search(r"\b(quand|lorsqu|dès que|à utiliser|use when)", description.lower() + " " + str(quand).lower()):
            alertes.append("la description ne dit pas QUAND utiliser le skill "
                           "(« À utiliser quand… ») : il risque de ne pas se lancer seul")

    # --- Arguments ---
    indice = en_tete.get("argument-hint")
    if isinstance(indice, list) and len(indice) > 1:
        alertes.append("argument-hint a été lu comme une liste (virgule ou plusieurs crochets) : "
                       "mets-le entre guillemets, par exemple \"[source] [cible]\"")
    noms_arguments = set(en_liste(en_tete.get("arguments")))
    corps_prose = texte_hors_code(corps)
    utilise_arguments = bool(re.search(r"\$ARGUMENTS|\$[0-9]", corps)) or any(
        f"${n}" in corps for n in noms_arguments)
    if indice is not None and not utilise_arguments:
        alertes.append("argument-hint présent mais aucun emplacement $ARGUMENTS dans le corps : "
                       "les arguments seront ajoutés à la fin du skill")
    inconnues = sorted({v for v in RE_VARIABLE.findall(corps_prose)
                        if v != "ARGUMENTS" and v not in noms_arguments})
    for variable in inconnues:
        alertes.append(f"variable « ${variable} » inconnue : utilise $ARGUMENTS, ou déclare "
                       f"« arguments: [{variable}] » dans l'en-tête. Pour un vrai dollar, écris \\$")

    # --- Autres champs ---
    effort = en_tete.get("effort")
    if effort is not None and str(effort) not in EFFORTS:
        alertes.append(f"effort « {effort} » : valeurs possibles {', '.join(sorted(EFFORTS))}")
    contexte = en_tete.get("context")
    if contexte is not None and str(contexte) != "fork":
        alertes.append(f"context « {contexte} » : la seule valeur prévue est fork")
    if contexte != "fork":
        for champ in ("agent", "background"):
            if champ in en_tete:
                alertes.append(f"{champ} n'a d'effet qu'avec « context: fork »")
    shell = en_tete.get("shell")
    if shell is not None and str(shell) not in ("bash", "powershell"):
        alertes.append(f"shell « {shell} » : valeurs possibles bash ou powershell")
    outils_autorises = en_liste(en_tete.get("allowed-tools"))
    if any(o in ("Bash", "Bash(*)") for o in outils_autorises):
        alertes.append("allowed-tools autorise toutes les commandes Bash sans te demander : "
                       "limite-le à des commandes précises, en lecture seule")

    # --- Corps ---
    lignes_corps = [l for l in corps.splitlines()]
    if not corps.strip():
        erreurs.append("le corps est vide : Claude n'aura aucune consigne")
    elif len(lignes_corps) > LIMITE_LIGNES_CORPS:
        alertes.append(f"corps de {len(lignes_corps)} lignes : moins de {LIMITE_LIGNES_CORPS} recommandé. "
                       "Range les détails dans des fichiers annexes")
    if MARQUEUR_MODELE in texte:
        alertes.append(f"il reste des « {MARQUEUR_MODELE} » : le modèle n'est pas complètement rempli")
    if "<!--" in corps:
        alertes.append("commentaires <!-- --> dans le corps : ils sont envoyés à Claude. "
                       "Supprime ceux du modèle")

    # --- Fichiers annexes et scripts ---
    for chemin in sorted(set(RE_FICHIER_SKILL.findall(corps))):
        chemin = chemin.rstrip(".,;:")
        if not (dossier / chemin).exists():
            erreurs.append(f"fichier annexe introuvable : ${{CLAUDE_SKILL_DIR}}/{chemin}")
    dossier_scripts = dossier / "scripts"
    if dossier_scripts.is_dir():
        for script in sorted(dossier_scripts.rglob("*")):
            if script.is_file() and script.suffix in (".sh", ".py", ".bash") and not os.access(script, os.X_OK):
                alertes.append(f"script non exécutable : scripts/{script.relative_to(dossier_scripts)} "
                               "(lance chmod +x)")
            if script.is_file() and script.suffix in (".sh", ".py", ".bash") and "\\" in str(script.relative_to(dossier)):
                alertes.append(f"chemin avec « \\ » : {script} (utilise « / »)")

    # --- Injection de commandes ---
    commandes = RE_INJECTION_LIGNE.findall(corps)
    for bloc in re.findall(r"```!\n(.*?)```", corps, re.DOTALL):
        commandes.extend(l for l in bloc.splitlines() if l.strip())
    for commande in commandes:
        if RE_SECRETS.search(commande):
            alertes.append(f"injection « {commande.strip()} » : son résultat pourrait afficher des secrets "
                           "dans la conversation")
        if "HEAD" in commande:
            infos.append(f"injection « {commande.strip()} » : échoue dans un dépôt sans aucun commit, "
                         "ce qui annule tout le skill")

    return erreurs, alertes, infos


# ---------------------------------------------------------------------------
# Recherche des skills et affichage
# ---------------------------------------------------------------------------

def trouver_skills(chemin):
    chemin = Path(chemin).expanduser()
    if chemin.is_file() and chemin.name == "SKILL.md":
        return [chemin.parent]
    if not chemin.is_dir():
        return None
    if (chemin / "SKILL.md").is_file():
        return [chemin]
    trouves = sorted(p.parent for p in chemin.glob("*/SKILL.md"))
    if not trouves and (chemin / ".claude" / "skills").is_dir():
        trouves = sorted(p.parent for p in (chemin / ".claude" / "skills").glob("*/SKILL.md"))
    return trouves


def main(arguments):
    if not arguments or arguments[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if arguments else 1

    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:  # pragma: no cover
        pass

    total_erreurs = total_alertes = nombre = 0
    for argument in arguments:
        skills = trouver_skills(argument)
        if skills is None:
            print(f"✗ introuvable : {argument}")
            total_erreurs += 1
            continue
        if not skills:
            print(f"✗ aucun skill (dossier contenant SKILL.md) trouvé dans : {argument}")
            total_erreurs += 1
            continue
        for dossier in skills:
            nombre += 1
            erreurs, alertes, infos = verifier_skill(dossier)
            total_erreurs += len(erreurs)
            total_alertes += len(alertes)
            print(f"━━ {dossier.name}  ({dossier})")
            for message in erreurs:
                print(f"  ✗ erreur    : {message}")
            for message in alertes:
                print(f"  ⚠ attention : {message}")
            for message in infos:
                print(f"  ℹ info      : {message}")
            if not erreurs and not alertes:
                print("  ✓ aucun problème détecté")
            print()

    print(f"{nombre} skill(s) vérifié(s) : {total_erreurs} erreur(s), {total_alertes} point(s) d'attention.")
    if yaml is None:
        print("(PyYAML n'est pas installé : lecture simplifiée de l'en-tête. "
              "Pour une vérification exacte : pip install pyyaml, ou claude plugin validate .claude/skills)")
    return 1 if total_erreurs else 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except BrokenPipeError:  # sortie coupée par « | head » : rien à signaler
        sys.exit(0)
