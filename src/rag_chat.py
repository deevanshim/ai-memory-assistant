from embeddings import generate_embedding
from vector_database import search_embedding
from ollama_client import ask_ollama
from chat_memory import add_message, get_history


def answer_question(question):

    # 1. Convert question into embedding
    question_embedding = generate_embedding(question)
    history = get_history()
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
You are an AI assistant.

Use the context and conversation history to answer.

Conversation history:
{history}


Context:
{context}


Question:
{question}


Answer:
"""

    # 5. Get answer from Ollama
    answer = ask_ollama(prompt)
    add_message("User", question)
    add_message("Assistant", answer)
    return answer, metadatas


# Main program
while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    response, sources = answer_question(question)

    print("\nAI:")
    print(response)

    print("\nSources:")
    for source in sources:
        print("-", source["filename"])