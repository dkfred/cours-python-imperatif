"""Exercice 2 - Le Titanic, avec le seul module csv.

À lancer depuis le dossier tp/ :  python titanic.py
"""

import csv

FICHIER = "data/titanic_survival.csv"


def lire_passagers(chemin):
    """Lit le CSV et rend la liste des lignes qui sont de vrais passagers.

    Le fichier se termine par une ligne vide (toutes les cases à "") : elle
    n'est pas un passager, on l'écarte en exigeant une classe renseignée.
    """
    with open(chemin, newline="", encoding="utf-8") as fichier:
        return [ligne for ligne in csv.DictReader(fichier) if ligne["pclass"] != ""]


def age_moyen(passagers):
    """Âge moyen des passagers dont l'âge est connu (case `age` non vide)."""
    ages = [float(p["age"]) for p in passagers if p["age"] != ""]
    return sum(ages) / len(ages), len(ages)


def survie_par_classe(passagers):
    """Pourcentage de survie pour chaque classe : {classe: pourcentage}."""
    totaux = {}
    survivants = {}
    for p in passagers:
        classe = p["pclass"]
        totaux[classe] = totaux.get(classe, 0) + 1
        survivants[classe] = survivants.get(classe, 0) + int(p["survived"])
    return {c: 100 * survivants[c] / totaux[c] for c in sorted(totaux)}


def compter_canots(passagers, decouper=False):
    """Compte les passagers par canot.

    Par défaut, la valeur de `boat` est comptée telle qu'elle est écrite.
    Avec decouper=True, une case « 13 15 » compte pour 13 et pour 15.
    Les cases vides (pas de canot) sont ignorées.
    """
    compteur = {}
    for p in passagers:
        valeur = p["boat"].strip()
        if valeur == "":
            continue
        canots = valeur.split() if decouper else [valeur]
        for canot in canots:
            compteur[canot] = compteur.get(canot, 0) + 1
    return compteur


def canot_le_plus_charge(compteur):
    """Rend (canot, effectif) pour le canot ayant recueilli le plus de monde."""
    canot = max(compteur, key=compteur.get)
    return canot, compteur[canot]


def main():
    passagers = lire_passagers(FICHIER)
    print(f"Passagers retenus : {len(passagers)} (ligne vide de fin écartée)\n")

    moyenne, nb_ages = age_moyen(passagers)
    print(f"1. Âge moyen : {moyenne:.1f} ans ({nb_ages} âges connus sur {len(passagers)})")

    print("\n2. Pourcentage de survie par classe")
    for classe, pourcentage in survie_par_classe(passagers).items():
        print(f"   classe {classe} : {pourcentage:.1f} %")

    canot, nombre = canot_le_plus_charge(compter_canots(passagers))
    print(f"\n3. Canot le plus chargé : « {canot} » avec {nombre} passagers")

    # Données sales : cases à deux canots ("13 15", "5 7", "C D"...).
    canot2, nombre2 = canot_le_plus_charge(compter_canots(passagers, decouper=True))
    print(f"   Après découpage des cases doubles : « {canot2} » avec {nombre2} passagers")

    # Pourquoi les deux décomptes diffèrent : en lisant la case telle quelle,
    # "13 15" est une valeur à part, qui n'est comptée ni pour 13 ni pour 15.
    # Découper sur les espaces ajoute ces passagers à chacun de leurs canots,
    # donc le total du canot 13 augmente. Je rends le décompte « tel qu'écrit »
    # (question 3), celui qui est demandé ; le découpé n'est donné qu'à titre indicatif.


if __name__ == "__main__":
    main()
