# Deployment Guide

## Intended hosting layout

- Frontend: Vercel, project root `dashboard`, `npm run build`, output `dist`.
- API: Render web service with repository root as Docker build context and `backend/Dockerfile` as the Dockerfile. The image installs psycopg 3, normalizes Render's `postgres://` or `postgresql://` internal database URL to `postgresql+psycopg://`, runs `alembic upgrade head`, then starts Uvicorn on Render's `PORT`. Configure the health-check path as `/api/v1/health`.
- Database: managed PostgreSQL. Set `DATABASE_URL` to a `postgresql+psycopg://` connection string. Do not use SQLite on an ephemeral host.
- Browser to API: HTTPS only; set `VITE_API_BASE_URL` to the API origin plus `/api/v1`. Set backend `CORS_ORIGINS` to the exact Vercel origin.

This layout is deployment configuration guidance only. No Render or Vercel service has been provisioned or deployed by this repository change. Do not publish a live URL until both services are provisioned and verified.

## Backend environment

Configure these in the backend host's secret/environment settings, never in Git or Vercel frontend variables:

- `APP_ENV=production`
- `DATABASE_URL` for managed PostgreSQL
- `CORS_ORIGINS` with the exact frontend origin
- `API_VIEWER_TOKEN`, `API_REVIEWER_TOKEN`, and `API_ADMIN_TOKEN`, each a separate randomly generated secret with at least 32 characters
- `API_RATE_LIMIT_PER_MINUTE` (default `120`); uploads are limited to 10 requests per minute per client
- `GEMINI_API_KEY` only when Gemini is intentionally enabled
- `DEMO_MODE=true` unless synthetic fixture seeding has been deliberately disabled

The role tokens are shared bearer credentials, not user accounts or SSO. Protect and rotate them through the host's secret manager. Never send them in URLs or logs. Production startup refuses absent, short, or duplicate role tokens. Viewer can read case data; reviewer can perform API writes; admin is required for settings and regulatory source operations. Health remains public for the platform's health probe. Rate limiting is in-process and resets on restart; use an edge/API gateway for distributed enforcement.

## Database and migrations

Run Alembic migrations as a release step with `alembic upgrade head` from `backend/`. Do not rely on SQLite or `Base.metadata.create_all` for production schema evolution. Backups, retention, region and recovery settings must be configured in the managed database provider. No real customer or regulated data is included or appropriate for this prototype.

## Frontend environment

Set `VITE_API_BASE_URL=https://<deployed-api-host>/api/v1` in Vercel. Values prefixed with `VITE_` are public and bundled into the browser; never put API role tokens or `GEMINI_API_KEY` there. The current dashboard does not provide an identity login flow, so it is not ready for direct public multi-user use with production bearer authentication. Add an identity provider and safe token delivery before exposing authenticated operations to end users.

## Security and limitations

No deployment or public URL is asserted here. Verify HTTPS, database connectivity, health, authorization, safe synthetic demo workflows, browser console, and host logs after provisioning. Keep demo data visibly synthetic. Local audit hash-chain verification is not an immutable checkpoint; reviewer names are free text, not authenticated identities. Client-supplied evidence provenance and authorization references are not independently verified. Therefore communication screening is unavailable for uploaded communication evidence and CS-18 cannot auto-suppress. DNS checks and disabled redirects reduce SSRF risk, but provider-level outbound network restrictions are still needed to address DNS rebinding. Regulatory retrieval records are candidates only; a human must validate interpretation and control mapping.
