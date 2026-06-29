# Sauvegarde et restauration de la base MongoDB

## 1. Objectif

L'objectif de cette procédure est de documenter la sauvegarde et la restauration de la base MongoDB utilisée dans le projet.

La base MongoDB contient les données médicales migrées depuis le fichier CSV vers la collection `patients`.

Cette documentation permet de garantir qu'en cas de problème, les données peuvent être sauvegardées puis restaurées proprement.

---

## 2. Base concernée

| Élément | Valeur |
|---|---|
| Base MongoDB | `medical_db` |
| Collection principale | `patients` |
| Nombre de documents | `54966` |
| Conteneur MongoDB | `projet5_mongodb` |
| Interface d'administration | Mongo Express |

Dans les commandes ci-dessous, les mots de passe sont indiqués sous forme de valeurs génériques. Les valeurs réelles sont définies dans le fichier `.env`, qui n'est pas versionné.

---

## 3. Création d'un dossier de sauvegarde

Les fichiers de sauvegarde sont stockés dans un dossier local nommé `backups`.

Commande utilisée :

```powershell
New-Item -ItemType Directory -Force -Path backups
```

Le dossier `backups` ne doit pas être versionné dans Git car il peut contenir des exports de données.

---

## 4. Sauvegarde de la base MongoDB

La sauvegarde peut être réalisée avec la commande `mongodump`.

Commande utilisée dans le conteneur MongoDB :

```powershell
docker exec projet5_mongodb mongodump --username admin --password <mot_de_passe_admin> --authenticationDatabase admin --db medical_db --archive=/tmp/medical_db.archive --gzip
```

Cette commande crée une archive compressée de la base `medical_db` dans le conteneur MongoDB.

Ensuite, l'archive est copiée depuis le conteneur vers le dossier local `backups` :

```powershell
docker cp projet5_mongodb:/tmp/medical_db.archive backups/medical_db.archive
```

---

## 5. Vérification de la sauvegarde

Après la sauvegarde, il faut vérifier que le fichier existe bien dans le dossier `backups`.

Commande utilisée :

```powershell
dir backups
```

Résultat attendu :

```text
medical_db.archive
```

Conclusion :

La sauvegarde de la base MongoDB est disponible localement dans le dossier `backups`.

---

## 6. Restauration de la base MongoDB

La restauration peut être réalisée avec la commande `mongorestore`.

Avant la restauration, le fichier d'archive est copié dans le conteneur MongoDB :

```powershell
docker cp backups/medical_db.archive projet5_mongodb:/tmp/medical_db.archive
```

Puis la base est restaurée avec la commande suivante :

```powershell
docker exec projet5_mongodb mongorestore --username admin --password <mot_de_passe_admin> --authenticationDatabase admin --archive=/tmp/medical_db.archive --gzip --drop
```

L'option `--drop` permet de supprimer les collections existantes avant restauration afin d'éviter les doublons.

---

## 7. Vérification après restauration

Après la restauration, il faut vérifier que la collection `patients` contient toujours le bon nombre de documents.

Commande utilisée :

```powershell
docker exec projet5_mongodb mongosh -u reader -p <mot_de_passe_reader> --authenticationDatabase medical_db --eval "db.getSiblingDB('medical_db').patients.countDocuments({})"
```

Résultat attendu :

```text
54966
```

Conclusion :

La base a été restaurée correctement si le nombre de documents est bien égal à `54966`.

---

## 8. Bonnes pratiques

Les sauvegardes ne doivent pas être ajoutées au dépôt Git.

Les éléments suivants doivent être ignorés :

```text
backups/
*.archive
```

Cela évite de versionner des fichiers volumineux ou contenant potentiellement des données sensibles.

---

## 9. Synthèse

| Étape            | Commande principale                                 | Objectif                         |
| ---------------- | --------------------------------------------------- | -------------------------------- |
| Créer le dossier | `New-Item -ItemType Directory -Force -Path backups` | Préparer l’espace de sauvegarde  |
| Sauvegarder      | `mongodump`                                         | Exporter la base MongoDB         |
| Copier l’archive | `docker cp`                                         | Récupérer la sauvegarde en local |
| Restaurer        | `mongorestore`                                      | Réinjecter les données           |
| Vérifier         | `countDocuments()`                                  | Contrôler le nombre de documents |


---

## 10. Conclusion

La procédure de sauvegarde et de restauration permet de maintenir la base MongoDB de manière fiable.

Elle garantit que les données peuvent être récupérées en cas d'erreur, de suppression accidentelle ou de réinitialisation du volume Docker.

Cette étape participe à la maintenance d'un système de stockage de données sécurisé et documenté.