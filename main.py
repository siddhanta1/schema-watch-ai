import time
import os
import json
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from core.analyzer import extract_schema_raw, generate_openapi_spec

DB_FILE_NAME = "app.db"
DOCS_OUTPUT_FILE = "templates/openapi.json"

class DatabaseSchemaWatcher(FileSystemEventHandler):
    """Listens specifically for database file rewrite/save operations."""
    def __init__(self):
        self.last_triggered = 0

    def on_modified(self, event):
        # Prevent double-triggering on single file save operations
        if os.path.basename(event.src_path) == DB_FILE_NAME:
            current_time = time.time()
            if current_time - self.last_triggered > 2:  # 2-second debounce rate
                self.last_triggered = current_time
                print("\n⚡ Database modification detected! Running autonomous documentation cycle...")
                self.process_schema_change(event.src_path)

    def process_schema_change(self, db_path):
        print("🔍 Step 1: Extracting new structural SQL schema...")
        raw_schema = extract_schema_raw(db_path)
        
        print("🤖 Step 2: Requesting local AI engine to rewrite OpenAPI blueprints...")
        spec = generate_openapi_spec(raw_schema)
        
        # Save structural JSON documentation down to disk
        with open(DOCS_OUTPUT_FILE, "w", encoding="utf-8") as f:
            json.dump(spec, f, indent=2)
        print(f"📝 Step 3: Successfully saved updated documentation to '{DOCS_OUTPUT_FILE}'")

def start_watcher():
    path_to_watch = "."
    event_handler = DatabaseSchemaWatcher()
    observer = Observer()
    observer.schedule(event_handler, path=path_to_watch, recursive=False)
    observer.start()
    print(f"👀 SchemaWatch AI is actively monitoring '{DB_FILE_NAME}' for schema updates...")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    # Ensure template destination folder exists
    os.makedirs("templates", exist_ok=True)
    start_watcher()
