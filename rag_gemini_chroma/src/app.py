import streamlit as st
from retriever import answer
import threading
from watcher import watch_folder

st.set_page_config(page_title="Gemini RAG", page_icon="💡")
st.title("💡 Gemini RAG Chat (Chroma + Auto Sync)")

# Run folder watcher in background (daemon so it doesn't block)
if "watcher_started" not in st.session_state:
    threading.Thread(target=watch_folder, daemon=True).start()
    st.session_state["watcher_started"] = True

query = st.text_area("Ask your question:")
if st.button("Ask Gemini"):
    if not query.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Thinking..."):
            ans = answer(query)
        st.markdown("### 🧠 Answer:")
        st.write(ans)

st.info("📂 Drop or edit files in `data/` folder — they’ll be auto-indexed into Chroma.")
