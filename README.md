# MuseGen — GenAI-enhanced Internship Project (Scaffold)

This scaffold contains a minimal, working backend (FastAPI) and a frontend (React + Vite)
with example endpoints and components to get interns started on the project.

## Quick start (backend)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
export DATABASE_URL="sqlite:///./dev.db"
export GENAI_API_KEY="<your-key>"
export JWT_SECRET="devsecret"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Quick start (frontend)

```bash
cd frontend
npm install
npm run dev
```

## What's included
- backend/: FastAPI app with auth, notes, and ai endpoints (minimal)
- frontend/: Vite + React TypeScript app skeleton
- infra/: docker-compose + simple CI stub
