import os
import google.generativeai as genai
from dotenv import load_dotenv
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def embed_texts(texts, model="models/embedding-001"):
    # Accepts a single string or a list of strings.
    if isinstance(texts, list):
        res = genai.embed_content(model=model, content=texts)
        # try to normalize output to list of vectors
        if isinstance(res, dict) and "embedding" in res:
            return [res["embedding"]]
        return [r["embedding"] for r in res]
    else:
        res = genai.embed_content(model=model, content=texts)
        return res.get("embedding") or res.get("embeddings") or res

def generate_completion(prompt, model="gemini-1.5-mini", **kwargs):
    # Wrapper for generation; adapt if genai client returns different structure.
    out = genai.generate_text(model=model, prompt=prompt, **kwargs)
    # Try multiple fallbacks for different client return structures:
    if hasattr(out, "result"):
        try:
            return out.result[0].content[0].text
        except Exception:
            pass
    if isinstance(out, dict) and "candidates" in out:
        return out["candidates"][0].get("content", "")
    return str(out)
