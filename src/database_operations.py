import sqlite3
from file_hash import calculate_hash
from file_metadata import get_file_metadata


def save_file(data):

    file_hash = calculate_hash(data["path"])
    metadata = get_file_metadata(data["path"])

    connection = sqlite3.connect("database/files.db")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM files WHERE file_hash = ?",
        (file_hash,)
    )

    existing = cursor.fetchone()

    if existing:
        print("File already exists. Skipping.")
        connection.close()
        return

    cursor.execute("""
    INSERT INTO files
    (filename, path, file_type, content, file_hash, size, created, modified)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """,
    (
        data["filename"],
        data["path"],
        data["type"],
        data.get("content", ""),
        file_hash,
        metadata["size"],
        metadata["created"],
        metadata["modified"]
    ))

    connection.commit()
    connection.close()

    print("File saved.")