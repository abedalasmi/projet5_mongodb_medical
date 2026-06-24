# Projet 5 - Migration de données médicales vers MongoDB

## 1. Contexte du projet

Ce projet a pour objectif de mettre en place un système de stockage NoSQL sécurisé, maintenable et performant pour des données médicales.

Le dataset utilisé contient des données synthétiques de santé : patients, admissions hospitalières, médecins, hôpitaux, assurances, traitements et résultats de tests.

L’objectif principal est de migrer ces données depuis un fichier CSV vers une base MongoDB, en utilisant un script Python et un environnement Docker Compose.

---

## 2. Objectifs du projet

Les objectifs du projet sont les suivants :

* lire un fichier CSV contenant des données médicales ;
* contrôler la qualité et l’intégrité des données ;
* supprimer les doublons ;
* nettoyer les noms de colonnes ;
* convertir les colonnes de dates ;
* migrer les données nettoyées vers MongoDB ;
* lancer MongoDB avec Docker Compose ;
* visualiser les données avec Mongo Express ;
* documenter le schéma de la base ;
* mettre en place une authentification MongoDB ;
* créer des rôles utilisateurs avec des droits séparés ;
* documenter les contrôles de sécurité ;
* documenter les requêtes MongoDB de base ;
* documenter la sauvegarde et la restauration ;
* vérifier l’utilisation des index pour les performances ;
* documenter les possibilités d’évolution vers AWS sans réaliser de déploiement cloud.

---

## 3. Structure du projet

