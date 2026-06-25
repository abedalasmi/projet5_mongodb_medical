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
* ajouter des tests unitaires sur les fonctions critiques de migration ;
* supprimer les doublons ;
* nettoyer les noms de colonnes ;
* convertir les colonnes de dates ;
* migrer les données nettoyées vers MongoDB ;
* lancer MongoDB avec Docker Compose ;
* visualiser les données avec Mongo Express ;
* exécuter la migration Python dans un conteneur Docker dédié ;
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
├── data/
│   ├── raw/
│   │   └── healthcare_dataset.csv
│   └── processed/                            # généré automatiquement, ignoré par Git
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
├── scripts/
│   ├── migrate.py
│   └── check_integrity.py
│
├── tests/
│   └── test_migrate.py
│
├── docker-compose.yml
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

Le fichier `.env` est utilisé localement mais n’est pas versionné dans Git.

Les dossiers `backups/`, `presentation/`, `data/processed/` et `.pytest_cache/` sont ignorés par Git, car ils correspondent à des fichiers locaux, des sauvegardes, des captures ou des résultats générés automatiquement. Le fichier source conservé dans Git est le CSV brut situé dans `data/raw/`.

---

## 4. Technologies utilisées

| Technologie    | Utilité                                                        |
| -------------- | -------------------------------------------------------------- |
| Python         | Lecture, nettoyage, contrôle et migration des données          |
| Pandas         | Manipulation du fichier CSV                                    |
| PyMongo        | Connexion et insertion des données dans MongoDB                |
| python-dotenv  | Chargement des variables d’environnement                       |
| MongoDB        | Base de données NoSQL orientée documents                       |
| Mongo Express  | Interface web pour visualiser MongoDB                          |
| Docker         | Conteneurisation des services                                  |
| Docker Compose | Lancement de MongoDB, Mongo Express et du service de migration |
| Git            | Versionnement du projet                                        |
| Pytest         | Tests unitaires des fonctions de migration                     |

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

Le projet peut être exécuté avec Docker, mais les dépendances Python peuvent aussi être installées localement pour lancer les scripts depuis la machine.

Installer les librairies nécessaires avec :

```powershell
py -m pip install -r requirements.txt
```

Le fichier `requirements.txt` contient les dépendances Python nécessaires au projet :

```text
pandas==2.2.2
numpy==1.26.4
pymongo==4.8.0
python-dotenv==1.0.1
pytest==8.2.2
```

La dépendance `pytest` est utilisée uniquement pour exécuter les tests unitaires.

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

## 8. Lancement de l’environnement avec Docker Compose

Lancer les services principaux :

```powershell
docker compose up -d
```

Dans cette version du projet, Docker Compose permet de gérer trois services :

* `mongodb` : base de données MongoDB ;
* `mongo-express` : interface web pour visualiser MongoDB ;
* `migrator` : service Docker permettant d’exécuter le script Python de migration et le contrôle d’intégrité.

Le service `migrator` utilise un profil Docker Compose nommé `migration`.

Il n’est donc pas lancé automatiquement avec `docker compose up -d`, afin d’éviter de relancer la migration à chaque démarrage classique du projet.

Vérifier que les services principaux sont actifs :

```powershell
docker compose ps
```

Les conteneurs attendus après le démarrage classique sont :

```text
projet5_mongodb
projet5_mongo_express
```

Le service `migrator` est lancé séparément lorsque l’on souhaite exécuter la migration.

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

Le projet contient également un service Docker Compose nommé `migrator`.

Ce service permet d’exécuter le script Python de migration directement dans un conteneur Docker. Il utilise le même réseau Docker que MongoDB et se connecte au service `mongodb`.

Avant de lancer la migration, démarrez MongoDB et Mongo Express :

```powershell
docker compose up -d
```

Pour exécuter la migration dans Docker :

```powershell
docker compose --profile migration up migrator
```

Cette commande exécute automatiquement :

1. l’installation des dépendances Python ;
2. le script `scripts/migrate.py` ;
3. le script `scripts/check_integrity.py`.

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
12. vérification du nombre de documents insérés ;
13. contrôle d’intégrité entre le CSV nettoyé et MongoDB.

