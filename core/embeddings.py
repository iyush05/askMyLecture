from openai import OpenAI
import os

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

def embed_texts(texts: list[str]):
    response = client.embeddings.create(
        input=texts,
        model="embeddinggemma:latest"
    )
    return [data.embedding for data in response.data]