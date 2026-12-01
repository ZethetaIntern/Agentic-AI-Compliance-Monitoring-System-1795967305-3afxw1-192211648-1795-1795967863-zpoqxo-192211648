# Agentic AI Compliance Monitoring System

Project 1B is a local, evidence-backed compliance monitoring application built around four bounded agents and a deterministic coordinator. Alerts are review signals, not legal findings. The repository retains the original D1–D7 architecture documents and CS-01–CS-20 scenario traces; those documents describe design intent and are not automatically converted into legal conclusions or test results.

The current application includes a FastAPI backend, SQLite persistence (PostgreSQL-compatible SQLAlchemy models), a React/Vite operations dashboard, deterministic transaction and communication indicator checks, a Gemini provider adapter, human review, audit events, reports, CSV import, and a synthetic demo case. Configure Gemini to enable live LLM-assisted communication review. No API key is included.

## Features

- Case creation, evidence attachment, filtering, investigation timeline and human review decisions.
- TM, CS, RU and RG run through one central coordinator. Direct agent-to-agent calls are not used.
- Deterministic confidence/risk formulas, explicit missing-evidence states, prioritization, and a CS-18 guard that prevents suppression without independent verification.
- Google Gemini adapter behind an LLM provider interface. Communication uploads remain unavailable until a trusted server-side authorization verifier is configured; policy, priority, escalation and workflow decisions remain deterministic.
- Persisted findings, reports, source references and per-case ordered audit hash links.
- Transaction and communication CSV import with required-column checks, row validation, duplicate detection and invalid-row retention.
- Scenario browser and synthetic scenario-text execution. Execution results are separate from documentation and tests.
- PDF and text report downloads.

## Four agents

| ID | Responsibility | Boundary |
|---|---|---|
| TM | Transaction/order/payment pattern indicators | No trade/payment action, filing, or guilt determination. |
| CS | Authorized communication indicators | Uses supplied case evidence; no intent or legal conclusions. Gemini output is schema checked and evidence-ID constrained. |
| RU | Regulatory source provenance and candidate mapping | No live source polling is configured; unavailable source coverage is reported explicitly. No legal applicability decision. |
| RG | Evidence-linked case snapshot reporting | Does not change severity, approve cases, or submit external reports. |

## Architecture and workflow

`React dashboard → FastAPI → SQLAlchemy repositories → central coordinator → TM / CS / RU / RG → deterministic scoring and review routing → immutable report snapshot → human review`.

MAMP and MDEC documents in `docs/` remain the design baseline. Current runtime is a single-process local prototype. SQLite is the default; the connection string supports PostgreSQL drivers. The local audit table stores per-case sequence numbers and SHA-256 links; it is not independently checkpointed immutable storage and is not tamper-proof against a privileged database operator.

## Repository structure

```text
backend/       FastAPI application, agents, coordinator, persistence and tests
dashboard/     Existing React/Vite application, upgraded to use the API
docs/          Preserved architecture, requirements, protocol and governance design
tests/         Preserved CS-01–CS-20 scenario documentation
```

## Screenshots

Add reviewed application screenshots here after running the local application. No screenshots are included yet.

## Prerequisites

- Python 3.12 or newer (3.12 recommended for the target environment).
- Node.js 20 or newer and npm.
- Gemini API key only for live Gemini calls. The rest of the system runs without it.

## Install and run locally (PowerShell)

```powershell
cd C:\Users\Admin\Project1B-Compliance-Monitoring-System\backend
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

In a second PowerShell window:

```powershell
cd C:\Users\Admin\Project1B-Compliance-Monitoring-System\dashboard
npm install
npm run dev
```

Dashboard: `http://localhost:5173` · API docs: `http://localhost:8000/docs` · Health: `http://localhost:8000/api/v1/health`.

SQLite creates `backend/compliance.db` when the backend starts. It is ignored by Git. Current development schema is initialized from SQLAlchemy metadata. For controlled schema changes, use Alembic migrations as described in [implementation guide](docs/implementation-guide.md).

## Gemini setup

