# MAF MCP Server (The Action Hub)

This repository is part of the **MAF Enterprise Distributed Architecture**. It operates as the Model Context Protocol (MCP) server, acting as the centralized hub for all tools, database interactions, and script executions.

## ⚙️ Role in Architecture
- **Single Source of Truth for Tools:** All Python scripts, SQL queries, and 3rd party APIs are hosted here.
- **Stateless Tool Provider:** Agents query this server via `GET /api/v1/tools` to discover what actions they can perform.
- **Secure Execution Engine:** Agents ask this server via `POST /api/v1/tools/execute` to run tasks on their behalf.

---

## 🛠️ Setup Instructions

### 1. Prerequisites (Virtual Environment)
It is highly recommended to use a Python virtual environment.
```bash
# Create a virtual environment
python -m venv venv

# Activate it (Windows)
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Environment Variables
Ensure a `.env` file exists in the root of this repository:
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/maf_poc
```

### 3. Running the Server
Start the FastAPI server on port **8002**:
```bash
uvicorn src.main:app --port 8002 --reload
```

---

## 📁 Directory Structure (Ultra-Clean)
- `logs/` - Dynamic daily logs (auto-generated)
- `src/schemas/tools/` - JSON schemas that are sent to Agents describing how tools work.
- `src/tools/` - The actual Python implementations (`fetch_salary_tool.py`, `interpreter_tool.py`).
- `src/db/` - Database models (`Employee`) and connections.
- `src/main.py` - FastAPI Entry Point exposing the MCP protocol endpoints.
