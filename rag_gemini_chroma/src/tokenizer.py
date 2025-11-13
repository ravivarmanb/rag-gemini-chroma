import tiktoken

def tokenize_text(text, model_encoding="cl100k_base"):
    enc = tiktoken.get_encoding(model_encoding)
    return enc.encode(text)

def detokenize(tokens, model_encoding="cl100k_base"):
    enc = tiktoken.get_encoding(model_encoding)
    return enc.decode(tokens)

def pre_chunk_text(text, chunk_size=400, overlap=50, model_encoding="cl100k_base"):
    """Splits text into token-based chunks with overlap. Returns list of string chunks."""
    tokens = tokenize_text(text, model_encoding=model_encoding)
    chunks = []
    start = 0
    n = len(tokens)
    while start < n:
        end = min(start + chunk_size, n)
        chunk_tokens = tokens[start:end]
        chunks.append(detokenize(chunk_tokens, model_encoding=model_encoding))
        start += chunk_size - overlap
    return chunks
