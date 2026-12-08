import os, json, re
from datetime import datetime
from fastapi import FastAPI, Depends, HTTPException, Header
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.orm import Session

from .db import Base, engine, get_db
from .models import Quartier, Categorie, Signalement

app = FastAPI(title="Novaria - Signalement citoyen", version="1.0.0",
              description="Service pilote UrbanHub : signalement d'incidents sur la voie publique.")

Base.metadata.create_all(bind=engine)

AGENT_TOKEN = "novaria-agent-2026"


class SignalementIn(BaseModel):
    titre: str
    description: str = ""
    categorie: str
    quartier: str
    latitude: float = None
    longitude: float = None
    auteur_email: str = None


class StatutIn(BaseModel):
    statut: str
    commentaire: str = None


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/quartiers")
def quartiers(db: Session = Depends(get_db)):
    return [{"code": q.code, "nom": q.nom, "habitants": q.habitants} for q in db.query(Quartier).order_by(Quartier.code).all()]


@app.get("/categories")
def categories(db: Session = Depends(get_db)):
    return [{"code": c.code, "libelle": c.libelle, "service": c.service} for c in db.query(Categorie).order_by(Categorie.code).all()]


@app.post("/signalements", status_code=201)
def creer(s: SignalementIn, db: Session = Depends(get_db)):
    # validation
    if len(s.titre.strip()) < 5:
        raise HTTPException(400, "titre trop court")
    if len(s.titre) > 120:
        raise HTTPException(400, "titre trop long")
    cat = db.query(Categorie).filter(Categorie.code == s.categorie).first()
    if cat is None:
        raise HTTPException(400, "categorie inconnue")
    q = db.query(Quartier).filter(Quartier.code == s.quartier).first()
    if q is None:
        raise HTTPException(400, "quartier inconnu")
    if s.latitude is not None:
        if s.latitude < 45.70 or s.latitude > 45.90:
            raise HTTPException(400, "position hors de Novaria")
    if s.longitude is not None:
        if s.longitude < 1.15 or s.longitude > 1.35:
            raise HTTPException(400, "position hors de Novaria")
    if s.auteur_email is not None and not re.match(r".+@.+", s.auteur_email):
        raise HTTPException(400, "email invalide")
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    sig = Signalement(titre=s.titre.strip(), description=s.description, categorie_id=cat.id, quartier_id=q.id,
                      latitude=s.latitude, longitude=s.longitude, auteur_email=s.auteur_email,
                      statut="nouveau", date_creation=now, date_maj=now)
    db.add(sig)
    db.commit()
    db.refresh(sig)
    return {"id": sig.id, "titre": sig.titre, "statut": sig.statut, "date_creation": sig.date_creation}


@app.get("/signalements")
def lister(statut: str = None, quartier: str = None, categorie: str = None, page: int = 1, taille: int = 20, db: Session = Depends(get_db)):
    d = db.query(Signalement, Categorie, Quartier).join(Categorie, Signalement.categorie_id == Categorie.id).join(Quartier, Signalement.quartier_id == Quartier.id)
    if statut:
        if statut in ["nouveau", "pris_en_charge", "resolu", "rejete"]:
            d = d.filter(Signalement.statut == statut)
        else:
            raise HTTPException(400, "statut inconnu")
    if quartier:
        d = d.filter(Quartier.code == quartier)
    if categorie:
        d = d.filter(Categorie.code == categorie)
    total = d.count()
    tmp = d.order_by(Signalement.id.desc()).offset((page - 1) * taille).limit(taille).all()
    res = []
    for x in tmp:
        sig, cat, q = x
        item = {}
        item["id"] = sig.id
        item["titre"] = sig.titre
        item["description"] = sig.description
        item["categorie"] = cat.code
        item["quartier"] = q.code
        item["latitude"] = sig.latitude
        item["longitude"] = sig.longitude
        item["auteur_email"] = sig.auteur_email
        item["statut"] = sig.statut
        item["date_creation"] = sig.date_creation
        item["date_maj"] = sig.date_maj
        res.append(item)
    return {"total": total, "page": page, "taille": taille, "resultats": res}


@app.get("/signalements/{id}")
def detail(id: int, db: Session = Depends(get_db)):
    x = db.query(Signalement, Categorie, Quartier).join(Categorie, Signalement.categorie_id == Categorie.id).join(Quartier, Signalement.quartier_id == Quartier.id).filter(Signalement.id == id).first()
    if x is None:
        raise HTTPException(404, "signalement introuvable")
    sig, cat, q = x
    item = {}
    item["id"] = sig.id
    item["titre"] = sig.titre
    item["description"] = sig.description
    item["categorie"] = cat.code
    item["quartier"] = q.code
    item["latitude"] = sig.latitude
    item["longitude"] = sig.longitude
    item["auteur_email"] = sig.auteur_email
    item["statut"] = sig.statut
    item["date_creation"] = sig.date_creation
    item["date_maj"] = sig.date_maj
    item["commentaire_agent"] = sig.commentaire_agent
    return item


@app.patch("/signalements/{id}/statut")
def changer_statut(id: int, s: StatutIn, x_agent_token: str = Header(None), db: Session = Depends(get_db)):
    if x_agent_token != AGENT_TOKEN:
        raise HTTPException(401, "jeton agent invalide")
    sig = db.query(Signalement).filter(Signalement.id == id).first()
    if sig is None:
        raise HTTPException(404, "signalement introuvable")
    if s.statut not in ["nouveau", "pris_en_charge", "resolu", "rejete"]:
        raise HTTPException(400, "statut inconnu")
    if sig.statut == "nouveau" and s.statut not in ["pris_en_charge", "rejete"]:
        raise HTTPException(409, "transition interdite")
    if sig.statut == "pris_en_charge" and s.statut not in ["resolu", "rejete"]:
        raise HTTPException(409, "transition interdite")
    if sig.statut in ["resolu", "rejete"]:
        raise HTTPException(409, "transition interdite")
    sig.statut = s.statut
    sig.commentaire_agent = s.commentaire
    sig.date_maj = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    db.commit()
    return {"id": sig.id, "statut": sig.statut, "date_maj": sig.date_maj}


@app.get("/statistiques")
def statistiques(quartier: str = None, db: Session = Depends(get_db)):
    sql = "SELECT q.code AS quartier, s.statut AS statut, COUNT(*) AS nb FROM signalements s JOIN quartiers q ON q.id = s.quartier_id"
    if quartier:
        sql += f" WHERE q.code = '{quartier}'"
    sql += " GROUP BY q.code, s.statut ORDER BY q.code, s.statut"
    rows = db.execute(text(sql)).fetchall()
    return [{"quartier": r[0], "statut": r[1], "nombre": r[2]} for r in rows]