Résultat attendu :

```text
54966 documents insérés dans MongoDB.
Cohérence CSV nettoyé / MongoDB : OK
Contrôle d'intégrité terminé avec succès.
```

Le service `migrator` utilise un profil Docker Compose afin d’éviter de relancer la migration à chaque démarrage classique du projet.

Il reste aussi possible d’exécuter la migration localement, après installation des dépendances Python :

```powershell
py scripts\migrate.py
py scripts\check_integrity.py
```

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

Quand la migration est exécutée avec le service Docker `migrator`, le contrôle d’intégrité est lancé automatiquement après l’insertion des données.

Il peut aussi être lancé localement avec la commande suivante :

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

## 13. Tests unitaires

Des tests unitaires ont été ajoutés afin de vérifier les fonctions principales du script de migration avant l’exécution complète du pipeline.

Les tests se trouvent dans :

```text
tests/test_migrate.py
```

Ils contrôlent notamment :

* le nettoyage des noms de colonnes ;
* la suppression des doublons ;
* la transformation des lignes du DataFrame en documents MongoDB ;
* la conversion des types Pandas et NumPy en types compatibles avec MongoDB.

Lancer les tests unitaires avec :

```powershell
py -m pytest -q
```

Résultat attendu :

```text
4 passed
```

Ces tests complètent le contrôle d’intégrité global. Les tests unitaires valident les fonctions Python individuellement, tandis que le contrôle d’intégrité vérifie la cohérence finale entre le CSV nettoyé et la base MongoDB.

---

## 14. Schéma de la base MongoDB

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

## 15. Authentification MongoDB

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

Lorsque la migration est exécutée dans Docker avec le service `migrator`, l’URI MongoDB est construite dans `docker-compose.yml` afin que le conteneur se connecte au service Docker `mongodb`.

Cela évite d’écrire directement les identifiants dans le code Python.

---

## 16. Rôles utilisateurs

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

## 17. Requêtes MongoDB de contrôle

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

## 18. Index créés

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

## 19. Sauvegarde et restauration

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

## 20. Recherche AWS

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

## 21. Commandes utiles

Arrêter les conteneurs sans supprimer les données :

```powershell
docker compose down
```

Arrêter les conteneurs et supprimer le volume MongoDB :

```powershell
docker compose down -v
```

Relancer les services principaux :

```powershell
docker compose up -d
```

Afficher les conteneurs actifs :

```powershell
docker compose ps
```

Lancer la migration et le contrôle d’intégrité dans Docker :

```powershell
docker compose --profile migration up migrator
```

Cette commande exécute automatiquement :

* `scripts/migrate.py` ;
* `scripts/check_integrity.py`.

Lancer les tests unitaires :

```powershell
py -m pytest -q
```

Alternative locale, après installation des dépendances Python :

```powershell
py scripts\migrate.py
py scripts\check_integrity.py
```

Afficher les logs MongoDB :

```powershell
docker logs projet5_mongodb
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

## 22. Documents de contrôle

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

Le dossier `tests/` complète cette documentation en apportant une validation automatisée des fonctions principales du script de migration.

---

## 23. Limites et améliorations possibles

Limites actuelles :

* le projet est exécuté en local pour la démonstration ;
* les sauvegardes sont déclenchées manuellement ;
* la partie AWS est documentée mais non déployée ;
* les dépendances Python du service `migrator` sont installées au lancement du conteneur.

Améliorations possibles :

* créer une image Docker dédiée pour le service `migrator`, afin d’éviter de réinstaller les dépendances à chaque exécution ;
* automatiser les sauvegardes MongoDB ;
* étendre les tests automatisés avec des tests d’intégration supplémentaires ;
* préparer une évolution vers AWS avec S3, DocumentDB, ECS et CloudWatch ;
* renforcer la gestion des secrets dans un environnement cloud.

---

## 24. Auteur

Projet réalisé dans le cadre du parcours Data Engineer OpenClassrooms.

Auteur : Abed AL ASMI
