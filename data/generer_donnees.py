"""Génère les données fictives du service pilote « Signalement citoyen » (Novaria).

Usage :
    python data/generer_donnees.py --graine 2026 --sortie data/jeu
Produit quartiers.csv, categories.csv et signalements.csv (bibliothèque standard uniquement).
Les quartiers et les coordonnées sont cohérents avec le kit EADL2 (Observatoire et Prévisions Novaria).
"""
import argparse, csv, os, random
from datetime import datetime, timedelta

QUARTIERS = ["Centre", "Gare", "Université", "Port", "Les Hauts", "Saint-Roch", "Belair",
             "Les Prés", "Montjoie", "La Forge", "Bellevue", "Vieux-Moulin"]
CATEGORIES = [("VOIRIE", "Voirie et chaussée", "Direction de la voirie"),
              ("ECLAIRAGE", "Éclairage public", "Service éclairage"),
              ("PROPRETE", "Propreté et dépôts sauvages", "Service propreté"),
              ("ESPACES_VERTS", "Espaces verts", "Service des espaces verts"),
              ("MOBILIER", "Mobilier urbain", "Direction de la voirie"),
              ("STATIONNEMENT", "Stationnement gênant", "Police municipale")]
LIBELLES = {"VOIRIE": ["Nid-de-poule profond", "Chaussée affaissée", "Bordure de trottoir cassée", "Plaque d'égout descellée"],
            "ECLAIRAGE": ["Lampadaire éteint", "Lampadaire qui clignote", "Éclairage allumé en journée"],
            "PROPRETE": ["Dépôt sauvage d'encombrants", "Poubelle publique débordante", "Tags sur un mur"],
            "ESPACES_VERTS": ["Branche dangereuse", "Arbre tombé", "Haie gênant le passage"],
            "MOBILIER": ["Banc cassé", "Panneau de signalisation tombé", "Abribus endommagé"],
            "STATIONNEMENT": ["Véhicule sur passage piéton", "Voiture ventouse", "Stationnement sur piste cyclable"]}
POIDS_CAT = [30, 18, 22, 12, 10, 8]


def ecrire(chemin, entetes, lignes):
    with open(chemin, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(entetes)
        w.writerows(lignes)


def generer(graine, sortie, nb, debut):
    rnd = random.Random(graine)
    os.makedirs(sortie, exist_ok=True)
    quartiers = [(f"Q{i+1:02d}", n, rnd.randint(12000, 31000)) for i, n in enumerate(QUARTIERS)]
    centres = {q[0]: (45.83 + rnd.uniform(-0.03, 0.03), 1.26 + rnd.uniform(-0.05, 0.05)) for q in quartiers}
    ecrire(f"{sortie}/quartiers.csv", ["code", "nom", "habitants"], quartiers)
    ecrire(f"{sortie}/categories.csv", ["code", "libelle", "service"], CATEGORIES)
    lignes, t = [], debut
    pas = (datetime(2026, 9, 30) - debut).total_seconds() / nb
    for i in range(nb):
        t += timedelta(seconds=rnd.uniform(0.3, 1.7) * pas)
        cat = rnd.choices([c[0] for c in CATEGORIES], POIDS_CAT)[0]
        q = rnd.choices(quartiers, [x[2] for x in quartiers])[0][0]
        lat, lon = centres[q]
        age = (datetime(2026, 9, 30) - t).days
        statut = "nouveau" if age < 3 else rnd.choices(["pris_en_charge", "resolu", "rejete"], [15, 75, 10] if age > 30 else [55, 35, 10])[0]
        maj = t + timedelta(hours=rnd.randint(2, 24 * min(max(age, 1), 20))) if statut != "nouveau" else t
        email = f"habitant{rnd.randint(1, 900):03d}@exemple.fr" if rnd.random() < 0.8 else ""
        lignes.append((i + 1, rnd.choice(LIBELLES[cat]), "Signalé via l'application UrbanHub.", cat, q,
                       round(lat + rnd.uniform(-0.008, 0.008), 5), round(lon + rnd.uniform(-0.01, 0.01), 5),
                       email, statut, t.strftime("%Y-%m-%d %H:%M:%S"), maj.strftime("%Y-%m-%d %H:%M:%S")))
    ecrire(f"{sortie}/signalements.csv", ["id", "titre", "description", "categorie", "quartier", "latitude", "longitude",
                                          "auteur_email", "statut", "date_creation", "date_maj"], lignes)
    print(f"{sortie} : {len(quartiers)} quartiers, {len(CATEGORIES)} catégories, {len(lignes)} signalements")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--graine", type=int, default=2026)
    p.add_argument("--sortie", default="data/jeu")
    p.add_argument("--nombre", type=int, default=2000)
    a = p.parse_args()
    generer(a.graine, a.sortie, a.nombre, datetime(2025, 9, 1, 7))
