import sqlite3
import json
import numpy as np

from embeddings import generate_embedding


def cosine_similarity(a, b):

    a = np.array(a)
    b = np.array(b)

    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )


def search(query):

    query_embedding = generate_embedding(query)

    connection = sqlite3.connect("database/files.db")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT filename, content, embedding FROM files"
    )

    results = []
    print("Query embedding created")

    cursor.execute(
    "SELECT filename, content, embedding FROM files"
)

    rows = cursor.fetchall()

    print("Files in database:", len(rows))

    for filename, content, embedding in rows:

        if embedding is None:
            continue

        stored_embedding = json.loads(embedding)

        score = cosine_similarity(
            query_embedding,
            stored_embedding
        )

        results.append(
            (filename, content, score)
        )

    connection.close()

    results.sort(
        key=lambda x: x[2],
        reverse=True
    )

    return results


query = input("Search: ")

results = search(query)

for result in results[:5]:

    print("----------------")
    print("File:", result[0])
    print("Content:", result[1])
    print("Similarity:", result[2])