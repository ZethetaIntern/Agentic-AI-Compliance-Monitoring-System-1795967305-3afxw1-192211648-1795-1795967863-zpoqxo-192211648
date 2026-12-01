# Security Guide

## Prototype controls

The backend keeps provider keys server-side, validates Pydantic request models, bounds CSV upload size, accepts CSV only, checks required columns and values, retains invalid rows with errors, limits CORS to configured origins, and returns generic messages for unhandled failures. LLM prompts treat supplied evidence as untrusted data. Gemini output must contain known evidence IDs and is rejected otherwise. No arbitrary code execution, shell tool, or model-generated SQL is exposed.

## Current limitations

There is no authentication or authorization enforcement, reviewer identity is self-entered, there is no malware scanning or secure object store, the SQLite DB is writable by the local process, and hash-linked audit rows have no external immutable checkpoint or signing service. The prototype is not certified and does not establish compliance with any regulatory regime.

Do not submit real customer, employee, trading, communication, or privileged data. Before any institution deployment, add SSO/MFA, case/field-level RBAC and jurisdiction controls, managed secret/key rotation, upload scanning, encryption and secure backup, approved evidence storage, immutable audit checkpoints, privacy/residency review, vendor/data processing approval for Gemini, rate limiting, threat modeling, incident response, penetration testing, and independent policy/model validation.
