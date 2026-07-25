import requests

OLLAMA_URL = "http://localhost:11434/api/embeddings"


def get_embeddings(texts):
    embeddings = []

    for text in texts:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": "nomic-embed-text",
                "prompt": text
            }
        )

        data = response.json()

        embeddings.append(data["embedding"])

    return embeddings