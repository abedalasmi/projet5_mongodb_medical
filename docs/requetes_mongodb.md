# Requêtes MongoDB de contrôle

## 1. Objectif

L’objectif de ce document est de montrer quelques requêtes MongoDB simples permettant de manipuler et vérifier la collection `patients`.

Ces requêtes illustrent les opérations de base de type CRUD :

* Create : créer un document ;
* Read : lire des documents ;
* Update : modifier un document ;
* Delete : supprimer un document.

Dans ce projet, ces requêtes servent uniquement à démontrer la manipulation de la base MongoDB.

---

## 2. Base et collection concernées

| Élément             | Valeur       |
| ------------------- | ------------ |
| Base MongoDB        | `medical_db` |
| Collection          | `patients`   |
| Nombre de documents | `54966`      |

---

## 3. READ — Lire des documents

Exemple de lecture d’un document correspondant à une condition médicale :

```javascript
db.patients.findOne({
  medical_condition: "Cancer"
})
```

Cette requête permet de vérifier que les documents sont bien accessibles dans la collection `patients`.

---

## 4. CREATE — Créer un document de test

Exemple d’insertion d’un document temporaire :

```javascript
db.patients.insertOne({
  name: "Test Patient",
  medical_condition: "Test",
  hospital: "Test Hospital"
})
```

Cette requête sert uniquement à vérifier qu’un utilisateur avec les droits d’écriture peut insérer un document.

---

## 5. UPDATE — Modifier un document de test

Exemple de modification du document temporaire :

```javascript
db.patients.updateOne(
  { name: "Test Patient" },
  { $set: { medical_condition: "Updated Test" } }
)
```

Cette requête permet de vérifier qu’un document existant peut être mis à jour.

---

## 6. DELETE — Supprimer le document de test

Exemple de suppression du document temporaire :

```javascript
db.patients.deleteOne({
  name: "Test Patient"
})
```

Cette étape permet de nettoyer la base après le test.

---

## 7. Remarque sur les droits utilisateurs

Les requêtes de création, modification et suppression doivent être exécutées avec un utilisateur ayant les droits d’écriture, comme `migrator`.

L’utilisateur `reader` est limité à la lecture seule. Il ne doit donc pas pouvoir exécuter les requêtes `insertOne`, `updateOne` ou `deleteOne`.

---

## 8. Conclusion

Ces requêtes montrent que la collection `patients` peut être interrogée et manipulée avec les opérations MongoDB de base.

Elles complètent les contrôles déjà documentés sur les rôles utilisateurs, l’intégrité des données, les sauvegardes et les performances.
