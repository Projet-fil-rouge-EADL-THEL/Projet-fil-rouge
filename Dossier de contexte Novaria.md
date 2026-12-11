# Dossier de contexte - Ville de Novaria

**Document remis aux étudiants au début de chaque projet (EC05 et EC06).**

## 1. La ville

Novaria est une métropole fictive de 250 000 habitants, répartie en 12 quartiers. Depuis 2022, la ville mène un programme « Ville intelligente » autour de trois priorités :

1. **Mobilité** : réduire les embouteillages et le temps passé à chercher une place de stationnement.
2. **Sobriété énergétique** : diminuer de 20 % la consommation des bâtiments municipaux et de l'éclairage public d'ici 2030.
3. **Qualité de vie** : mieux informer les habitants et réagir plus vite aux épisodes de pollution.

## 2. Le socle numérique : Novaria Core et UrbanHub

**UrbanHub** est l'écosystème numérique de la ville : application mobile citoyenne, portail des services municipaux, outils des agents.

**Novaria Core** est la plateforme centrale d'UrbanHub. Elle fournit :

| Brique | Rôle |
|---|---|
| Architecture | Services centraux, référentiels de données (quartiers, équipements, capteurs) |
| Gouvernance | Pilotage du programme, indicateurs, gestion des risques |
| Plateforme DevOps | GitLab, conteneurs, Kubernetes, qualité logicielle |
| Fondation cloud | Hébergement, sécurité, supervision, sauvegardes |

Novaria Core est en production. Les étudiants l'utilisent comme socle existant : ils n'ont pas à le reconstruire.

## 3. Les capteurs et les données

| Domaine | Équipements | Fréquence |
|---|---|---|
| Trafic routier | 40 boucles de comptage | Toutes les heures (historique), toutes les 10 secondes (temps réel) |
| Stationnement | 8 parkings publics, 4 200 places | Toutes les heures |
| Transports | 6 lignes de navettes électriques | Fréquentation journalière |
| Énergie | 35 bâtiments municipaux, éclairage public | Relevé journalier |
| Météo | 1 station municipale | Journalière |
| Événements | Agenda culturel et sportif de la ville | Au fil de l'eau |


## 4. Les acteurs

| Acteur | Attentes |
|---|---|
| Élus (maire, adjoint mobilité, adjointe transition écologique) | Indicateurs clairs pour décider, communication aux habitants |
| Direction « Ville intelligente » (commanditaire) | Observatoire fiable, services en production, preuves d'impact |
| Services techniques (voirie, bâtiments, transports) | Outils simples, alertes exploitables |
| Équipe d'exploitation Novaria Core | Solutions documentées, supervisées, maintenables |
| Délégué à la protection des données (DPO) | Conformité RGPD, traçabilité |
| Habitants | Information fiable et en temps utile via l'application UrbanHub |

## 5. Les nouveaux services du bloc 5

| Épreuve | Service UrbanHub |
|---|---|
| EC05 | **Observatoire Novaria** : entrepôt de données, traitements Big Data, tableaux de bord, automatisation RPA |
| EC06 | **Prévisions Novaria** : modèle de prévision de l'occupation des parkings et du trafic à J+1, en production |

## 6. Contraintes communes

- Les données personnelles sont exclues ou pseudonymisées.
- Toute solution doit être documentée et pouvoir être reprise par l'équipe d'exploitation.
- L'impact environnemental des traitements doit rester proportionné au besoin (sobriété numérique).
- L'accessibilité des tableaux de bord et de l'application est un critère de qualité.
