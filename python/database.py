import sqlite3

conn = sqlite3.connect("../learning.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM foods")
rows = cursor.fetchall()

print("My foods from the database:")
for row in rows:
    print(row)

conn.close()