Create `backend/.env` by copying `backend/.env.example`. Set `GEMINI_API_KEY` to your private key and optionally update `GEMINI_MODEL`. Keep the key only in the backend environment; never add it to frontend configuration or commit it. Restart the backend. `/api/v1/health` reports `llm.configured`; it never returns the key. A configured Gemini key does not bypass the server-side communication authorization gate. See [implementation guide](docs/implementation-guide.md).

## Production access tokens

When `APP_ENV=production`, the backend requires three distinct random secrets of at least 32 characters: `API_VIEWER_TOKEN`, `API_REVIEWER_TOKEN`, and `API_ADMIN_TOKEN`. Provision and rotate them only through the backend host's secret manager. The dashboard accepts the assigned bearer token in its header and keeps it in the current tab's `sessionStorage`; disconnect or close the tab to clear it. These shared role tokens do not provide individual identity, SSO, or authenticated reviewer attribution. See [deployment guide](docs/deployment-guide.md).

## Tests and build

```powershell
cd backend
python -m pytest
ruff check app tests
cd ..\dashboard
npm run build
npm run lint
```

Run results are reported separately from the design scenario narratives. See [testing guide](docs/testing-guide.md).

## API overview

Core routes include `/health`, `/api/v1/agents`, `/api/v1/cases`, case evidence/events/analyze/review/reports, `/api/v1/scenarios`, `/api/v1/imports/{transactions|communications}`, `/api/v1/reports`, `/api/v1/sources`, and `/api/v1/settings/status`. `POST /api/v1/settings/provider-check` performs an explicit minimal Gemini check with a fixed prompt and no case data. Full examples are in [API guide](docs/api-guide.md); interactive OpenAPI is available at `/docs` while the API is running.

## Deployment

The existing Render services are [agentic-compliance-dashboard.onrender.com](https://agentic-compliance-dashboard.onrender.com) and [agentic-compliance-api.onrender.com](https://agentic-compliance-api.onrender.com), with API docs at [agentic-compliance-api.onrender.com/docs](https://agentic-compliance-api.onrender.com/docs). The frontend returned HTTP 200 during the latest check; the backend health request timed out, so API/database readiness is not verified. These are configured service URLs, not a claim that deployment is healthy. The production frontend build uses `dashboard/.env.production` to target the API at `/api/v1`. The Render API Docker build requires repository root as context and `backend/Dockerfile` as the Dockerfile. Configure the database using its Render internal URL, run Alembic migrations, and set `CORS_ORIGINS` to `https://agentic-compliance-dashboard.onrender.com`. See [deployment guide](docs/deployment-guide.md) for required production secrets and limitations.

## Security limitations

This is a prototype, not a certified or production compliance system. Production API access supports configured viewer, reviewer, and admin bearer tokens; these are manually provisioned shared secrets, not SSO or authenticated individual identities. Reviewer names remain free text and are not authenticated identities. Do not use real regulated data. Production deployment still requires managed identity/SSO, secure evidence storage, external immutable audit checkpoints, privacy/residency review, and independent model/rule validation. Local hash-chain checks detect modification only against the locally stored chain and are not immutable or independently checkpointed. See [security guide](docs/security-guide.md).

## Known limitations

- The transaction checks are transparent prototype indicators, not validated surveillance models. Communication analysis is gated off because this repository has no independent authorization verifier.
- Gemini is not used to make legal or disposition decisions. A configured key alone does not enable communication analysis.
- RU has no live regulatory feed connector or source allowlist configured.
- CSV rows are persisted and linked as case evidence when a case is selected; no financial institution source-system reconciliation is provided.
- The scenario execution endpoint analyzes synthetic text from each document; it does not claim to reproduce its expected disposition or count as a passed scenario test.
- Human review decisions are persisted, but the reviewer name is caller supplied and cannot establish the reviewer's identity. Evidence/audit hash linkage is not an immutable write-once control.
- Client supplied evidence provenance and authorization claims are untrusted. Without a configured independent verifier, communication evidence is unavailable for analysis and CS-18 evidence remains reviewable; no alert suppression is enabled.
- Workload, throughput, availability, recovery, and regulatory effectiveness targets have not been benchmarked or validated.

## Preserved design documentation

Original requirements, architecture, agent specifications, protocol and governance documentation remain in `docs/`. The 20 scenario trace-throughs remain under `tests/scenarios/`. Implementation status does not rewrite or upgrade the claims in those design artifacts.
