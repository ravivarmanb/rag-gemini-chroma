# Gemini + Chroma RAG App (Ready-to-run)

## What this contains
- Streamlit UI (`src/app.py`) that runs a chat-style RAG interface.
- Automatic folder watcher (`src/watcher.py`) that indexes files added/modified in `data/`.
- Multi-format file loader (`src/file_loader.py`) for TXT, PDF, DOCX, XLSX.
- Hybrid chunking (token pre-chunking + semantic merge) and embedding caching.
- Local Chroma DB persistence in `chroma_db/`.

## Quickstart (Windows)
1. Rename `.env.template` to `.env` and add your Gemini API key:
   ```
   GEMINI_API_KEY=sk-...
   ```
2. Create a Python virtual environment and install dependencies:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Run the Streamlit app (this also spawns the folder watcher in a background thread):
   ```powershell
   streamlit run src/app.py
   ```
4. Drop files into the `data/` folder (txt, pdf, docx, xlsx). They will be auto-indexed.
5. Ask questions via the Streamlit UI. The app will try local knowledge first, then fallback to Gemini.

## Notes
- This package uses the free-tier Gemini embedding & generation models. Watch your quota.
- Chroma DB files will be written to `chroma_db/` in the project root.
- If you want sample test files, add them to `data/` and the watcher will index them.
