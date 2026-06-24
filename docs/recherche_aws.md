# Recherche AWS pour une évolution cloud

## 1. Objectif de la recherche

L’objectif de cette partie est de documenter les possibilités d’évolution du projet vers le cloud AWS.

Il ne s’agit pas de réaliser un déploiement cloud, mais d’identifier les services AWS qui pourraient être utilisés pour rendre le système plus scalable, sécurisé et maintenable.

Dans ce projet, l’environnement reste local avec Docker Compose.

---

## 2. Création d’un compte AWS

Pour utiliser AWS, il faut créer un compte AWS et configurer les accès de manière sécurisée.

Les principales étapes seraient :

* créer un compte AWS ;
* renseigner les informations de facturation ;
* activer l’authentification multifactorielle sur le compte principal ;
* éviter d’utiliser le compte root au quotidien ;
* créer un utilisateur IAM avec des droits limités.

Cette approche permet de sécuriser l’accès à l’environnement cloud.

---

## 3. Tarification AWS

AWS fonctionne principalement avec un modèle de paiement à l’usage.

Les coûts peuvent dépendre :

* du volume de stockage utilisé ;
* du temps d’exécution des services ;
* du trafic réseau ;
* du nombre de sauvegardes ;
* du niveau de disponibilité choisi.

Dans le cadre de ce projet, aucune ressource AWS n’est créée afin d’éviter tout coût.

---

## 4. Amazon S3

Amazon S3 est un service de stockage d’objets.

Dans ce projet, il pourrait être utilisé pour stocker :

* les fichiers CSV source ;
* les sauvegardes MongoDB ;
* les archives exportées ;
* certains documents techniques.

Avantages :

* stockage durable ;
* possibilité de versionner les fichiers ;
* adapté aux sauvegardes et aux archives.

Limites :

* S3 n’est pas une base de données MongoDB ;
* il sert au stockage de fichiers, pas à l’interrogation directe des documents MongoDB.

---

## 5. Amazon DocumentDB

Amazon DocumentDB est un service de base de données managé compatible avec MongoDB.

Il pourrait remplacer une base MongoDB locale dans une architecture cloud.

Avantages :

* service managé par AWS ;
* sauvegardes automatiques possibles ;
* haute disponibilité ;
* supervision avec les outils AWS.

Limites :

* coût plus élevé qu’un environnement local ;
* compatibilité MongoDB à vérifier selon les fonctionnalités utilisées ;
* configuration réseau et sécurité plus avancées.

---

## 6. Amazon RDS et MongoDB

Amazon RDS est un service managé pour des bases relationnelles comme PostgreSQL, MySQL ou MariaDB.

Pour un besoin compatible MongoDB, le service AWS le plus adapté n’est pas RDS, mais plutôt Amazon DocumentDB.

Dans ce projet, RDS ne serait donc pas le choix principal, car la base cible est MongoDB.

---

## 7. Amazon ECS

Amazon ECS permet d’exécuter des conteneurs Docker dans le cloud AWS.

Dans une évolution du projet, ECS pourrait servir à exécuter :

* un conteneur pour le script de migration Python ;
* un conteneur applicatif ;
* éventuellement un service lié à MongoDB ou à l’administration.

Avantages :

* cohérent avec l’utilisation de Docker ;
* facilite le déploiement de conteneurs ;
* permet d’automatiser l’exécution de certains traitements.

Limites :

* configuration plus complexe que Docker Compose local ;
* gestion du réseau, des droits et des volumes à prévoir ;
* nécessite une surveillance plus avancée.

---

## 8. Sauvegardes et surveillance sur AWS

Pour une version cloud, plusieurs services AWS pourraient aider à maintenir le système.

Exemples :

* S3 pour stocker les sauvegardes ;
* CloudWatch pour consulter les logs et métriques ;
* alertes AWS pour détecter un problème ;
* sauvegardes automatisées avec un service managé comme DocumentDB.

Ces éléments permettraient de mieux surveiller l’état du système et de faciliter la récupération en cas d’incident.

---

## 9. Architecture cloud possible

Une évolution cloud possible serait :

```text
CSV source → S3 → conteneur de migration sur ECS → DocumentDB → sauvegardes S3 + surveillance CloudWatch
```

Cette architecture permettrait de conserver la logique actuelle du projet, tout en remplaçant l’environnement local par des services cloud managés.

---

## 10. Conclusion

Pour ce projet, Docker Compose suffit pour démontrer la migration localement.

Pour une évolution cloud, AWS pourrait apporter :

* S3 pour le stockage des fichiers et sauvegardes ;
* DocumentDB pour une base compatible MongoDB managée ;
* ECS pour exécuter des conteneurs ;
* CloudWatch pour surveiller les services.

Cette recherche permet de répondre au besoin de documentation cloud sans réaliser de déploiement AWS.
