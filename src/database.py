import sqlite3
import os


def create_database():

    os.makedirs("database", exist_ok=True)

    connection = sqlite3.connect("database/files.db")

    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS files (
        id INTEGER PRIMARY KEY,
        filename TEXT,
        path TEXT,
        file_type TEXT,
        content TEXT,
        file_hash TEXT UNIQUE,
        size INTEGER,
        created TEXT,
        modified TEXT,
        embedding TEXT
    )
    """)

    connection.commit()
    connection.close()


create_database()