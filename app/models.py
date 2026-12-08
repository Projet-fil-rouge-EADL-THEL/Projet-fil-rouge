from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text
from .db import Base


class Quartier(Base):
    __tablename__ = "quartiers"
    id = Column(Integer, primary_key=True)
    code = Column(String(8), unique=True, nullable=False)
    nom = Column(String(80), nullable=False)
    habitants = Column(Integer)


class Categorie(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True)
    code = Column(String(20), unique=True, nullable=False)
    libelle = Column(String(80), nullable=False)
    service = Column(String(80))


class Signalement(Base):
    __tablename__ = "signalements"
    id = Column(Integer, primary_key=True)
    titre = Column(String(120), nullable=False)
    description = Column(Text)
    categorie_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    quartier_id = Column(Integer, ForeignKey("quartiers.id"), nullable=False)
    latitude = Column(Float)
    longitude = Column(Float)
    auteur_email = Column(String(120))
    statut = Column(String(20), default="nouveau")
    date_creation = Column(String(30))
    date_maj = Column(String(30))
    commentaire_agent = Column(Text)
