# Contrôle d’intégrité des données

## 1. Objectif du contrôle

Ce contrôle permet de vérifier la qualité des données avant et après la migration vers MongoDB.

L’objectif est de s’assurer que les données migrées dans la collection `patients` correspondent bien au fichier CSV nettoyé.

---

## 2. Contrôles réalisés avant migration

Les contrôles réalisés avant la migration portent sur :

* le nombre de lignes dans le CSV brut ;
* la liste des colonnes disponibles ;
* les types des variables ;
* le nombre de doublons ;
* les valeurs manquantes par colonne.

Ces contrôles permettent d’identifier les éventuels problèmes avant l’insertion dans MongoDB.

---

## 3. Contrôles réalisés après nettoyage

Après le nettoyage, les contrôles portent sur :

* le nombre de lignes dans le CSV nettoyé ;
* la suppression des doublons ;
* la conversion des types nécessaires, notamment les dates ;
* la création du fichier nettoyé `data/processed/healthcare_dataset_clean.csv`.

---

## 4. Contrôles réalisés après migration MongoDB

Après la migration, les contrôles portent sur :

* le nombre de documents dans `medical_db.patients` ;
* la comparaison entre le nombre de lignes nettoyées et le nombre de documents MongoDB ;
* la vérification que la collection `patients` n’est pas vide.

---

## 5. Résultat obtenu

Le nombre de documents MongoDB doit être égal au nombre de lignes du CSV nettoyé.

Dans ce projet :

| Élément contrôlé   | Résultat           |
| ------------------ | ------------------ |
| CSV brut           | `55500` lignes    |
| Doublons supprimés | `534`              |
| CSV nettoyé        | `54966` lignes    |
| MongoDB            | `54966` documents |

Le résultat montre que le nombre de documents insérés dans MongoDB correspond bien au nombre de lignes du fichier nettoyé.

---

## 6. Commande de vérification

Après la migration, le nombre de documents peut être vérifié avec la commande suivante :

```powershell
docker exec projet5_mongodb mongosh -u reader -p <mot_de_passe_reader> --authenticationDatabase medical_db --eval "db.getSiblingDB('medical_db').patients.countDocuments({})"
```

Résultat attendu :

```text
54966
```

---

## 7. Conclusion

Le contrôle d’intégrité confirme que les doublons ont été supprimés avant migration et que le volume de données inséré dans MongoDB est cohérent avec le fichier CSV nettoyé.

Cette étape permet de vérifier que la migration n’a pas créé de perte ou d’ajout de documents.
