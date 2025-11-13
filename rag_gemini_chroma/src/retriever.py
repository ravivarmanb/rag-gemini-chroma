import chromadb
from gemini_client import generate_completion

chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_or_create_collection("knowledge")

def retrieve(query, n=4):
    res = collection.query(query_texts=[query], n_results=n)
    docs = (res.get("documents") or [[]])[0]
    return [d for d in docs if d and d.strip()]

def answer(query):
    docs = retrieve(query)
    if docs:
        context = "\n\n".join(docs)
        prompt = f"Use the context below to answer the question accurately. If not found, answer with your own knowledge.\n\nContext:\n{context}\n\nQuestion: {query}"
    else:
        prompt = query
    reply = generate_completion(prompt)
    return reply
