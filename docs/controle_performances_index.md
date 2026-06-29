# Contrôle des performances et des index MongoDB

## 1. Objectif du contrôle

L'objectif de ce contrôle est de vérifier que la base MongoDB utilise des index pour améliorer les performances des recherches fréquentes.

Dans le projet, la collection principale est `patients`, stockée dans la base `medical_db`.

Les index permettent d'accélérer les recherches sur certains champs utilisés régulièrement, par exemple :

- le nom du patient ;
- la condition médicale ;
- la date d'admission ;
- l'hôpital.

---

## 2. Base et collection concernées

| Élément             | Valeur            |
| ------------------- | ----------------- |
| Base MongoDB        | `medical_db`      |
| Collection          | `patients`        |
| Nombre de documents | `54966`           |
| Conteneur MongoDB   | `projet5_mongodb` |


Dans les commandes ci-dessous, les mots de passe sont indiqués sous forme de valeurs génériques. Les valeurs réelles sont définies dans le fichier `.env`, qui n'est pas versionné.

---

## 3. Index créés

Les index suivants sont créés sur la collection `patients` :

```javascript
db.patients.createIndex({ name: 1 })
db.patients.createIndex({ medical_condition: 1 })
db.patients.createIndex({ date_of_admission: 1 })
db.patients.createIndex({ hospital: 1 })
```

Ces index ont été choisis car ils correspondent à des champs susceptibles d'être utilisés dans des recherches fréquentes.

---

## 4. Vérification des index existants

Commande utilisée :

```powershell
docker exec projet5_mongodb mongosh -u reader -p <mot_de_passe_reader> --authenticationDatabase medical_db --eval "db.getSiblingDB('medical_db').patients.getIndexes()"
```

Résultat attendu :

```text
name_1
medical_condition_1
date_of_admission_1
hospital_1
```

Conclusion :

Les index nécessaires sont présents sur la collection `patients`.

---

## 5. Test d'utilisation d'un index

Pour vérifier qu'un index est réellement utilisé, une requête a été exécutée avec la méthode `explain`.

Commande utilisée :

```powershell
docker exec projet5_mongodb mongosh -u reader -p <mot_de_passe_reader> --authenticationDatabase medical_db --eval "const e = db.getSiblingDB('medical_db').patients.find({ medical_condition: 'Cancer' }).explain('executionStats'); printjson(e.queryPlanner.winningPlan); print('Documents retournés : ' + e.executionStats.nReturned); print('Documents examinés : ' + e.executionStats.totalDocsExamined);"
```

---

## 6. Résultat obtenu

Le plan d'exécution indique :

```text
stage: 'IXSCAN'
indexName: 'medical_condition_1'
```

Le résultat indique également :

```text
Documents retournés : 9140
Documents examinés : 9140
```

---

## 7. Interprétation

Le terme `IXSCAN` signifie que MongoDB utilise un index pour exécuter la requête.

Dans ce cas, MongoDB utilise l'index :

```text
medical_condition_1
```

Cela montre que la recherche sur le champ `medical_condition` est optimisée.

Le nombre de documents examinés est égal au nombre de documents retournés, ce qui confirme que MongoDB ne parcourt pas inutilement toute la collection.

---

## 8. Comparaison avec un scan complet

Sans index, MongoDB devrait parcourir l'ensemble des documents de la collection, ce qui correspondrait à un `COLLSCAN`.

Un `COLLSCAN` signifie que MongoDB lit toute la collection pour trouver les documents correspondant au critère.

Dans ce projet, l'utilisation de `IXSCAN` montre que l'index est bien pris en compte.

---

## 9. Synthèse du contrôle

| Élément contrôlé                | Résultat              | Statut |
| ------------------------------- | --------------------- | ------ |
| Index sur `name`                | Présent               | Validé |
| Index sur `medical_condition`   | Présent               | Validé |
| Index sur `date_of_admission`   | Présent               | Validé |
| Index sur `hospital`            | Présent               | Validé |
| Requête sur `medical_condition` | Utilise `IXSCAN`      | Validé |
| Index utilisé                   | `medical_condition_1` | Validé |
| Documents retournés             | `9140`                | Validé |
| Documents examinés              | `9140`                | Validé |


---

## 10. Conclusion

Le contrôle confirme que la collection `patients` dispose d'index adaptés aux recherches fréquentes.

La requête testée utilise bien l'index `medical_condition_1`, ce qui améliore les performances par rapport à un parcours complet de la collection.

Cette étape contribue à maintenir un système de stockage de données performant et documenté.