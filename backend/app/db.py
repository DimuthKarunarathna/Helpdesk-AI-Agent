import chromadb

client = chromadb.PersistentClient(path="chroma_store")
collection = client.get_or_create_collection("docs")

def add_chunks(chunks, embeddings, metadatas):
    # Use provided doc_id to make IDs unique across documents
    base = metadatas[0].get("doc_id", "doc") if metadatas else "doc"
    ids = [f"{base}-chunk-{i}" for i in range(len(chunks))]
    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

def query_chunks(query_embedding, k=5):
    results = collection.query(query_embeddings=[query_embedding], n_results=k)
    return results
