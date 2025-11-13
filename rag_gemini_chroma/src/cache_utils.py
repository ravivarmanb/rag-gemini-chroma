import shelve
import hashlib
import os
from contextlib import contextmanager

CACHE_PATH = "./emb_cache.db"

def make_hash(key_str: str):
    return hashlib.sha256(key_str.encode("utf-8")).hexdigest()

@contextmanager
def open_cache(path=CACHE_PATH):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    db = shelve.open(path)
    try:
        yield db
    finally:
        db.close()

def get_cached_embedding(chunk_hash):
    with open_cache() as db:
        return db.get(chunk_hash)

def set_cached_embedding(chunk_hash, embedding):
    with open_cache() as db:
        db[chunk_hash] = embedding
