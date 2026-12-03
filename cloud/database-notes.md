# Cloud database notes

- SQLite is a file on one computer, good for learning, only one app can use it easily.
- A cloud database lives in the cloud, always on, many users and apps can use it at the same time.
- AWS RDS = Azure SQL Database. Same job, different name.
- Managed database = the cloud company does updates, backups, security and restarts for you.
- SQL is the same: SELECT, INSERT, UPDATE, DELETE.
- Relational database = tables, rows and columns, with a primary key, like my foods table.
- NoSQL = for data that does not fit in tables, AWS DynamoDB, Azure Cosmos DB. Learn relational first.
- My Flask app now uses sqlite3.connect("../learning.db"). In the cloud it would connect to RDS or Azure SQL instead.