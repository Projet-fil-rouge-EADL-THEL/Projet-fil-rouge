"""Charge un jeu de données CSV dans la base du service (SQLite par défaut, PostgreSQL via DATABASE_URL).

Usage :
    python -m data.charger data/jeu
"""
import csv, sys
from app.db import Base, engine, SessionLocal
from app.models import Quartier, Categorie, Signalement


def lire(chemin):
    with open(chemin, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=";"))


def charger(dossier):
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    qs = {r["code"]: Quartier(code=r["code"], nom=r["nom"], habitants=int(r["habitants"])) for r in lire(f"{dossier}/quartiers.csv")}
    cs = {r["code"]: Categorie(code=r["code"], libelle=r["libelle"], service=r["service"]) for r in lire(f"{dossier}/categories.csv")}
    db.add_all(list(qs.values()) + list(cs.values()))
    db.flush()
    for r in lire(f"{dossier}/signalements.csv"):
        db.add(Signalement(titre=r["titre"], description=r["description"], categorie_id=cs[r["categorie"]].id,
                           quartier_id=qs[r["quartier"]].id, latitude=float(r["latitude"]), longitude=float(r["longitude"]),
                           auteur_email=r["auteur_email"] or None, statut=r["statut"],
                           date_creation=r["date_creation"], date_maj=r["date_maj"]))
    db.commit()
    print(f"{len(qs)} quartiers, {len(cs)} catégories, {db.query(Signalement).count()} signalements chargés")
    db.close()


if __name__ == "__main__":
    charger(sys.argv[1] if len(sys.argv) > 1 else "data/jeu")
