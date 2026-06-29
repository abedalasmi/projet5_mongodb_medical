# Schéma de la base MongoDB

## 1. Contexte

Ce projet consiste à migrer un dataset médical depuis un fichier CSV vers une base de données NoSQL MongoDB.

Le dataset utilisé contient des informations synthétiques liées à des patients, des admissions hospitalières, des médecins, des hôpitaux, des traitements, des assurances et des résultats de tests.

## 2. Base de données

Nom de la base MongoDB :

```text
medical_db
```

## 3. Collection principale

Nom de la collection :

```text
patients
```

Chaque ligne du fichier CSV nettoyé est transformée en un document MongoDB dans la collection `patients`. Dans ce projet, un document représente une admission médicale associée à un patient.

## 4. Structure d’un document

Exemple de document MongoDB :

```javascript
{
  "name": "John Smith",
  "age": 45,
  "gender": "Male",
  "blood_type": "A+",
  "medical_condition": "Diabetes",
  "date_of_admission": ISODate("2023-05-12T00:00:00.000Z"),
  "doctor": "Dr. Brown",
  "hospital": "City Hospital",
  "insurance_provider": "Blue Cross",
  "billing_amount": 1200.50,
  "room_number": "305",
  "admission_type": "Emergency",
  "discharge_date": ISODate("2023-05-20T00:00:00.000Z"),
  "medication": "Aspirin",
  "test_results": "Normal"
}
```

## 5. Champs de la collection

| Champ                | Type prévu | Description                   |
| -------------------- | ---------- | ----------------------------- |
| `name`               | string     | Nom du patient                |
| `age`                | integer    | Âge du patient                |
| `gender`             | string     | Genre du patient              |
| `blood_type`         | string     | Groupe sanguin                |
| `medical_condition`  | string     | Condition médicale principale |
| `date_of_admission`  | date       | Date d'admission              |
| `doctor`             | string     | Médecin responsable           |
| `hospital`           | string     | Établissement hospitalier     |
| `insurance_provider` | string     | Assurance du patient          |
| `billing_amount`     | float      | Montant facturé               |
| `room_number`        | string     | Numéro de chambre             |
| `admission_type`     | string     | Type d'admission              |
| `discharge_date`     | date       | Date de sortie                |
| `medication`         | string     | Médicament prescrit           |
| `test_results`       | string     | Résultat du test médical      |

## 6. Choix de modélisation

MongoDB est utilisé car il permet de stocker les données sous forme de documents.

Ce modèle est adapté à des données médicales qui peuvent contenir plusieurs informations liées à un même patient dans une structure flexible.

Dans cette première version, une seule collection `patients` est utilisée afin de simplifier la migration et de faciliter les requêtes.

## 7. Nettoyage réalisé avant migration

Avant l'import dans MongoDB, les opérations suivantes ont été réalisées :

* chargement du fichier CSV source ;
* contrôle du nombre de lignes et de colonnes ;
* vérification des valeurs manquantes ;
* détection des doublons ;
* suppression des doublons ;
* nettoyage des noms de colonnes ;
* conversion des colonnes de dates ;
* export d'un fichier CSV nettoyé.

## 8. Index créés

Des index sont créés sur les champs les plus utilisés dans les recherches :

```js
db.patients.createIndex({ name: 1 })
db.patients.createIndex({ medical_condition: 1 })
db.patients.createIndex({ date_of_admission: 1 })
db.patients.createIndex({ hospital: 1 })
```

Ces index permettront d'améliorer les performances des recherches fréquentes.
