import hashlib
import unittest

from marquage import png as png_outils
from marquage.moteur import (LISTE_CONTROLE, Registre, bilan_controle,
                             exporter_dossier, generer_bandeau, marquer_fichier,
                             marquer_texte, lire_marquage_texte)

META = {"systeme": "Système de test", "operateur": "Opérateur Test",
        "date_marquage": "2027-01-15"}
CONFIG = {"nom_systeme": "Assistant de test", "fournisseur": "Syntropie"}


class TestTexte(unittest.TestCase):
    def test_aller_retour(self):
        marque = marquer_texte("Contenu synthétique fictif.", META)
        lu = lire_marquage_texte(marque)
        self.assertEqual(lu["systeme"], "Système de test")
        self.assertTrue(marque.endswith("Contenu synthétique fictif."))

    def test_texte_non_marque(self):
        self.assertIsNone(lire_marquage_texte("Texte ordinaire."))


class TestPng(unittest.TestCase):
    def test_aller_retour_segment(self):
        brut = png_outils.creer_png()
        self.assertIsNone(png_outils.lire_marquage(brut))
        marque = png_outils.inserer_marquage(brut, META)
        self.assertEqual(png_outils.lire_marquage(marque)["operateur"], "Opérateur Test")

    def test_remplacement_sans_doublon(self):
        brut = png_outils.creer_png()
        une = png_outils.inserer_marquage(brut, META)
        deux = png_outils.inserer_marquage(une, dict(META, operateur="Autre"))
        self.assertEqual(png_outils.lire_marquage(deux)["operateur"], "Autre")
        self.assertEqual(deux.count(b"Syntropie-Marquage-IA"), 1)


class TestRegistre(unittest.TestCase):
    def test_empreinte_et_idempotence(self):
        registre = Registre()
        contenu = "Contenu synthétique fictif.".encode("utf-8")
        meta = dict(META, format_marquage="en-tete structure delimite")
        entree = registre.ajouter("a.txt", "texte", contenu, meta)
        self.assertEqual(entree["sha256"], hashlib.sha256(contenu).hexdigest())
        registre.ajouter("a.txt", "texte", contenu, meta)
        self.assertEqual(len(registre), 1)  # pas de doublon

    def test_marquage_fichier_types(self):
        marques, meta = marquer_fichier("a.txt", "Texte.".encode(), "texte", META)
        self.assertEqual(meta["format_marquage"], "en-tete structure delimite")
        with self.assertRaises(ValueError):
            marquer_fichier("a.bin", b"\x00", "inconnu", META)


class TestBandeauEtControle(unittest.TestCase):
    def test_bandeau_parametre(self):
        bandeau = generer_bandeau(CONFIG)
        self.assertIn("Vous interagissez avec un système d'IA", bandeau)
        self.assertIn("Assistant de test", bandeau)
        self.assertIn("Syntropie", bandeau)

    def test_bilan_controle(self):
        bilan = bilan_controle()
        self.assertEqual(bilan, {"fait": 3, "a_faire": 1, "sans_objet": 1})
        with self.assertRaises(ValueError):
            bilan_controle([{"id": "X", "point": "p", "statut": "peut-etre"}])

    def test_dossier_exporte(self):
        registre = Registre()
        contenu = b"Contenu."
        registre.ajouter("a.txt", "texte", contenu,
                         dict(META, format_marquage="en-tete structure delimite"))
        dossier = exporter_dossier(registre, CONFIG)
        self.assertIn("Registre des contenus marqués", dossier)
        self.assertIn("Liste de contrôle article 50", dossier)
        self.assertIn("a.txt", dossier)
        self.assertEqual(len(LISTE_CONTROLE), 5)


if __name__ == "__main__":
    unittest.main()
