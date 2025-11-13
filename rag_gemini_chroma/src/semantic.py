import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def cosine(a, b):
    a = np.array(a).reshape(1, -1)
    b = np.array(b).reshape(1, -1)
    return float(cosine_similarity(a, b)[0][0])

def merge_adjacent_by_similarity(chunks, embeddings, merge_threshold=0.78, max_chars=2000):
    merged_chunks = []
    merged_embeddings = []

    cur_chunk = chunks[0]
    cur_vecs = [embeddings[0]]

    for i in range(1, len(chunks)):
        sim = cosine(np.mean(cur_vecs, axis=0), embeddings[i])
        if sim >= merge_threshold and len(cur_chunk) + len(chunks[i]) <= max_chars:
            cur_chunk = cur_chunk + "\n\n" + chunks[i]
            cur_vecs.append(embeddings[i])
        else:
            merged_chunks.append(cur_chunk)
            merged_embeddings.append(np.mean(cur_vecs, axis=0).tolist())
            cur_chunk = chunks[i]
            cur_vecs = [embeddings[i]]
    merged_chunks.append(cur_chunk)
    merged_embeddings.append(np.mean(cur_vecs, axis=0).tolist())
    return merged_chunks, merged_embeddings
