import sqlite3


def search_files(keyword):

    connection = sqlite3.connect("database/files.db")

    cursor = connection.cursor()

    cursor.execute("""
SELECT filename, path, file_type, content
FROM files
WHERE filename LIKE ?
OR content LIKE ?
OR file_type LIKE ?
""",
('%' + keyword + '%',
 '%' + keyword + '%',
 '%' + keyword + '%'))

    results = cursor.fetchall()

    connection.close()

    return results


query = input("Search: ")

files = search_files(query)

if len(files) == 0:
    print("No files found.")

else:
    for file in files:
        print("----------------")
        print("Filename:", file[0])
        print("Path:", file[1])
        print("Type:", file[2])
        print("Content:", file[3])