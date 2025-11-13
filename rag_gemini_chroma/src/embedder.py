import os
import hashlib
from tokenizer import pre_chunk_text
from semantic import merge_adjacent_by_similarity
from cache_utils import get_cached_embedding, set_cached_embedding
from gemini_client import embed_texts
from file_loader import load_text_from_file
import chromadb

chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_or_create_collection("knowledge", metadata={"hnsw:space": "cosine"})

def process_file(file_path):
    text = load_text_from_file(file_path)
    if not text or not text.strip():
        print(f"[WARN] No readable text in {file_path}")
        return

    pre_chunks = pre_chunk_text(text, chunk_size=400, overlap=50)
    embeddings, chunk_ids = [], []

    for i, chunk in enumerate(pre_chunks):
        cid = hashlib.sha256((file_path + chunk).encode()).hexdigest()
        chunk_ids.append(cid)
        emb = get_cached_embedding(cid)
        if emb is None:
            emb = embed_texts(chunk)
            set_cached_embedding(cid, emb)
        embeddings.append(emb)

    merged_chunks, merged_embeddings = merge_adjacent_by_similarity(
        pre_chunks, embeddings, merge_threshold=0.78, max_chars=2000
    )

    # delete old data for this source
    try:
        old = collection.get(where={"source": file_path})
        if old and old.get("ids"):
            collection.delete(ids=old["ids"])
    except Exception:
        pass

    for i, (chunk, emb) in enumerate(zip(merged_chunks, merged_embeddings)):
        cid = hashlib.sha256((file_path + str(i)).encode()).hexdigest()
        collection.add(
            documents=[chunk],
            embeddings=[emb],
            ids=[cid],
            metadatas=[{"source": file_path, "chunk_index": i}]
        )
    print(f"✅ Indexed {file_path}: {len(merged_chunks)} chunks")
