"""PNG minimal en bibliothèque standard : création, insertion et lecture
d'un segment tEXt portant les métadonnées de marquage."""

import json
import struct
import zlib

SIGNATURE = b"\x89PNG\r\n\x1a\n"
MOT_CLE = "Syntropie-Marquage-IA"


def _segment(type_, donnees):
    return (struct.pack(">I", len(donnees)) + type_ + donnees
            + struct.pack(">I", zlib.crc32(type_ + donnees) & 0xFFFFFFFF))


def creer_png(couleur=(24, 60, 120), largeur=16, hauteur=16):
    """PNG RGB uni, valide, sans aucune dépendance."""
    ihdr = struct.pack(">IIBBBBB", largeur, hauteur, 8, 2, 0, 0, 0)
    ligne = b"\x00" + bytes(couleur) * largeur
    idat = zlib.compress(ligne * hauteur)
    return SIGNATURE + _segment(b"IHDR", ihdr) + _segment(b"IDAT", idat) + _segment(b"IEND", b"")


def _segments(png):
    pos = len(SIGNATURE)
    while pos < len(png):
        longueur = struct.unpack(">I", png[pos:pos + 4])[0]
        type_ = png[pos + 4:pos + 8]
        donnees = png[pos + 8:pos + 8 + longueur]
        yield type_, donnees
        pos += 12 + longueur


def inserer_marquage(png, metadonnees):
    """Insère (ou remplace) le segment tEXt de marquage, avant IEND."""
    texte = MOT_CLE.encode("latin-1") + b"\x00" + json.dumps(
        metadonnees, ensure_ascii=False).encode("latin-1")
    morceaux = [SIGNATURE]
    for type_, donnees in _segments(png):
        if type_ == b"tEXt" and donnees.split(b"\x00", 1)[0] == MOT_CLE.encode("latin-1"):
            continue  # ancien marquage remplacé
        if type_ == b"IEND":
            morceaux.append(_segment(b"tEXt", texte))
        morceaux.append(_segment(type_, donnees))
    return b"".join(morceaux)


def lire_marquage(png):
    for type_, donnees in _segments(png):
        if type_ == b"tEXt":
            cle, _, valeur = donnees.partition(b"\x00")
            if cle.decode("latin-1") == MOT_CLE:
                return json.loads(valeur.decode("latin-1"))
    return None
