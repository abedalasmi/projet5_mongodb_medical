const databaseName = process.env.MONGO_DATABASE || "medical_db";

const migratorUsername = process.env.MONGO_MIGRATOR_USERNAME;
const migratorPassword = process.env.MONGO_MIGRATOR_PASSWORD;

const readerUsername = process.env.MONGO_READER_USERNAME;
const readerPassword = process.env.MONGO_READER_PASSWORD;

if (!migratorUsername || !migratorPassword || !readerUsername || !readerPassword) {
  throw new Error("Variables d'environnement MongoDB manquantes pour créer les utilisateurs.");
}

db = db.getSiblingDB(databaseName);

db.createUser({
  user: migratorUsername,
  pwd: migratorPassword,
  roles: [
    {
      role: "readWrite",
      db: databaseName,
    },
  ],
});

db.createUser({
  user: readerUsername,
  pwd: readerPassword,
  roles: [
    {
      role: "read",
      db: databaseName,
    },
  ],
});

db.patients.createIndex({ name: 1 });
db.patients.createIndex({ medical_condition: 1 });
db.patients.createIndex({ date_of_admission: 1 });
db.patients.createIndex({ hospital: 1 });

print("Utilisateurs migrator et reader créés avec succès.");