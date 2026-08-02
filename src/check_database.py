import sqlite3


connection = sqlite3.connect("database/files.db")

cursor = connection.cursor()

cursor.execute("SELECT * FROM files")

rows = cursor.fetchall()

for row in rows:
    print(row)

connection.close()