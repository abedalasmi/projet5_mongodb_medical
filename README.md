# Projet 5 - Migration de données médicales vers MongoDB

## 1. Contexte du projet

Ce projet a pour objectif de mettre en place un système de stockage NoSQL sécurisé et performant pour des données médicales.

Le dataset utilisé contient des données synthétiques de santé : patients, admissions hospitalières, médecins, hôpitaux, assurances, traitements et résultats de tests.

L'objectif principal est de migrer ces données depuis un fichier CSV vers une base MongoDB, en utilisant un script Python et un environnement Docker Compose.

---

## 2. Objectifs

Les objectifs du projet sont les suivants :

- lire un fichier CSV contenant des données médicales ;
- contrôler la qualité des données ;
- supprimer les doublons ;
- nettoyer les noms de colonnes ;
- convertir les colonnes de dates ;
- migrer les données nettoyées vers MongoDB ;
- lancer MongoDB dans un conteneur Docker ;
- visualiser les données avec Mongo Express ;
- documenter le schéma de la base ;
- mettre en place une authentification MongoDB simple.

---

## 3. Structure du projet

```text
projet5_mongodb_medical/
│
├── data/
│   ├── raw/
│   │   └── healthcare_dataset.csv
│   └── processed/
│       └── healthcare_dataset_clean.csv
│
├── docs/
│   └── schema_base.md
│
├── scripts/
│   └── migrate.py
│
├── mongo-init/
│
├── presentation/
│
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 4. Technologies utilisées

| Technologie | Utilité |
|---|---|
| Python | Lecture, nettoyage et migration des données |
| Pandas | Manipulation du fichier CSV |
| PyMongo | Connexion et insertion des données dans MongoDB |
| MongoDB | Base de données NoSQL orientée documents |
| Mongo Express | Interface web pour visualiser MongoDB |
| Docker | Conteneurisation des services |
| Docker Compose | Lancement de MongoDB et Mongo Express |

---

## 5. Prérequis

Avant de lancer le projet, il faut installer :

- Python 3.11 ou supérieur ;
- Docker Desktop ;
- Git ;
- Visual Studio Code.

Vérifier les installations :

```powershell
py --version
docker --version
docker compose version
git --version
```

---

## 6. Installation des dépendances Python

Installer les librairies nécessaires avec :

```powershell
py -m pip install -r requirements.txt
```

Le fichier `requirements.txt` contient :

```text
pandas
pymongo
python-dotenv
```
### Configuration des variables d'environnement

Le projet utilise un fichier `.env` pour stocker les identifiants MongoDB et Mongo Express.

Créer le fichier `.env` à partir du modèle :

```powershell
Copy-Item .env.example .env
```

Le fichier `.env` n'est pas versionné dans Git afin d'éviter d'exposer des identifiants sensibles.

Le fichier `.env.example` sert uniquement de modèle.
---

## 7. Lancement de MongoDB avec Docker Compose

Lancer les services :

```powershell
docker compose up -d
```

Vérifier que les conteneurs sont actifs :

```powershell
docker ps
```

Les conteneurs attendus sont :

```text
projet5_mongodb
projet5_mongo_express
```

---

## 8. Accès à Mongo Express

Mongo Express est disponible dans le navigateur à l'adresse suivante :

```text
http://localhost:8081
```

Identifiants :

```text
Username : admin
Password : admin_password
```

---

## 9. Migration des données

Le script de migration se trouve dans :

```text
scripts/migrate.py
```

Pour lancer la migration :

```powershell
py scripts\migrate.py
```

Le script effectue les étapes suivantes :

1. chargement du fichier CSV brut ;
2. affichage des informations principales du dataset ;
3. vérification des valeurs manquantes ;
4. détection des doublons ;
5. suppression des doublons ;
6. nettoyage des noms de colonnes ;
7. conversion des colonnes de dates ;
8. sauvegarde d'un fichier CSV nettoyé ;
9. transformation des lignes en documents MongoDB ;
10. insertion dans la collection `patients` ;
11. création d'index ;
12. vérification du nombre de documents insérés.

---

## 10. Résultat de la migration

Le fichier brut contient :

```text
55 500 lignes
```

Le contrôle qualité a détecté :

```text
534 doublons
```

Après nettoyage, le nombre de documents insérés dans MongoDB est :

```text
54 966 documents
```

Base MongoDB créée :

```text
medical_db
```

Collection créée :

```text
patients
```

---

## 11. Schéma de la base MongoDB

Le schéma de la base est documenté dans :

```text
docs/schema_base.md
```

La collection principale est :

```text
patients
```

Chaque document représente une admission médicale issue du dataset.

Exemple de champs :

```text
name
age
gender
blood_type
medical_condition
date_of_admission
doctor
hospital
insurance_provider
billing_amount
room_number
admission_type
discharge_date
medication
test_results
```

---

## 12. Authentification MongoDB

MongoDB est lancé avec un utilisateur administrateur défini dans le fichier `docker-compose.yml`.

Identifiants MongoDB :

```text
Utilisateur : admin
Mot de passe : admin_password
Base d'authentification : admin
```

URI de connexion utilisée par le script Python :

```text
mongodb://admin:admin_password@localhost:27017/?authSource=admin
```

---

## 13. Rôles utilisateurs

Dans cette première version, un utilisateur administrateur est utilisé pour initialiser et gérer la base.

| Rôle | Description |
|---|---|
| admin | Peut administrer MongoDB, créer des bases, écrire et lire les données |
| migrator | Rôle prévu pour exécuter uniquement la migration |
| reader | Rôle prévu pour consulter les données en lecture seule |

Amélioration prévue : créer des utilisateurs séparés pour limiter les droits selon les usages.

---

## 14. Index créés

Le script crée des index sur les champs suivants :

```js
db.patients.createIndex({ name: 1 })
db.patients.createIndex({ medical_condition: 1 })
db.patients.createIndex({ date_of_admission: 1 })
db.patients.createIndex({ hospital: 1 })
```

Ces index permettent d'améliorer les performances des recherches fréquentes.

---

## 15. Commandes utiles

Arrêter les conteneurs sans supprimer les données :

```powershell
docker compose down
```

Relancer les conteneurs :

```powershell
docker compose up -d
```

Afficher les conteneurs actifs :

```powershell
docker ps
```

Afficher l'état Git :

```powershell
git status
```

---

## 16. Limites et améliorations possibles

Limites actuelles :

- les identifiants sont écrits directement dans le `docker-compose.yml` ;
- un seul utilisateur MongoDB est utilisé ;
- le projet est exécuté localement ;
- le déploiement cloud n'est pas encore réalisé.

Améliorations possibles :

- utiliser un fichier `.env` pour les identifiants ;
- créer des rôles MongoDB séparés ;
- ajouter des tests automatisés ;
- ajouter une documentation AWS ;
- préparer un déploiement sur Amazon ECS ou Amazon DocumentDB ;
- ajouter des sauvegardes automatiques.

---

## 17. Auteur

Projet réalisé dans le cadre du parcours Data Engineer OpenClassrooms.

Auteur : Abed AL ASMI