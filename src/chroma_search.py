from embeddings import generate_embedding
from vector_database import search_embedding


query = input("Ask something: ")

query_embedding = generate_embedding(query)

results = search_embedding(query_embedding)

print(results)