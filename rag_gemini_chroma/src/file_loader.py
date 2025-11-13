import os
import pandas as pd
from PyPDF2 import PdfReader
from docx import Document

def load_text_from_file(file_path: str) -> str:
    ext = os.path.splitext(file_path)[-1].lower()
    try:
        if ext == ".txt":
            with open(file_path, "r", encoding="utf-8") as f:
                return f.read()

        elif ext == ".pdf":
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() or ""
            return text

        elif ext == ".docx":
            doc = Document(file_path)
            return "\n".join([p.text for p in doc.paragraphs])

        elif ext in [".xls", ".xlsx"]:
            df = pd.read_excel(file_path, dtype=str)
            return df.to_string(index=False)

        else:
            return ""
    except Exception as e:
        print(f"[ERROR] Failed to read {file_path}: {e}")
        return ""
