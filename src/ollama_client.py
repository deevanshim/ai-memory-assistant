import requests


def ask_ollama(prompt):

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5:3b",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()

    return result["response"]


answer = ask_ollama("Explain Python in one sentence.")

print(answer)
