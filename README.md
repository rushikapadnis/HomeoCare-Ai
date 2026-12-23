# HomeoCare AI

An educational health-information chatbot prototype. It is not a medical device or clinical decision-support system.

## Stack
- React + Vite
- FastAPI + Groq
- PostgreSQL + pgvector
- SQLAlchemy

## Local development
1. Start PostgreSQL: `docker compose up -d db`
2. Backend: create a Python 3.11 virtual environment in `backend`, install `requirements.txt`, copy `.env.example` to `.env`, add your Groq API key, then run `uvicorn app.main:app --reload`.
3. Frontend: in `frontend`, run `npm install`, then `npm run dev`.

Backend: http://localhost:8000  
Swagger: http://localhost:8000/docs  
Frontend: http://localhost:5173

## Safety scope
The assistant must not diagnose, prescribe remedies or doses, claim homeopathy cures disease, or recommend replacing evidence-based care. Emergency messages are escalated to urgent medical care guidance. The initial version does not yet have RAG, authentication, rate limiting, migrations, or production observability.

## Before production
Add Alembic migrations, authentication and authorization, rate limiting, request size limits, structured audit-safe logging, secrets management, backup/restore, monitoring, privacy/retention controls, security review, and a clinically reviewed safety test suite. Do not ingest identifiable patient records into this prototype.