```text
projet5_mongodb_medical/
│
├── backups/
│   └── medical_db.archive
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
│   ├── controle_integrite.md
│   ├── requetes_mongodb.md
│   ├── sauvegarde_restauration.md
│   ├── controle_performances_index.md
│   └── recherche_aws.md
│
├── mongo-init/
│   └── init-users.js
│
├── presentation/
│   └── captures/
│
├── scripts/
│   ├── migrate.py
│   └── check_integrity.py
│
├── docker-compose.yml
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

Le fichier `.env` est utilisé localement mais n’est pas versionné dans Git.

Les dossiers `backups/` et `presentation/captures/` sont également ignorés par Git, car ils peuvent contenir des fichiers locaux ou des données sensibles.

---

## 4. Technologies utilisées

| Technologie    | Utilité                                               |
| -------------- | ----------------------------------------------------- |
| Python         | Lecture, nettoyage, contrôle et migration des données |
| Pandas         | Manipulation du fichier CSV                           |
| PyMongo        | Connexion et insertion des données dans MongoDB       |
| python-dotenv  | Chargement des variables d’environnement              |
| MongoDB        | Base de données NoSQL orientée documents              |
| Mongo Express  | Interface web pour visualiser MongoDB                 |
| Docker         | Conteneurisation des services                         |
| Docker Compose | Lancement de MongoDB et Mongo Express                 |
| Git            | Versionnement du projet                               |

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

Le fichier `requirements.txt` contient les dépendances Python nécessaires au projet.

---

## 7. Configuration des variables d’environnement

Le projet utilise un fichier `.env` pour stocker les identifiants MongoDB et Mongo Express.

Créer le fichier `.env` à partir du modèle :

```powershell
Copy-Item .env.example .env
```

Le fichier `.env` n’est pas versionné dans Git afin d’éviter d’exposer des identifiants sensibles.

Le fichier `.env.example` sert uniquement de modèle.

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

L’utilisateur `migrator` est utilisé par le script Python pour insérer les données dans MongoDB.

---

## 8. Lancement de MongoDB avec Docker Compose

Lancer les services :

```powershell
docker compose up -d
```

Dans cette version du projet, Docker Compose lance :

* MongoDB ;
* Mongo Express.

Le script Python de migration est exécuté depuis la machine locale, avec les dépendances indiquées dans `requirements.txt`.

Ce choix permet de garder une démonstration simple et facilement reproductible. Une amélioration possible serait d’ajouter un service Docker dédié à la migration pour exécuter le script directement dans un conteneur.

Vérifier que les conteneurs sont actifs :

```powershell
docker compose ps
```

Les conteneurs attendus sont :

```text
projet5_mongodb
projet5_mongo_express
```

---

## 9. Accès à Mongo Express

Mongo Express est disponible dans le navigateur à l’adresse suivante :

```text
http://localhost:8081
```

Mongo Express permet de visualiser la base MongoDB, les collections et les documents insérés.

Les identifiants sont définis dans le fichier `.env`.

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
3. contrôle des valeurs manquantes ;
4. détection des doublons ;
5. suppression des doublons ;
6. nettoyage des noms de colonnes ;
7. conversion des colonnes de dates ;
8. sauvegarde du fichier CSV nettoyé ;
9. transformation des lignes en documents MongoDB ;
10. insertion dans la collection `patients` ;
11. création des index ;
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

## 12. Contrôle d’intégrité

Un script de contrôle d’intégrité a été ajouté afin de vérifier la cohérence des données avant et après migration.

Le script se trouve dans :

```text
scripts/check_integrity.py
```

Pour lancer le contrôle :

```powershell
py scripts\check_integrity.py
```

Ce script vérifie notamment :

* la présence du CSV brut ;
* la présence du CSV nettoyé ;
* les colonnes attendues ;
* l’absence de doublons dans le fichier nettoyé ;
* les valeurs manquantes ;
* les types des colonnes ;
* la cohérence entre le nombre de lignes du CSV nettoyé et le nombre de documents MongoDB.

Résultat attendu :

```text
Cohérence CSV nettoyé / MongoDB : OK
Contrôle d'intégrité terminé avec succès.
```

Le contrôle d’intégrité est documenté dans :

```text
docs/controle_integrite.md
```

---

## 13. Schéma de la base MongoDB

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

## 14. Authentification MongoDB

MongoDB est lancé avec un utilisateur administrateur défini à partir des variables d’environnement.

L’utilisateur administrateur est réservé à l’administration de MongoDB.

Le script Python utilise un utilisateur dédié à la migration :

```text
Utilisateur : migrator
Rôle : readWrite
Base d’authentification : medical_db
```

L’URI de connexion utilisée par le script Python est chargée depuis le fichier `.env` grâce à la variable :

```text
MONGO_URI
```

Cela évite d’écrire directement les identifiants dans le code Python.

---

## 15. Rôles utilisateurs

Le projet utilise plusieurs utilisateurs MongoDB afin de limiter les droits selon les usages.

| Utilisateur | Rôle MongoDB   | Description                                                     |
| ----------- | -------------- | --------------------------------------------------------------- |
| admin       | administrateur | Utilisateur réservé à l’administration de MongoDB               |
| migrator    | readWrite      | Utilisateur utilisé pour exécuter la migration des données      |
| reader      | read           | Utilisateur utilisé pour consulter les données en lecture seule |

Les utilisateurs `migrator` et `reader` sont créés automatiquement au premier démarrage de MongoDB grâce au fichier :

```text
mongo-init/init-users.js
```

Cette séparation des rôles permet d’appliquer le principe du moindre privilège.

Les contrôles des rôles sont documentés dans :

```text
docs/controle_roles.md
```

---

## 16. Requêtes MongoDB de contrôle

Des exemples de requêtes MongoDB sont documentés afin de montrer les opérations de base sur la collection `patients`.

Le document se trouve dans :

```text
docs/requetes_mongodb.md
```

Il présente des exemples de requêtes de type :

* Create ;
* Read ;
* Update ;
* Delete.

Ces requêtes servent uniquement à démontrer la manipulation de la base MongoDB.

Les opérations d’écriture doivent être exécutées avec un utilisateur ayant les droits nécessaires, comme `migrator`.

L’utilisateur `reader` est limité à la lecture seule.

---

## 17. Index créés

Le script crée des index sur les champs suivants :

```javascript
db.patients.createIndex({ name: 1 })
db.patients.createIndex({ medical_condition: 1 })
db.patients.createIndex({ date_of_admission: 1 })
db.patients.createIndex({ hospital: 1 })
```

Ces index permettent d’améliorer les performances des recherches fréquentes.

Le contrôle de performance a confirmé l’utilisation de l’index `medical_condition_1` avec un plan d’exécution de type `IXSCAN`.

Le contrôle des index est documenté dans :

```text
docs/controle_performances_index.md
```

---

## 18. Sauvegarde et restauration

Une procédure de sauvegarde et de restauration MongoDB est documentée dans :

```text
docs/sauvegarde_restauration.md
```

La sauvegarde est réalisée avec :

```text
mongodump
```

La restauration est réalisée avec :

```text
mongorestore
```

Le dossier local utilisé pour les sauvegardes est :

```text
backups/
```

Ce dossier est ignoré par Git afin d’éviter de versionner des fichiers de sauvegarde.

---

## 19. Recherche AWS

Une recherche AWS est documentée dans :

```text
docs/recherche_aws.md
```

Cette partie ne réalise pas de déploiement cloud.

Elle documente les possibilités d’évolution du projet vers AWS, notamment :

* création d’un compte AWS ;
* principes de tarification ;
* Amazon S3 pour les fichiers et sauvegardes ;
* Amazon DocumentDB pour une base compatible MongoDB managée ;
* Amazon ECS pour exécuter des conteneurs Docker ;
* CloudWatch pour les logs, métriques et alertes.

Cette documentation permet d’expliquer comment le projet pourrait évoluer vers une architecture cloud sans créer de ressources AWS.

---

## 20. Commandes utiles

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
docker compose ps
```

