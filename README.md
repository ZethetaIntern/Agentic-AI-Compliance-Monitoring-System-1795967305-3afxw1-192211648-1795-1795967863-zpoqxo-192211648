# Agentic AI Compliance Monitoring System

Project 1B is a local, evidence-backed compliance monitoring application built around four bounded agents and a deterministic coordinator. Alerts are review signals, not legal findings. The repository retains the original D1–D7 architecture documents and CS-01–CS-20 scenario traces; those documents describe design intent and are not automatically converted into legal conclusions or test results.

The current application includes a FastAPI backend, SQLite persistence (PostgreSQL-compatible SQLAlchemy models), a React/Vite operations dashboard, deterministic transaction and communication indicator checks, a Gemini provider adapter, human review, audit events, reports, CSV import, and a synthetic demo case. Configure Gemini to enable live LLM-assisted communication review. No API key is included.

## Features

- Case creation, evidence attachment, filtering, investigation timeline and human review decisions.
- TM, CS, RU and RG run through one central coordinator. Direct agent-to-agent calls are not used.
- Deterministic confidence/risk formulas, explicit missing-evidence states, prioritization and narrow CS-18 suppression guard.
- Google Gemini adapter behind an LLM provider interface. Gemini is used only for bounded communication analysis when configured; policy, priority, escalation and workflow decisions remain deterministic.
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

Create `backend/.env` by copying `backend/.env.example`. Set `GEMINI_API_KEY` to your private key and optionally update `GEMINI_MODEL`. Keep the key only in the backend environment; never add it to frontend configuration or commit it. Restart the backend. `/api/v1/health` reports `llm.configured`; it never returns the key. Without the key, CS uses the local deterministic indicator check and labels no LLM result as Gemini output. See [implementation guide](docs/implementation-guide.md).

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

Frontend and backend are separate deployment units. The Vercel deployment is not modified by local development. Configure Vercel’s project root as `dashboard`, build command `npm run build`, output `dist`, and frontend variable `VITE_API_BASE_URL` to the hosted backend API base ending in `/api/v1`. Configure backend CORS with the exact deployed frontend origin. Details: [deployment guide](docs/deployment-guide.md).

## Security limitations

This is a prototype, not a certified or production compliance system. It has no user authentication/authorization or role enforcement yet; reviewer names are recorded as submitted. Do not expose it publicly or use real regulated data. Before institution use, implement SSO/RBAC, authorization policy enforcement, secure evidence storage, managed secrets and keys, privacy/residency review, source connector validation, immutable external audit checkpoints, threat modeling, operational controls, and independent model/rule validation. See [security guide](docs/security-guide.md).

## Known limitations

- The transaction and communication checks are transparent prototype indicators, not validated surveillance models.
- Gemini currently assists only communication evidence analysis; it must be configured and network-accessible. Its output is not a legal decision.
- RU has no live regulatory feed connector or source allowlist configured.
- CSV rows are persisted and linked as case evidence when a case is selected; no financial institution source-system reconciliation is provided.
- The scenario execution endpoint analyzes synthetic text from each document; it does not claim to reproduce its expected disposition or count as a passed scenario test.
- Human review is persisted but not authenticated. Evidence/audit hash linkage is not an immutable write-once control.
- Workload, throughput, availability, recovery, and regulatory effectiveness targets have not been benchmarked or validated.

## Preserved design documentation

Original requirements, architecture, agent specifications, protocol and governance documentation remain in `docs/`. The 20 scenario trace-throughs remain under `tests/scenarios/`. Implementation status does not rewrite or upgrade the claims in those design artifacts.
