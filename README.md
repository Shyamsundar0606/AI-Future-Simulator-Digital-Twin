# AI Future Simulator / Digital Twin

A portfolio-ready full-stack local AI app that builds a personal digital twin profile, simulates future career paths, compares tradeoffs, and creates practical roadmaps. It runs 100% locally with SQLite and Ollama, and it still works with a rule-based fallback when Ollama is not running.

## Features

- JWT authentication with local user accounts
- Personal profile builder for education, skills, interests, goals, habits, time, countries, career interests, and risk tolerance
- Modular AI-style agent pipeline: Profile Agent, Scenario Agent, Simulation Agent, Roadmap Agent, Critic Agent
- Local Ollama integration at `http://localhost:11434`
- Rule-based fallback simulation when Ollama is unavailable
- Local RAG knowledge base for career documents with PDF/TXT/MD upload
- Offline keyword retrieval fallback when local embedding packages are unavailable
- Scenario comparison with scores out of 100
- Roadmaps for 7 days, 30 days, 6 months, and 2 years
- Clean Next.js dashboard, profile, simulation, and results screens
- SQLite MVP with SQLAlchemy structure that can later point to PostgreSQL

## Architecture

```text
Next.js + React + Tailwind
        |
        | JWT + JSON over HTTP
        v
FastAPI + SQLAlchemy + SQLite
        |
        | optional local LLM call
        v
Ollama llama3.1:8b
```

The backend orchestrator runs:

```text
Profile Agent -> Scenario Agent -> Simulation Agent -> Roadmap Agent -> Critic Agent
```

## Tech Stack

- Frontend: Next.js, React, Tailwind CSS, lucide-react
- Backend: FastAPI, Python, SQLAlchemy, JWT auth
- Database: SQLite for MVP
- Local AI: Ollama with `llama3.1:8b` by default
- Deployment style: local dev or Docker Compose

## Screenshots

Add screenshots here after running the app:

- Dashboard
- Profile Builder
- Simulation Page
- Results Page

## Folder Structure

```text
ai-future-simulator/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── core/
│   │   ├── db/
│   │   ├── schemas/
│   │   ├── api/
│   │   ├── agents/
│   │   └── utils/
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
├── frontend/
│   ├── app/
│   ├── components/
│   ├── lib/
│   ├── package.json
│   ├── tailwind.config.js
│   └── README.md
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Local Setup

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Linux/Mac:

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Seed demo data:

```bash
cd backend
python -m app.utils.seed
```

Demo account:

- Email: `shyamsundar@example.com`
- Password: `Password123!`

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000`.

### Ollama

```bash
ollama pull llama3.1:8b
ollama serve
```

Alternative local models can be configured in `backend/.env`:

```text
OLLAMA_MODEL=mistral
OLLAMA_MODEL=phi3
OLLAMA_MODEL=gemma2:2b
```

If Ollama is not running, the backend catches the connection failure and returns a practical Python-generated fallback simulation.

## Docker

```bash
docker compose up --build
```

The frontend runs at `http://localhost:3000` and the backend at `http://localhost:8000`.

## API Endpoints

Auth:

- `POST /api/auth/register`
- `POST /api/auth/login`

Profile:

- `POST /api/profile`
- `GET /api/profile`
- `PUT /api/profile`
- `POST /api/profile/upload-resume`
- `POST /api/profile/save-from-resume`
- `GET /api/profile/resume-preview`

Resume upload is local-only and uses PyMuPDF to extract PDF text in memory. The parser tries Ollama first and falls back to a rule-based parser if the local model is unavailable.

Knowledge Base:

- `POST /api/knowledge/upload`
- `GET /api/knowledge/documents`
- `DELETE /api/knowledge/documents/{id}`
- `POST /api/knowledge/query`
- `GET /api/knowledge/categories`

The knowledge base supports PDF, TXT, and MD files. Documents are extracted locally, chunked, stored in SQLite, and retrieved during simulations. If `sentence-transformers` and `chromadb` are installed, the backend can use local embeddings and a local Chroma store. If they are unavailable, the app falls back to keyword-based retrieval so it still works offline.

Example use cases:

- Upload AI Engineer job descriptions to improve skill gap analysis
- Upload cybersecurity roadmaps to make AI Security Engineer simulations more specific
- Upload startup notes to improve founder path risks and milestones
- Ask questions on `/knowledge-base` and inspect the source chunks used

Simulation:

- `POST /api/simulate`
- `GET /api/simulations`
- `GET /api/simulations/{id}`
- `GET /api/simulations/{id}/activities`
- `GET /api/dashboard/summary`

The dashboard summary endpoint returns total simulations, best path, average score, latest simulation, recent simulations, and recent agent activity. The activities endpoint returns the per-agent workflow timeline for a saved simulation.

## Demo Profile

The seed script creates a local demo user for Shyamsundar Sasikumar:

- Background: Master's in Computer Security at EPITA, Paris
- Skills: Python, Linux, networking, Flask, FastAPI, React basics, machine learning basics
- Interests: AI agents, applied AI, full-stack AI products
- Goals: Become job-ready for AI or AI-related roles
- Preferred countries: France, India, Remote
- Risk tolerance: Medium

Demo simulation paths:

- AI Security Engineer
- SOC Analyst / Detection Engineer
- Cybersecurity Startup Founder

## Future Improvements

- Add PostgreSQL support through `DATABASE_URL`
- Add Alembic migrations
- Add downloadable PDF reports
- Add scenario history analytics
- Add local embeddings with FAISS or SQLite vector extensions
- Add richer Ollama prompt evaluation and JSON repair
- Add Playwright end-to-end tests

## Resume Bullet

Built a full-stack local AI digital twin simulator using Next.js, FastAPI, SQLite, JWT authentication, Ollama local LLM integration, modular AI agents, fallback simulation logic, and personalized career roadmapping.
