# Backend

FastAPI backend for the AI Future Simulator. It provides JWT auth, SQLite persistence, profile management, local Ollama integration, and a rule-based fallback simulation engine.

## Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Linux/Mac activation:

```bash
source venv/bin/activate
```

Seed demo data:

```bash
python -m app.utils.seed
```

Demo login:

- Email: `shyamsundar@example.com`
- Password: `Password123!`
