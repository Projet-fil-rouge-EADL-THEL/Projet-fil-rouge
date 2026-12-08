# Novaria · Signalement citoyen

Service pilote du projet Novaria Core (EADL 1re année, blocs 1 à 4). Il permet aux habitants de Novaria de signaler un incident sur la voie publique et aux agents de la ville de suivre son traitement.

Ce service est le fil commun des quatre contributions : il est modélisé et fait évoluer en BC01 (Architecture), son évolution est pilotée en BC02 (Governance), il est livré en BC03 (Delivery Platform) et hébergé en BC04 (Cloud Foundation).

## Contenu

| Élément | Rôle |
|---|---|
| `app/` | API REST (FastAPI, SQLAlchemy) |
| `data/generer_donnees.py` | Génère un jeu de données fictives (bibliothèque standard uniquement) |
| `data/charger.py` | Charge un jeu de données dans la base |
| `data/jeu/` | Jeu de données de référence (graine 2026, 2 000 signalements depuis le 01/09/2025) |
| `tests/` | Tests automatisés |
| `contrat/contrat_reference_v1.json` | Contrat de l'API (OpenAPI), version de référence |
| `Dockerfile`, `docker-compose.yml` | Exécution en conteneurs avec PostgreSQL |

## Démarrage local (SQLite)

```
pip install -r requirements.txt
python -m data.charger data/jeu
uvicorn app.main:app --reload
```

L'API est alors disponible sur http://localhost:8000 et sa documentation sur http://localhost:8000/docs.

## Démarrage en conteneurs (PostgreSQL)

```
docker compose up -d --build
```

## Tests

```
python -m pytest
```

## Régénérer les données

```
python data/generer_donnees.py --graine 2026 --sortie data/jeu --nombre 2000
```

Les quartiers (Q01 à Q12) et les coordonnées sont cohérents avec les données de la ville utilisées en deuxième année.

## Points d'accès

| Méthode | Chemin | Rôle |
|---|---|---|
| GET | `/health` | État du service |
| GET | `/quartiers` | Liste des 12 quartiers |
| GET | `/categories` | Catégories de signalement et service responsable |
| POST | `/signalements` | Créer un signalement |
| GET | `/signalements` | Lister et filtrer (statut, quartier, catégorie, pagination) |
| GET | `/signalements/{id}` | Détail d'un signalement |
| PATCH | `/signalements/{id}/statut` | Changer le statut (agents) |
| GET | `/statistiques` | Nombre de signalements par quartier et par statut |

Cycle de vie d'un signalement : `nouveau` → `pris_en_charge` → `resolu`, ou `rejete` depuis `nouveau` ou `pris_en_charge`.

## Avertissement

Ce service est volontairement perfectible. Le code, les tests, la sécurité et la documentation font partie de ce que vous analyserez et améliorerez au fil des blocs. Toutes les données sont fictives.
