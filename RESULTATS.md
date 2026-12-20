# Résultats d'exécution — syntropie-marquage-ia

Exécutions réelles du 20 décembre 2026 (Python 3.12.3).

## Démonstration

```
$ python3 demo.py
Contenus marqués             : 3
  article-saison.txt (texte) — en-tete structure delimite — sha256 189a9ad88d052bdd…
  notice-oeuvre.txt (texte) — en-tete structure delimite — sha256 841b7df52479c45d…
  visuel-saison.png (image_png) — segment tEXt PNG — sha256 0aa5ac17e156886f…
Sorties : data/marques/ ; data/registre_marquage.csv ; data/bandeau.html ; data/dossier_tracabilite.md
```

Le dossier de traçabilité exporté rassemble le registre des 3 contenus (empreintes SHA-256 complètes dans le CSV), la liste de contrôle article 50 (bilan : 3 fait, 1 à faire, 1 sans objet) et la description du bandeau généré, dont le HTML figure dans `data/bandeau.html`.

## Tests

```
$ python3 -m unittest discover -s tests
Ran 9 tests in 0.001s
OK
```

9 tests : aller-retour du marquage texte, texte non marqué reconnu comme tel, aller-retour du segment tEXt PNG, remplacement du marquage PNG sans doublon de segment, empreinte SHA-256 exacte et idempotence du registre, formats de marquage par type et refus d'un type inconnu, bandeau paramétré contenant la phrase d'information et le nom du système, bilan de la liste de contrôle (3/1/1) et refus d'un statut invalide, export du dossier complet.
