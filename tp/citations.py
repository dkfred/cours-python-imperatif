"""Exercice 1 - Trente citations d'Edgar Allan Poe : livres et mots les plus fréquents.

À lancer depuis le dossier tp/ :  python citations.py
"""

import re
import sys
from pathlib import Path

AUTEUR = "Edgar Allan Poe"
NB_CITATIONS = 30
SEUIL_MOTS = 5


def charger_citations(auteur, nombre):
    """Récupère `nombre` citations de `auteur`.

    Essaie d'abord le module en ligne `quote` ; s'il est absent ou ne rend
    rien (pas de réseau), bascule sur le repli hors-ligne du dossier
    citations-hors-ligne/.
    """
    citations = None
    try:
        from quote import quote
        citations = quote(auteur, limit=nombre)
    except Exception:  # module absent, certificat, réseau...
        citations = None

    if not citations:
        sys.path.insert(0, str(Path(__file__).resolve().parent / "citations-hors-ligne"))
        from quote_offline import quote
        citations = quote(auteur, limit=nombre)
    return citations


def classer_decroissant(compteur):
    """Rend la liste de tuples (clé, effectif) triée par effectif décroissant.

    À effectif égal, l'ordre alphabétique départage, pour un résultat stable.
    """
    return sorted(compteur.items(), key=lambda paire: (-paire[1], paire[0]))


def inventaire_livres(citations):
    """Compte les titres de livres des citations, classés par fréquence décroissante.

    Les citations sans livre (champ vide) sont ignorées.
    """
    compteur = {}
    for citation in citations:
        livre = (citation.get("book") or "").strip()
        if livre:
            compteur[livre] = compteur.get(livre, 0) + 1
    return classer_decroissant(compteur)


def decouper_en_mots(texte):
    """Découpe un texte en mots minuscules, sans ponctuation.

    Une apostrophe ou un tiret à l'intérieur d'un mot le conserve entier
    (« don't », « well-known »).
    """
    return re.findall(r"[a-zà-ÿ]+(?:['’-][a-zà-ÿ]+)*", texte.lower())


def inventaire_mots(citations, seuil):
    """Compte les mots de toutes les citations, du plus au moins fréquent.

    Les mots présents moins de `seuil` fois sont écartés.
    """
    compteur = {}
    for citation in citations:
        for mot in decouper_en_mots(citation["quote"]):
            compteur[mot] = compteur.get(mot, 0) + 1
    return [(mot, n) for mot, n in classer_decroissant(compteur) if n >= seuil]


def main():
    citations = charger_citations(AUTEUR, NB_CITATIONS)
    print(f"{len(citations)} citations de {AUTEUR}\n")

    print("1. Titres de livres par fréquence décroissante")
    for livre, nombre in inventaire_livres(citations):
        print(f"   {nombre:3d}  {livre}")

    print(f"\n2. Mots présents au moins {SEUIL_MOTS} fois, par fréquence décroissante")
    for mot, nombre in inventaire_mots(citations, SEUIL_MOTS):
        print(f"   {nombre:3d}  {mot}")


if __name__ == "__main__":
    main()