Afficher les logs MongoDB :

```powershell
docker logs projet5_mongodb
```

Lancer la migration :

```powershell
py scripts\migrate.py
```

Lancer le contrôle d’intégrité :

```powershell
py scripts\check_integrity.py
```

Afficher l’état Git :

```powershell
git status
```

Afficher l’historique Git :

```powershell
git log --oneline --all
```

---

## 21. Documents de contrôle

Les procédures de contrôle et de maintenance sont documentées dans le dossier `docs`.

| Document                              | Objectif                                                    |
| ------------------------------------- | ----------------------------------------------------------- |
| `docs/schema_base.md`                 | Décrire la structure de la base MongoDB                     |
| `docs/controle_roles.md`              | Vérifier les rôles et droits utilisateurs MongoDB           |
| `docs/controle_integrite.md`          | Documenter le contrôle d’intégrité avant et après migration |
| `docs/requetes_mongodb.md`            | Présenter des exemples de requêtes MongoDB de type CRUD     |
| `docs/sauvegarde_restauration.md`     | Documenter la sauvegarde et la restauration de la base      |
| `docs/controle_performances_index.md` | Vérifier les index et les performances des requêtes         |
| `docs/recherche_aws.md`               | Documenter les options AWS sans déploiement cloud           |

Ces documents permettent de justifier la sécurité, la maintenance, l’intégrité, les performances et l’évolution possible du système de stockage.

---

## 22. Limites et améliorations possibles

Limites actuelles :

* le projet est exécuté localement pour la démonstration ;
* les sauvegardes sont déclenchées manuellement ;
* le script Python de migration est lancé depuis la machine locale ;
* la partie AWS est documentée mais non déployée.

Améliorations possibles :

* ajouter un service Docker dédié au script de migration ;
* automatiser les sauvegardes MongoDB ;
* ajouter davantage de tests automatisés ;
* préparer une évolution vers AWS avec S3, DocumentDB, ECS et CloudWatch ;
* renforcer la gestion des secrets dans un environnement cloud.

---

## 23. Auteur

Projet réalisé dans le cadre du parcours Data Engineer OpenClassrooms.

Auteur : Abed AL ASMI
