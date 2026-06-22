# Projet 5 - Migration de données médicales vers MongoDB

## 1. Contexte du projet

Ce projet a pour objectif de mettre en place un système de stockage NoSQL sécurisé, maintenable et performant pour des données médicales.

Le dataset utilisé contient des données synthétiques de santé : patients, admissions hospitalières, médecins, hôpitaux, assurances, traitements et résultats de tests.

L'objectif principal est de migrer ces données depuis un fichier CSV vers une base MongoDB, en utilisant un script Python et un environnement Docker Compose.

---

## 2. Objectifs

Les objectifs du projet sont les suivants :

* lire un fichier CSV contenant des données médicales ;
* contrôler la qualité des données ;
* supprimer les doublons ;
* nettoyer les noms de colonnes ;
* convertir les colonnes de dates ;
* migrer les données nettoyées vers MongoDB ;
* lancer MongoDB dans un conteneur Docker ;
* visualiser les données avec Mongo Express ;
* documenter le schéma de la base ;
* mettre en place une authentification MongoDB ;
* créer des rôles utilisateurs avec des droits séparés ;
* documenter les contrôles de sécurité ;
* documenter la sauvegarde et la restauration ;
* vérifier l'utilisation des index pour les performances.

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
│   ├── schema_base.md
│   ├── controle_roles.md
│   ├── sauvegarde_restauration.md
│   └── controle_performances_index.md
│
├── mongo-init/
│   └── init-users.js
│
├── presentation/
│
├── scripts/
│   └── migrate.py
│
├── docker-compose.yml
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

Le fichier `.env` est utilisé localement mais n'est pas versionné dans Git.

Le dossier `backups/` est également ignoré par Git afin d'éviter de versionner des sauvegardes de base de données.

---

## 4. Technologies utilisées

| Technologie    | Utilité                                         |
| -------------- | ----------------------------------------------- |
| Python         | Lecture, nettoyage et migration des données     |
| Pandas         | Manipulation du fichier CSV                     |
| PyMongo        | Connexion et insertion des données dans MongoDB |
| python-dotenv  | Chargement des variables d'environnement        |
| MongoDB        | Base de données NoSQL orientée documents        |
| Mongo Express  | Interface web pour visualiser MongoDB           |
| Docker         | Conteneurisation des services                   |
| Docker Compose | Lancement de MongoDB et Mongo Express           |
| Git            | Versionnement du projet                         |

---

## 5. Prérequis

Avant de lancer le projet, il faut installer :

* Python 3.11 ou supérieur ;
* Docker Desktop ;
* Git ;
* Visual Studio Code.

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

---

## 7. Configuration des variables d'environnement

Le projet utilise un fichier `.env` pour stocker les identifiants MongoDB et Mongo Express.

Créer le fichier `.env` à partir du modèle :

```powershell
Copy-Item .env.example .env
```

Le fichier `.env` n'est pas versionné dans Git afin d'éviter d'exposer des identifiants sensibles.

Le fichier `.env.example` sert uniquement de modèle.

Les valeurs ci-dessous sont des exemples pour l’environnement local. Elles peuvent être modifiées dans le fichier `.env` selon le besoin.

Exemple de variables utilisées :

```text
MONGO_ROOT_USERNAME=admin
MONGO_ROOT_PASSWORD=change_me_admin_password
MONGO_DATABASE=medical_db

MONGO_EXPRESS_USERNAME=admin
MONGO_EXPRESS_PASSWORD=change_me_mongo_express_password

MONGO_MIGRATOR_USERNAME=migrator
MONGO_MIGRATOR_PASSWORD=change_me_migrator_password

MONGO_READER_USERNAME=reader
MONGO_READER_PASSWORD=change_me_reader_password

MONGO_URI=mongodb://migrator:change_me_migrator_password@localhost:27017/medical_db?authSource=medical_db
```

L'utilisateur `migrator` est utilisé par le script Python pour insérer les données dans MongoDB.

---

## 8. Lancement de MongoDB avec Docker Compose

Lancer les services :

```powershell
docker compose up -d
```
Dans cette version du projet, Docker Compose permet de lancer MongoDB et Mongo Express. Le script Python de migration est exécuté depuis la machine locale, avec les dépendances indiquées dans `requirements.txt`.

J’ai fait ce choix pour garder une démonstration simple et facile à expliquer. Une amélioration possible serait d’ajouter un service Docker dédié à la migration pour exécuter le script directement dans un conteneur.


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

## 9. Accès à Mongo Express

Mongo Express est disponible dans le navigateur à l'adresse suivante :

```text
http://localhost:8081
```

Identifiants utilisés en local :

```text
Username : admin
Password : change_me_mongo_express_password
```

Ces identifiants sont définis dans le fichier `.env`.

Mongo Express permet de visualiser la base MongoDB, les collections et les documents insérés.

---

## 10. Migration des données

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

## 11. Résultat de la migration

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

## 12. Schéma de la base MongoDB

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

## 13. Authentification MongoDB

