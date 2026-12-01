# Testing Guide

Install test tools from `backend/` with `python -m pip install -e ".[dev]"`, then run `python -m pytest -q`. Run Ruff with `python -m ruff format --check app tests migrations` and `python -m ruff check app tests migrations`. From `dashboard/`, run `npm run lint` and `npm run build`.

Backend coverage includes score and priority rules, missing evidence, CSV validation, case lifecycle, review persistence, exports, audit-chain verification, duplicate analysis, mocked Gemini provider success and sanitized failures, and database/API behavior.

CS-01 through CS-20 are each executed as a separately reported parameterized workflow test. Each checks synthetic labeling, documented primary-agent evidence attribution, all four coordinator runs, evidence-bounded findings, ordered audit verification, report creation, and CSV download. This is workflow and traceability coverage; it does not assert every design document's risk tier, legal applicability, source validation, or reviewer disposition.

CS-18 additionally tests the suppression guard with a structured synthetic fixture containing all seven required verification checks, and verifies that suppression does not create an escalation. Each missing guard is tested and must route to human review. The prose-only CS-18 browser execution remains in review because its illustrative hashes are not verifiable evidence artifacts.

CS-20 additionally verifies contributions from all four agents, transaction/communication/regulatory evidence references, a traceable report, and a valid audit chain. It does not validate a real regulatory source or legal conclusion.

The scenario Markdown files remain architecture trace-throughs. No automated test claims they reproduce real investigations. Regulatory source integrations, complete D1-D7 expected-outcome acceptance, authentication/RBAC, production resilience, and performance testing remain work before deployment.

Gemini tests use a mocked SDK client and never call Google. To validate live connectivity, configure a backend-only key and use `POST /api/v1/settings/provider-check`, which sends a fixed health prompt without case data. Do not include real customer data in provider tests.
