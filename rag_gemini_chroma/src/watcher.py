import time, os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from embedder import process_file
import chromadb

WATCH_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data") if os.path.dirname(__file__) else "./data"

class KBWatcher(FileSystemEventHandler):
    def on_modified(self, event):
        if event.is_directory: return
        process_file(event.src_path)

    def on_created(self, event):
        if event.is_directory: return
        process_file(event.src_path)

    def on_deleted(self, event):
        if event.is_directory: return
        client = chromadb.PersistentClient(path="./chroma_db")
        collection = client.get_or_create_collection("knowledge")
        existing = collection.get(where={"source": event.src_path})
        if existing and existing.get("ids"):
            collection.delete(ids=existing["ids"])
            print(f"🗑️ Deleted from Chroma: {event.src_path}")

def watch_folder():
    os.makedirs(WATCH_DIR, exist_ok=True)
    handler = KBWatcher()
    obs = Observer()
    obs.schedule(handler, WATCH_DIR, recursive=True)
    obs.start()
    print(f"📂 Watching {WATCH_DIR} for changes...")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        obs.stop()
    obs.join()

if __name__ == "__main__":
    watch_folder()
