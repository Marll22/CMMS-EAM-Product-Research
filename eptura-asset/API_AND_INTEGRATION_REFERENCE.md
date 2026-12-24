# Eptura Asset (ManagerPlus / Hippo) — API & Integration Reference

## 1. API Version 2 & Authentication (verified from extracted ManagerPlus API PDF)
- **Header-Based Auth (API v2):** API keys are no longer accepted in URL query strings (`?api_key=...`); they **must** be supplied in the `Authorization` HTTP header.
- **Service Account Setup:** Integrations require a dedicated API-enabled service account provisioned with database name, email, and password (with Eptura technical support enabling the connector).
- **Use Cases:** Data synchronization with ERP/HR/telematics systems and centralizing data for Business Intelligence (BI) dashboards.

## 2. Collected Official Specs
- `specs/managerplus-api-extracted.txt` — Extracted text from Eptura's official *ManagerPlus API* PDF (`knowledge.eptura.com`).

## Verified Sources
- https://knowledge.eptura.com/@api/deki/pages/6005/pdf/ManagerPlus%2BAPI.pdf?stylesheet=default