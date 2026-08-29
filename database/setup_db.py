import sqlite3
import os

DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "../app.db"))

def init_database():
    """Creates a basic starting schema."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create an initial users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()
    print(f"✅ Initialized app.db at {DB_PATH}")

def simulate_schema_change():
    """Simulates a developer adding a new column or table later."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        # Simulate adding a 'role' column to the users table
        cursor.execute("ALTER TABLE users ADD COLUMN role TEXT DEFAULT 'user';")
        conn.commit()
        print("🚀 Schema change simulated: Added 'role' column to 'users' table.")
    except sqlite3.OperationalError:
        print("ℹ️ Column 'role' already exists or schema modification skipped.")
    finally:
        conn.close()

if __name__ == "__main__":
    init_database()
