# Deployment Guide

Local Windows instructions are in the root README. Frontend and backend deploy independently; nothing in this guide publishes or changes the existing Vercel deployment.

## Backend host

Use a Python 3.12 runtime. Install from `backend/` with `pip install .`, then run `uvicorn app.main:app --host 0.0.0.0 --port $PORT`. Supply `DATABASE_URL`, `CORS_ORIGINS`, and any Gemini key through the host's secret/configuration facility. SQLite is appropriate only for local development or a single-instance disposable demo; use PostgreSQL with reviewed migrations for hosted multi-user use. The prototype has no authentication and should not be exposed publicly.

For local container development, `docker compose up --build` starts PostgreSQL and the API. Set `POSTGRES_PASSWORD` in your shell or an untracked local `.env` file before starting Compose; there is no committed password fallback. The API port is bound to loopback. Do not use real customer data or expose this unauthenticated prototype to a public network.

## Existing Vercel frontend

Keep Vercel project root at `dashboard`, build command `npm run build`, output directory `dist`, install command `npm install`. Configure `VITE_API_BASE_URL` to the hosted API URL ending in `/api/v1`, then redeploy the frontend only when explicitly desired. Configure backend `CORS_ORIGINS` with the exact Vercel origin (scheme and hostname, no wildcard). Do not put `GEMINI_API_KEY` in Vercel frontend variables.

For local Vite, set `VITE_API_BASE_URL=http://localhost:8000/api/v1` in `dashboard/.env.local` if the default is unsuitable. Frontend env values are bundled and public.

## Build checks

From `dashboard/`, use `npm run build`; deploy the generated `dist/` directory. API docs are served at `/docs`. No deployment has been performed or verified as part of this local implementation.
