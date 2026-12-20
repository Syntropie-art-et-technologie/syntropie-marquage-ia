"""Marquage, registre, bandeau d'information et liste de contrôle art. 50.

Le marquage joint aux contenus synthétiques des métadonnées structurées,
lisibles par machine : en-tête délimité pour les textes, segment tEXt pour
les images PNG. Le registre conserve l'empreinte SHA-256 de chaque contenu
marqué ; le dossier de traçabilité exporté rassemble registre, liste de
contrôle et bandeau — la documentation que l'article 50 rend utile.
"""

import hashlib
import json

from . import png as png_outils

DEBUT = "<!-- SYNTROPIE-MARQUAGE-IA"
FIN = "-->"

# Liste de contrôle article 50 (AI Act) : points de transparence, statuts.
LISTE_CONTROLE = [
    {"id": "ART50-1",
     "point": "Informer les personnes qu'elles interagissent avec un système d'IA (art. 50 §1)",
     "statut": "fait"},
    {"id": "ART50-2",
     "point": "Marquage lisible par machine des contenus synthétiques générés (art. 50 §2)",
     "statut": "fait"},
    {"id": "ART50-3",
     "point": "Information des personnes exposées à un système de reconnaissance des émotions ou de catégorisation biométrique (art. 50 §3)",
     "statut": "sans_objet"},
    {"id": "ART50-4",
     "point": "Mention de la génération par IA pour les textes publiés informant le public sur des sujets d'intérêt général (art. 50 §4)",
     "statut": "a_faire"},
    {"id": "ART50-5",
     "point": "Registre des contenus marqués et dossier de traçabilité tenus à jour",
     "statut": "fait"},
]
STATUTS_VALIDES = ("fait", "a_faire", "sans_objet")


def empreinte(contenu_bytes):
    return hashlib.sha256(contenu_bytes).hexdigest()


def marquer_texte(texte, metadonnees):
    bloc = DEBUT + "\n" + json.dumps(metadonnees, ensure_ascii=False, indent=2) + "\n" + FIN + "\n"
    return bloc + texte


def lire_marquage_texte(texte):
    if not texte.startswith(DEBUT):
        return None
    fin = texte.find(FIN)
    if fin < 0:
        return None
    return json.loads(texte[len(DEBUT):fin].strip())


class Registre:
    """Registre des contenus marqués, indexé par empreinte du contenu d'origine.

    Marquer deux fois le même contenu met à jour l'entrée existante :
    le registre ne contient jamais deux lignes pour un même contenu.
    """

    def __init__(self):
        self.entrees = {}

    def ajouter(self, fichier, type_contenu, contenu_original, metadonnees):
        sha = empreinte(contenu_original)
        self.entrees[sha] = {
            "fichier": fichier,
            "type": type_contenu,
            "sha256": sha,
            "systeme": metadonnees["systeme"],
            "operateur": metadonnees["operateur"],
            "date_marquage": metadonnees["date_marquage"],
            "format_marquage": metadonnees["format_marquage"],
        }
        return self.entrees[sha]

    def __len__(self):
        return len(self.entrees)


def marquer_fichier(nom, contenu, type_contenu, metadonnees):
    """Marque un contenu (bytes) et renvoie les bytes marqués."""
    meta = dict(metadonnees)
    if type_contenu == "texte":
        meta["format_marquage"] = "en-tete structure delimite"
        return marquer_texte(contenu.decode("utf-8"), meta).encode("utf-8"), meta
    if type_contenu == "image_png":
        meta["format_marquage"] = "segment tEXt PNG"
        return png_outils.inserer_marquage(contenu, meta), meta
    raise ValueError(f"Type de contenu non pris en charge : {type_contenu}")


def generer_bandeau(config):
    """Bandeau d'information paramétrable (art. 50 §1)."""
    nom = config["nom_systeme"]
    fournisseur = config.get("fournisseur", "")
    texte = config.get("texte", "Vous interagissez avec un système d'IA.")
    mention = f" — {fournisseur}" if fournisseur else ""
    return (
        '<div class="bandeau-ia" role="note" '
        'style="border:1px solid #2456a6;padding:12px 16px;font-family:sans-serif;">\n'
        f"  <strong>{texte}</strong><br>\n"
        f"  Système : {nom}{mention}. Les réponses sont générées automatiquement "
        "et peuvent contenir des erreurs ; un humain reste joignable.\n"
        "</div>\n"
    )


def bilan_controle(liste=LISTE_CONTROLE):
    bilan = {s: 0 for s in STATUTS_VALIDES}
    for item in liste:
        if item["statut"] not in STATUTS_VALIDES:
            raise ValueError(f"Statut invalide pour {item['id']} : {item['statut']}")
        bilan[item["statut"]] += 1
    return bilan


def exporter_dossier(registre, config, liste=LISTE_CONTROLE):
    bilan = bilan_controle(liste)
    lignes = ["# Dossier de traçabilité — transparence IA (AI Act, article 50)", "",
              f"Système : {config['nom_systeme']}", "",
              "## Registre des contenus marqués", "",
              "| Fichier | Type | SHA-256 | Système | Opérateur | Date | Format |",
              "|---|---|---|---|---|---|---|"]
    for e in registre.entrees.values():
        lignes.append(f"| {e['fichier']} | {e['type']} | {e['sha256'][:16]}… | "
                      f"{e['systeme']} | {e['operateur']} | {e['date_marquage']} | "
                      f"{e['format_marquage']} |")
    lignes += ["", "## Liste de contrôle article 50", "",
               f"Bilan : {bilan['fait']} fait, {bilan['a_faire']} à faire, "
               f"{bilan['sans_objet']} sans objet.", ""]
    for item in liste:
        lignes.append(f"- [{item['statut']}] {item['id']} — {item['point']}")
    lignes += ["", "## Bandeau d'information (art. 50 §1)", "",
               "Le bandeau généré par `generer_bandeau` accompagne les interfaces "
               "du système ; son texte par défaut : « Vous interagissez avec un "
               "système d'IA. »", ""]
    return "\n".join(lignes)