MongoDB est lancé avec un utilisateur administrateur défini à partir des variables d'environnement.

Exemple d'identifiants administrateur utilisés en local :

```text
Utilisateur : admin
Mot de passe : change_me_admin_password
Base d'authentification : admin
```

L'utilisateur administrateur est réservé à l'administration de MongoDB.

Le script Python utilise un utilisateur dédié à la migration :

```text
Utilisateur : migrator
Rôle : readWrite
Base d'authentification : medical_db
```

URI de connexion utilisée par le script Python :

```text
mongodb://migrator:change_me_migrator_password@localhost:27017/medical_db?authSource=medical_db
```

Dans le projet, cette URI est chargée depuis le fichier `.env` grâce à la variable :

```text
MONGO_URI
```

Cela évite d'écrire directement les identifiants dans le code Python et permet d'utiliser un utilisateur dédié à la migration.

---

## 14. Rôles utilisateurs

Le projet utilise plusieurs utilisateurs MongoDB afin de limiter les droits selon les usages.

| Utilisateur | Rôle MongoDB   | Description                                                     |
| ----------- | -------------- | --------------------------------------------------------------- |
| admin       | administrateur | Utilisateur réservé à l'administration de MongoDB               |
| migrator    | readWrite      | Utilisateur utilisé pour exécuter la migration des données      |
| reader      | read           | Utilisateur utilisé pour consulter les données en lecture seule |

Les utilisateurs `migrator` et `reader` sont créés automatiquement au démarrage de MongoDB grâce au fichier :

```text
mongo-init/init-users.js
```

Cette séparation des rôles permet d'appliquer le principe de moindre privilège.

Les contrôles des rôles sont documentés dans :

```text
docs/controle_roles.md
```

---

## 15. Index créés

Le script crée des index sur les champs suivants :

```js
db.patients.createIndex({ name: 1 })
db.patients.createIndex({ medical_condition: 1 })
db.patients.createIndex({ date_of_admission: 1 })
db.patients.createIndex({ hospital: 1 })
```

Ces index permettent d'améliorer les performances des recherches fréquentes.

Le contrôle de performance a confirmé l'utilisation de l'index `medical_condition_1` avec un plan d'exécution de type `IXSCAN`.

Le contrôle des index est documenté dans :

```text
docs/controle_performances_index.md
```

---

## 16. Sauvegarde et restauration

Une procédure de sauvegarde et de restauration MongoDB est documentée dans :

```text
docs/sauvegarde_restauration.md
```

La sauvegarde est réalisée avec `mongodump`.

La restauration est réalisée avec `mongorestore`.

Le dossier local utilisé pour les sauvegardes est :

```text
backups/
```

Ce dossier est ignoré par Git afin d'éviter de versionner des fichiers de sauvegarde.

La restauration a été testée avec succès, avec le résultat suivant :

```text
54 966 documents restaurés
0 document échoué
```

---

## 17. Commandes utiles

Arrêter les conteneurs sans supprimer les données :

```powershell
docker compose down
```

Arrêter les conteneurs et supprimer le volume MongoDB :

```powershell
docker compose down -v
```

Relancer les conteneurs :

```powershell
docker compose up -d
```

Afficher les conteneurs actifs :

```powershell
docker ps
```

Afficher les logs MongoDB :

```powershell
docker logs projet5_mongodb
```

Lancer la migration :

```powershell
py scripts\migrate.py
```

Afficher l'état Git :

```powershell
git status
```

Afficher l'historique Git :

```powershell
git log --oneline --all
```

---

## 18. Limites et améliorations possibles

Limites actuelles :

* le projet est exécuté localement pour la démonstration ;
* les sauvegardes sont déclenchées manuellement ;
* le script Python de migration est lancé depuis la machine locale ;
* les tests ne sont pas encore automatisés.

Améliorations possibles :

* ajouter un service Docker dédié au script de migration ;
* automatiser les sauvegardes MongoDB ;
* ajouter des tests automatisés ;
* préparer une évolution vers un environnement cloud, par exemple avec Amazon ECS pour les conteneurs, Amazon DocumentDB pour une base compatible MongoDB ou Amazon S3 pour stocker les sauvegardes ;
* renforcer la gestion des secrets dans un environnement cloud.


---

## 19. Documents de contrôle

Les procédures de contrôle et de maintenance sont documentées dans le dossier `docs`.

| Document                              | Objectif                                               |
| ------------------------------------- | ------------------------------------------------------ |
| `docs/schema_base.md`                 | Décrire la structure de la base MongoDB                |
| `docs/controle_roles.md`              | Vérifier les rôles et droits utilisateurs MongoDB      |
| `docs/sauvegarde_restauration.md`     | Documenter la sauvegarde et la restauration de la base |
| `docs/controle_performances_index.md` | Vérifier les index et les performances des requêtes    |

Ces documents permettent de justifier la sécurité, la maintenance et les performances du système de stockage.

---

## 20. Auteur

Projet réalisé dans le cadre du parcours Data Engineer OpenClassrooms.

Auteur : Abed AL ASMI
