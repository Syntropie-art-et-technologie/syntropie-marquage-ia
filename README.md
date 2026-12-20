# syntropie-marquage-ia — boîte à outils de transparence (AI Act, article 50)

*Un projet du laboratoire public de [Syntropie](https://syntropie.netlify.app), agence de production et d'ingénierie culturelle — Paris.*
*Contact : syntropie.art@gmail.com · GitHub : [Syntropie-art-et-technologie](https://github.com/Syntropie-art-et-technologie)*

---

## Français

### Ce que démontre ce projet

L'**opportunité n° 1** de la recherche Gemini « Automatisation 2027 » de Syntropie (dossier Sintropia > IA) : le pack **« Mise en conformité IA & traçabilité créative »**, adossé à l'**article 50 de l'AI Act** — obligations de transparence en application depuis le 2 août 2026 (délai de grâce clos le 2 décembre 2026 pour les systèmes déjà sur le marché) : informer les personnes qu'elles interagissent avec un système d'IA, et marquer les contenus générés par IA dans un format lisible par machine. Cible de la recherche : institutions culturelles, studios, producteurs, agences de communication ; fourchette de forfait de la recherche (hypothèse calibrée sur le marché) : 2 900–8 000 € HT pour audit + marquage + documentation + charte (à valider avant usage externe).

Le démonstrateur est une boîte à outils complète, en bibliothèque standard :

- **marquage lisible par machine** de contenus synthétiques fictifs : en-tête structuré délimité portant les métadonnées JSON pour les textes ; **segment tEXt PNG** inséré (et remplaçable sans doublon) dans les images — le PNG de démonstration est lui-même fabriqué en bibliothèque standard ;
- **registre des contenus marqués** : une ligne par contenu, indexée par son empreinte **SHA-256** — marquer deux fois le même contenu met à jour l'entrée, jamais de doublon ;
- **bandeau d'information paramétrable** (art. 50 §1) : nom du système, fournisseur, texte personnalisable, phrase par défaut « Vous interagissez avec un système d'IA » ;
- **liste de contrôle article 50** en 5 points avec statuts **fait / à faire / sans objet** (un statut inconnu est refusé) et bilan compté ;
- **export du dossier de traçabilité** : registre + liste de contrôle + bandeau, en Markdown.

La démonstration marque 3 contenus fictifs (un article de saison, une notice d'œuvre, un visuel PNG) et produit le registre, le bandeau et le dossier.

### Écarts assumés

- Le marquage démontre le principe (métadonnées structurées jointes au fichier) ; les standards de provenance complets (par exemple C2PA) et les formats audio/vidéo relèvent de la version installée, sur la même architecture de registre.
- La liste de contrôle est un outil de travail documentaire : elle organise la preuve et les restes à faire, elle ne vaut ni qualification juridique ni certification — celles-ci relèvent des professionnels habilités.
- Les statuts initiaux de la liste décrivent le périmètre de la démonstration (le point §3, reconnaissance des émotions, y est « sans objet ») ; chaque installation part d'un inventaire réel des usages du client.

### Architecture

```
syntropie-marquage-ia/
├── marquage/
│   ├── moteur.py    # marquage texte, registre SHA-256, bandeau, contrôle art. 50, dossier
│   └── png.py       # PNG minimal : création, segment tEXt, lecture (zlib/struct)
├── demo.py          # marquage de 3 contenus + registre + bandeau + dossier
├── data/
│   ├── contenus/    # 2 textes fictifs sources (le PNG est généré par le code)
│   ├── marques/     # les 3 contenus marqués
│   ├── registre_marquage.csv, bandeau.html, dossier_tracabilite.md
└── tests/           # tests unitaires (unittest, bibliothèque standard)
```

### Utilisation

Aucune dépendance (Python 3.10+) :

```bash
python3 demo.py
python3 -m unittest discover -s tests -v
```

Résultats d'exécution réels : voir [RESULTATS.md](RESULTATS.md).

---

## English

**AI transparency toolkit — EU AI Act, Article 50 (Gemini "Automation 2027" research, opportunity #1).** Machine-readable marking of fictional synthetic content: a delimited structured metadata header for texts, and a real PNG tEXt chunk for images (the demo PNG is itself built with the standard library; re-marking replaces the chunk, never duplicates it). A SHA-256-indexed register of marked content (idempotent), a parameterisable "You are interacting with an AI system" information banner (Art. 50 §1), a 5-item Article 50 checklist with done / to-do / not-applicable statuses, and a Markdown traceability dossier export. A documentation work tool — not a legal qualification or certification. Real run results in [RESULTATS.md](RESULTATS.md).
