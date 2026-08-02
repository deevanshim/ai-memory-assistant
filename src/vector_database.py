import chromadb


client = chromadb.PersistentClient(
    path="database/chroma"
)


collection = client.get_or_create_collection(
    name="files"
)


def add_embedding(file_id, content, embedding, metadata):

    collection.add(
        ids=[str(file_id)],
        embeddings=[embedding],
        documents=[content],
        metadatas=[metadata]
    )


def search_embedding(query_embedding):

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=5
    )

    return results