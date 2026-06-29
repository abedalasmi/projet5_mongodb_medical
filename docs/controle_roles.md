# Contrôle des rôles utilisateurs MongoDB

## 1. Objectif du contrôle

L'objectif de ce contrôle est de vérifier que les utilisateurs MongoDB disposent uniquement des droits nécessaires à leur usage.

Trois types d'utilisateurs sont prévus dans le projet :

| Utilisateur | Rôle MongoDB   | Objectif                               |
| ----------- | -------------- | -------------------------------------- |
| `admin`     | administrateur | Gérer la base MongoDB                  |
| `migrator`  | `readWrite`    | Exécuter la migration des données      |
| `reader`    | `read`         | Consulter les données en lecture seule |


Cette séparation permet d'appliquer le principe de moindre privilège.

Dans les commandes ci-dessous, les mots de passe sont indiqués sous forme de valeurs génériques. Les valeurs réelles sont définies dans le fichier `.env`, qui n'est pas versionné.

---

## 2. Création des utilisateurs

Les utilisateurs `migrator` et `reader` sont créés automatiquement au démarrage de MongoDB grâce au fichier :

```text
mongo-init/init-users.js
```

Ce fichier est exécuté par MongoDB au premier démarrage du conteneur avec un volume vide.

La commande suivante a été utilisée pour réinitialiser le volume MongoDB et relancer l'initialisation :

```powershell
docker compose down -v
docker compose up -d
```

---

## 3. Vérification de l'exécution du script d'initialisation

Commande utilisée :

```powershell
docker logs projet5_mongodb 2>&1 | Select-String "Utilisateurs"
```

Résultat obtenu :

```text
Utilisateurs migrator et reader créés avec succès.
```

Conclusion :

Le script `init-users.js` a bien été exécuté au démarrage de MongoDB.

---

## 4. Vérification des utilisateurs créés

Commande utilisée :

```powershell
docker exec projet5_mongodb mongosh -u admin -p <mot_de_passe_admin> --authenticationDatabase admin --eval "db.getSiblingDB('medical_db').getUsers()"
```

Résultat observé :

```text
user: 'migrator'
roles: [ { role: 'readWrite', db: 'medical_db' } ]

user: 'reader'
roles: [ { role: 'read', db: 'medical_db' } ]
```

Conclusion :

Les deux utilisateurs ont bien été créés dans la base `medical_db`.

---

## 5. Test du rôle reader en lecture

Commande utilisée :

```powershell
docker exec projet5_mongodb mongosh -u reader -p <mot_de_passe_reader> --authenticationDatabase medical_db --eval "db.getSiblingDB('medical_db').patients.countDocuments({})"
```

Résultat obtenu :

```text
54966
```

Conclusion :

L'utilisateur `reader` peut lire les documents de la collection `patients`.

---

## 6. Test du rôle reader en écriture

Commande utilisée :

```powershell
docker exec projet5_mongodb mongosh -u reader -p <mot_de_passe_reader> --authenticationDatabase medical_db --eval "db.getSiblingDB('medical_db').patients.insertOne({ test: true })"
```

Résultat obtenu :

```text
MongoServerError: not authorized
```

Conclusion :

L'utilisateur `reader` ne peut pas insérer de documents.  
Le rôle lecture seule est donc correctement configuré.

---

## 7. Test du rôle migrator en écriture

Commande utilisée :

```powershell
docker exec projet5_mongodb mongosh -u migrator -p <mot_de_passe_migrator> --authenticationDatabase medical_db --eval "db.getSiblingDB('medical_db').patients.insertOne({ test_role: 'migrator' }); db.getSiblingDB('medical_db').patients.deleteOne({ test_role: 'migrator' }); db.getSiblingDB('medical_db').patients.countDocuments({})"
```

Résultat obtenu :

```text
54966
```

Conclusion :

L'utilisateur `migrator` peut écrire et supprimer un document de test.  
Le document de test a ensuite été supprimé, ce qui explique que le nombre total reste à `54966`.

---

## 8. Synthèse des contrôles

| Contrôle                        | Résultat               | Statut |
| ------------------------------- | ---------------------- | ------ |
| Création de `migrator`          | Utilisateur créé       | Validé |
| Création de `reader`            | Utilisateur créé       | Validé |
| Lecture avec `reader`           | `54966` documents lus  | Validé |
| Écriture avec `reader`          | Refusée                | Validé |
| Écriture avec `migrator`        | Autorisée              | Validé |
| Suppression du document de test | Autorisée              | Validé |


---

## 9. Conclusion

Les contrôles confirment que les rôles MongoDB sont correctement séparés.

L'utilisateur `reader` dispose uniquement d'un accès en lecture.  
L'utilisateur `migrator` dispose des droits nécessaires pour exécuter la migration.  
L'utilisateur `admin` reste réservé à l'administration de la base.

Cette configuration améliore la sécurité du système de stockage en limitant les droits selon les usages.