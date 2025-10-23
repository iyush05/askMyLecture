from pinecone import Pinecone, ServerlessSpec
from dotenv import load_dotenv
import os, uuid

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
pc = Pinecone(api_key=PINECONE_API_KEY)

def get_index(index_name: str = "multimodal-agent", dimension: int = 768):
    # Check if index exists; if not, create it
    existing_indexes = [i.name for i in pc.list_indexes()]
    if index_name not in existing_indexes:
        print(f"Creating new Pinecone index '{index_name}'...")
        pc.create_index(
            name=index_name,
            dimension=dimension,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1"),
        )
    else:
        print(f"Connecting to existing index '{index_name}'...")
    return pc.Index(index_name)

def store_embeddings(user_id, notebook_id, embeddings, chunks, source_type, index = "multimodal-agent"):
    vectors = []
    index = get_index(index_name=index)
    for emb, text in zip(embeddings, chunks):
        vectors.append({
            "id": str(uuid.uuid4()),
            "values": emb,
            "metadata": {
                "user_id": user_id,
                "notebook_id": notebook_id,
                "content": text,
                "type": source_type
            }
        })
    index.upsert(vectors=vectors)