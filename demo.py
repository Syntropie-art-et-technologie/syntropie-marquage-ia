"""Démonstration : marquage complet de trois contenus synthétiques fictifs.

Écrit dans data/ : marques/ (contenus marqués), registre_marquage.csv,
bandeau.html, dossier_tracabilite.md.
"""

import csv
import os

from marquage import png as png_outils
from marquage.moteur import (Registre, exporter_dossier, generer_bandeau,
                             marquer_fichier)

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ICI, "data")
CONFIG = {"nom_systeme": "Assistant documentaire de la Maison Clairval (démo)",
          "fournisseur": "Syntropie"}
META_BASE = {"systeme": CONFIG["nom_systeme"], "operateur": "Syntropie (démo)",
             "date_marquage": "2027-01-15"}


def main():
    dossier_marques = os.path.join(DATA, "marques")
    os.makedirs(dossier_marques, exist_ok=True)
    registre = Registre()

    contenus = []
    for nom in ("article-saison.txt", "notice-oeuvre.txt"):
        with open(os.path.join(DATA, "contenus", nom), "rb") as f:
            contenus.append((nom, f.read(), "texte"))
    contenus.append(("visuel-saison.png", png_outils.creer_png(), "image_png"))

    for nom, contenu, type_contenu in contenus:
        marques, meta = marquer_fichier(nom, contenu, type_contenu, META_BASE)
        with open(os.path.join(dossier_marques, nom), "wb") as f:
            f.write(marques)
        registre.ajouter(nom, type_contenu, contenu, meta)

    with open(os.path.join(DATA, "registre_marquage.csv"), "w", newline="",
              encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["fichier", "type", "sha256", "systeme", "operateur",
                    "date_marquage", "format_marquage"])
        for e in registre.entrees.values():
            w.writerow([e["fichier"], e["type"], e["sha256"], e["systeme"],
                        e["operateur"], e["date_marquage"], e["format_marquage"]])

    with open(os.path.join(DATA, "bandeau.html"), "w", encoding="utf-8") as f:
        f.write(generer_bandeau(CONFIG))

    with open(os.path.join(DATA, "dossier_tracabilite.md"), "w", encoding="utf-8") as f:
        f.write(exporter_dossier(registre, CONFIG))

    print(f"Contenus marqués             : {len(registre)}")
    for e in registre.entrees.values():
        print(f"  {e['fichier']} ({e['type']}) — {e['format_marquage']} — "
              f"sha256 {e['sha256'][:16]}…")
    print("Sorties : data/marques/ ; data/registre_marquage.csv ; "
          "data/bandeau.html ; data/dossier_tracabilite.md")


if __name__ == "__main__":
    main()
