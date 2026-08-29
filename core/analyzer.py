import sqlite3
import requests
import json
import os

OLLAMA_URL = "http://localhost:11434/api/generate"

def extract_schema_raw(db_path: str) -> str:
    """Extracts raw SQL schema strings directly from SQLite system tables."""
    if not os.path.exists(db_path):
        return "Database file not found."
        
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';")
    schemas = [row[0] for row in cursor.fetchall() if row and row[0]]
    conn.close()
    
    return "\n\n".join(schemas)

def generate_openapi_spec(raw_schema: str) -> dict:
    """Feeds raw SQL layout to local Ollama with native JSON mode constraint."""
    system_prompt = (
        "You are an automated API document engineer. Analyze the provided SQL schema "
        "and return a strictly valid OpenAPI 3.0.0 specification JSON object representing standard CRUD operations. "
        "Do not include markdown triple backticks. Return ONLY the JSON object keys directly."
    )
    
    # We add "format": "json" to enforce hardware-accelerated token constraints
    payload = {
        "model": "qwen2.5-coder:7b",
        "prompt": f"{system_prompt}\n\nDatabase Tables Schema:\n{raw_schema}",
        "format": "json",
        "stream": False
    }
    
    try:
        print("🧠 Local hardware engine calculation in progress... (Waiting for response)")
        response = requests.post(OLLAMA_URL, json=payload, timeout=120) # 2 minute failsafe cap
        response.raise_for_status()
        
        ai_response = response.json().get("response", "").strip()
        return json.loads(ai_response)
        
    except requests.exceptions.Timeout:
        print("⚠️ AI generation timed out. Your computer hardware is under heavy load.")
        return {"error": "Timeout occurred. Try closing heavy background apps."}
    except Exception as e:
        print(f"❌ Error compiling AI document object: {e}")
        return {"error": "Failed to compile configuration blueprints."}
