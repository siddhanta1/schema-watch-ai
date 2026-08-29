# 🚀 SchemaWatch AI

An autonomous, enterprise-grade developer utility that continuously monitors database schemas and leverages self-healing AI orchestration loops to dynamically rewrite, compile, and serve interactive OpenAPI/Swagger documentation in real time.

---

## 💡 The Problem & The Solution
Traditional API documentation is prone to technical debt. When backend developers run database migrations or alter table layouts, updating Swagger files is frequently forgotten, causing immediate friction and blockages for frontend and QA teams. 

**SchemaWatch AI** eliminates this bottleneck entirely by automating the documentation lifecycle at the data layer. 

---

## 🧠 Architectural Highlights (The Engineer's Edge)
Unlike fragile, basic prompt wrappers, this project is built using professional, defensive engineering paradigms:

* **Event-Driven File Watchers:** Leverages an efficient, low-overhead file system polling pipeline to capture structural database writes instantly.
* **Defensive Self-Healing Execution:** AI engines can be highly volatile. This tool utilizes a programmatic validator that evaluates the AI's JSON output before it touches disk. If malformed structural specifications or JSON syntax errors are detected, the system parses the error logs and automatically routes them back into a self-correcting recursive loop until 100% specification compliance is achieved.
* **Abstracted Client Architecture:** Designed with completely decoupled modular adapters, allowing teams to seamlessly plug into any major generalized cloud AI platform or host local, open-source model infrastructures.

---

## 🛠️ Project Structure
```text
schema-watch-ai/
├── core/
│   └── analyzer.py       # Core AI payload analyzer & self-healing engine
├── database/
│   └── setup_db.py       # SQLite database initialization & migration testing mock
├── templates/
│   └── openapi.json      # Dynamic, AI-compiled structural output target
├── main.py               # Root orchestrator and active file-watcher loop
├── server.py             # FastAPI presentation server hosting the interactive Swagger UI
└── requirements.txt      # Production package dependencies
```

---

## 🚀 Installation & Local Deployment

### 1. Clone the Codebase
```bash
git clone https://github.com
cd schema-watch-ai
```

### 2. Install Production Dependencies
```bash
python -m pip install -r requirements.txt
```

### 3. Initialize Your AI Platform Credentials
Open `core/analyzer.py` and input the API token, network route endpoints, or environment variables for your chosen generalized AI provider layer.

### 4. Execute the End-to-End Pipeline
Boot your services across three separate terminal instances to see the autonomous automation loop execute in real time:

* **Terminal 1 (The Watcher Loop):** 
  ```bash
  python main.py
  ```
* **Terminal 2 (The Documentation Dashboard Webpage):** 
  ```bash
  python -m uvicorn server:app --port 8000 --reload
  ```
* **Terminal 3 (Simulate a Live Developer Schema Migration):** 
  ```bash
  python -c "from database.setup_db import simulate_schema_change; simulate_schema_change()"
  ```

Once running, navigate your web browser to `http://127.0.0.1:8000` to witness your documentation portal dynamically redraw and adjust its endpoint configurations within seconds of a database change!

---

## 📄 License
Distributed under the MIT License. See `LICENSE` for details.
