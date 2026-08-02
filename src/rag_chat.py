from embeddings import generate_embedding
from vector_database import search_embedding
from ollama_client import ask_ollama


def answer_question(question):

    # 1. Convert question into embedding
    question_embedding = generate_embedding(question)

    # 2. Search ChromaDB
    results = search_embedding(question_embedding)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    # 3. Build context with sources
    context = ""

    for doc, meta in zip(documents, metadatas):
        context += f"""
Source: {meta['filename']}

Content:
{doc}

---
"""

    # 4. Create prompt for Ollama
    prompt = f"""
You are an AI assistant that answers questions using the user's files.

Use ONLY the information provided in the context.
If the answer is not in the context, say:
"I could not find that information in your files."

Context:
{context}

Question:
{question}

Answer:
"""

    # 5. Get answer from Ollama
    answer = ask_ollama(prompt)

    return answer, metadatas


# Main program
question = input("Ask something: ")

response, sources = answer_question(question)

print("\nAI Answer:")
print(response)

print("\nSources:")

for source in sources:
    print("-", source["filename"])