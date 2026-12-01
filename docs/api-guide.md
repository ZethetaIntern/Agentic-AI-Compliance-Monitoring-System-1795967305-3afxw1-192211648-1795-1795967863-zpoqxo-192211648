# API Guide

Base URL during local development: `http://localhost:8000/api/v1`. JSON requests use `Content-Type: application/json`; CSV import uses multipart form data. Interactive schema: `http://localhost:8000/docs`.

## Main routes

| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Database status and LLM configuration; configured providers are marked `not_probed`. |
| GET | `/agents` | Agent readiness and last persisted execution. |
| GET | `/agents/{TM\|CS\|RU\|RG}/activity` | Persisted agent activity. |
| GET | `/dashboard/summary` | Case counts, priorities and recent cases. |
| GET/POST | `/cases` | Paginated/searchable case list and case creation. |
| GET | `/cases/{id}` | Case, findings, evidence and review history. |
| POST | `/cases/{id}/evidence` | Attach typed case evidence. |
| POST | `/cases/{id}/analyze` | Run the coordinator workflow. |
| GET | `/cases/{id}/events` | Ordered audit events and hash links. |
| POST | `/cases/{id}/review` | Persist human review decision. |
| GET | `/cases/{id}/reports` | Case report history. |
| GET | `/reports/{id}/download?format=pdf\|txt\|csv` | Download report artifact. |
| POST | `/imports/transactions?case_id={id}` | Validate and persist transaction CSV rows. |
| POST | `/imports/communications?case_id={id}` | Validate and persist communication CSV rows. |
| GET | `/scenarios` | Read original scenario titles and distinguish docs/tests. |
| POST | `/scenarios/{CS-01..CS-20}/execute` | Create a synthetic case from scenario text and run the workflow. |
| GET | `/sources` | List case-linked regulatory source evidence, marked unverified. |
| POST | `/sources` | Register an HTTPS source whose exact hostname is in `REGULATORY_ALLOWED_DOMAINS`. |
| POST | `/sources/{id}/check?case_id={id}` | Fetch <=2 MB with redirects disabled, hash content and store a source version. |
| GET | `/escalations?status=OPEN` | List persisted human-review escalations. |
| GET | `/settings/status` | Backend, database, provider and prototype security status. |
| POST | `/settings/provider-check` | Send a fixed, case-free health prompt to Gemini and report configured/available status. With no key, returns `NOT_CONFIGURED` without network access. |

## Example: create a case and attach evidence

```powershell
$case = Invoke-RestMethod -Method Post http://localhost:8000/api/v1/cases -ContentType 'application/json' -Body '{"title":"Example review","description":"Synthetic fixture only"}'
$evidence = @{kind='TRANSACTION';source='Authorized source reference';summary='Repeated unusual deposits in a defined period';provenance=@{fixture=$true}} | ConvertTo-Json
Invoke-RestMethod -Method Post "http://localhost:8000/api/v1/cases/$($case.id)/evidence" -ContentType 'application/json' -Body $evidence
Invoke-RestMethod -Method Post "http://localhost:8000/api/v1/cases/$($case.id)/analyze"
```

Case evidence kinds: `TRANSACTION`, `COMMUNICATION`, `REGULATORY`, `OTHER`. Review decisions: `ACKNOWLEDGED`, `NEEDS_MORE_EVIDENCE`, `ESCALATED`, `CLOSED`. The API has no authentication in this prototype; do not expose it beyond a trusted local environment.

## CSV columns

Transaction CSV requires `amount,description`; communications CSV requires `content,timestamp,authorization_ref`. Timestamps must be ISO 8601. Additional columns are retained in provenance. Rows with missing required content, invalid numeric/date values, missing archive authorization references, or duplicates remain in the import table with their row number and validation error. When `case_id` is provided, valid rows also become case evidence. Invalid rows are never silently discarded.
